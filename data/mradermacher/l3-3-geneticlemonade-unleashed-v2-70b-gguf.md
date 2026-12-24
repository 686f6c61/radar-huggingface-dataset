# mradermacher/L3.3-GeneticLemonade-Unleashed-v2-70B-GGUF

## Resumen

L3.3-GeneticLemonade-Unleashed-v2-70B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base zerofata/L3.3-GeneticLemonade-Unleashed-v2-70B, publicada por el usuario mradermacher. El modelo base pertenece a la familia Llama 3.3 (la nomenclatura "L3.3" y los 70.553.706.560 parametros de los metadatos del Hub encajan con la arquitectura Llama 3.3 70B de Meta) y ha sido ajustado o fusionado por el autor original bajo el nombre GeneticLemonade-Unleashed.

La relevancia de esta publicacion es puramente practica: permite ejecutar un modelo de 70B con cuantizacion de 2 a 8 bits en hardware local mediante llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), reduciendo el peso en disco desde mas de 140 GB en precision completa hasta 26,5 GB en Q2_K. El repositorio ocupa 481,3 GB porque agrupa todas las variantes de cuantizacion, no por el tamano de un unico archivo.

No hay informacion sobre el proceso de ajuste, la composicion del dataset ni evaluaciones del modelo fusionado. La ficha se limita a los datos disponibles en el Hub y en la model card de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Llama 3.3 (deducido de la nomenclatura "L3.3" y del numero de parametros; no declarado explicitamente) |
| Parametros totales | 70.553.706.560 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); existe un repositorio separado con cuantizaciones ponderadas/imatrix (i1-GGUF) |
| Idiomas soportados | Ingles (segun tags y model card) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (los archivos Q6_K y Q8_0 estan partidos en dos partes) |

## Arquitectura y entrenamiento

La cuantizacion se realizo en formato GGUF sobre los pesos convertidos desde Hugging Face (convert_type: hf), con cuantizacion estatica y version de cuantizacion 2 segun los metadatos del README. No hay decodificacion especulativa, atencion lineal ni otras innovaciones declaradas en la model card; el proceso es el estandar de conversion a GGUF sin calibracion de imatrix, para lo cual el autor remite al repositorio L3.3-GeneticLemonade-Unleashed-v2-70B-i1-GGUF, donde ofrece variantes ponderadas de mayor calidad.

No se dispone de datos sobre el entrenamiento del modelo base: ni el numero de tokens, ni la composicion del dataset, ni si hubo RLHF o DPO, ni la naturaleza exacta del ajuste o fusion que produjo GeneticLemonade-Unleashed-v2. Tampoco se documenta la ventana de contexto original, aunque el preentrenamiento de la base Llama 3.3 70B suele utilizar 128K tokens; dado que este dato no figura en la informacion proporcionada, no se afirma como especificacion verificada.

## Capacidades

- Generacion de texto conversacional en ingles (el pipeline no esta declarado, pero la etiqueta conversational y la model card implican ese uso).
- Razonamiento y generacion de codigo heredados del modelo base Llama 3.3 70B, aunque sin evaluacion publicada en este repositorio.
- Capacidades multilingues limitadas: los tags declaran unicamente "en"; se debe asumir un uso principal en ingles.
- Ejecucion offline en CPU y GPU mediante llama.cpp y compatible con endpoints (endpoints_compatible) para servidores compatibles con OpenAI.
- No se declara soporte de tool calling, agentes, vision ni audio en la informacion disponible.
- No se declara un modo de razonamiento con etiquetas think en la model card.

## Casos de uso

- Asistente de chat local en ingles: cargando Q4_K_M (42,6 GB) o Q4_K_S (40,4 GB) en un servidor con 48 GB de VRAM o RAM 64 GB, se obtiene un asistente conversacional de 70B sin trafico a la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion de 26,5 a 75,1 GB, lo que permite medir la degradacion de perplejidad entre Q2_K y Q8_0 en un pipeline propio.
- Servicio de inferencia interno con endpoints compatibles OpenAI: usando llama.cpp server o vLLM sobre los pesos fusionados del modelo original, se puede conectar a clientes que esperan la API de OpenAI.
- Prototipado en estaciones de trabajo con GPU consumer: con Q2_K (26,5 GB) y Q4_K_S (40,4 GB) es posible usar llama.cpp con offload parcial en GPU de 24 GB, manteniendo las capas excedentes en RAM.
- Investigacion de modelos fusionados: el modelo GeneticLemonade-Unleashed-v2 puede servir para reproducir resultados de fusiones comunitarias en la familia Llama 3.3 70B.
- Generacion de texto en entornos aislados: el formato GGUF y la ejecucion en CPU mediante llama.cpp permiten desplegar en maquinas sin acceso a internet ni GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de mradermacher no reporta metricas (MMLU, HumanEval, GSM8K u otras) ni para el modelo base ni para las cuantizaciones. Solo incluye un grafico comparativo de perplejidad entre tipos de cuantizacion, elaborado por ikawrakow, que no aporta valores numericos de rendimiento de tareas.

