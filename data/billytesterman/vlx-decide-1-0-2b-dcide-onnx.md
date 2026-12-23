# billytesterman/VLX-Decide-1.0-2B-dcide-ONNX

## Resumen

VLX-Decide-1.0-2B-dcide-ONNX es una version cuantizada en formato ONNX del modelo VLX-Decide-1.0-2B de OmAI, un modelo de decision multimodal de 2.000 millones de parametros que recibe texto, imagenes y video y devuelve una distribucion de probabilidad sobre un conjunto de opciones predefinidas. La conversion, realizada por el usuario billytesterman, prepara el modelo para ejecutarse con el runtime dcide (basado en ONNX Runtime) en lugar de PyTorch.

El modelo emplea una arquitectura hibrida derivada de Qwen3.5-2B: capas de atencion completa combinadas con Gated DeltaNet implementado como un operador ONNX `Scan`, mas un codificador visual separado (torre de vision de Qwen3.5-2B en fp16). La cabeza de salida no es generativa: expone un logit por opcion y la respuesta se obtiene aplicando softmax a temperatura 1.

Su relevancia practica es acotada pero especifica: permite desplegar un clasificador multimodal de opciones multiples (preguntas con alternativas sobre texto, imagenes o video) sin dependencias de PyTorch, con un grafo ONNX de 2,6 GB de repositorio y cuantizacion mixta de 4 y 8 bits. La licencia OmAI Model License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion completa + Gated DeltaNet (derivada de Qwen3.5-2B), con torre de vision Qwen3.5-2B |
| Parametros totales | 2.000 millones (2B, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4 bits (proyecciones gate y up del MLP), 8 bits (resto de matrices y embedding), fp32 (readouts); bloque 32 asimetrico con `MatMulNBits` y `GatherBlockQuantized`; codificador visual en fp16 |
| Idiomas soportados | no disponible |
| Licencia | OmAI Model License v1.0 (uso comercial permitido solo con ingresos anuales < 10.000.000 USD) |
| Formato de pesos | ONNX (grafos `decoder` y `vision_encoder_fp16.onnx`) |

## Arquitectura y entrenamiento

El grafo del decodificador parte del decodificador ONNX de Qwen3.5-2B de onnx-community, que comparte arquitectura con VLX-Decide-1.0-2B y ejecuta Gated DeltaNet mediante un operador ONNX `Scan`. Sobre esa base se sustituyen los pesos por los de VLX, se hacen no causales las capas de atencion completa (coherente con el modo de lectura de VLX) y se anaden dos cabezas de lectura: un readout de codigo y un readout de puntero al "ultimo token". Las entradas del decodificador son `input_ids`, `position_ids` (posiciones rotatorias 3D de Qwen3.5 via `get_rope_index`), `vision_features` (filas del codificador visual para los placeholders de imagen y video) y `option_positions` (indice del ultimo token de cada opcion). La salida son los logits por opcion.

El codificador visual es el de Qwen3.5-2B-ONNX en fp16, sin cambios salvo el nombre del archivo de datos; todos los tensores `visual.*` son identicos a los del modelo base y sus caracteristicas coinciden con la torre de vision PyTorch de VLX con coseno 1,0000 (frente a 0,82-0,91 del codificador de 8 bits de onnx-community). Acepta `pixel_values` [patches, 1536] e `image_grid_thw` [1, 3] y devuelve `image_features`; se invoca una vez por imagen y una vez por par de fotogramas de video con rejilla [1, h, w]. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de opciones multiples sobre texto: dada una pregunta con alternativas, devuelve un logit por opcion y su softmax a temperatura 1.
- Comprension de imagenes: procesa una o varias imagenes mediante placeholders `<|image_pad|>` expandidos por el procesador de VLX.
- Comprension de video: procesa secuencias de fotogramas mediante placeholders `<|video_pad|>`; el grafo de vision atiende entre fotogramas cuando recibe la rejilla completa del video.
- Razonamiento de decision: incorpora un readout de codigo y un readout de puntero al ultimo token de cada opcion, pensados para seleccionar alternativas.
- Ejecucion sin PyTorch: inferencia via ONNX Runtime con el runtime dcide.
- No es un modelo generativo de texto libre: no produce respuestas abiertas, solo puntuaciones sobre opciones.
- Soporte de tool calling, agentes, modo thinking, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion visual de opciones multiples: en un pipeline de control de calidad, el modelo recibe una imagen de producto y una pregunta con alternativas (por ejemplo, "defecto: si/no/tipo A/tipo B") y devuelve la probabilidad de cada opcion, sustituyendo a un clasificador dedicado sin reentrenamiento.
- Moderacion de contenido con categorias predefinidas: dado un texto o una imagen y un conjunto cerrado de etiquetas de politica, el softmax por opcion permite fijar umbrales de confianza y derivar casos dudosos a revision humana.
- Analisis de video corto para seleccion de fotogramas clave: con la rejilla completa de un video de 8 fotogramas (caso cubierto en las pruebas de referencia), el modelo puntua opciones sobre lo que ocurre en la secuencia, util en triaje de clips.
- Evaluacion automatizada de preguntas tipo test con soporte visual: en plataformas educativas, el modelo puede responder preguntas con imagenes y alternativas, devolviendo la distribucion completa para calibrar la confianza.
- Despliegue en entornos sin stack de Python/PyTorch: al ser un grafo ONNX con runtime ONNX Runtime, encaja en servicios escritos en Go (dcide) o C++ donde no se quiere arrastrar dependencias de PyTorch.
- Enrutado de consultas multimodales: usar los logits por opcion como senal de clasificacion para decidir que especialista atiende una entrada (por ejemplo, texto, imagen o video) en una arquitectura de enrutador.
- Verificacion de respuestas en pipelines de agentes: dado un contexto multimodal y varias respuestas candidatas, puntuar cada una como opcion y seleccionar la de mayor probabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si reporta una comparacion de fidelidad frente al runtime PyTorch de VLX (fp32, CPU) sobre los casos de `internal/d1/testdata/reference_vlx.json` (texto, una y dos imagenes, una imagen vertical y un video de 8 fotogramas):

| Grafo | Mayor desplazamiento de probabilidad | Respuestas cambiadas |
|---|---|---|
| Antes de cuantizar, con codificador visual fp16 | 0,0017 | ninguna |
| Grafo cuantizado de este repositorio | 0,093 | una casi empatada (texto): 0,44 frente a 0,41 en PyTorch; 0,42 frente a 0,45 aqui |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,6 GB; con cuantizacion mixta de 4 y 8 bits y codificador visual fp16, la inferencia cabe holgadamente en GPUs de 8 GB, aunque no se publica una cifra exacta de VRAM en uso.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente, pero no hay datos de rendimiento por modelo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas (no confirmado por el autor).
- Opciones de despliegue: ONNX Runtime con el runtime dcide (https://github.com/xen0bit/dcide); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estos no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato | Licencia |
|---|---|---|---|---|---|
| VLX-Decide-1.0-2B-dcide-ONNX | 2B | no disponible | Texto, imagen, video (clasificacion de opciones) | ONNX cuantizado | OmAI Model License v1.0 |
| omlab/VLX-Decide-1.0-2B (original) | 2B | no disponible | Texto, imagen, video (clasificacion de opciones) | PyTorch | OmAI Model License v1.0 |
| Qwen3.5-2B (base arquitectonica) | 2B | no disponible | Texto (y vision en su variante) | safetensors / ONNX | Qwen (Alibaba Cloud) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. El modelo original de OmAI es la referencia natural; la version ONNX sacrifica precision (desplazamiento maximo de 0,093 en probabilidades) a cambio de portabilidad y ejecucion sin PyTorch.

## Limitaciones y advertencias

- La cuantizacion introduce un desplazamiento de probabilidad de hasta 0,093 y provoco un cambio de respuesta en un caso casi empatado (0,44 frente a 0,41); en decisiones con margenes estrechos puede invertir el resultado.
- Es un modelo de clasificacion de opciones, no generativo: no puede producir texto libre ni razonamiento abierto.
- La licencia OmAI Model License v1.0 solo permite uso comercial con ingresos anuales inferiores a 10.000.000 USD; por encima se requiere licencia separada de OmAI.
- El modelo deriva de Qwen3.5-2B (Copyright 2026 Alibaba Cloud), por lo que pueden aplicar restricciones adicionales segun el NOTICE.
- No hay informacion publicada sobre sesgos, idiomas soportados, longitud de contexto efectiva ni comportamiento fuera de los casos de prueba del autor.
- El repositorio tiene 41 descargas y 1 like: es una conversion de terceros con validacion limitada a los casos de `reference_vlx.json`.
- El codificador visual se invoca una vez por imagen o por par de fotogramas de video; el coste de preprocesado en videos largos puede ser significativo y no se documenta.
- No se publican datos de latencia ni throughput, por lo que el dimensionamiento en produccion debe medirse directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/billytesterman/VLX-Decide-1.0-2B-dcide-ONNX
- Modelo base: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Runtime dcide: https://github.com/xen0bit/dcide
- Decodificador ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-2B-ONNX
