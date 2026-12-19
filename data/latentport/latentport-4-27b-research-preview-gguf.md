# latentport/latentport-4-27b-research-preview-GGUF

## Resumen

LatentPort-4-27B Research Preview es un puente de transferencia de estado entre dos modelos de la familia Qwen: Qwen3.5-4B (como modelo fuente) y Qwen3.8-27B (como modelo destino). Desarrollado por Simon P. Villani bajo el proyecto LatentPort, no es un modelo de lenguaje independiente, sino un artefacto que captura el estado oculto (atención, estado recurrente, convolución y estado oculto terminal) generado por el modelo pequeño tras procesar el prompt y lo traduce para inicializar el modelo grande, de modo que este último no necesita procesar los tokens del prompt.

La propuesta técnica es reducir el tiempo hasta el primer token (TTFT) en el modelo de 27B aprovechando el prefill ya realizado por el modelo de 4B, transfiriendo el estado en lugar de repetir el cálculo. En la evaluación publicada con configuración NF4/BF16 sobre una RTX 5090, el sistema compuesto mejora el éxito estricto en tareas frente al 4B nativo (23/64 frente a 11/64 en la confirmación B) y acelera el TTFT entre 1,65x y 2,19x en prompts de 2K a 16K tokens, aunque el 27B nativo sigue siendo superior en calidad global.

Es relevante ahora porque explora una vía de optimización de inferencia poco común (transferencia de estado entre modelos de distinto tamaño) y porque el repositorio GGUF se distribuye como vista previa de investigación archivada, con artefactos y manifiestos de procedencia, mientras el proyecto recomienda usar el repositorio canónico LPBridge para nuevas aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de transferencia de estado (hybrid-composite) entre Qwen3.5-4B y Qwen3.8-27B; no es un transformer standalone |
| Parametros totales | 644.583.547 (metadatos del Hub para los pesos del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de los modelos base, no especificada en la ficha) |
| Tipos de cuantizacion | GGUF (preview); runtime de investigación NF4/BF16 para la evaluacion publicada |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 (pesos del puente; los modelos base conservan sus licencias) |
| Formato de pesos | GGUF y artefactos nativos del puente; manifiestos y recibos SHA-256 |

## Arquitectura y entrenamiento

El artefacto implementa un mecanismo de transferencia de estado entre un modelo fuente (Qwen3.5-4B) y un modelo destino (Qwen3.8-27B). El modelo de 4B procesa el prompt completo, incluida la pregunta, y captura cuatro tipos de estado: atención, estado recurrente, convolución y estado oculto terminal. El puente traduce ese estado a un formato compatible con el modelo de 27B, que lo instala y comienza la generación sin haber procesado ningún token del prompt. La model card describe el sistema como "hybrid-composite" con etiquetas de kv-cache-transfer, cross-model-transfer y recurrent-state, lo que sugiere que el destino puede ser un modelo híbrido con componentes recurrentes además de atención.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación publicada se realizó con un runtime de investigación fijado (NF4/BF16) sobre RTX 5090, Windows x64, Python 3.11 y CUDA 13.0, con modelos y puente residentes en memoria. La model card advierte explícitamente que el preview está ligado a la pareja exacta de checkpoints y al runtime registrado en su manifiesto, y que no debe inferirse compatibilidad con otros checkpoints ni con cargadores GGUF estándar.

## Capacidades

- Transferencia de estado entre Qwen3.5-4B y Qwen3.8-27B para evitar el prefill completo en el modelo grande.
- Reducción del tiempo hasta el primer token (TTFT) en el modelo destino: hasta 2,19x en prompts de ~16K tokens según la evaluación publicada.
- Captura y traducción de estado de atención, recurrente, convolución y estado oculto terminal.
- Ejecución en runtime de investigación con cuantización NF4/BF16 y artefactos GGUF.
- No es un modelo de generación autónomo: requiere el paquete LatentPort y los modelos base para funcionar.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Soporte multilingüe limitado al inglés según los metadatos.

## Casos de uso

- Investigación en optimización de inferencia: servir como banco de pruebas para estudiar la transferencia de estado entre modelos de distinto tamaño y medir su impacto en TTFT y calidad, usando los manifiestos y `COMPOSITE_RESULTS.json` incluidos en el repositorio.
- Reducción de latencia en asistentes conversacionales con prompts largos: en escenarios donde el usuario envía contextos de 8K-16K tokens, el compuesto reduce el TTFT del modelo de 27B de 8,871 s a 4,459 s (~8K) y de 24,663 s a 11,087 s (~16K) en la configuración evaluada, lo que mejora la percepción de respuesta inmediata.
- Evaluación comparativa de puentes de estado: reproducir la evaluación publicada (panel A y confirmación B, 64 tareas cada uno) para validar la metodología de transferencia frente a los modelos nativos.
- Integración en pipelines de investigación reproducibles: el repositorio conserva manifiestos, artefactos del puente y recibos SHA-256 que permiten reconstruir exactamente las revisiones evaluadas, útil para auditoría de resultados.
- Prototipado de arquitecturas híbridas: explorar cómo se comporta un modelo destino con componentes recurrentes cuando recibe estado traducido en lugar de prefill convencional.
- Estudio de degradación de calidad por transferencia: comparar el éxito estricto del compuesto (23/64 en confirmación B) frente al 27B nativo (29/64) para cuantificar la pérdida de calidad asociada a la optimización de latencia.

