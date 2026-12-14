# anonymous-research-4d82b1/review-artifacts

## Resumen

`anonymous-research-4d82b1/review-artifacts` no es un modelo generativo al uso, sino un paquete de reproduccion de inferencia publicado de forma anonima para acompanar un articulo cientifico en revision. Contiene checkpoints fijos, codigo de definicion de modelos, datos de evaluacion desidentificados y configuraciones para reproducir los resultados de siete metodos de prediccion de expresion proteica a partir de imagenes de histologia (H&E): MIPHEI-ViT, ROSIE, HEMIT, MUPAD, GigaTIME, NeighborMIF H&E-only y NeighborMIF Full.

El objetivo es permitir a revisores y terceros reproducir exactamente los resultados reportados en las tablas 1 y 7 del articulo asociado, sobre un conjunto de test propio de secciones consecutivas. Se evaluan cinco marcadores proteicos (AFP, CK7, ARG1, CDX2 y SATB2) a lo largo de tres particiones (folds) disjuntas por caso, con un total de checkpoints fijos para cada combinacion metodo/fold/proteina.

El repositorio es enorme (386 GB de tamano reportado, con unos 379 GB de descarga y hasta 1,1 TB de espacio recomendado durante la ejecucion), esta etiquetado con la libreria `diffusers` y formato `safetensors`, y no declara licencia, idiomas ni pipeline. Por su naturaleza, es material de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete agrupa varios metodos: MIPHEI-ViT, ROSIE, HEMIT, MUPAD, GigaTIME, NeighborMIF H&E-only y NeighborMIF Full; no se detalla la arquitectura interna de cada uno) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints de inferencia anonimizados) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los metodos evaluados. El paquete incluye definiciones de modelo en `code/`, pesos de modelos fundacionales requeridos en `weights/` y configuraciones portables de inferencia por metodo, fold y proteina en `configs/`. El nombre `MIPHEI-ViT` sugiere una arquitectura basada en Vision Transformer para al menos uno de los metodos, y `NeighborMIF` se presenta como un modelo guiado por referencia (reference-guided) con una variante H&E-only que elimina la referencia mIF, pero no se aportan detalles de capas, dimensiones ni mecanismos de atencion.

Tampoco se especifican datos de entrenamiento: numero de tokens o imagenes, composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO (poco probables en este dominio). Lo que si se documenta es el protocolo de evaluacion: correlacion de Pearson a nivel de celula calculada de forma independiente en las direcciones A2B y B2A, con la puntuacion por proteina definida como la media equipesada de ambas direcciones multiplicada por 100, y la media global como promedio aritmetico de los cinco marcadores. Los datos de test se distribuyen en 24 fragmentos TAR independientes con sumas de verificacion, y las caches deterministas de MUPAD contienen caracteristicas por celula preextraidas e identificadores estables, sin predicciones ni metricas precalculadas.

## Capacidades

