# matsuxr/kimodo-gemma-multilingual

## Resumen

kimodo-gemma-multilingual es un paquete de modelos distribuido por el usuario matsuxr para la aplicacion AvaAvaDance, que convierte prompts de texto multilingues (japones, ingles, chino y espanol) en sugerencias de movimiento para avatares humanoides en formato SOMA30 a 30 fps. El paquete combina un encoder de texto EmbeddingGemma 2 afinado y cuantizado en GGUF Q8_0, una cabeza de condicionamiento en ONNX que proyecta embeddings de 768 dimensiones a vectores de condicion de 2048 dimensiones para Kimodo, y una exportacion ONNX del denoiser Kimodo SOMA30.

El modelo resuelve un problema concreto: la generacion offline de animacion humana condicionada por texto dentro de una aplicacion de escritorio Windows, sin depender de servicios en la nube. Tecnicamente es un pipeline de difusion con condicionamiento textual: el texto se codifica con un modelo de embeddings, se proyecta a una representacion de condicion dividida en 1024 dimensiones de raiz y 1024 de cuerpo, y se usa en un sampler DDIM de 100 pasos que predice rasgos de pose.

Es relevante ahora por su enfoque de empaquetado ligero y multilingue (1,5 GB de repo, ONNX y GGUF para inferencia local en CPU o GPU de consumo), y por apoyarse en dos modelos base de terceros: google/embeddinggemma-2 y nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: encoder Transformer de embeddings (EmbeddingGemma 2) + cabeza de proyeccion ONNX + denoiser de difusion Kimodo SOMA30 en ONNX |
| Parametros totales | 271.002.648 (metadatos del Hub; suma del paquete) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (BOS y EOS incluidos) para el encoder de texto GGUF |
| Tipos de cuantizacion | GGUF Q8_0 para el encoder de texto; ONNX en float32 para cabeza y denoiser |
| Idiomas soportados | japones (ja), ingles (en), chino (zh), espanol (es) |
| Licencia | component-licenses (Apache License 2.0 para el GGUF derivado de EmbeddingGemma 2 y para condition-head-v4.onnx; NVIDIA Open Model License para el denoiser Kimodo convertido a ONNX) |
| Formato de pesos | GGUF (ardy-text-v4-Q8_0.gguf) y ONNX (condition-head-v4.onnx, kimodo-denoiser.onnx) |

## Arquitectura y entrenamiento

El paquete esta compuesto por tres componentes con interfaces definidas. El primero es `ardy-text-v4-Q8_0.gguf`, un EmbeddingGemma 2 microafinado y cuantizado a Q8_0 que convierte frases multilingues en embeddings de 768 dimensiones. El texto se procesa con el prefijo `task: sentence similarity | query: `, dentro de un limite de 128 tokens, con pooling por media y normalizacion L2. El segundo es `condition-head-v4.onnx`, una cabeza que transforma el embedding `float32[1,768]` en un vector de condicion `float32[1,2048]`; las primeras 1024 dimensiones condicionan la raiz y las 1024 restantes el cuerpo. El tercero es `kimodo-denoiser.onnx`, exportacion ONNX del denoiser SOMA30 de Kimodo (base nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2), que recibe el movimiento ruidoso `float32[1,T,366]`, la condicion `float32[1,1,2048]` y el timestep `int64[1]`, y predice rasgos de pose.

La generacion sigue un muestreo DDIM de 100 pasos implementado por la aplicacion AvaAvaDance, que actualiza la variable `clean` y usa la salida `pose` y `reference` del ultimo paso. La salida es una secuencia de pose SOMA30 a 30 fps, que la aplicacion reutiliza para retargeting sobre el avatar. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en los componentes originales.

## Capacidades

