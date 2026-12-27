# image2garment/Image2Garment

## Resumen

Image2Garment es un proyecto de investigacion presentado en 3DV 2027 (paper: "Image2Garment: Simulation-Ready Garment Generation from a Single Image") que aborda la generacion de ropa lista para simulacion fisica a partir de una unica imagen. A diferencia de enfoques de reconstruccion 3D de prendas que producen mallas visuales sin estructura de confeccion, el sistema predice un patron de costura (sewing pattern) y parametros fisicos de tejido, de modo que la prenda puede simularse sobre un cuerpo en movimiento.

El proyecto se distribuye como un ecosistema de repositorios separados, no como un modelo unico: I2G-GarmentParticles (imagen de prenda a patron de costura), I2G-Attributes-Qwen3.5-9B (imagen a material dominante, estructura y familia de tejido) e I2G-Mechanics-TabPFN (atributos de tejido a 18 parametros de simulacion). Este repositorio concreto (image2garment/Image2Garment) es un indice central sin pesos propios.

Es relevante porque desacopla la percepcion visual de la estimacion de propiedades mecanicas mediante prediccion tabular fundacional (TabPFN), lo que permite obtener parametros fisicos calibrados sin simulacion inversa costosa. El acceso esta restringido a investigacion academica no comercial y se aprueba manualmente por repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio indice sin pesos; los componentes incluyen un modelo basado en Qwen3.5-9B y un predictor tabular TabPFN, segun los nombres de los repositorios) |
| Parametros totales | No disponible (el componente I2G-Attributes-Qwen3.5-9B indica 9B en su nombre; el resto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Research-only (uso no comercial en investigacion academica; aprobacion manual) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los modelos. El diseno del proyecto se organiza en tres etapas encadenadas: un modelo de particulas (I2G-GarmentParticles) que convierte una imagen de prenda en un patron de costura; un modelo multimodal basado en Qwen3.5-9B (I2G-Attributes-Qwen3.5-9B) que extrae material dominante, estructura y familia de tejido; y un predictor tabular basado en TabPFN (I2G-Mechanics-TabPFN) que mapea atributos de tejido a 18 parametros de simulacion fisica.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion de los datasets, ni si se emplearon tecnicas de RLHF o DPO. Los datasets asociados incluyen I2G-Attributes (etiquetas de tejido de 2.355 prendas de venta al publico, sin imagenes), I2G-Mechanics (1.361 tejidos con composicion y parametros de simulacion) e I2G-Dynamics (40 prendas con patrones de costura y materiales).

## Capacidades

- Prediccion de patrones de costura a partir de una unica imagen de prenda (I2G-GarmentParticles).
- Extraccion de atributos de tejido desde imagen: material dominante, estructura y familia de tejido (I2G-Attributes-Qwen3.5-9B).
- Estimacion de 18 parametros fisicos de simulacion a partir de atributos de tejido (I2G-Mechanics-TabPFN).
- Generacion de prendas simulables sobre un cuerpo en movimiento, integrable con Marvelous Designer para nuevas simulaciones sobre el benchmark.
- Capacidades conversacionales, de codigo, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en vision por computador y graficos: reproduccion de los resultados del paper sobre el benchmark I2G-Dynamics, combinando patrones de costura y materiales para simulaciones fisicas comparables.
- Diseno de moda asistido por computador: generar un patron de costura inicial desde una fotografia de producto para iterar en herramientas de confeccion (por ejemplo, Marvelous Designer) antes de la fabricacion fisica.
- Clasificacion automatica de tejidos en catalogos de comercio electronico: aplicar I2G-Attributes-Qwen3.5-9B a imagenes de prenda para etiquetar material, estructura y familia de tejido en conjuntos de datos de gran volumen.
- Estimacion de propiedades mecanicas para simulacion: encadenar la salida de atributos con I2G-Mechanics-TabPFN para obtener los 18 parametros de simulacion sin ajuste manual.
- Realidad aumentada y prueba virtual de ropa: usar el patron generado para simular la prenda sobre un avatar en movimiento, reduciendo la necesidad de captura 3D de la prenda.
- Generacion de datos sinteticos para entrenamiento: producir prendas simulables y sus parametros asociados para ampliar datasets de vision de ropa orientados a investigacion.
- Analogia quimica de tejidos: usar I2G-Mechanics e I2G-Mechanics-TabPFN para interpolar propiedades de tejidos con nuevas composiciones en estudios academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; se menciona el uso de recursos GPU del cluster Marlowe de Stanford para entrenamiento y evaluacion, sin especificar modelos de GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el codigo de ejecucion se describe en el repositorio de GitHub del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Image2Garment (suite) | No disponible (componente de 9B indicado en el nombre) | No disponible | Imagen a patron de costura y parametros fisicos de tejido | Research-only | Aprobacion manual en Hugging Face |
| Alternativas de reconstruccion 3D de prendas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en el material proporcionado.

## Limitaciones y advertencias

- Este repositorio concreto no contiene archivos ni pesos: es un indice que enlaza a otros repositorios separados.
- Licencia research-only: prohibido el uso comercial; solo investigacion academica no comercial.
- El acceso es manual y por repositorio: hay que solicitar unicamente los componentes necesarios, indicando nombre, institucion y uso previsto, mediante el contacto selimcan@stanford.edu.
- Los benchmarks de evaluacion se centran en 40 prendas (I2G-Dynamics), lo que limita la generalizacion a otras condiciones.
- No se documentan sesgos, riesgo de alucinacion, idiomas soportados ni requisitos de hardware en la informacion disponible.
- Caveat para produccion: la restriccion de licencia y la aprobacion manual impiden despliegues comerciales o servicios publicos sin autorizacion expresa.

## Enlaces

- Repositorio Hugging Face del indice: https://huggingface.co/image2garment/Image2Garment
- I2G-GarmentParticles: https://huggingface.co/image2garment/I2G-GarmentParticles
- I2G-Attributes-Qwen3.5-9B: https://huggingface.co/image2garment/I2G-Attributes-Qwen3.5-9B
- I2G-Mechanics-TabPFN: https://huggingface.co/image2garment/I2G-Mechanics-TabPFN
- Dataset I2G-Attributes: https://huggingface.co/datasets/image2garment/I2G-Attributes
- Dataset I2G-Mechanics: https://huggingface.co/datasets/image2garment/I2G-Mechanics
- Dataset I2G-Dynamics: https://huggingface.co/datasets/image2garment/I2G-Dynamics
- Pagina del proyecto: https://image2garment.github.io/
- Codigo: https://github.com/image2garment/Image2Garment
- Contacto: selimcan@stanford.edu
