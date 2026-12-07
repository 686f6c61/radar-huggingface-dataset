# mradermacher/Qwen4-35B-A3B-i1-GGUF

## Resumen

Qwen4-35B-A3B-i1-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario mradermacher. Se trata de una conversion de pesos orientada a inferencia local eficiente mediante llama.cpp y herramientas compatibles, no de un modelo entrenado desde cero por el autor de la cuantizacion. El modelo subyacente es un MoE (mixture of experts) de Qwen con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, segun indica el propio nombre del modelo base.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran tamano en hardware de consumo gracias a la cuantizacion. El repositorio incluye un fichero imatrix (matriz de importancia) pensado para generar cuantizaciones de mayor calidad, y el autor remite a un repositorio estatico hermano para los cuantos fijos y para los ficheros mmproj de vision. La model card indica explicitamente que el modelo base es un modelo de vision, por lo que parte de las capacidades multimodales pueden requerir esos ficheros adicionales.

La informacion disponible en la model card es muy limitada: no se detallan datos de entrenamiento, benchmarks ni especificaciones completas del modelo base. Esta ficha se limita a lo que consta en la informacion proporcionada y marca como "no disponible" todo aquello que no aparece en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mezcla de expertos (MoE), segun el nombre del modelo base; detalles no disponibles |
| Parametros totales | 35B nominales segun el nombre del modelo; el dato safetensors del repo de cuantizacion indica 97.310.637 (corresponde al fichero imatrix, no al modelo completo) |
| Parametros activos | 3B (A3B) segun el nombre del modelo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (cuantos ponderados con imatrix) |
| Idiomas soportados | en (segun la model card); cobertura real multilingue no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); fichero imatrix incluido en el repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, por la nomenclatura, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token. La model card de la cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se especifica si emplea innovaciones como decodificacion especulativa, atencion lineal o mecanismos hibridos.

Lo que si documenta esta publicacion es el proceso de cuantizacion: el autor ha generado cuantos ponderados mediante imatrix (matriz de importancia) a partir del modelo base, con la version de cuantizacion 2 y conversion de tipo hf, segun los metadatos embebidos en la model card. El repositorio incluye el fichero imatrix (0,5 GB) para que terceros puedan generar sus propios cuantos, y remite a un repositorio estatico hermano para los cuantos fijos y los ficheros mmproj de vision, lo que confirma que el modelo base incorpora capacidad multimodal de imagen.

## Capacidades

- Generacion de texto y razonamiento: capacidades propias del modelo base Qwen4-35B-A3B, si bien no se detallan en la informacion disponible.
- Vision: la model card indica que es un modelo de vision; los ficheros mmproj, si existen, estarian en el repositorio estatico hermano.
- Codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles (en); cobertura adicional no disponible.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.
- Inferencia local eficiente: al estar en formato GGUF con cuantos desde IQ1 hasta Q6, permite ejecucion en CPU y GPU con llama.cpp y derivados.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU de datacenter: los cuantos de baja precision (Q2, IQ2, IQ3) permiten cargar el modelo en equipos con memoria limitada, aprovechando que solo 3B parametros estan activos por token para reducir el coste computacional por paso.
- Prototipado rapido de aplicaciones de chat: el formato GGUF se integra directamente en llama.cpp, Ollama y servidores compatibles, lo que facilita levantar un endpoint de prueba en minutos.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix incluido permite generar cuantos propios y comparar la perdida de calidad entre precisiones sobre el mismo modelo base.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles donde no se permite enviar informacion a APIs externas.
- Tareas multimodales basicas: si se descargan los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto, util para prototipos de descripcion de imagenes o extraccion de informacion visual.
- Ajuste fino y experimentacion: el repositorio estatico y el imatrix sirven como punto de partida para generar variantes de cuantizacion adaptadas a un presupuesto de memoria concreto.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE de 35B con 3B activos en hardware asequible, comparando precisiones y midiendo throughput real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del cuanto. Los cuantos de 1 a 2 bits (IQ1, IQ2) pueden ocupar del orden de 10-15 GB, los de 3-4 bits (Q3, Q4) del orden de 18-25 GB y los de 5-6 bits (Q5, Q6) por encima de 25 GB; estas cifras son estimaciones orientativas basadas en el tamano nominal de 35B y no constan en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Como referencia general, los cuantos de baja precision pueden caber en GPU de consumo con 16-24 GB, mientras que los de mayor precision requieren GPUs profesionales tipo A100 o H100.
- GPU de consumo: previsiblemente viable con cuantos Q2-IQ3 en tarjetas de 12-16 GB y con Q4 en tarjetas de 24 GB, sujeto a verificacion empirica.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y, segun los tags del repo, endpoints compatibles. La libreria declarada es transformers, aunque el formato de pesos es GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-i1-GGUF (esta ficha) | 35B (nominal) | 3B | no disponible | apache-2.0 | GGUF |
| Qwen4-35B-A3B (modelo base) | 35B (nominal) | 3B | no disponible | apache-2.0 | safetensors |
| Qwen4-35B-A3B-GGUF (cuantos estaticos, mismo autor) | 35B (nominal) | 3B | no disponible | apache-2.0 | GGUF |

No se dispone de datos de rendimiento para comparar con alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto al modelo base; los cuantos de 1-2 bits pueden degradar notablemente el razonamiento y la coherencia.
- La model card no documenta sesgos conocidos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base.
- El unico idioma declarado es el ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La longitud de contexto no consta, por lo que no se puede garantizar el comportamiento en conversaciones o documentos largos.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- El dato de parametros totales del repo safetensors (97.310.637) corresponde al fichero imatrix y no al modelo completo; no debe interpretarse como el tamano real del modelo.
- Para usar la capacidad de vision es necesario descargar los ficheros mmproj del repositorio estatico hermano, que no estan incluidos en este repositorio.
- El autor agradece el uso de un supercomputador privado de terceros para generar los cuantos imatrix; la reproducibilidad exacta de esos cuantos no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantos estaticos del mismo autor: https://huggingface.co/mradermacher/Qwen4-35B-A3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantos de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
