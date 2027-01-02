# kammakamma/KammaVortex

## Resumen

KammaVortex (KAMMA-JUP-01) es un pequeno clasificador de imagenes convolucional publicado por kammakamma para ordenar recortes de JunoCam de Jupiter en cuatro categorias: vortice, turbulento, bandas de nubes y sin rasgos. El modelo resuelve una tarea acotada de astronomia observacional: filtrar y etiquetar automaticamente imagenes de alta resolucion de la atmosfera joviana para facilitar su analisis posterior. Su relevancia actual reside en que es un modelo muy ligero, con pesos en safetensors, ejecutable en CPU y con una funcion de prediccion directa sobre la libreria del repositorio, lo que permite integrarlo en pipelines de procesamiento de datos sin infraestructura GPU.

La red se ha entrenado con 2.315 recortes de 24 sobrevuelos de Juno etiquetados por voluntarios. El contexto de aplicacion es limitado a imagenes RGB de 96 x 96 pixeles y a recortes preparados con un protocolo similar al de Jovian Vortex Hunter. El modelo esta bajo licencia CC BY 4.0 para pesos y textos, y MIT para el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional pequena (procesamiento promediado sobre cuatro rotaciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica a clasificacion de imagenes; entrada fija de 96 x 96 x 3) |
| Tipos de cuantizacion | no disponible (pesos listos para CPU, sin datos de cuantizacion publicados) |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 (pesos y textos); MIT (codigo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un clasificador convolucional pequeno cuya prediccion se promedia sobre cuatro rotaciones de la imagen. No se publican detalles sobre capas, numero de parametros, funcion de perdida ni hiperparametros de entrenamiento. La entrada es un recorte RGB de 96 x 96 pixeles en `uint8` con forma `(n, 96, 96, 3)`.

El conjunto de entrenamiento consta de 2.315 recortes de JunoCam procedentes de 24 sobrevuelos, etiquetados por voluntarios en el proyecto Jovian Vortex Hunter. El protocolo de validacion es cruzada y agrupa las particiones por sobrevuelo, de modo que todos los pasos de entrenamiento quedan dentro de cada particion; despues, el fichero publicado se reentrena con todos los objetos disponibles. No se reportan datos de ajuste fino, RLHF, DPO ni tecnicas de aumentacion distintas del promedio por rotacion.

El rendimiento publicado en validacion cruzada es de un 87 % de acierto medio entre clases, frente a un 25 % aleatorio. Para la clase de vortices, la tasa de acierto es del 79 %, con un 56 % de deteccion a un 1 % de falsas alarmas.

## Capacidades

- Clasificacion de imagenes de Jupiter en cuatro categorias: vortice, turbulento, bandas de nubes y sin rasgos.
- Inferencia directa sobre recortes RGB de 96 x 96 pixeles.
- Predictor accesible mediante Python con `load("KAMMA-JUP-01", folder=folder)` y llamada `m.predict(pictures)`.
- Ejecucion en CPU sin necesidad de GPU, gracias al tamano reducido de la red y a que los pesos se cargan desde safetensors.
- Agrupacion por rotacion para reducir la sensibilidad a la orientacion del recorte.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Filtrado previo de archivos de JunoCam: el modelo clasifica rapidamente cada recorte en una de las cuatro categorias antes de ingresar en un catalogo de analisis, lo que acelera el procesamiento de miles de imagenes de varios sobrevuelos.
- Priorizacion de vortices para investigacion: la capacidad de detectar vortices con una tasa controlada de falsas alarmas (56 % a 1 %) permite ordenar recortes candidatos en lugar de revisarlos manualmente uno por uno.
- Validacion de etiquetados ciudadanos: el clasificador puede cruzarse con las etiquetas de voluntarios de Jovian Vortex Hunter para detectar recortes ambiguos o mal etiquetados.
- Preprocesamiento en pipelines de datos cientificos: al ejecutarse en CPU, puede integrarse en un paso batch de ETL que route las imagenes hacia el grupo de analisis correspondiente.
- Analisis de cobertura por sobrevuelo: clasificar automaticamente los recortes de cada sobrevuelo para obtener distribuciones por categoria y comparar entre pasos de Juno.
- Demonstration educational: el codigo de carga y prediccion es muy corto, lo que hace util el modelo en talleres de astronomia y en ejemplos de aplicacion de PyTorch a datos cientificos.
- Priorizacion de recortes sin rasgos: identificar automaticamente zonas de nubes sin rasgos para reducir el volumen de imagenes que pasan a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion reportada es de validacion cruzada por sobrevuelo: 87 % de acierto medio entre clases (frente a un 25 % aleatorio) y 79 % para la clase de vortices, con un 56 % de deteccion al 1 % de falsas alarmas.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card indica que el modelo se ejecuta en CPU.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en consumer GPU: si, aunque el caso previsto es CPU.
- Opciones de despliegue: ejecucion directa en Python con PyTorch, numpy, safetensors y huggingface_hub; no se documentan servicios como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible.

No se dispone de datos sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas provienen de mayorias de voluntarios, no de un etiquetado experto verificado.
- La validacion se ha realizado solo con recortes preparados de forma similar a los de Jovian Vortex Hunter; recortes con otro recorte, escala o tratamiento pueden degradar el rendimiento.
- La entrada esta fijada a 96 x 96 pixeles en RGB; imagenes de otras dimensiones o canales deberian reformatearse previamente.
- El rendimiento en la clase de vortices es inferior al acierto medio: 79 % de acierto y un 56 % de deteccion al 1 % de falsas alarmas.
- La clasificacion se limita a cuatro categorias; no detecta otras estructuras ni proporciona localizacion dentro de la imagen.
- Los pesos se distribuyen bajo CC BY 4.0, por lo que cualquier uso debe atribuir la autoria (KammaKamma y KammaVortex v1.0) y respetar la licencia; el codigo es MIT.
- La model card indica que el modelo se ha desarrollado con ayuda de IA (Claude).
- No hay informacion publicada sobre sesgos mas alla de los derivados de los datos de voluntarios.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaVortex
- Repositorio de codigo y tests: https://github.com/KammaKamma/kamma-models
- Jovian Vortex Hunter (Sankar et al., Zooniverse): https://doi.org/10.5281/zenodo.11659728
- Creditos de imagenes: JunoCam, NASA/JPL-Caltech/SwRI/MSSS