- Prediccion de expresion proteica a partir de imagenes de histologia H&E para cinco marcadores: AFP, CK7, ARG1, CDX2 y SATB2.
- Inferencia con checkpoints fijos por metodo, fold y proteina, reproducible mediante un unico script (`scripts/run_all_inference.sh`).
- Evaluacion estandarizada con metrica de correlacion de Pearson celular en ambas direcciones (A2B y B2A).
- Comparacion controlada entre metodos, incluida la ablacion NeighborMIF H&E-only frente a NeighborMIF Full con referencia mIF.
- Restauracion y verificacion de datos de evaluacion desidentificados mediante scripts y sumas de verificacion.
- Ejecucion secuencial en un solo proceso, con posibilidad de distribuir comandos entre varias GPU por fold y/o proteina.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Reproduccion de resultados para revision por pares: el paquete permite a revisores ejecutar el pipeline completo y regenerar las tablas 1 y 7 del articulo con los mismos checkpoints y configuraciones.
- Auditoria de metodos de prediccion proteica: comparar de forma controlada MIPHEI-ViT, ROSIE, HEMIT, MUPAD, GigaTIME y las variantes NeighborMIF sobre el mismo conjunto de test disjunto por caso.
- Estudio de ablacion de referencia mIF: evaluar la contribucion de la guia mIF comparando NeighborMIF Full con NeighborMIF H&E-only bajo identico protocolo.
- Desarrollo de pipelines de evaluacion en patologia computacional: reutilizar las utilidades de preparacion de datos, implementaciones de metricas y configuraciones portables como base para nuevos experimentos.
- Validacion de infraestructura de inferencia a gran escala: el paquete exige gestion de cientos de GB de datos y caches, util para probar flujos de almacenamiento y computo multi-GPU en entornos de investigacion.
- Docencia y formacion en reproducibilidad cientifica: sirve como ejemplo practico de empaquetado con manifiestos, sumas de verificacion, entornos Conda y datos desidentificados.
- Analisis de correlacion celular por marcador: permite inspeccionar el rendimiento por proteina (AFP, CK7, ARG1, CDX2, SATB2) y por fold, habilitando estudios de variabilidad entre particiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la ejecucion completa reproduce los resultados de las tablas 1 y 7 del articulo asociado, pero no incluye los valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete incluye unos 87 GB de checkpoints y pesos de modelos fundacionales, pero no se detalla el consumo de memoria por GPU.
- GPU recomendadas: no disponible. La model card solo menciona la posibilidad de distribuir comandos entre varias GPU por fold y/o proteina para reducir el tiempo total.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno Conda propio (`environment.yml`, entorno `anonymous-review`) y script `scripts/run_all_inference.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: unos 379 GB de descarga, unos 685 GB con datos extraidos y fragmentos retenidos, unos 393 GB tras borrar los fragmentos, unos 715 GB de pico tras la ejecucion y al menos 800 GB recomendados (1,1 TB si se conservan los fragmentos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIPHEI-ViT | no disponible | no aplica | no disponible | no disponible | incluido en este paquete |
| ROSIE | no disponible | no aplica | no disponible | no disponible | incluido en este paquete |
| HEMIT | no disponible | no aplica | no disponible | no disponible | incluido en este paquete |
| MUPAD | no disponible | no aplica | no disponible | no disponible | incluido en este paquete |
| GigaTIME | no disponible | no aplica | no disponible | no disponible | incluido en este paquete |
| NeighborMIF H&E-only | no disponible | no aplica | no disponible | no disponible | incluido en este paquete |
| NeighborMIF Full | no disponible | no aplica | no disponible | no disponible | incluido en este paquete |

No se dispone de datos de parametros, contexto ni rendimiento para ninguno de los metodos, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial, la redistribucion y la modificacion no estan autorizados de forma explicita.
- El paquete es material de reproduccion de un articulo en revision, no un modelo listo para produccion; los checkpoints son de solo inferencia y estan anonimizados.
- Los datos estan desidentificados y las coordenadas y nombres de caso se han sustituido por identificadores locales; no hay mapeo de vuelta a los identificadores originales.
- Requisitos de almacenamiento muy elevados: hasta 1,1 TB recomendados si se conservan los fragmentos TAR durante la inferencia.
- La ejecucion por defecto no guarda imagenes de prediccion a resolucion nativa, por lo que la inspeccion cualitativa requiere cambiar `save_native_predictions` a `true`.
- El script proporcionado ejecuta todo secuencialmente en un solo proceso; el paralelismo multi-GPU es manual y podria alterar la reproducibilidad si no se respetan configuraciones y argumentos.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma, al no tratarse de un modelo de lenguaje.
- El rendimiento esta acotado al conjunto de test propio de secciones consecutivas y a cinco marcadores; la generalizacion a otros tejidos, marcadores o centros no esta documentada.
- El repositorio esta etiquetado con `diffusers`, lo que puede inducir a error sobre su naturaleza real (paquete de evaluacion de patologia computacional).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anonymous-research-4d82b1/review-artifacts
- Instrucciones de restauracion de datos: `data_archives/README.md` dentro del repositorio
- Paper, blog, repositorio de codigo independiente y demos: no disponibles en la informacion proporcionada
