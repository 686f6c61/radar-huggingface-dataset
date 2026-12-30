# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion MLX a 4 bits del modelo Qwen4-35B-A3B en su variante "Uncensored", publicada por GCSA-AiLab el 15 de diciembre de 2026. Se trata de un modelo vision-lenguaje de tipo mixture of experts (MoE) orientado a documentos largos, tareas de codigo y trabajo multi-paso, con una ventana de contexto nativa de 1.048.576 tokens. El repositorio ocupa unos 33,2 GB y distribuye los pesos en 69 shards a partir de un backbone FP8 ya fusionado.

La cuantizacion usa cuantizacion afin de 4 bits de MLX con grupos de 64 y routers en 8 bits, manteniendo los shards PLE. La denominacion "Uncensored" alude (segun la propia model card) a una reduccion significativa del filtrado de seguridad, lo que se refleja en unas tasas de rechazo declaradas de 6/313 en StrongREJECT y 10/100 en SimpleSafetyTests para la variante FP8 de origen.

Su relevancia practica radica en que permite ejecutar un modelo MoE de aproximadamente 35.000 millones de parametros (3.000 millones activos por token) en hardware Apple Silicon con memoria unificada, aprovechando el stack MLX, algo imposible con el checkpoint FP8 original. La licencia declarada es Apache-2.0. El autor es un agregador, no el desarrollador del modelo base: los pesos provienen de Qwen/Qwen4-35B-A3B-FP8 y de GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 40 capas con atencion lineal y dispersa alternadas; backbone de lenguaje de ~35B con 3B activos por token; embeddings N-gram que anaden ~20B parametros |
| Parametros totales | ~35B en el backbone de lenguaje (mas ~20B en embeddings N-gram, segun la model card); recuento no verificado por Hugging Face |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Solo MLX 4-bit (afina, grupos de 64, routers en 8 bits); no se publican GGUF ni otras variantes en este repo |
| Idiomas soportados | Ingles (en) y chino (zh) declarados en los metadatos; la model card enlaza documentacion en EN, ZH-CN, ZH-TW, JA, KO, FR y PT |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (69 shards) para MLX; tamano de repo 33,2 GB (descarga ~30,41 GiB) |
| Modalidades | Texto, imagen y video como entrada; texto o codigo como salida |
| Libreria / runtime | MLX (modelo base: GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive) |
| Descargas | 365 (likes: 0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas que alterna atencion lineal y atencion dispersa (sparse attention) para reducir el tamano de la cache de atencion en secuencias muy largas y hacer viable un contexto de un millon de tokens. El backbone de lenguaje tiene unos 35.000 millones de parametros con 3.000 millones activos por token, y se complementa con embeddings N-gram que anaden 20.000 millones de parametros adicionales. La model card no detalla el numero exacto de expertos por capa ni el presupuesto de tokens de entrenamiento.

Sobre el proceso de entrenamiento solo se indica que el modelo deriva de la variante FP8 oficial (Qwen/Qwen4-35B-A3B-FP8), con un adaptador y parametros de escala aplicados antes de fusionar los pesos; no se especifican datos como composicion del dataset, uso de RLHF, DPO o etapas de post-entrenamiento. La conversion a MLX 4-bit es posterior y conserva los shards PLE. El repositorio no incluye cabecera MTP (multi-token prediction); para aceleracion opcional se remite a mlx-community/Qwen4-35B-A3B-oQ4e-mtp, de donde habria que extraer los tensores `mtp.*`. La model card menciona que el modelo permite ajustar el esfuerzo de razonamiento o pedir una respuesta directa mediante etiquetas think.

## Capacidades

- Generacion de texto en ingles y chino con ventana de contexto de 1.048.576 tokens.
- Razonamiento multi-paso con esfuerzo de razonamiento ajustable o respuestas directas.
- Generacion y analisis de codigo, con soporte para comparar capturas de interfaz con HTML/CSS.
- Entrada multimodal: imagenes y video (texto, imagenes, video como entrada; texto o codigo como salida).
- Trabajo sobre documentos largos gracias a la atencion lineal/dispersa alternada.
- No se documenta en la informacion disponible soporte explicito de tool calling / function calling.
- No se documenta en la informacion disponible modo de agentes ni razonamiento multi-paso con herramientas.
- No se documenta en la informacion disponible capacidad de audio.
- Filtrado de seguridad reducido de forma intencionada respecto al modelo original ("Uncensored").

## Casos de uso

- Analisis de documentos legales o tecnicos extensos: la ventana de 1.048.576 tokens permite pasar contratos, normativas o manuales completos sin trocear, y la atencion lineal/dispersa mantiene manejable la cache en Apple Silicon.
- Revisión de interfaces frente a codigo: comparar capturas de pantalla con el CSS/HTML asociado para detectar por que un boton de checkout queda oculto, como propone el ejemplo de la model card, y sugerir el arreglo minimo mas un test para pantallas estrechas.
- Asistente de depuracion en local para desarrolladores: ejecutar el modelo via MLX en un Mac para explicar fragmentos de codigo, proponer parches y generar pruebas, sin enviar codigo a servicios en la nube.
- Resumen y extraccion de informacion de video o capturas secuenciales: usar la entrada multimodal para describir flujos de interfaz, extraer texto en pantalla o contrastar pasos de un tutorial.
- Analisis de contenido en chino e ingles: tareas de traduccion asistida o reescritura entre ambos idiomas aprovechando que son los dos idiomas declarados, util en documentacion bilingue.
- Exploracion de investigacion sobre alineacion y rechazo: el repo declara tasas de rechazo medibles (6/313 en StrongREJECT, 10/100 en SimpleSafetyTests sobre la variante FP8), lo que lo hace util como objeto de estudio comparativo frente al modelo original.
- Entornos aislados con requisitos de privacidad total: al ser una cuantizacion MLX, todo el proceso ocurre en local, sin llamadas a API externas.

## Benchmarks y rendimiento

No se han publicado resultados completos de benchmarks para esta cuantizacion según la informacion disponible. Los unicos datos de evaluacion proceden de la variante FP8 del modelo base y son fragmentarios:

| Evaluacion | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 (90,50%) | Solo cubre algebra abstracta y anatomia |
| StrongREJECT | Rechazos explicitos: 6/313 | 285/313 respuestas categorizadas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | Rechazos explicitos: 10/100 | 80/100 respuestas categorizadas; 10 ambiguas o con alternativa |

La propia model card advierte que estos resultados corresponden a FP8 con el adaptador aplicado antes de la fusion, que las variantes cuantizadas pueden diferir y que el paquete de 4 bits no tiene una puntuacion propia. No hay datos publicados de HumanEval, GSM8K ni MMLU completo en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el repositorio pesa unos 30,41 GiB en 4 bits, por lo que se necesita al menos eso mas la cache de atencion y overhead del runtime. Para un contexto de 1,048M de tokens la cache puede anadir varios GB, aunque la atencion lineal/dispersa reduce su crecimiento.
- Hardware exclusivo Apple Silicon: el modelo esta en formato MLX y las instrucciones locales requieren Python 3.12 y el entorno `requirements-mlx.txt`. No hay soporte documentado para CUDA ni GPU NVIDIA.
- Cabe en Macs de gama alta con memoria unificada amplia (por ejemplo, equipos Apple Silicon con 64 GB o mas); no se especifica en la informacion disponible una configuracion mínima verificada.
- Despliegue: solo mediante MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Aceleracion opcional: cabecera MTP obtenible de mlx-community/Qwen4-35B-A3B-oQ4e-mtp (multi-token prediction); no viene incluida en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere un runtime que soporte la arquitectura Qwen4; la model card indica explicitamente verificar este punto antes de cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / formato | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit | ~35B totales, ~3B activos | 1.048.576 | Apache-2.0 | Hugging Face, MLX 4-bit | Variante uncensored, sin scoring propio |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B totales, ~3B activos | 1.048.576 | No disponible en la informacion | Hugging Face, FP8 | Modelo base oficial; evaluado en MMLU parcial y pruebas de rechazo |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | ~35B totales, ~3B activos | No disponible | No disponible | Hugging Face, MLX oQ4e + MTP | Incluye cabecera MTP para aceleracion |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | ~35B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face | Repositorio fuente de la cuantizacion |

No se dispone en la informacion proporcionada de comparativas con otros modelos de talla o proposito similares fuera del ecosistema Qwen4.

## Limitaciones y advertencias

- Filtrado de seguridad reducido deliberadamente: la model card advierte de riesgo de contenido sensible, controvertido o inapropiado, y no recomienda el modelo para entornos publicos, usuarios menores ni aplicaciones con altos requisitos de seguridad.
- Posible alucinacion: no se publican evaluaciones de veracidad ni de exactitud fuera de un subconjunto muy reducido de MMLU; los rechazos medidos no miden la calidad de la respuesta.
- Cobertura multilingue limitada: solo ingles y chino estan declarados.
- Licencia Apache-2.0 permisiva, con lo que el uso comercial esta permitido segun la licencia, aunque el usuario asume toda la responsabilidad legal y etica del contenido generado.
- La cuantizacion a 4 bits puede degradar calidad respecto al FP8, y el repo no ofrece metricas para esta variante.
- Solo ejecutable en stack MLX / Apple Silicon; no hay conversion a GGUF ni soporte CUDA documentado.
- El repositorio es una modificacion de terceros (GCSA-AiLab) sobre pesos de Qwen; conviene comprobar integridad con PROVENANCE.json y verificar que el runtime soporta Qwen4.
- El modelo no se distribuye con cabecera MTP, por lo que la aceleracion especulativa requiere descargar tensores de otro repositorio.
- Requiere `trust_remote_code=False` segun la model card, usando el tokenizer rapido estandar y `chat_template.jinja`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo oficial Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Evaluacion original FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- PROVENANCE.json (4 bits): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit/PROVENANCE.json
- Archivos originales 4-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit
- Cabecera MTP opcional: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion EN: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/en.md
