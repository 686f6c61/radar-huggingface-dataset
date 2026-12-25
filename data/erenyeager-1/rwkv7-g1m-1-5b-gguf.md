# erenyeager-1/RWKV7-G1m-1.5B-GGUF

## Resumen

RWKV7-G1m-1.5B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 G1m de 1.500 millones de parámetros, publicada por el usuario erenyeager-1 a partir del checkpoint original de BlinkDL (rwkv7-g1, revisión G1m de noviembre de 2026). RWKV-7, conocido como "Goose", es una arquitectura de lenguaje autorregresiva sin atención: emplea un estado recurrente de tamaño constante en lugar de una caché KV que crece con la secuencia, lo que se traduce en un coste de memoria y de cómputo por token constante durante la inferencia y en la posibilidad de entrenar de forma paralela.

El paquete está orientado a inferencia local con Ollama (a partir de la versión 0.33.2, que incorpora soporte para RWKV-7) y llama.cpp, e incluye cinco variantes de cuantización que van desde Q4_K_M (0,95 GiB) hasta FP16 (2,87 GiB), además de un `Modelfile.ollama` con la plantilla conversacional Go Bot y una configuración de muestreo predefinida.

Su relevancia actual radica en que permite ejecutar un modelo de 1.5B con un contexto declarado de 65.536 tokens en hardware de consumo, con una huella de estado recurrente que no aumenta con la longitud del prefijo. Conviene subrayar que se trata de un modelo base, no de un asistente alineado para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), recurrente causal sin atención (transformer-like recurrente, estado fijo) |
| Parametros totales | 1.527.799.808 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (según el checkpoint fuente `ctx65536` y `num_ctx 65536` del Modelfile) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16 (casi todo F16) |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también checkpoint original en `.pth` en el repositorio de BlinkDL) |

## Arquitectura y entrenamiento

RWKV-7 es un modelo de lenguaje causal recurrente en el que cada capa mantiene un estado de tamaño fijo que se actualiza token a token, en lugar de almacenar las claves y valores de todos los tokens previos. Esto implica que el trabajo computacional por token generado es constante independientemente de la longitud del contexto y que el estado recurrente ocupa un espacio fijo, aunque el consumo total de memoria sigue dependiendo de los pesos seleccionados, del runtime, de la configuración de contexto, del tamaño de lote y del backend de hardware. La propiedad de entrenamiento en paralelo se conserva, a diferencia de las RNN clásicas.

Esta publicación es únicamente una conversión a GGUF del checkpoint G1m del modelo base `BlinkDL/rwkv7-g1` (archivo fuente inmutable `rwkv7-g1m-1.5b-20261130-ctx65536.pth`, 3.055.444.605 bytes). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de ajuste como RLHF o DPO. El GGUF incrusta en `tokenizer.chat_template` la plantilla Jinja NAS G1m exacta, y el `Modelfile.ollama` proporciona una plantilla `TEMPLATE` explícita en Go para conversaciones ordinarias tipo Bot, con un flag `.Think` que abre la etiqueta think cuando está activo y emite la etiqueta think vacía cuando está desactivado.

## Capacidades

