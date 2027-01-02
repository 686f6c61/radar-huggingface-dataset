# bulltech-sarl/FLUX.2-klein-4B-makenessai-mflux-q4

## Resumen
`bulltech-sarl/FLUX.2-klein-4B-makenessai-mflux-q4` es una copia redistribuida del modelo de generacion de imagen a imagen FLUX.2-klein-4B de Black Forest Labs, convertida al formato de mflux (MLX) en cuantizacion de 4 bits y adaptada para la aplicacion MakeNess AI en iPhone, iPad y Mac. No se ha entrenado ningun parametro nuevo: el autor (bulltech) copia el artefacto de la conversion realizada por MFlux-Community con la herramienta mflux para garantizar que la aplicacion disponga siempre de los ficheros exactos con los que fue validada.

La modificacion principal respecto a la conversion de referencia es que el codificador de texto conserva unicamente las primeras 27 capas de 36, que son las que FLUX.2 klein consume; el resto de pesos queda igual. Esto reduce la descarga en unos 0,5 GB. El repositorio ocupa 4,1 GB.

Su relevancia es acotada: no es un lanzamiento oficial ni un modelo nuevo, sino un artefacto de despliegue para un caso de uso concreto (generacion y edicion de imagen local en Apple Silicon). Para cualquier otro proposito, la model card recomienda usar el modelo base o la conversion original de MFlux-Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de imagen, base FLUX.2-klein-4B; se describe como transformer en la familia FLUX, sin detalle en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo base); recuento tras cuantizacion no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (cuantizacion de 4 bits en formato mflux/MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX/mflux) |

## Arquitectura y entrenamiento
Se trata de una version cuantizada a 4 bits, en formato MLX/mflux, del modelo `black-forest-labs/FLUX.2-klein-4B` de Black Forest Labs. La informacion disponible no detalla la arquitectura interna (tipo de transformer, mecanismo de atencion, esquema de difusion), los datos de entrenamiento, el numero de tokens ni si hubo fases de alineacion como RLHF o DPO: esos detalles corresponden al modelo base y no se reproducen en esta ficha.

El autor no ha entrenado el modelo. La conversion a mflux la realizo MFlux-Community (revision `794cd15` de `mflux-community/flux2-klein-4b-mflux-q4`) y MakeNess AI (bulltech) la copia. La unica alteracion respecto a esa conversion es recortar el codificador de texto a sus 27 primeras capas de 36, las unicas que FLUX.2 klein lee, lo que ahorra aproximadamente 0,5 GB de descarga. El resto de pesos es identico. Como consecuencia, cargadores que esperan el codificador de texto completo, como mflux, pueden rechazar esta copia; en ese caso debe usarse la conversion enlazada.

## Capacidades
- Generacion y edicion de imagen a imagen (pipeline `image-to-image`), heredadas de FLUX.2-klein-4B.
- Ejecucion local en Apple Silicon mediante mflux/MLX (la model card la vincula a la app MakeNess AI para iPhone, iPad y Mac).
- Cuantizacion Q4 que reduce el peso del repositorio a 4,1 GB.
- Capacidades de texto, vision, tool calling, agentes o multilingues: no disponibles o no aplicables en la informacion proporcionada (modelo de imagen).

## Casos de uso
- Edicion de imagen en local en Mac con Apple Silicon: el modelo puede cargarse con mflux en formato MLX Q4 para transformar imagenes de entrada sin depender de servicios en la nube, aprovechando que el artefacto esta empaquetado para ese runtime.
- Generacion de variaciones de imagen en una app iOS/iPadOS/macOS: es el caso para el que se creo la copia; la app MakeNess AI dispone de ficheros fijos y verificados, evitando cambios de version en el modelo base.
- Prototipado de pipelines image-to-image en portatiles Apple: el tamano de 4,1 GB y la cuantizacion de 4 bits permiten iterar en equipos con memoria unificada moderada, frente a versiones sin cuantizar.
- Reduccion de ancho de banda en despliegues distribuidos: al recortar el codificador de texto a 27 de 36 capas se ahorran unos 0,5 GB por descarga, util en instalaciones repetidas o en dispositivos con almacenamiento limitado.
- Pruebas de regresion de una aplicacion concreta: al fijar una revision exacta de los pesos, sirve para reproducir el comportamiento observado en la app y detectar cambios si se actualiza la conversion de referencia.
- Evaluacion comparativa de cuantizacion Q4 frente a otros formatos: permite medir la perdida de calidad y el ahorro de memoria respecto al modelo base y a la conversion original de MFlux-Community.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: el repositorio pesa 4,1 GB en cuantizacion Q4; el modelo base declara 4B parametros. La memoria total necesaria para inferencia (pesos mas activaciones del codificador de texto y del decodificador de imagen) no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. El formato MLX/mflux esta orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra con memoria unificada).
- Cabe en GPU de consumo: si, en principio, en equipos Apple Silicon con memoria unificada suficiente para 4,1 GB de pesos mas activaciones; el minimo exacto no esta disponible. No hay datos para GPUs NVIDIA de consumo (RTX 4090, etc.).
- Opciones de despliegue: mflux (formato nativo de este repositorio); otros runtimes (llama.cpp, vLLM, TGI) no estan soportados por el formato MLX y, segun la model card, mflux mismo puede rechazar esta copia por el codificador de texto recortado, en cuyo caso debe usarse la conversion original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bulltech-sarl/FLUX.2-klein-4B-makenessai-mflux-q4 | 4B (base), Q4 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, formato MLX/mflux |
| black-forest-labs/FLUX.2-klein-4B (base) | 4B | no disponible | no disponible en esta ficha | no disponible en esta ficha (el derivado declara Apache 2.0 "as the original") | Hugging Face, pesos originales |
| mflux-community/flux2-klein-4b-mflux-q4 | 4B (base), Q4 | no disponible | no disponible | no disponible en esta ficha | Hugging Face, revision `794cd15`, codificador de texto completo |

## Limitaciones y advertencias
- No es un lanzamiento oficial: Black Forest Labs y los autores del modelo base no patrocinan ni respaldan esta copia.
- El codificador de texto esta recortado a 27 de 36 capas; los programas que cargan el codificador completo, incluido mflux, pueden rechazar el modelo. Para uso general debe emplearse la conversion de MFlux-Community o el modelo base.
- La cuantizacion Q4 puede introducir perdida de calidad frente a los pesos originales; no hay evaluaciones publicadas que la cuantifiquen.
- Sesgos y riesgos de alucinacion: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base, que segun el autor describe sus capacidades, limites y condiciones de uso.
- Uso comercial: la licencia declarada es Apache 2.0, con nombres y marcas pertenecientes a sus titulares; conviene verificar la licencia del modelo base antes de un despliegue comercial.
- El pipeline declarado es image-to-image; no hay informacion sobre otros modos de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces
- Hugging Face: https://huggingface.co/bulltech-sarl/FLUX.2-klein-4B-makenessai-mflux-q4
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Conversion original de MFlux-Community: https://huggingface.co/mflux-community/flux2-klein-4b-mflux-q4/tree/794cd159538149ad9830848508c31f0ea7088e58
- Aplicacion MakeNess AI: https://makenessai.com
