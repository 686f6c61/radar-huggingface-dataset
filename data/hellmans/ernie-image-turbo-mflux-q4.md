# hellmans/ernie-image-turbo-mflux-q4

## Resumen

hellmans/ernie-image-turbo-mflux-q4 es una conversion comunitaria en formato MLX y cuantizacion Q4 del modelo de generacion de imagenes ERNIE-Image-Turbo, desarrollado originalmente por Baidu. El repositorio esta pensado para ejecutarse en Apple Silicon mediante MFlux, una implementacion nativa en MLX de modelos generativos de imagen, y ocupa 6,6 GB en disco. La ficha del autor la etiqueta como no oficial: no procede de los autores originales y solo modifica los pesos mediante conversion a MLX y cuantizacion afina de 4 bits.

El pipeline declarado es text-to-image, con licencia apache-2.0 heredada del modelo base baidu/ERNIE-Image-Turbo. Los datos de arquitectura, parametros, contexto e idiomas no estan disponibles en la informacion proporcionada; la model card solo documenta la conversion, la cuantizacion y el uso mediante el comando mflux-generate-ernie-image-turbo.

Su relevancia practica radica en que permite ejecutar localmente en Mac un modelo text-to-image de la familia ERNIE-Image Turbo con una huella de 6,6 GB, frente a los 23,1 GB de la variante BF16, usando MLX como backend nativo de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (text-to-image; text encoder, transformer y VAE segun la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine quantization a 4 bits (Q4) en text encoder, transformer y VAE |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 6,6 GB |
| Modelo base | baidu/ERNIE-Image-Turbo |
| Libreria | mflux |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento. La model card de esta conversion solo indica que el modelo base es baidu/ERNIE-Image-Turbo y que la cuantizacion MLX affine de 4 bits se aplica de forma uniforme al text encoder, al transformer y al VAE.

La innovacion principal de este repositorio es la propia conversion: el nivel de cuantizacion va almacenado en los pesos, de modo que no hace falta pasar ninguna bandera de cuantizacion en tiempo de ejecucion. Existen variantes de la misma conversion en BF16 (23,1 GB), Q8 (12,4 GB), Q6 (9,5 GB), Q5 (8,1 GB), Q4 (6,6 GB) y Q3 (5,2 GB), lo que permite elegir el compromiso entre calidad y huella de memoria. La conversion se realizo el 3 de agosto de 2026.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el comando mflux-generate-ernie-image-turbo.
- Control de dimensiones de salida (por ejemplo, 1024x1024 indicado en el ejemplo de uso).
- Reproducibilidad mediante semilla (por ejemplo, --seed 42).
- Ejecucion local sin dependencia de servicios en la nube, integrada en MLX sobre Apple Silicon.
- Soporte de resoluciones y prompts arbitrarios no documentado en detalle; la model card solo muestra un ejemplo de 1024x1024.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni modalidades adicionales.

## Casos de uso

- Generacion de imagenes para prototipos de diseno en Mac: un desarrollador puede lanzar el comando mflux-generate-ernie-image-turbo con un prompt y obtener una imagen de 1024x1024 localmente, sin enviar datos a servicios externos.
- Automatizacion de assets visuales para desarrollo web o de aplicaciones: el modelo puede invocarse desde scripts o pipelines locales para producir imagenes de marcador de posicion o ilustraciones tematicas con semilla fija y resultados reproducibles.
- Investigacion sobre cuantizacion de modelos generativos: la existencia de variantes Q3 a BF16 en la misma serie permite comparar degradacion de calidad frente a tamano de los pesos en un mismo entorno de ejecucion MLX.
- Pruebas de concepto en entornos con recursos limitados: la variante Q4 de 6,6 GB reduce el consumo de memoria frente a la BF16 de 23,1 GB, lo que permite experimentar en equipos Apple Silicon de gama alta pero no profesional.
- Generacion de datos sinteticos para entrenamiento o validacion en local: permite crear lotes de imagenes a partir de descripciones textuales controlando a semilla para reproducir exactamente las muestras.
- Demostraciones interactivas o talleres: al ser una instalacion via uv tool install --upgrade mflux y un comando CLI, es adecuado para sesiones formativas donde se quiere ensenar generacion de imagen local sin infraestructura en la nube.
- Integracion en flujos de trabajo personales de automatizacion en macOS: el script CLI puede encadenarse en tareas locales para producir imagenes bajo demanda con parametros fijos de resolucion y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas como FID, CLIP Score ni comparativas numericas frente a las variantes BF16, Q8 u otras cuantizaciones.

## Requisitos de hardware

- Los pesos ocupan 6,6 GB en disco; la VRAM o memoria unificada necesaria durante la inferencia no esta documentada, pero sera como minimo del orden del tamano del repositorio mas las activaciones del text encoder, transformer y VAE.
- Entorno objetivo declarado: Apple Silicon con MLX. No se documentan requisitos para GPUs NVIDIA o AMD.
- Para comparar, la variante BF16 del mismo modelo ocupa 23,1 GB, la Q8 12,4 GB y la Q3 5,2 GB; el modelo Q4 requiere menos memoria unificada que las variantes superiores, lo que facilita su ejecucion en Apple Silicon de gama alta con 16-24 GB de memoria unificada, aunque la model card no confirma un minimo exacto.
- Despliegue: MFlux mediante el comando mflux-generate-ernie-image-turbo; instalacion con uv tool install --upgrade mflux. Descarga de pesos con hf download mflux-community/ernie-image-turbo-mflux-q4 o directamente desde el repositorio hellmans.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, dado que el pipeline es text-to-image con backend MLX.
- Latencia, throughput y calidad frente a otras cuantizaciones: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Licencia | Backend | Notas |
|---|---|---|---|---|---|
| hellmans/ernie-image-turbo-mflux-q4 (este repo) | 6,6 GB | Q4 MLX | apache-2.0 | mflux / MLX | Conversion comunitaria; 0 descargas y 0 likes en la informacion proporcionada |
| mflux-community/ernie-image-turbo-mflux-bf16 | 23,1 GB | BF16 | apache-2.0 | mflux / MLX | Version sin cuantizar de la misma conversion |
| mflux-community/ernie-image-turbo-mflux-q8 | 12,4 GB | Q8 MLX | apache-2.0 | mflux / MLX | Mayor calidad esperada a costa de mas memoria |
| mflux-community/ernie-image-turbo-mflux-q3 | 5,2 GB | Q3 MLX | apache-2.0 | mflux / MLX | Huella minima dentro de la serie |
| baidu/ERNIE-Image-Turbo | No disponible | No disponible | apache-2.0 | No disponible | Modelo original desarrollado por Baidu |

No se dispone de modelos comparables de otros autores con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: la model card indica explicitamente que MFlux-Community no es el autor original y que el repositorio solo modifica los pesos por conversion a MLX y cuantizacion.
- La cuantizacion Q4 introduce degradacion de calidad frente a BF16, Q8, Q6 y Q5; no se han publicado metricas que cuantifiquen esa perdida.
- Este repositorio aparece con 0 descargas y 0 likes en la informacion proporcionada, y la model card sugiere usar el repositorio de mflux-community en los ejemplos; conviene verificar la procedencia antes de desplegarlo.
- No se documentan sesgos ni riesgos de contenido para el modelo base dentro de la informacion disponible; deben consultarse los terminos de la model card original de baidu/ERNIE-Image-Turbo.
- Licencia apache-2.0 heredada, sujeta a las restricciones de uso que indique la model card del modelo original.
- No hay informacion sobre idiomas soportados ni sobre rendimiento fuera de Apple Silicon; no se garantiza su funcionamiento en otros backends.
- En produccion, la ausencia de benchmarks y de detalles de arquitectura obliga a validar empiricamente la calidad de salida de la variante Q4 frente a las variantes superiores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hellmans/ernie-image-turbo-mflux-q4
- Modelo base original: https://huggingface.co/baidu/ERNIE-Image-Turbo
- MFlux (implementacion MLX): https://github.com/filipstrand/mflux
- Organizacion MFlux-Community: https://huggingface.co/mflux-community
