# mobilint/regnety_040_ra3_in1k

## Resumen

`mobilint/regnety_040_ra3_in1k` es una distribucion empaquetada del modelo de clasificacion de imagenes RegNetY-040 con entrenamiento RandAugment-3 e inicializacion en ImageNet-1k, originalmente publicado por el equipo de `timm` (PyTorch Image Models) y reempaquetado por Mobilint para su runtime `mobilint` en formato MXQv7, orientado a aceleradores Aries-RB. No es un modelo de lenguaje: es una red convolucional de vision para clasificacion de imagenes en 1.000 clases de ImageNet.

El modelo resuelve la tarea de clasificacion de imagen a nivel de imagen completa (single-label, 1.000 categorias), con una precision top-1 verificada de 0,82808 sobre las 50.000 imagenes de validacion de ImageNet en la release check 1.5.1. Su relevancia practica es que Mobilint publica un artefacto ya compilado y verificado (SHA-256 y metadatos de evaluacion incluidos) para su toolchain, con soporte de cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), lo que simplifica el despliegue en hardware Aries-RB.

El repositorio ocupa aproximadamente 0,1 GB y el fichero de pesos MXQv7 pesa 69.441.569 bytes. La licencia declarada es Apache-2.0, heredada del checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional con bloques residuales y Squeeze-and-Excitation), variante 040 con configuracion RA3 |
| Parametros totales | no disponible (el model card no declara el recuento; la variante RegNetY-040 de timm ronda los 20,6 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (no aplica; clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (fichero de 69.441.569 bytes, SHA-256 `61e5f44c105f21601a15a18c02668b3ed125a044035c532cc0b605d6434016c1`) |

## Arquitectura y entrenamiento

RegNetY es una familia de redes convolucionales disenada mediante busqueda de arquitectura (design space exploration) sobre parametros estructurales como anchura, profundidad y grupos de convolucion. La variante `regnety_040` incluye bloques residuales con capas de Squeeze-and-Excitation, que aplican recalibracion de canales mediante pooling global y dos capas densas. El sufijo `ra3` indica que el entrenamiento utilizo RandAugment con 3 operaciones por imagen, y `in1k` que el conjunto de entrenamiento es ImageNet-1k (1.000 clases).

El model card no detalla el numero de tokens ni de imagenes de entrenamiento, la composicion exacta del dataset mas alla de ImageNet-1k, ni si se aplicaron tecnicas de ajuste fino adicionales. Tampoco se documentan innovaciones tecnicas especificas del reempaquetado mas alla del formato MXQv7 y los modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`), que corresponden a esquemas de inferencia del runtime de Mobilint. La evaluacion se realizo con el toolchain `2ce0bc8a4676` en la release check 1.5.1 (run `20261205T111608Z-fe8d671a`).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (single-label, top-1 y top-5).
- Extraccion de caracteristicas visuales mediante las representaciones internas de la red convolucional (uso como backbone, aunque no documentado en el model card).
- Inferencia en cuatro modos de ejecucion del runtime `mobilint`: `single`, `multi`, `global4` y `global8`.
- Ejecucion sobre aceleradores Aries-RB mediante el toolchain de Mobilint.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No se documentan capacidades de deteccion, segmentacion ni vision-lenguaje.

## Casos de uso

- Clasificacion automatica de imagenes en produccion: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen de entrada, con una precision top-1 verificada de 0,82808 sobre el conjunto de validacion completo (50.000 muestras), adecuado para tareas de etiquetado generico.
- Filtrado y moderacion de contenido visual: como clasificador previo en pipelines de subida de imagenes para descartar o etiquetar categorias no permitidas antes de un analisis mas profundo.
- Organizacion de bibliotecas de imagenes: clasificacion por lotes de fotografias o assets para indexacion y busqueda por categoria en sistemas de gestion documental o DAM.
- Preetiquetado en flujos de anotacion: generacion de etiquetas iniciales que un anotador humano revisa, reduciendo el coste de construir datasets propios.
- Despliegue en hardware Aries-RB: el artefacto MXQv7 ya compilado y verificado permite ejecutar la inferencia en el acelerador de Mobilint sin recompilar desde el checkpoint original de `timm`.
- Benchmarking y validacion de toolchain: el model card incluye hashes de evaluacion y metadatos de la release check, lo que permite reproducir la medicion de 0,82808 de top-1 como test de regresion del runtime.
- Componente de un sistema de vision en dos etapas: usar el modelo como primer filtro de clasificacion y derivar a un modelo mas especifico solo las imagenes de las clases de interes.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,82808 | ImageNet (validacion) | 50.000 |
| Retencion top-1 | 99,72782233783752 % | ImageNet (validacion) | 50.000 |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-fe8d671a`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de top-5 accuracy ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el model card. El fichero de pesos MXQv7 ocupa 69.441.569 bytes (aproximadamente 66 MiB), por lo que el peso en memoria es reducido; el consumo total depende del runtime y del tamano de lote.
- GPU recomendadas: no disponible. El artefacto esta orientado al acelerador Aries-RB de Mobilint mediante el runtime `mobilint`, no a GPU genericas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para CUDA ni para tarjetas como RTX 4090.
- Opciones de despliegue: runtime `mobilint` con los modos `single`, `multi`, `global4` y `global8` sobre Aries-RB. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnety_040_ra3_in1k | no disponible | no aplica | top-1 0,82808 en ImageNet (50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/regnety_040.ra3_in1k (origen) | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, checkpoint original de timm |
| Otras variantes RegNetY de timm | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint original de `timm` del que deriva este artefacto; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet: no puede etiquetar categorias fuera de ese vocabulario ni localizar objetos (no hay bounding boxes ni mascaras).
- La precision top-1 de 0,82808 implica un 17,2 % de errores en validacion; en dominios distintos de ImageNet el rendimiento puede degradarse de forma no cuantificada.
- Sesgos conocidos: no se documentan en el model card; al entrenarse con ImageNet-1k hereda los sesgos de ese dataset (representacion desigual de clases y sesgos de genero, raza y contexto geografico), aunque no se aportan mediciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en forma de clasificaciones erroneas con alta confianza.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; el model card indica que la licencia upstream de `timm` sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar para usos comerciales.
- El artefacto esta empaquetado para el runtime `mobilint` y el acelerador Aries-RB; no se documenta portabilidad a otros backends.
- El model card no declara numero de parametros, esquema de cuantizacion ni requisitos de hardware, lo que limita la planificacion de despliegue.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnety_040_ra3_in1k
- Checkpoint original de timm: https://huggingface.co/timm/regnety_040.ra3_in1k/blob/a1875159c7b04f3b3189af804642eebba1e2c118/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnety_040_ra3_in1k
