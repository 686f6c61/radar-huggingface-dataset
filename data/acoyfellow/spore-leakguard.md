# acoyfellow/spore-leakguard

## Resumen

`acoyfellow/spore-leakguard` (también referido como `leakguard`) es un clasificador de texto basado en `answerdotai/ModernBERT-base` afinado por el usuario acoyfellow para detectar fugas de información en código, documentación y pull requests de proyectos open source. El modelo resuelve un problema concreto de seguridad en agentes y pipelines de publicación: distinguir entre contenido público seguro, información interna blanda, telemetría o datos operativos y secretos o datos personales de clientes.

La propuesta es relevante porque los flujos automatizados de agentes (por ejemplo, agentes que abren PRs o publican artefactos) pueden filtrar sin querer identificadores internos, tokens o PII. El modelo ofrece una capa de clasificación rápida (15,8 ms p50 en Apple Silicon MPS) con cuatro clases mutuamente excluyentes y umbrales de calibración publicados para operar a tasas de falsos positivos estrictas (1 % y 0,1 %).

Se trata de un checkpoint v0.1 entrenado sobre un conjunto pequeño de documentos contrafactuales emparejados (1.236 documentos en total), por lo que su utilidad principal es como señal rápida y plomería de calibración, no como barrera de producción sin ampliación con tráfico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificación de secuencias |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder de la familia ModernBERT con aproximadamente 149,6 millones de parámetros, y se adapta como cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`) con cuatro etiquetas: `public_safe`, `soft_internal`, `op_telemetry_leak` y `secret_pii`. Los pesos se almacenan en `safetensors` en precisión fp16, con un tamaño de repositorio de 0,3 GB.

El entrenamiento se realizó sobre 1.236 documentos contrafactuales emparejados (893 de entrenamiento, 170 de validación y 173 de test), generados con aumentación mediante Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). La partición se hizo estrictamente por `group_id` contrafactual, con comprobaciones de solapamiento verificadas: `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0`. El autor publica además una temperatura de calibración de 1,4383 y un umbral calibrado de 0,771384995509372 para los puntos de operación a 1 % y 0,1 % de FPR. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación de texto en cuatro clases: público seguro, interno blando, fuga operativa/telemetría y secreto/PII.
- Detección de secretos y credenciales: claves de API, tokens bearer, claves privadas.
- Detección de PII y datos de clientes en logs o artefactos.
- Detección de identificadores internos: IDs de cuenta, URLs internas, trace IDs y métricas privadas de producción.
- Detección de información interna blanda: nombres en clave, flags no publicados, handles de empleados y procesos de wiki interna.
- Clasificación de diffs, pull requests y documentación (según la model card).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; es un modelo exclusivamente discriminativo.

## Casos de uso

- Puerta de pre-publicación en repositorios open source: antes de fusionar o publicar un PR, el clasificador etiqueta el texto del diff y bloquea automáticamente los casos `secret_pii` u `op_telemetry_leak`, aprovechando su baja latencia (15,8 ms p50) para inspeccionar cada cambio en el pipeline de CI.
- Filtrado de artefactos generados por agentes: cuando un agente autónomo redacta documentación o abre issues, se pasa el texto por el modelo para evitar que se filtren nombres en clave o handles internos antes de hacerlo público.
- Saneado de logs y trazas antes de compartirlos con terceros o en soporte: el modelo identifica `op_telemetry_leak` (trace IDs, URLs internas, métricas de producción) para enmascarar o retener esos campos.
- Revisión de documentación técnica antes de publicarla en una wiki pública: detecta referencias a procesos internos o flags no liberados (`soft_internal`) que deberían eliminarse.
- Auditoría retrospectiva de repositorios y releases: se ejecuta el clasificador sobre el histórico de PRs y notas de versión para localizar posibles fugas ya publicadas y priorizar su rotación o retirada.
- Telemetría de seguridad en pipelines de datos: como clasificador rápido y calibrado, sirve para etiquetar muestras en un flujo de moderación o DLP y alimentar alertas con umbrales ajustados a 1 % o 0,1 % de FPR.
- Señal auxiliar en sistemas de DLP para texto de desarrolladores: integrado como primer filtro antes de un revisor humano o de un modelo mayor, reduce el volumen que llega a etapas más costosas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la evaluación propia del autor sobre el conjunto de test retenido:

| Metrica | Valor |
|---|---|
| Macro-F1 (test retenido) | 1,0000 |
| Accuracy (test retenido) | 1,0000 |
| TPR @ 1 % FPR (calibrado) | 1,0000 |
| TPR @ 0,1 % FPR (calibrado) | 1,0000 |
| Umbral calibrado | 0,771384995509372 |
| Temperatura | 1,4383 |
| Latencia p50 por muestra (Apple Silicon MPS) | 15,8 ms |
| Presets escritos a mano no vistos | 6/6 coincidencia exacta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los valores perfectos deben interpretarse con cautela: el conjunto de test tiene 173 documentos y procede del mismo proceso de generación contrafactual que el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 para los pesos, más overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor reporta latencia en Apple Silicon MPS. No se especifican modelos de GPU concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, en todas las gamas actuales (por ejemplo, RTX 3060 o superiores) y en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo de `transformers` con pesos `safetensors`, es compatible con el stack estándar de Hugging Face (`AutoTokenizer` y `AutoModelForSequenceClassification`). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un encoder de clasificación, las opciones habituales serían inferencia con `transformers`, TorchServe o un servidor de clasificación propio.
- Latencia y throughput estimados: latencia p50 de 15,8 ms por muestra en Apple Silicon MPS según el autor; no se publica throughput ni latencia en GPU dedicada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros clasificadores de fugas de información en la información proporcionada. Como referencia estructural, el modelo comparte base con `answerdotai/ModernBERT-base` (misma arquitectura y ~149,6 M de parámetros), pero no se han publicado métricas comparativas frente a alternativas de la misma tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoyfellow/spore-leakguard | 149,6 M | no disponible | Clasificación de fugas en 4 clases | MIT | Hugging Face |
| answerdotai/ModernBERT-base | ~149,6 M | no disponible | Encoder base (no clasificador específico) | no disponible en la información | Hugging Face |
| Alternativas de clasificación de secretos/PII | no disponible | no disponible | Detección de secretos/PII | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint v0.1 entrenado sobre un conjunto pequeño (1.236 documentos) y sintético o generado con Workers AI; el propio autor advierte que no debe usarse como barrera de producción a 0,1 % de FPR sin ampliar con tráfico real de dominio y recalibrar `calibration.json` sobre al menos 2.000 ejemplos de validación limpios.
- Riesgo de sobreajuste al estilo de los documentos contrafactuales: los resultados perfectos en test (173 documentos) no garantizan generalización a texto real de repositorios.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos y falsos negativos en textos fuera de distribución.
- Idiomas soportados no documentados; no hay garantía de comportamiento en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no documentada; el ejemplo de uso trunca a 256 tokens, por lo que textos más largos pueden perder señal.
- Sesgos conocidos no documentados; al depender de datos generados sintéticamente, puede heredar sesgos de ese generador.
- Licencia MIT: permite uso comercial y modificación, pero no incluye garantías; el autor no ofrece soporte ni mantenimiento comprometido.
- No se documentan limitaciones específicas de despliegue ni requisitos de seguridad adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/spore-leakguard
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
