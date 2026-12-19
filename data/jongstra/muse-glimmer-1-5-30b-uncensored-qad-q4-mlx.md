# jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX

## Resumen

Muse Glimmer 1.5 30B Uncensored QAD Q4 MLX es un checkpoint cuantizado a 4 bits en formato MLX para Apple Silicon, con capacidad de vision y un asistente DFlash2 de decodificacion especulativa incluido en el propio repositorio. Lo publica el usuario jongstra a partir de dos modelos base: la conversion MLX con vision de Shiftedx sobre el Muse Glimmer 1.5 30B QAD INT4 de Meta, y la edicion "uncensored" de OpenUncensored, que ya viene fusionada en los pesos sin necesidad de adaptadores.

El paquete ocupa unos 18,25 GB: 16,51 GB de pesos objetivo y 1,71 GB del asistente DFlash2. La cuantizacion es QAD (quantization-aware distillation) sobre rejillas afinadas de 4 bits con grupo de 128, y la edicion OpenUncensored se aplico directamente sobre el checkpoint MLX cuantizado modificando pesos empaquetados de atencion y down-projection en las 52 capas del modelo de lenguaje.

Su relevancia es practica: permite ejecutar un modelo multimodal de 30B con razonamiento configurable (low, medium, high, xhigh) en un Mac con Apple Silicon mediante oMLX, con decodificacion especulativa integrada y sin dependencias de adaptadores externos. Es un modelo experimental y de nicho, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision), 52 capas en el modelo de lenguaje; no se detalla si es denso o MoE |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (QAD, rejillas afinadas, grupo 128); el encoder de vision mezcla 4 bits, 8 bits y punto flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), con subcarpeta `dflash/` para el asistente |

## Arquitectura y entrenamiento

El modelo parte de Muse Glimmer 1.5 30B QAD INT4 de Meta, convertido a MLX con soporte de vision por Shiftedx, y sobre esa base se aplico la edicion direccional de OpenUncensored. La cuantizacion QAD (quantization-aware distillation) precede a la modificacion: se cambiaron los pesos empaquetados de salida de atencion y de down-projection del MLP en cada una de las 52 capas del modelo de lenguaje, usando redondeo compensado que reparte el error de proyeccion entre los valores de 4 bits disponibles sobre las rejillas afinadas originales.

La verificacion frente al checkpoint MLX de partida encontro 104 tensores modificados y 2.768 tensores identicos byte a byte; todas las escalas, sesgos y pesos de vision se conservaron. El encoder de vision mantiene su mezcla de tensores de 4 bits, 8 bits y punto flotante. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el asistente DFlash2 de 4 bits incluido (1,71 GB), que habilita decodificacion especulativa con verificacion adaptativa y tamano de bloque 8. La plantilla de chat por defecto fija el esfuerzo de razonamiento en `high`, y el esfuerzo se puede cambiar por peticion mediante `chat_template_kwargs` con los valores `low`, `medium`, `high` y `xhigh`.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, medium, high, xhigh).
- Capacidad de vision: pipeline image-text-to-text con encoder multimodal.
- Generacion de codigo: el autor reporta 7/7 en solicitudes independientes de codigo con esfuerzo high.
- Escenarios de herramientas simulados: 3/3 superados con esfuerzo high.
- Razonamiento multi-paso orientado a agentes: 9/9 etapas del benchmark Pion con esfuerzo high.
- Decodificacion especulativa integrada mediante el asistente DFlash2 incluido.
- Modelo "uncensored": la edicion direccional reduce los rechazos del modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en Mac: con esfuerzo `high` el modelo completo 7/7 solicitudes de codigo independientes en el benchmark del autor; se integraria en editores o terminales mediante oMLX y decodificacion especulativa para reducir latencia.
- Agentes multi-paso con herramientas: el modelo supero 3/3 escenarios de herramientas simulados y 9/9 etapas de un flujo de trabajo tipo Pion, por lo que es adecuado para pipelines agenticos donde se encadenan llamadas a funciones.
- Analisis de imagenes en local: al ser image-text-to-text, permite describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, relevante en entornos con requisitos de privacidad.
- Iteracion rapida en desarrollo: con esfuerzo `medium` el modelo resuelve 7/9 etapas Pion y 5/7 solicitudes de codigo en 19:20 minutos frente a 30:00 con `high`, util cuando el desarrollador puede verificar la respuesta.
- Razonamiento profundo bajo demanda: `xhigh` alcanza 9/9, 7/7 y 3/3 con 85.187 tokens de salida, adecuado para tareas dificiles donde la precision prima sobre el tiempo.
- Generacion de contenido sin filtros restrictivos: la edicion OpenUncensored esta pensada para casos donde los rechazos del modelo base resultan un obstaculo, como investigacion sobre sesgos o redaccion creativa.
- Despliegue en estaciones de trabajo Apple Silicon: el paquete de 18,25 GB cabe en Mac Studio con 32 GB o mas de memoria unificada, permitiendo inferencia multimodal local sin GPU dedicada.

