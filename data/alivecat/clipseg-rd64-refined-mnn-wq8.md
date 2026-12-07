# alivecat/clipseg-rd64-refined-mnn-wq8

## Resumen

CLIPSeg RD64 Refined MNN WQ8 es una conversion cuantizada del modelo CIDAS/clipseg-rd64-refined, un modelo de segmentacion de imagenes guiada por texto desarrollado originalmente por Timo Lueddecke y Alexander Ecker. Este repositorio, mantenido por el usuario alivecat, redistribuye los pesos en formato MNN (Motor de inferencia de Alibaba) con cuantizacion de 8 bits por bloques de 128, lo que reduce el tamano del modelo a unos 210 MiB en su variante completa. El modelo resuelve la tarea de segmentacion semantica zero-shot: dado un par imagen-prompt de texto, genera una mascara que delimita la region descrita.

La relevancia de esta ficha radica en que permite ejecutar un modelo de vision-lenguaje en entornos de inferencia ligeros y multiplataforma (MNN soporta CPU, GPU movil y escritorio) sin necesidad de frameworks de deep learning pesados. La arquitectura subyacente es CLIPSeg, un transformer multimodal que combina un encoder de vision CLIP con un encoder de texto CLIP y un decodificador convolucional ligero que produce logits de mascara a resolucion 352x352.