- Generación de texto causal en modo base: continuación, redacción y respuesta a prompts, con la salvedad de que no está ajustado para seguir instrucciones de forma fiable.
- Interfaz conversacional mediante la plantilla Go Bot incluida en el Modelfile, con stops predefinidos (`✿`, `\nUser:`, `\n### User`).
- Modo de razonamiento conmutable mediante el flag `.Think` de la plantilla de Ollama (etiquetas think activadas o vacías).
- Multilingüismo declarado en 12 idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Contexto largo de hasta 65.536 tokens con coste por token constante, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecución local en Ollama y llama.cpp, con integración en pipelines de inferencia locales y sin dependencia de servicios en la nube.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Inferencia local en portátiles y equipos de sobremesa: con la variante Q6_K (1,24 GiB) o Q4_K_M (0,95 GiB) el modelo cabe en memoria de CPU o en GPUs de gama media, lo que permite generar texto sin conexión y sin coste por token.
- Procesamiento de documentos largos: el contexto de 65.536 tokens y el estado recurrente constante permiten resumir, extraer información o responder preguntas sobre contratos, informes o expedientes extensos en una sola pasada, sin que la memoria crezca con el prefijo.
- Continuación de texto y generación creativa en modo base: al ser un modelo no alineado, encaja en tareas de autocompletado, redacción asistida y generación de borradores donde se controla el prompt y no se requiere obediencia estricta a instrucciones.
- Chat experimental multi-turno local: la plantilla Go Bot y los parámetros de muestreo incluidos (temperature 0.96, top_p 0.9, frequency_penalty 0.09, presence_penalty 1.0) permiten montar un bot conversacional de bajo coste para pruebas y prototipos.
- Prototipado de aplicaciones multilingües: la cobertura de 12 idiomas permite evaluar traducción, resumen y generación en español, francés, alemán, chino, árabe o vietnamita antes de pasar a un modelo mayor o a un servicio gestionado.
- Evaluación de arquitecturas recurrentes en investigación: útil para comparar el rendimiento y el consumo de memoria de un modelo sin atención frente a transformers equivalentes en tareas de perplejidad, longitud de contexto y throughput por token.
- Despliegue en entornos con restricciones de memoria: al no mantener una caché KV creciente, es adecuado para dispositivos embebidos, contenedores con límites estrictos de RAM y servidores que atienden muchas sesiones concurrentes con estado recurrente acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 0,95 GiB de pesos con Q4_K_M, 1,09 GiB con Q5_K_M, 1,24 GiB con Q6_K, 1,58 GiB con Q8_0 y 2,87 GiB con FP16, a los que hay que sumar estado recurrente, contexto configurado, tamaño de lote y overhead del runtime. El tamaño del archivo no garantiza el consumo total de RAM o VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4–Q8; RTX 4060, RTX 3060, RTX 4090, A100 y H100 son válidas, aunque el modelo está dimensionado para consumo, no para centros de datos.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales con 4 GB o más de VRAM, y también en modo CPU mediante llama.cpp.
- Opciones de despliegue: Ollama 0.33.2 o superior (con `Modelfile.ollama` y `num_ctx 65536`), llama.cpp, y cualquier runtime compatible con GGUF que soporte la arquitectura RWKV-7. vLLM y TGI no están documentados como compatibles en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura garantiza trabajo constante por token generado, pero no se publican cifras de tokens por segundo ni de latencia en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1m-1.5B-GGUF (este) | 1,53B | 65.536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | GGUF en Hugging Face; base original en BlinkDL/rwkv7-g1 |
| BlinkDL/rwkv7-g1 (checkpoint fuente) | 1,53B | 65.536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | Pesos `.pth` |
| Alternativas transformer de ~1,5B (p. ej. familia Qwen2.5-1.5B, Llama-3.2-1B) | ~1–1,5B | variable según modelo | Transformer con atención | variable según modelo | no verificado en la información disponible comparativa |

Los modelos comparables concretos y sus cifras no están disponibles en la información proporcionada; la comparación se limita a la categoría de modelos transformer de tamaño similar, cuyo contexto y consumo de memoria crecen con la secuencia frente al estado fijo de RWKV-7.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado para instrucciones: la propia model card advierte de que la interfaz conversacional puede no seguir instrucciones de forma consistente.
- Riesgo de alucinación inherente a un modelo de 1,5B sin ajuste supervisado; no debe usarse en producción para tareas que requieran exactitud factual sin verificación.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque al entrenarse con datos web y multilingües se esperan sesgos de dominio e idioma; el inglés y el chino son los idiomas de referencia.
- Idioma y contexto: aunque se declaran 12 idiomas, no hay evaluación pública del rendimiento por idioma; el español se lista sin métricas.
- Restricción de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; conviene revisar las condiciones del checkpoint original y del runtime (Ollama 0.33.2 o superior).
- Dependencia de versión: el soporte de RWKV-7 en Ollama requiere la versión 0.33.2 o posterior; versiones anteriores no cargarán el modelo correctamente.
- Integridad de archivos: el repositorio proporciona SHA-256 por archivo; se recomienda verificar las sumas antes de usar, especialmente por el tamaño del repo (8,3 GB).
- El estado recurrente constante no implica consumo constante de memoria total: la memoria depende de los pesos, el runtime, la configuración de contexto, el lote y el backend.
- No se documentan capacidades de tool calling, function calling ni uso como agente; no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/erenyeager-1/RWKV7-G1m-1.5B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint fuente directo: https://huggingface.co/BlinkDL/rwkv7-g1/blob/336a1f0f7464e91992b4623cbab0ff1374cae0af/rwkv7-g1m-1.5b-20261130-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web del proyecto: https://www.rwkv.com/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