## Benchmarks y rendimiento

Evaluación publicada del puente congelado LatentPort-4+27B frente a los modelos nativos (configuración NF4/BF16, RTX 5090; el 4B lee el prompt completo incluida la pregunta y el 27B procesa cero tokens del prompt):

| Tareas completadas | 4B nativo | LatentPort-4+27B | 27B nativo |
|---|---:|---:|---:|
| Panel A (64 tareas) | 9 / 64 | 26 / 64 | 29 / 64 |
| Confirmación independiente B (64 tareas) | 11 / 64 | 23 / 64 | 29 / 64 |

En la confirmación B, el compuesto mejora el éxito estricto en 18,75 puntos porcentuales sobre el 4B nativo (intervalo pareado del 95 %: +0,74 a +33,92 puntos). El 27B nativo sigue siendo superior en conjunto. La model card indica que son tareas públicas adaptadas y propias, no puntuaciones oficiales de leaderboard.

Tiempo hasta el primer token (TTFT):

| Longitud de prompt | Mediana 27B nativo | Mediana compuesto | Aceleración TTFT pareada (IC 95 %) |
|---|---:|---:|---:|
| Corto | 0,603 s | 0,513 s | 1,06x (0,87–1,29) |
| ~2K | 2,148 s | 1,295 s | 1,65x (1,61–1,69) |
| ~8K | 8,871 s | 4,459 s | 2,01x (1,96–2,05) |
| ~16K | 24,663 s | 11,087 s | 2,19x (2,15–2,23) |

En las 32 peticiones, la aceleración TTFT pareada fue de 1,67x (IC 95 %: 1,49–1,86). Ocho peticiones independientes por longitud, tres repeticiones pareadas por petición; las ratios son estimaciones geométricas pareadas, no cocientes de las medianas mostradas. El TTFT incluye prefill de la fuente, traducción de estado, instalación y primer token emitido; excluye la carga en frío. El primer token emitido puede ser un token de razonamiento o control, no texto de respuesta útil. La model card advierte que estos resultados no demuestran respuestas completas más rápidas ni mayor throughput de decodificación, y que las puntuaciones de calidad no se han reestablecido para el runtime GGUF.

## Requisitos de hardware

- La evaluación publicada se ejecutó en una NVIDIA RTX 5090 con runtime de investigación fijado NF4/BF16, modelos y puente residentes en memoria.
- El preview GGUF original estaba dirigido a Windows x64, Python 3.11, CUDA 13.0 y NVIDIA RTX 5090 (Blackwell).
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 24,7 GB y los modelos base (4B y 27B) deben residir simultáneamente en memoria según la configuración descrita.
- No se documenta compatibilidad con GPU consumer distintas de la RTX 5090 ni con cargadores GGUF estándar.
- Opciones de despliegue: paquete LatentPort (PyPI) con API `lp.load(...)`; el repositorio canónico LPBridge es el recomendado para nuevas aplicaciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT mediano del compuesto de 0,513 s (prompt corto), 1,295 s (~2K), 4,459 s (~8K) y 11,087 s (~16K) en la configuración evaluada. Throughput de decodificación: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (confirmación B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentPort-4+27B (compuesto) | Puente de 644M sobre 4B + 27B | No disponible | 23 / 64 éxito estricto; TTFT 1,67x pareado | Apache-2.0 (puente) | Hugging Face (preview archivado) |
| Qwen3.5-4B nativo | 4B | No disponible | 11 / 64 éxito estricto | Licencia del modelo base | Hugging Face |
| Qwen3.8-27B nativo | 27B | No disponible | 29 / 64 éxito estricto | Licencia del modelo base | Hugging Face |

No se dispone de datos de benchmarks oficiales ni de comparativas con otros puentes de transferencia de estado en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje independiente: requiere el paquete LatentPort y ambos modelos base para funcionar.
- El preview está ligado a la pareja exacta de checkpoints y al runtime registrado en su manifiesto; no debe asumirse compatibilidad con otros checkpoints ni con cargadores GGUF estándar.
- Las puntuaciones de calidad NF4/BF16 no son puntuaciones de calidad del runtime GGUF y no describen el puente canónico actual.
- El TTFT en caliente excluye la carga en frío y no demuestra aceleración de respuestas completas ni de throughput de decodificación.
- El primer token emitido puede ser un token de razonamiento o control, no texto de respuesta útil.
- La evaluación de prosa se realizó con grading por IA a ciegas de identidad; las diferencias de plantilla y los juicios ambiguos limitan la generalización.
- El 27B nativo sigue siendo superior en calidad global (29/64 frente a 23/64 en confirmación B).
- Los modelos base y las dependencias nativas conservan sus respectivas licencias; la licencia Apache-2.0 cubre solo los pesos del puente.
- Idioma soportado limitado al inglés según los metadatos.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/latentport-4-27b-research-preview-GGUF
- Repositorio canónico LPBridge: https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Resultados compuestos (machine-readable): COMPOSITE_RESULTS.json (incluido en el repositorio)
