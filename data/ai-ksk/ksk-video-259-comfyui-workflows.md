# AI-KSK/ksk-video-259-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-259-comfyui-workflows` no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como episodio 259 de la serie AI-KSK. Contiene tres grafos en formato JSON que orquestan modelos de terceros (Ideogram 4, Flux 2, Qwen3VL-8B y Gemma 4 31B) para tareas de image-to-image: una ruta de "lavado" mediante prompt estructurado en JSON, una reconstruccion en espacio latente con denoising de sigma dividido y una pasada de reparacion con Flux 2 destilado a 8 pasos.

El valor del repositorio es metodologico: documenta como varia el comportamiento de Ideogram 4 img2img segun se condicione con una frase o con un objeto JSON estructurado, y compara dos enfoques de fidelidad frente a obediencia sobre la misma imagen de referencia. El autor no entrena ni redistribuye pesos; los checkpoints se referencian por nombre de fichero y deben obtenerse por separado.

El repositorio tiene 0 descargas, 2 likes, 0 GB de tamano y fue creado el 9 de noviembre de 2026, con ultima actualizacion el 14 de diciembre de 2026. La licencia declarada es "other" y el unico idioma indicado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflows ComfyUI (grafos JSON) que orquestan modelos de difusion de terceros |
| Parametros totales | No disponible (no es un modelo; los pesos referenciados son de terceros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 scaled, nvfp4 mixed, GGUF Q8_0, fp8 mixed (segun los ficheros referenciados) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | JSON (workflows); los pesos referenciados son safetensors y GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su contenido son tres grafos de ComfyUI con 57, 61 y 20 nodos respectivamente. El grafo principal (`Ideogram 4 洗图结构化 JSON 重组.json`) construye el prompt con un LLM local (Qwen3VL-8B en GGUF Q8_0, con Gemma 4 31B abliterated como alternativa), extrae campos con `JsonExtractString`, realiza operaciones aritmeticas con `ComfyMathExpression`, convierte tipos con `ComfyNumberConvert` y ensambla la cadena final con `StringReplace` antes de llegar al sampler (`SamplerCustomAdvanced` con `euler` y `RandomNoise`). Incluye doce nodos `MarkdownNote` de documentacion.

El segundo grafo (`Ideogram 图生图参考潜空间重构.json`) prescinde de la capa de lenguaje: codifica la referencia con el VAE de Flux 2, anade ruido a un sigma controlado y aplica denoising con sigma dividido, usando `ImageScale` (lanczos, 1024x1024, center crop) para fijar la geometria y `ConditioningZeroOut` para la rama incondicional. El tercero (`flxu2图像修复.json`) es un grafo minimo de reparacion con Flux 2 destilado a 8 pasos y `FluxGuidance` 2.2.

## Capacidades

- Image-to-image en ComfyUI sobre una imagen de referencia, con dos estrategias diferenciadas: control de composicion y texto mediante prompt JSON estructurado, y control de fidelidad mediante reconstruccion en espacio latente.
- Construccion de prompts estructurados dentro del propio grafo, sin scripts externos, con extraccion de campos, aritmetica y ensamblado de cadenas.
- Denoising con sigma dividido y control explicito de escala (lanczos, 1024x1024, center crop) para que la geometria de la referencia sea predecible.
- Pasada de reparacion independiente con Flux 2 destilado a 8 pasos para recuperar detalle perdido (manos, estructuras finas, textura de tela).
- Previsualizacion del prompt intermedio mediante `PreviewAny` para verificar que la condicion que llega al sampler es la deseada.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, agentes ni capacidades multilingues propias.

## Casos de uso

- Prototipado de pipelines img2img en ComfyUI: servir como punto de partida reproducible para comparar dos estrategias de condicionamiento (JSON frente a latente) sobre la misma referencia antes de disenar un flujo propio.
- Control de composicion en ilustracion editorial: usar la ruta JSON cuando se necesita fijar disposicion, elementos textuales y estructura de la escena, aprovechando la extraccion de campos y el ensamblado de cadenas dentro del grafo.
- Preservacion de fidelidad en retoque de imagen: emplear la ruta de espacio latente con sigma dividido cuando lo prioritario es mantener la geometria y el contenido de la referencia, con la primera mitad del proceso generosa y la segunda conservadora.
- Reparacion de artefactos en produccion: enviar resultados con manos deformadas, estructuras finas colapsadas o texturas de tela degradadas al grafo de Flux 2 a 8 pasos en lugar de repetir el sampler de Ideogram, reduciendo coste computacional frente a un re-roll completo.
- Auditoria de prompts: abrir `PreviewAny` para inspeccionar la cadena exacta que alcanza el sampler y depurar discrepancias entre la intencion descrita y la condicion efectiva.
- Formacion y documentacion tecnica: los doce nodos `MarkdownNote` del grafo JSON convierten el workflow en material didactico para explicar el papel de cada campo del prompt estructurado.
- Evaluacion comparativa de modelos de difusion: usar las tres rutas y las portadas de resultado como referencia de los modos de fallo caracteristicos de cada enfoque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica. El autor indica que se necesita VRAM suficiente para el GGUF de 8B mas el modelo de imagen; la alternativa de 31B "necesita sustancialmente mas" y no es un reemplazo directo en una tarjeta de 24 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. La unica referencia concreta es la tarjeta de 24 GB como limite para la ruta con el LLM de 8B.
- Cabe en consumer GPU: si, con el LLM de 8B en GGUF Q8_0 y los checkpoints en fp8/nvfp4; la variante de 31B no cabe en 24 GB.
- Opciones de despliegue: ComfyUI con soporte de cargador GGUF y packs de nodos que aporten `JsonExtractString`, `ComfyMathExpression`, `StringReplace`, `ComfyNumberConvert` y `PreviewAny`. ComfyUI nombra cualquier clase ausente al cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con alternativas equivalentes de la misma categoria; los modelos que orquesta (Ideogram 4, Flux 2, Qwen3VL-8B, Gemma 4 31B) son componentes de terceros y no se comparan aqui.

## Limitaciones y advertencias

- No es un modelo entrenado ni redistribuido: los pesos se referencian por nombre de fichero y deben obtenerse por separado; el autor declara explicitamente que no los entrena ni los redistribuye.
- Licencia "other": las condiciones concretas no se detallan en la informacion disponible, por lo que el uso comercial requiere revisar los terminos de cada peso de terceros implicado.
- Dependencia de terceros: el funcionamiento depende de versiones concretas de ComfyUI, de soporte GGUF y de packs de nodos externos; la ausencia de cualquiera de ellos rompe la carga del grafo.
- Consumo de VRAM: la ruta con Gemma 4 31B como LLM de prompt no es viable en 24 GB y no es un intercambio directo con la de 8B.
- Modos de fallo conocidos: ninguna de las dos rutas principales sustituye a una pasada de reparacion cuando la fuente contiene manos, estructuras finas o textura de tela; el autor recomienda el grafo de Flux 2 en esos casos.
- Repositorio sin traccion: 0 descargas y 2 likes en la fecha de consulta, sin evidencia de validacion por parte de la comunidad.
- Idioma: la documentacion y los tags se declaran solo en ingles.
- Los resultados de la busqueda web asociada no guardan relacion con el repositorio y no aportan informacion tecnica aprovechable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-259-comfyui-workflows
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio de codigo o demo) en la informacion disponible.
