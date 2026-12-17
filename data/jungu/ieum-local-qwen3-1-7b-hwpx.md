# JUNGU/ieum-local-qwen3-1.7b-hwpx

## Resumen

ieum-local-qwen3-1.7b-hwpx es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario JUNGU para el proyecto IeumOffice (이음오피스). El modelo está especializado en la generación y manipulación de documentos en formato HWPX (el formato abierto de documentos de la suite Hancom Office, estándar en Corea del Sur) y está diseñado para ejecutarse localmente en CPU.

La relevancia del modelo radica en su enfoque: en lugar de un asistente generalista, es un modelo pequeño (1,7B parámetros base) destilado a partir de datos generados por un "profesor frontera" sobre siete tipos de documentos HWPX, con énfasis en el enrutamiento de habilidades (skill routing) y la precisión semántica. El autor publica el adaptador LoRA (PEFT) y una cuantización GGUF Q5_K_M de 1,37 GiB, pensada para despliegue en CPU con llama-server.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no documentados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (base Qwen3-1.7B; el autor indica 34,87M parámetros entrenables en el adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de despliegue usa `--ctx-size 8192` |
| Tipos de cuantizacion | GGUF Q5_K_M (1.471.811.232 bytes, 1,37 GiB) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B (commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) y se ajusta con LoRA de rango 32 y alpha 64 sobre 7 proyecciones, con 34,87 millones de parámetros entrenables. El entrenamiento utiliza teacher-forcing restringido al turno del asistente (assistant-only teacher-forcing) y el checkpoint publicado corresponde al paso `runs/v5/step-00290`.

Los datos de entrenamiento provienen del dataset JUNGU/ieumoffice-hwpx-distill-v5, descrito por el autor como datos de destilación de un profesor frontera especializados en siete tipos de documentos HWPX, con énfasis en contraste semántico fino. La model card menciona etiquetas think del modelo base, pero no detalla el uso de RLHF, DPO ni otros métodos de alineación. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia al propio dataset.

## Capacidades

- Generación de texto en coreano orientada a tareas de oficina y documentos HWPX.
- Enrutamiento de habilidades (skill routing): selección de la habilidad adecuada o rechazo de la petición, con 69/70 aciertos en la evaluación FINAL.
- Generación de documentos HWPX: construcción de archivos `.hwpx` y validación de XML, con 23/24 aciertos en la evaluación BLIND_V5.
- Cumplimiento de la estructura normativa HWPX (`gosu`/`exam`), con 23/24 aciertos.
- Ejecución de procedimientos MCP HWPX: 4/4 aciertos.
- Razonamiento semántico en casos trampa: 6/14 aciertos en la evaluación BLIND_V5.
- Capacidad conversacional (tag `conversational`).
- No se documentan capacidades de visión, audio ni tool calling genérico fuera del flujo MCP HWPX.

## Casos de uso

- Automatización de documentos HWPX en entorno de oficina: el modelo genera y estructura archivos `.hwpx` conformes a la norma, útil para flujos administrativos en Corea del Sur donde HWPX es el formato estándar.
- Enrutamiento de peticiones en un asistente de oficina: dado un mensaje del usuario, el modelo decide qué habilidad aplicar o si debe rechazar la petición, con una tasa de acierto de 69/70 en la evaluación del autor.
- Ejecución de procedimientos MCP HWPX: el modelo puede orquestar llamadas a herramientas MCP específicas de HWPX (4/4 en la evaluación), integrándose en un agente local.
- Despliegue local en CPU sin GPU: la cuantización Q5_K_M de 1,37 GiB permite ejecutar el modelo con llama-server en equipos sin acelerador, con `--ctx-size 8192` y 6 hilos en el ejemplo del autor.
- Edición asistida de documentos con validación estructural: el modelo produce XML HWPX válido (23/24) y respeta las reglas de estructura `gosu`/`exam`, reduciendo errores de formato en producción.
- Integración en IeumOffice mediante descarga integrada: el proyecto ofrece un menú de configuración (설정 → AI → 로컬 AI → 내장 로컬 모델 바로 받기) para descargar y ejecutar el modelo con un clic.
- Reentrenamiento y fusión del adaptador: el adaptador LoRA en `lora-adapter/` (`adapter_model.safetensors` y `adapter_config.json`) puede cargarse sobre Qwen3-1.7B para ajustes posteriores o fusión de pesos.

## Benchmarks y rendimiento

Evaluación independiente a ciegas BLIND_V5 (28 casos HWPX + 14 trampas semánticas + 6 de control), ejecutada en CPU con `llama-server b12774` y Q5_K_M:

| Metrica | Base (Qwen3-1.7B) | V4C (profesor 4B) | V5 (este modelo) |
|---|---:|---:|---:|
| Enrutamiento global (48) | 22/48 | 47/48 | 47/48 |
| Aprobación completa global (42) | 4/42 | 20/42 | 29/42 |
| Documento HWPX aprobado completo (24) | 1/24 | 14/24 | 19/24 |
| Construcción `.hwpx` y XML (24) | 11/24 | 18/24 | 23/24 |
| Estructura normativa HWPX `gosu`/`exam` (24) | 2/24 | 21/24 | 23/24 |
| Procedimiento MCP HWPX (4) | 0/4 | 4/4 | 4/4 |
| Trampas semánticas de alta dificultad (14) | 3/14 | 2/14 | 6/14 |

Evaluación holdout FINAL (70 clasificaciones / 60 documentos):

| Metrica | V4C (profesor 4B) | V5 (este modelo) |
|---|---:|---:|
| Selección y rechazo de habilidad (70) | 70/70 | 69/70 |
| Primer borrador con habilidad designada (60) | 51/60 | 54/60 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el autor indica despliegue en CPU. El archivo GGUF Q5_K_M ocupa 1,37 GiB, por lo que la memoria necesaria ronda esa cifra más la caché de contexto.
- GPU recomendadas: no disponibles; el modelo está pensado para CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 1,37 GiB, aunque no está documentado.
- Opciones de despliegue: llama-server (`llama.cpp`, build b12774 en las pruebas del autor), con ejemplo `llama-server --host 127.0.0.1 --port 18180 --model v5-hwpx-q5_k_m.gguf --ctx-size 8192 --threads 6 --alias ieum-local-hwpx-1.7b`. También mediante el menú integrado de IeumOffice y como adaptador PEFT LoRA sobre Qwen3-1.7B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ieum-local-qwen3-1.7b-hwpx (V5) | Base 1,7B + LoRA 34,87M | No disponible (ejemplo con 8192) | 29/42 aprobación completa; 23/24 XML HWPX | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Base Qwen3-1.7B | 1,7B | No disponible | 4/42 aprobación completa; 11/24 XML HWPX | Apache 2.0 | Hugging Face |
| V4C (profesor 4B, versión previa) | No disponible (profesor 4B) | No disponible | 20/42 aprobación completa; 18/24 XML HWPX | No disponible | Referenciado en la model card |

No se dispone de comparativas con otros modelos especializados en HWPX en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en coreano y en documentos HWPX; su rendimiento fuera de ese dominio no está documentado y previsiblemente será limitado.
- La tasa de acierto en trampas semánticas de alta dificultad es baja (6/14), lo que indica riesgo de errores en casos ambiguos o adversariales.
- Riesgo de alucinación en la generación de contenido de documentos: no se documentan mecanismos de verificación más allá de la validación estructural XML.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta restricciones adicionales ni condiciones de atribución específicas más allá de la licencia.
- El modelo está publicado con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- El adaptador LoRA y el GGUF se publican sin verificación independiente de los benchmarks por parte de terceros.
- El contexto efectivo en despliegue depende de la configuración de llama-server; no se documenta una longitud de contexto nativa específica para el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JUNGU/ieum-local-qwen3-1.7b-hwpx
- Dataset de entrenamiento: https://huggingface.co/datasets/JUNGU/ieumoffice-hwpx-distill-v5
- Logs de experimentos (Trackio): https://huggingface.co/spaces/JUNGU/ieumoffice-local-trackio
- Repositorio IeumOffice: https://github.com/pblsketch/ieumoffice
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
