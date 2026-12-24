# mradermacher/Carangas-2B-i1-GGUF

## Resumen
Carangas-2B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Carangas-2B, generada automaticamente por mradermacher a partir de los pesos originales publicados por Carangueijo-Labs. El modelo base tiene aproximadamente 2.000 millones de parametros (el Hub reporta 812,9 millones de pesos completos, dato que no concuerda con la nomenclatura 2B y conviene verificar) y esta orientado a inferencia local y despliegue en entornos con recursos limitados mediante llama.cpp y derivados.

El aporte de este repositorio no es un modelo nuevo, sino un conjunto amplio de variantes cuantizadas con el metodo imatrix (importance matrix) de llama.cpp en una veintena de niveles de precision, desde IQ1_S e IQ1_M hasta Q6_K. Esto permite elegir el compromiso entre calidad y memoria segun el hardware disponible, desde CPUs con poca RAM hasta GPUs de consumo.

Es relevante porque facilita probar y desplegar el modelo base sin necesidad de convertirlo ni cuantizarlo, aunque la informacion publicada sobre el modelo original (arquitectura, licencia, datos de entrenamiento, benchmarks) es practicamente inexistente en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | ~2B segun nomenclatura; 812,9 M reportados en metadatos del Hub (dato contradictorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, Q3_K_M, IQ3_M, Q3_K_L, Q4_0, Q4_1, small-IQ4_NL, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion imatrix/weighted, quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento
El repositorio es exclusivamente una reempaquetacion de pesos: la model card indica que se trata de cuantizaciones weighted/imatrix del modelo original https://huggingface.co/Carangueijo-Labs/Carangas-2B. El proceso emplea la herramienta de cuantizacion de llama.cpp en version 2, con conversion desde formato Hugging Face (convert_type hf) y cuantizacion de tensores de salida (output_tensor_quantised 1).

No se proporciona informacion sobre la arquitectura del modelo base (tipo de transformer, uso de atencion lineal o decodificacion especulativa), el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla el proceso de generacion de la importance matrix, salvo que se usan cuantizaciones ponderadas.

## Capacidades
- Generacion de texto en el modelo base, sujeta a las capacidades no documentadas del mismo.
- Se infiere soporte de inferencia local via llama.cpp al ser formato GGUF, aunque no hay documentacion explicita de la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades multimodales (vision, audio): no disponibles.
- Se menciona un tag "nicoboss" en los metadatos de la cuantizacion, sin explicacion adicional.

## Casos de uso
- Inferencia local en CPU: usar una cuantizacion como Q4_K_M o Q3_K_M en equipos sin GPU, cargando el GGUF con llama.cpp para generar texto con un consumo de RAM reducido. Es adecuado porque el formato esta disenado para ejecucion en CPU.
- Despliegue en portatiles con GPU de consumo: emplear Q4_K_S o Q5_K_M en GPUs con 4-6 GB de VRAM mediante llama-cpp-python o Ollama, aprovechando las cuantizaciones de menor huella.
- Prototipos de aplicaciones de chat offline: integrar el GGUF en interfaces como llama.cpp server para pruebas de conversacion sin dependencia de la nube.
- Experimentacion academica con cuantizacion: comparar la calidad de IQ1/IQ2 frente a Q5/Q6 usando la misma matriz de importancia para estudiar la degradacion por precision.
- Evaluacion comparativa en entornos restringidos: medir throughput y consumo de memoria de distintas variantes en Raspberry Pi o mini-PCs con 8 GB de RAM.
- Pipelines de generacion local para pruebas unitarias: servir el modelo con llama.cpp en CI para validar integraciones de texto sin coste de API, siempre que la licencia del modelo base lo permita (no verificable con la informacion disponible).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: no se ofrecen cifras en la model card; para un modelo de ~2B, las cuantizaciones Q4 rondarian los 1,2-1,5 GB y Q6 cerca de 2 GB, estimacion orientativa no verificada.
- GPU recomendadas: no disponible en la documentacion.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 4 GB o mas de VRAM, aunque no hay datos confirmados.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); tambien Ollama, llama-cpp-python y servidores compatibles con GGUF, no documentados en la ficha del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion del repositorio no permite confirmar el modelo base ni identificar alternativas comparables con datos de rendimiento verificables.

## Limitaciones y advertencias
- Tamano de parametros contradictorio: la nomenclatura indica 2B pero los metadatos del Hub reportan 812,9 millones de pesos; conviene verificar el modelo base antes de asumir requisitos de hardware.
- Repo de 0,0 GB: el tamano reportado sugiere que los ficheros de cuantizacion no estan presentes o no son accesibles, lo que impide su uso inmediato sin revisar el repositorio.
- Sin model card detallada: no hay informacion sobre datos de entrenamiento, sesgos, idioma ni calidad del modelo original.
- Sin licencia declarada: no se puede confirmar el uso comercial; hay que consultar la licencia de Carangueijo-Labs/Carangas-2B.
- Riesgo de alucinacion y degradacion: las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) producen perdidas notables de calidad que no se han documentado con benchmark alguno.
- Sin soporte verificado de tool calling, contexto largo o multilenguaje.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carangas-2B-i1-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-2B
