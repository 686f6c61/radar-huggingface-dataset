# IteraCompute/Molmo3-8B-NVFP4

## Resumen

Molmo3-8B-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 (grupo de 16) del modelo multimodal allenai/Molmo3-8B de AllenAI, publicada por IteraCompute mediante la libreria compressed-tensors. El modelo base es un image-text-to-text de 8.695 millones de parametros (8.695.178.240) que combina un backbone de lenguaje transformer con un Vision Transformer y un conector multimodal. Esta version comprime el checkpoint original de 32,39 GiB a 10,16 GiB, una reduccion del 68,7 %, manteniendo intactas las partes criticas para la percepcion visual.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones NVFP4 orientadas a hardware Blackwell (FP4 nativo) y servidas con vLLM. El autor preserva a precision nativa los 403 tensores del Vision Transformer, el conector, las cabezas de grounding espacial y subpatch, los embeddings wte y el lm_head, de modo que solo se cuantizan las 144 matrices lineales del backbone del lenguaje. El SQNR medio de reconstruccion es de 20,466 dB, lo que sitúa la perdida de fidelidad en torno al 9,48 % de RMSE relativo.

El modelo hereda la licencia Apache-2.0 del modelo base y esta pensado para despliegues de inferencia multimodal en produccion sobre GPUs Blackwell con vLLM. No se dispone de informacion publica sobre idiomas soportados ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + Vision Transformer + conector); detalles internos no disponibles |
| Parametros totales | 8.695.178.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32); export nvfp4-pack-quantized de compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 1.021 tensores, SHA256SUMS verificados |

Datos adicionales de la cuantizacion: tamano del checkpoint fuente 32,39 GiB (34,78 GB); tamano del export NVFP4 10,16 GiB (10,90 GB); matrices del backbone LLM cuantizadas 144 (3,64 GiB); subsistemas protegidos a precision nativa 6,52 GiB; SQNR medio de reconstruccion lineal 20,466 dB (minimo 20,42 dB, RMSE relativo aproximado 9,48 %).

## Arquitectura y entrenamiento

El modelo base Molmo3-8B es un modelo multimodal image-text-to-text de AllenAI que acopla un Vision Transformer (tensores model.vit.*), un conector (model.connector.*) y un backbone de lenguaje transformer (model.transformer.blocks.*). Incluye cabezas especializadas de grounding espacial, subpatch y mascaras, ademas de embeddings wte y lm_head. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta ficha es la cuantizacion: se aplica NVFP4 con grupo de 16 y escalas de bloque FP8-E4M3 sobre las 144 matrices lineales del backbone, mientras que todo el pipeline de percepcion visual y las cabezas de localizacion se mantienen en su precision original. Este enfoque de cuantizacion selectiva busca preservar la calidad del grounding espacial, que es especialmente sensible a la perdida de precision, a la vez que reduce el peso del modelo en casi un 70 %. No se documentan tecnicas de decodificacion especulativa ni mecanismos de atencion alternativos en la informacion disponible.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text.
- Razonamiento visual y descripcion de imagenes a partir de entradas imagen-texto.
- Grounding espacial: cabezas de localizacion, subpatch y mascaras preservadas a precision nativa, lo que permite referenciar regiones concretas de la imagen.
- Capacidades de lenguaje heredadas del backbone Molmo3-8B (razonamiento, codigo y matematicas), si bien no se detallan en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en produccion: el modelo acepta pares imagen-texto y genera descripciones o respuestas, con el Vision Transformer intacto en precision nativa para preservar la calidad de la percepcion.
- Grounding espacial y localizacion de objetos: las cabezas de subpatch y mascaras se mantienen sin cuantizar, lo que permite tareas de referenciacion de regiones y deteccion guiada por lenguaje en aplicaciones de inspeccion visual.
- Asistentes multimodales en hardware Blackwell: al ser un export NVFP4 servible con vLLM, encaja en despliegues de inferencia de baja latencia sobre GPUs con soporte FP4 nativo.
- Procesamiento documental y extraccion de informacion: el modelo puede recibir imagenes de documentos y responder preguntas sobre su contenido, aprovechando las capacidades image-text-to-text del modelo base.
- Moderacion y etiquetado de contenido visual: la combinacion de comprension de imagen y generacion de texto permite clasificar y anotar lotes de imagenes en pipelines automatizados.
- Prototipado e investigacion multimodal: al reducir el checkpoint de 32,39 GiB a 10,16 GiB, facilita experimentos con modelos de 8B multimodales en entornos con VRAM limitada, manteniendo la fidelidad de las partes visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el SQNR medio de reconstruccion lineal de 20,466 dB (minimo 20,42 dB, RMSE relativo aproximado 9,48 %) sobre las 144 matrices cuantizadas del backbone.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 10,16 GiB en disco; el peso en memoria se situa en torno a esa cifra mas overhead de activaciones y cache KV, no cuantificado en la informacion disponible.
- GPU recomendadas: GPUs Blackwell con soporte FP4 nativo, dado el tag blackwell y el formato NVFP4; modelos concretos no especificados en la informacion.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; el soporte depende del hardware con instrucciones FP4.
- Opciones de despliegue: vLLM (tag explicito y libreria compressed-tensors); otros motores no confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Molmo3-8B-NVFP4 | 8.695.178.240 | No disponible | NVFP4 (W4A16, group_size=16) | Apache-2.0 | Hugging Face |
| IteraCompute/Molmo3-8B-MXFP4 | No disponible en la informacion | No disponible | MXFP4 | Apache-2.0 (heredada del base) | Hugging Face |
| allenai/Molmo3-8B (base) | 8.695.178.240 | No disponible | Sin cuantizar (BF16/FP16 presumible) | Apache-2.0 | Hugging Face |

El gemelo MXFP4 de IteraCompute se menciona en la model card como variante OCP MXFP4 del mismo modelo base. No se dispone de datos de rendimiento comparativo entre las tres variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad medible en el backbone (SQNR medio 20,466 dB, RMSE relativo aproximado 9,48 %); puede degradar tareas de lenguaje que dependan de precision numerica fina.
- Requiere hardware Blackwell para aprovechar el formato FP4 nativo; en GPUs sin soporte el rendimiento o la compatibilidad pueden verse comprometidos.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; no se documentan evaluaciones de fidelidad factual en la informacion disponible.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto; deben evaluarse con el modelo base allenai/Molmo3-8B.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de compressed-tensors y vLLM en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.
- El repositorio depende de custom_code, por lo que la carga requiere confiar en el codigo remoto del autor.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Molmo3-8B-NVFP4
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Variante MXFP4 gemela: https://huggingface.co/IteraCompute/Molmo3-8B-MXFP4
- Coleccion NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion en GitHub: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/
