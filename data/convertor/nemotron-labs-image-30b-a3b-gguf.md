# convertor/nemotron-labs-image-30b-a3b-gguf

## Resumen

Nemotron-Labs-Image-30B-A3B es un modelo de generación de imágenes desarrollado por NVIDIA dentro de su familia Nemotron Labs. Se distribuye como pesos cuantizados en formato GGUF por el usuario `convertor` a partir del modelo original `nvidia/Nemotron-Labs-Image-30B-A3B`. El nombre indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 30 mil millones de parámetros totales y unos 3 mil millones activos por token, aunque el repositorio GGUF declara un total de 618.289.816 parámetros en safetensors, dato que no concuerda con la nomenclatura y que conviene tratar con cautela.

El modelo resuelve la tarea de texto-a-imagen: recibe una descripción textual detallada y genera una imagen coherente con ella. La model card incluye ejemplos de prompts muy largos y estructurados (fotografía gastronómica, hojas de referencia de personajes, láminas de pegatinas) que sugieren una capacidad notable para seguir instrucciones compositivas complejas, incluyendo disposición en rejillas, texto incrustado en la imagen y consistencia de personaje entre viñetas.

Es relevante ahora porque permite ejecutar un generador de imágenes de escala grande en formato GGUF, presumiblemente con la herramienta `ggk` que aparece en la model card, lo que facilita su despliegue fuera de entornos de datacenter. La licencia es la NVIDIA License, no una licencia de código abierto estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun nomenclatura; detalles internos no disponibles |
| Parametros totales | 30B segun nomenclatura; 618.289.816 declarados en safetensors del repo (dato no concordante) |
| Parametros activos | 3B segun nomenclatura (A3B); no confirmado en documentacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; variante NVFP4 mencionada en el ejemplo de uso |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | NVIDIA License (license_name: nvidia-license) |
| Formato de pesos | GGUF (repo); modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

La nomenclatura del modelo apunta a una arquitectura de mezcla de expertos con 30B parámetros totales y 3B activos, un patron habitual en la familia Nemotron para reducir coste de inferencia manteniendo capacidad. Sin embargo, no se proporciona en la información disponible el número de expertos, la política de enrutamiento, la dimensión de las capas ni el tipo de tokenizador visual (VAE o tokenizer de imagen propio). La model card menciona un fichero `nemotron_labs_image_tokenizer_bf16.gguf`, lo que indica que el pipeline emplea un tokenizer de imagen separado del modelo principal.

No hay datos publicados sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La información disponible se limita a la model card del repositorio GGUF y a los ejemplos de prompts.

## Capacidades

- Generación de imágenes a partir de descripciones textuales detalladas.
- Seguimiento de instrucciones compositivas complejas: rejillas 3x3, disposición vertical u horizontal, etiquetado de elementos.
- Renderizado de texto dentro de la imagen (títulos, subtítulos y etiquetas en los ejemplos).
- Consistencia de personaje entre múltiples viñetas de una misma imagen.
- Estilos variados: fotografía gastronómica, ilustración digital semi-realista, estilo anime, láminas de pegatinas con contorno die-cut.
- Control de iluminación y materiales descritos en el prompt (luz de estudio difusa, brillo del cabello, sombreado cel-shading).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; los ejemplos están en inglés.

## Casos de uso

- Generación de material gráfico para marketing: el modelo puede producir imágenes de producto (por ejemplo, fotografía gastronómica cenital) a partir de un prompt descriptivo, útil para prototipado rápido de creatividades.
- Hojas de referencia de personajes: los prompts de ejemplo muestran rejillas de retratos con variaciones de peinado y etiquetas, lo que encaja en flujos de preproducción de animación o videojuegos.
- Diseño de láminas de pegatinas y emojis: la capacidad de generar una cuadrícula de expresiones coherentes del mismo personaje sirve para paquetes de stickers para mensajería.
- Ilustración editorial y de blog: generación de imágenes de acompañamiento con estilo consistente y control de composición vertical u horizontal según el formato de publicación.
- Prototipado de UI y assets de apps: generación de iconos, fondos y elementos gráficos con paletas y estilos especificados en el prompt.
- Exploración creativa en estudios de diseño: iteración rápida sobre variaciones de un mismo concepto (peinados, poses, expresiones) manteniendo la identidad del personaje.
- Generación local en estaciones de trabajo: al distribuirse en GGUF y con una variante NVFP4, puede ejecutarse en hardware de gama alta de escritorio, lo que facilita pruebas sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 30B en FP16 requeriría del orden de 60 GB, mientras que una cuantización de 4 bits lo reduciría a unos 15-20 GB; estas cifras son estimaciones generales, no datos del repositorio.
- El repositorio ocupa 20,8 GB, lo que sugiere que los pesos GGUF incluidos están en una cuantización de aproximadamente 4-5 bits.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar viabilidad en GPUs de 24 GB (RTX 4090) con cuantización agresiva y en A100/H100 para precisión completa, pero no hay confirmación oficial.
- Cabe en consumer GPU: probablemente en RTX 4090 o superiores con cuantización, sin confirmación.
- Opciones de despliegue: la model card muestra el uso de la herramienta `ggk` con el flag `--vae` apuntando a `nemotron_labs_image_tokenizer_bf16.gguf`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nemotron-Labs-Image-30B-A3B (GGUF) | 30B (MoE, 3B activos) | no disponible | NVIDIA License | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parámetros: la nomenclatura indica 30B totales y 3B activos, pero el repositorio declara 618.289.816 parámetros en safetensors. Es necesario verificar las especificaciones reales antes de planificar el despliegue.
- Licencia NVIDIA License: no es una licencia de código abierto estándar; revisar los términos exactos antes de cualquier uso comercial.
- Idiomas no documentados: los ejemplos están en inglés y no hay evidencia de soporte multilingüe en los prompts.
- Sin benchmarks publicados: no hay métricas objetivas de calidad, fidelidad al prompt ni consistencia que permitan evaluar el modelo frente a alternativas.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir texto ilegible, anatomías incorrectas o elementos inconsistentes con el prompt, especialmente en composiciones con muchas restricciones.
- Sesgos: no documentados; los modelos de imagen suelen heredar sesgos de sus datasets de entrenamiento en cuanto a representación demográfica y cultural.
- Tooling limitado: solo se documenta `ggk`; la integración con ecosistemas habituales (Diffusers, ComfyUI, etc.) no está confirmada.
- Fecha de creación del repositorio (2026-11-29): conviene verificar que la información y los ficheros estén actualizados y estables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/convertor/nemotron-labs-image-30b-a3b-gguf
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Licencia: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/blob/main/LICENSE