El modelo esta pensado para desarrolladores que necesitan segmentacion guiada por lenguaje natural en aplicaciones de escritorio o moviles con recursos limitados. No es un modelo generativo de texto ni un LLM; es un modelo de vision especializado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIPSeg (transformer multimodal CLIP + decodificador convolucional) |
| Parametros totales | no disponible (pesos cuantizados a 8 bits, tamano 210.73 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen de entrada 352x352 |
| Tipos de cuantizacion | WQ8 (8 bits por bloques de 128) sobre pesos elegibles; entradas y logits en float32 |
| Idiomas soportados | no disponible (el encoder de texto CLIP subyacente soporta principalmente ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | MNN (model_fp32_wq8_block128.mnn y modulos divididos en split_wq8/) |

## Arquitectura y entrenamiento

CLIPSeg combina un encoder de vision CLIP (ViT) y un encoder de texto CLIP, cuyas representaciones se fusionan mediante un decodificador convolucional ligero que produce una mascara de segmentacion. La variante RD64 Refined utiliza una dimension de reduccion de 64 en el decodificador y una cabeza de mascara convolucional refinada, lo que mejora la calidad de los bordes frente a la variante RD16. El modelo base fue entrenado por Lueddecke y Ecker y publicado en el paper "Image Segmentation Using Text and Image Prompts" (arXiv:2112.10003).

Esta version concreta no ha sido reentrenada: es una conversion de Xenova/clipseg-rd64-refined a formato MNN con cuantizacion WQ8 por bloques de 128. Los pesos divididos en split_wq8/ se extrajeron directamente del modelo completo ya cuantizado, sin recuantizar. El repositorio incluye tokenizador CLIP BPE, preprocessor_config.json, config.json de arquitectura, manifest.json con hashes SHA-256 y SHA256SUMS. La validacion numerica documentada compara el pipeline completo y el dividido sobre seis combinaciones de entrada, con diferencia maxima absoluta de 0 en los logits.

## Capacidades

- Segmentacion de imagenes guiada por texto: genera una mascara para la region descrita por un prompt corto (por ejemplo, "table" o "cup").
- Segmentacion zero-shot: no requiere entrenamiento especifico por clase ni por dominio.
- Procesamiento multimodal imagen-texto con entrada de imagen RGB 352x352 y texto de hasta 77 tokens.
- Salida de logits float32 de forma [1, 352, 352] que, tras aplicar sigmoid, producen probabilidades de mascara.
- Pipeline dividido con cache de caracteristicas: permite cachear la proyeccion de texto ([1, 512]) y las caracteristicas de las capas 3, 6 y 9 del encoder de vision ([1, 485, 768]) para reutilizarlas en inferencias repetidas.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo puramente de segmentacion.
- Capacidades multilingues: no disponibles; el encoder CLIP subyacente esta orientado a ingles.

## Casos de uso

- Edicion fotografica asistida por texto: el usuario escribe "cielo" o "persona" y el modelo devuelve una mascara para aplicar ajustes selectivos, aprovechando la segmentacion zero-shot sin anotaciones previas.
- Herramientas de recorte automatico en aplicaciones de escritorio: integracion via MNN en apps nativas ligeras que necesitan separar objetos descritos por el usuario sin depender de servicios en la nube.
- Preprocesado en pipelines de vision por computador: generacion de mascaras para tareas posteriores (inpainting, matting, clasificacion por region) en entornos con recursos limitados.
- Prototipado rapido en investigacion: evaluacion de la segmentacion guiada por lenguaje en conjuntos de datos propios sin entrenar un modelo desde cero, gracias a la licencia Apache-2.0.
- Aplicaciones moviles de realidad aumentada: superposicion de elementos graficos sobre regiones identificadas por texto, usando el runtime MNN en GPU movil con el modelo de 210 MiB.
- Automatizacion de catalogacion de imagenes: generar mascaras de productos descritos por texto para recortes y fondos transparentes en flujos de e-commerce.
- Cache de caracteristicas en servidores de inferencia: reutilizar la proyeccion de texto y las caracteristicas de vision cuando se aplican multiples prompts sobre la misma imagen, reduciendo el coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es de consistencia numerica entre el pipeline completo y el dividido (diferencia maxima absoluta de 0 en los logits sobre seis combinaciones de entrada), que no constituye una medida de calidad de segmentacion ni de rendimiento en Android u otros backends.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo completo pesa 210.73 MiB en WQ8, por lo que la huella de memoria es modesta y cabe en GPUs de gama baja y en memoria unificada de dispositivos moviles.
- GPU recomendadas: no disponibles; MNN soporta CPU, GPU movil (OpenCL/Vulkan) y aceleradores de escritorio, pero el autor no documenta GPU concretas.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: runtime MNN (API Module/Express con entradas de forma mutable; el autor indica que la API Session no es la interfaz validada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; la validacion se realizo en CPU4 con MNN Python 3.6.0, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alivecat/clipseg-rd64-refined-mnn-wq8 | no disponible (210.73 MiB WQ8) | 77 tokens texto; imagen 352x352 | MNN WQ8 | Apache-2.0 | Hugging Face |
| CIDAS/clipseg-rd64-refined | no disponible | 77 tokens texto; imagen 352x352 | PyTorch/safetensors | Apache-2.0 | Hugging Face |
| Xenova/clipseg-rd64-refined | no disponible | 77 tokens texto; imagen 352x352 | ONNX/Transformers.js | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado a prompts en ingles; el soporte multilingue no esta documentado y probablemente sea limitado.
- Riesgo de mascaras imprecisas en escenas complejas, objetos pequenos o prompts ambiguos, inherente a la segmentacion zero-shot.
- La cuantizacion WQ8 introduce una perdida de precision respecto al modelo original en float32; el autor no publica metricas de degradacion de calidad.
- La validacion documentada es un test de consistencia numerica en escritorio (CPU4), no una garantia de calidad de segmentacion ni de rendimiento en Android u otros backends.
- El pipeline dividido requiere usar la API Module/Express de MNN con nombres de tensor exactos y cachear caracteristicas por modelo y entrada preprocesada; mezclar caracteristicas de distintos checkpoints produce resultados invalidos.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse LICENSE y NOTICE y atribuirse el trabajo original de Lueddecke y Ecker.
- No es un modelo generativo ni un LLM; no debe evaluarse con benchmarks de texto como MMLU o HumanEval.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alivecat/clipseg-rd64-refined-mnn-wq8
- Modelo base: https://huggingface.co/CIDAS/clipseg-rd64-refined
- Conversion de origen: https://huggingface.co/Xenova/clipseg-rd64-refined
- Paper CLIPSeg: https://arxiv.org/abs/2112.10003
- Runtime MNN: https://github.com/alibaba/MNN