## Benchmarks y rendimiento

Datos del autor sobre Mac Studio M2 Ultra, con el modelo ya cargado, esfuerzo explicito y el asistente DFlash2 con verificacion adaptativa y bloque 8:

| Esfuerzo | Etapas Pion | Codigo independiente | Escenarios de herramientas | Tiempo | Tokens de salida |
|---|---:|---:|---:|---:|---:|
| Medium | 7/9 | 5/7 | 3/3 | 19:20 | 44.888 |
| High | 9/9 | 7/7 | 3/3 | 30:00 | 73.023 |
| Xhigh | 9/9 | 7/7 | 3/3 | 34:47 | 85.187 |

El autor advierte que la muestra es pequena e incluye tareas repetidas, y que un segundo intento puede cambiar el resultado en cualquier nivel de esfuerzo. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio pesa 18,25 GB (16,51 GB de pesos objetivo y 1,71 GB de asistente); se necesita margen adicional para el runtime, la cache de prompt y las activaciones.
- Hardware probado: Mac Studio M2 Ultra con activaciones FP16 habilitadas en oMLX.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a Apple Silicon, no a GPU NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.7 (probado), con ajustes de Float16 Activations, DFlash activado, sin re-cuantizacion del draft, bloque 8 y verificacion adaptativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: en el benchmark del autor, 73.023 tokens de salida en 30 minutos con esfuerzo high, aproximadamente 40 tokens por segundo de media sobre el conjunto de pruebas.
- El asistente es opcional en tiempo de ejecucion: se puede descargar solo el modelo objetivo excluyendo `dflash/*` con la CLI de Hugging Face.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencias del propio ecosistema del modelo se pueden citar los checkpoints de los que deriva:

| Modelo | Relacion | Licencia | Disponibilidad |
|---|---|---|---|
| Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX | Base MLX con vision | no disponible | Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Edicion uncensored aplicada | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | Modelo original QAD INT4 | no disponible | Hugging Face |
| kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit | Asistente DFlash2 de 4 bits | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental, con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.
- La muestra del benchmark es pequena e incluye tareas repetidas; los resultados no son concluyentes.
- La edicion "uncensored" reduce los rechazos del modelo base, lo que implica mayor riesgo de generar contenido inapropiado o danoso; requiere supervision en produccion.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion de fidelidad.
- Longitud de contexto e idiomas soportados no disponibles.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA.
- El ajuste Float16 Activations se probo solo en M2 Ultra; en otro hardware puede ser preferible mantener BF16.
- El asistente DFlash2 debe permanecer en la subcarpeta `dflash/` para que oMLX lo detecte; los ajustes de carga requieren recargar el modelo si ya estaba en ejecucion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El recuento de parametros de 30B no esta verificado y no debe usarse para inferir requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX
- Base MLX con vision: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
- Edicion uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Asistente DFlash2 de 4 bits: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Detalles de benchmark del autor: BENCHMARKS.md dentro del repositorio del modelo