## Requisitos de hardware

- Peso en disco segun cuantizacion: Q2_K 26,5 GB; Q3_K_S 31,0 GB; Q3_K_M 34,4 GB; Q3_K_L 37,2 GB; IQ4_XS 38,4 GB; Q4_K_S 40,4 GB; Q4_K_M 42,6 GB; Q5_K_S 48,8 GB; Q5_K_M 50,0 GB; Q6_K 58,0 GB; Q8_0 75,1 GB.
- VRAM estimada para inferencia: al menos el tamano del archivo GGUF mas la cache KV y el contexto de trabajo; para Q4_K_M se requiere aproximadamente 46-50 GB de memoria total (VRAM + RAM con offload).
- GPU recomendadas para cuantizacion alta: una o dos A100 80 GB, H100 80 GB o un Mac con memoria unificada de 64 GB o mas; para Q8_0 se recomiendan configuraciones de 80 GB o mas.
- GPU consumer: en RTX 4090 (24 GB) solo caben parcialmente Q2_K y Q4_K_S con offload de capas a RAM del sistema; no cabe un 70B completo en una unica GPU de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y KoboldCpp sobre GGUF; tambien llama.cpp server para exponer endpoints compatibles con OpenAI. El repositorio no incluye pesos safetensors, por lo que vLLM y TGI requeririan el modelo base en formato Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| L3.3-GeneticLemonade-Unleashed-v2-70B-GGUF (este repo) | 70,5B | No disponible | No disponible | llama3 | GGUF | Comunidad, 290 descargas |
| zerofata/L3.3-GeneticLemonade-Unleashed-v2-70B | 70,5B | No disponible | No disponible | llama3 | Hugging Face (pesos originales) | Modelo base |
| mradermacher/L3.3-GeneticLemonade-Unleashed-v2-70B-i1-GGUF | 70,5B | No disponible | No disponible | llama3 | GGUF con imatrix | Variante ponderada |
| Llama 3.3 70B Instruct (Meta) | 70,5B | 128K (dato general, no verificado en esta ficha) | No disponible aqui | llama3 | Safetensors, GGUF | Amplia disponibilidad |

La comparativa se limita a variantes del mismo modelo y su base. No se dispone de datos suficientes para comparar con otros 70B alternativos (DeepSeek, Qwen 2.5 72B, Mistral Large) con cifras verificadas.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo ni evaluaciones de seguridad para este ajuste derivado; los sesgos del modelo base Llama 3.3 siguen presentes.
- Riesgo de alucinacion: el modelo no declara filtros de seguridad especificos de Meta; el nombre "Unleashed" sugiere un ajuste que reduce las restricciones de rechazo, lo que puede aumentar la probabilidad de respuestas no verificadas.
- Idioma: los tags declaran unicamente ingles, por lo que el uso en castellano no esta garantizado y debe validarse.
- Contexto: la longitud de contexto no esta declarada en el repositorio; no se debe asumir un valor sin verificarlo en la configuracion original.
- Licencia: Llama 3 Community License; cualquier uso comercial requiere revisar los terminos y, en algunos casos, solicitar permiso a Meta. La redistribucion debe conservar el aviso de licencia.
- Cuantizaciones Q2_K y Q3_K pueden degradar la calidad de forma notable; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S o Q4_K_M como equilibrio rapido.
- Repositorio muy pesado (481,3 GB): descargar solo el archivo de cuantizacion deseado para evitar problemas de almacenamiento.
- Los archivos Q6_K y Q8_0 estan partidos en dos partes; es necesario concatenarlos antes de usarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/L3.3-GeneticLemonade-Unleashed-v2-70B-GGUF
- Modelo base: https://huggingface.co/zerofata/L3.3-GeneticLemonade-Unleashed-v2-70B
- Cuantizaciones ponderadas/imatrix (i1-GGUF): https://huggingface.co/mradermacher/L3.3-GeneticLemonade-Unleashed-v2-70B-i1-GGUF
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#L3.3-GeneticLemonade-Unleashed-v2-70B-GGUF
- Guia de uso citada en la card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