- Generacion de movimiento humanoide condicionado por texto: convierte una descripcion en una secuencia de pose SOMA30 a 30 fps.
- Codificacion semantica multilingue de prompts en japones, ingles, chino y espanol.
- Extraccion de caracteristicas de texto: el componente GGUF es un modelo de `feature-extraction` con embeddings de 768 dimensiones.
- Condicionamiento desacoplado de raiz y cuerpo mediante el vector de 2048 dimensiones.
- Inferencia 100 % local y offline, con formatos ONNX y GGUF compatibles con multiples runtimes.
- Integracion en escritorio: pensado para la version Windows de AvaAvaDance y su pipeline de retargeting de avatar.
- No incluye tool calling, function calling, modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Animacion por prompt en tiempo de diseno: un animador escribe una descripcion en japones, ingles, chino o espanol y obtiene una propuesta de movimiento SOMA30 a 30 fps que luego edita en la herramienta.
- Generacion de animaciones para streaming de avatares: la aplicacion de escritorio traduce frases o guiones a movimientos basicos para el avatar en emisiones en directo, sin conexion a servidores externos.
- Prototipado rapido de escenas: equipos de desarrollo de videojuegos pueden generar borradores de animacion para NPC antes de pasar a captura de movimiento o animacion manual.
- Accesibilidad para usuarios sin conocimientos de animacion: personas que crean contenido con avatares pueden describir el movimiento deseado en su idioma y aplicarlo directamente.
- Integracion en herramientas educativas de animacion: instructores pueden mostrar la relacion entre una descripcion textual y una pose resultante para ensenar conceptos de animacion.
- Generacion offline en entornos con requisitos de privacidad: al ejecutarse completamente en local con GGUF y ONNX, es adecuado para estudios o equipos que no pueden enviar prompts a servicios en la nube.
- Reentrenamiento o sustitucion modular: el encoder se puede cambiar por otro GGUF compatible de 768 dimensiones sin tocar la cabeza de condicion ni el denoiser.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 1,5 GB; un GGUF Q8_0 de EmbeddingGemma 2 ronda el orden de 0,3-0,7 GB y los ONNX en float32 suman el resto, por lo que una GPU con 4-6 GB de VRAM deberia poder ejecutar el pipeline completo con margen.
- GPU recomendadas: no disponibles; el diseno ONNX/GGUF permite ejecucion en CPU y en GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de gama media y alta (RTX 3060, RTX 4060, RTX 4090 y similares), aunque el autor no publica una lista oficial.
- Opciones de despliegue: ejecucion nativa en Windows via la aplicacion AvaAvaDance (implementacion C# del sampler), y runtimes de GGUF y ONNX (llama.cpp, ONNX Runtime) para el uso independiente de los tres ficheros.
- Latencia y throughput: no disponibles. El sampler DDIM de la aplicacion hace 100 pasos por generacion, lo que es el principal coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matsuxr/kimodo-gemma-multilingual | 271.002.648 | 128 tokens | Generacion de movimiento humanoide por texto | component-licenses (Apache 2.0 + NVIDIA Open Model License) | Hub de Hugging Face |
| google/embeddinggemma-2 | no disponible en la informacion | no disponible en la informacion | Embeddings de texto | Apache License 2.0 | Hub de Hugging Face |
| nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2 | no disponible en la informacion | no disponible en la informacion | Denoiser de movimiento SOMA30 | NVIDIA Open Model License | Hub de Hugging Face |

Los dos modelos base son la comparacion natural porque el paquete es una integracion de ambos; para su tarea especifica (generacion de movimiento humanoide condicionado por texto) no se dispone de alternativas publicas con benchmark comparable en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: el denoiser puede producir poses fisicamente inverosimiles o mal alineadas con el prompt; la evaluacion cualitativa no esta documentada.
- Contexto de texto limitado a 128 tokens (BOS y EOS incluidos): prompts largos o descripciones muy detalladas se truncan.
- Idiomas limitados a japones, ingles, chino y espanol; el rendimiento en otras lenguas no esta garantizado.
- Licencia fragmentada: el GGUF y la cabeza son Apache 2.0, pero el denoiser Kimodo tiene NVIDIA Open Model License, que impone condiciones adicionales; es obligatorio revisar el NOTICE y las licencias antes de un uso comercial o redistribucion.
- La app incluida solo implementa el sampler y el retargeting para Windows; usar los modelos en otros sistemas exige implementar el bucle DDIM y el formato SOMA30.
- No hay informacion publicada sobre sesgos, evaluacion de calidad de los movimientos ni datos de entrenamiento.
- Las salidas dependen de la salida de 30 fps y del esqueleto SOMA30; no hay soporte documentado para otros esqueletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matsuxr/kimodo-gemma-multilingual
- Modelo base EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Modelo base Kimodo: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2
- Repositorio AvaAvaDance: https://github.com/matsuvr/AvaAvaDance
- Documentacion de integracion: https://github.com/matsuvr/AvaAvaDance/blob/main/Docs/motion-suggestion.md
- Implementacion del sampler en C#: https://github.com/matsuvr/AvaAvaDance/blob/main/Native/Desktop/Windows/KimodoMotionSuggestion.cs
- Codigo nativo Windows: https://github.com/matsuvr/AvaAvaDance/tree/main/Native/Desktop/Windows
- NOTICE de licencias: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion/blob/main/NOTICE.txt
