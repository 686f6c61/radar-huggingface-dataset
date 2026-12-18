# h2oai/h2o-lightning-4b-nemotron-nano

## Resumen

H2O-Lightning-4B-Nemotron-Nano es un modelo de decisión de 4.000 millones de parámetros desarrollado por H2O.ai, construido mediante ajuste fino sobre nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. A diferencia de un modelo generativo convencional, su tarea es responder preguntas de decisión tipadas sobre un registro (un documento, un ticket, una política o una conversación) devolviendo una distribución de probabilidad sobre las opciones posibles: elección entre alternativas nombradas (choice), verdadero/falso (yes/no) o un nivel ordinal en una escala (score).

El modelo lee únicamente texto y está diseñado para ejecutarse sobre vLLM 0.30.0 sin modificaciones, con un pequeño shim delante (`lightning_nemo4b_shim.py`). Cada decisión se resuelve en un único forward pass y un único token de salida, de modo que el coste computacional depende solo de los tokens de entrada y no de la generación. Esta propiedad lo hace especialmente adecuado para enrutamiento, clasificación y calibración a gran escala con latencias muy bajas.

Su relevancia actual radica en la combinación de tamaño reducido (3.973.556.832 parámetros), calibración explícita de probabilidades y umbrales de enrutamiento medidos, que permiten derivar decisiones inciertas a un modelo mayor o a una persona con tasas de error controladas. El modelo está publicado en Hugging Face con licencia NVIDIA Nemotron Open Model License y su modelo base es de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer, según el tag de arquitectura del Hub) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en la configuración servida; admite hasta 131.072 tokens con `MAX_LEN=131072` |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el repo ocupa 15,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (librería transformers, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo se construye sobre nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un transformer de aproximadamente 4.000 millones de parámetros con arquitectura `nemotron_h`. H2O.ai realiza un ajuste fino orientado a decisión tipada, con cabecera de salida en `float32` (`head_dtype: "float32"` en `config.json`) para que vLLM calcule los logits en precisión fp32 y las probabilidades resultantes sean utilizables para calibración y umbrales.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta un mecanismo de gestión de estado: cuando un registro supera el presupuesto de 12.000 tokens, se conservan la cabeza y la cola alrededor de una línea `...`, de modo que ninguna entrada larga se rechaza por longitud. El modelo se sirve con vLLM 0.30.0 y un shim en Python de biblioteca estándar (más el paquete `tokenizers`), y cada decisión consume un único token de salida.

## Capacidades

- Decisión tipada con distribución de probabilidad: `choice` (una entre opciones nombradas), `yes/no` (probabilidad de que una afirmación sea cierta) y `score` (nivel ordinal con su distribución).
- Calibración de confianza: probabilidades utilizables directamente para umbrales de enrutamiento.
- Procesamiento de registros largos: documentos, tickets, políticas y conversaciones, con recorte cabeza-cola por encima de 12.000 tokens.
- Modo de enrutamiento opcional (`routing mode`) que desactiva el suelo de las respuestas yes/no para despliegues con fallback.
- Entrada exclusivamente textual; no procesa imágenes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada ticket en categorías nombradas (`choice`) y escalar automáticamente los casos con probabilidad superior por debajo del umbral. Con umbral 0,9 se escala el 56,9 % de las preguntas de tipo choice y la precisión sobre el resto sube al 96,9 %, con solo un 1,3 % de errores confiados.
- Moderación y filtrado de contenido: evaluar afirmaciones binarias (`yes/no`) sobre textos de usuario con una latencia p50 de 0,027 s en L40S, adecuada para filtrar en línea.
- Evaluación de cumplimiento de políticas: dado un documento y una política, devolver la probabilidad de que se cumpla cada cláusula, aprovechando el presupuesto de contexto de 40.960 tokens.
- Puntuación ordinal de calidad: asignar niveles en escalas definidas (`score`) a respuestas, resúmenes o conversaciones, con distribución completa para detectar casos ambiguos.
- Enrutamiento entre modelos: usar el modelo como primera etapa que decide si una consulta se resuelve localmente o se deriva a un modelo mayor o a un humano, con tasas de escalado y error medidas.
- Análisis de conversaciones: clasificar diálogos multi-turno por intención, sentimiento o resolución, con coste proporcional solo a los tokens de entrada.
- Calibración de pipelines existentes: sustituir clasificadores sin probabilidades por un modelo que devuelve distribuciones calibradas, facilitando la definición de umbrales operativos.

## Benchmarks y rendimiento

Resultados medidos por el autor con `serve.sh` tal cual se distribuye (vLLM 0.30.0, temperatura 0,75 para todos los tipos de pregunta) sobre una NVIDIA L40S.

JevBench, conjunto público de 231 ítems (commit `bb05a33`, adaptador `--adapter typesafe`):

| Metrica | 1x L40S |
|---|---|
| Correctas | 192 / 231 (83,1 %) |
| Por nivel: easy / standard / hard | 48/48 · 71/72 · 73/111 |
| Respondidas y válidas | 231 / 231 |
| Yes/no con P(yes) estrictamente entre 0,2 y 0,8 | 0 de 74 |
| Tokens de entrada medios por decisión | 699 |
| Latencia p50 / p95, nivel standard, serial | 0,027 s / 0,027 s |
| Latencia p50 / p95, todos los 231 ítems, serial | 0,028 s / 0,124 s |

Decision Index 0.3, suite pública de texto (140.178 filas puntuadas, ejecuciones propias del autor):

| Configuracion | DI index | raw index |
|---|---|---|
| Tal cual (`serve.sh`: contexto 40.960, presupuesto de estado 12.000) | 53,20 | 65,46 |
| Sin recorte de estado (`MAX_LEN=131072`, `SHIM_MAX_STATE_TOKENS=1000000`) | 53,22 | 65,47 |

Umbrales de enrutamiento sobre 3.474 preguntas retenidas de dos conjuntos públicos de terceros (modo routing, suelo yes/no desactivado):

| Tipo de pregunta (n) | Umbral | Escaladas | Precision en el resto | Confiadamente erroneas |
|---|---|---|---|---|
| choice (1.854) | 0,8 | 43,6 % | 94,3 % | 3,2 % |
| choice | 0,9 | 56,9 % | 96,9 % | 1,3 % |
| yes/no (1.367) | 0,8 | 47,3 % | 93,5 % | 3,4 % |
| yes/no | 0,9 | 64,3 % | 98,2 % | 0,7 % |
| score (253) | 0,8 | 54,9 % | 89,5 % | 4,7 % |
| score | 0,9 | 77,5 % | 96,5 % | 0,8 % |
| all (3.474) | 0,8 | 45,9 % | 93,7 % | 3,4 % |
| all (3.474) | 0,9 | 61,3 % | 97,3 % | 1,0 % |

Sin umbral, la precisión es del 75,4 % (choice), 79,4 % (yes/no) y 68,4 % (score). Tal cual se distribuye, las respuestas yes/no se reportan con un mínimo de 0,801, por lo que ninguna se escalaría por debajo de 0,8.

## Requisitos de hardware

- VRAM para pesos: 7,47 GiB cargados por vLLM; los pesos en disco ocupan 7,95 GB.
- GPU medida: NVIDIA L40S. No se documentan pruebas en otras GPU.
- Con `--gpu-memory-utilization 0.90` en una L40S, la KV cache ocupa 31,64 GiB, equivalentes a 1.611.093 tokens o 39,33 peticiones simultáneas de 40.960 tokens.
- Reducir `GPU_UTIL` permite compartir la GPU con otros procesos.
- Despliegue: vLLM 0.30.0 (instalación con `pip install "vllm==0.30.0+cu129"` desde los índices de wheels de vLLM y PyTorch cu129) más el shim `lightning_nemo4b_shim.py` en el mismo entorno. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia medida en L40S: p50 de 0,027 s y p95 de 0,027 s en el nivel standard; p50 de 0,028 s y p95 de 0,124 s sobre los 231 ítems de JevBench.
- El modelo requiere `custom_code` y una cabecera en fp32, por lo que no es un despliegue estándar de transformers sin el shim.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O-Lightning-4B-Nemotron-Nano | ~4B | 40.960 (hasta 131.072) | Decisión tipada calibrada sobre Nemotron-3-Nano-4B | nvidia-nemotron-open-model-license | Hugging Face (h2oai) |
| H2O-Lightning-4B | ~4B | no disponible | Decisión tipada calibrada sobre Qwen3.5-4B | no disponible | Hugging Face (h2oai) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | Modelo base generativo | nvidia-nemotron-open-model-license | Hugging Face (nvidia) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se establece comparación numérica de rendimiento.

## Limitaciones y advertencias

- El modelo solo lee texto; la mitad de visión de Decision Index 0.3 no aplica y no debe esperarse capacidad multimodal.
- Los resultados de Decision Index 0.3 son ejecuciones propias del autor, no un resultado de leaderboard; las pruebas privadas del leaderboard no se ejecutaron.
- La precisión sin umbral es moderada (68,4 % en score, 75,4 % en choice, 79,4 % en yes/no); en producción conviene usar umbrales de enrutamiento y un fallback.
- En la configuración tal cual se distribuye, las respuestas yes/no tienen un suelo de 0,801, lo que impide escalarlas con umbrales inferiores a 0,8; para despliegues con fallback debe activarse el modo routing.
- Los registros que superan 12.000 tokens se recortan a cabeza y cola alrededor de `...`, con posible pérdida de información intermedia.
- La licencia es NVIDIA Nemotron Open Model License, no una licencia permisiva estándar; deben revisarse sus términos antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión, el riesgo principal es la clasificación errónea confiada, cuantificada en las tablas de enrutamiento.
- Requiere vLLM 0.30.0 y el shim; no se documentan alternativas de servido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h2oai/h2o-lightning-4b-nemotron-nano
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Modelo hermano: https://huggingface.co/h2oai/h2o-lightning-4b
- Licencia: LICENSE (incluido en el repositorio del modelo)
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios o demos.
