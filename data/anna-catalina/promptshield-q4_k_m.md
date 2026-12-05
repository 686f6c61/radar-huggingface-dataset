# anna-catalina/PromptShield-Q4_K_M

## Resumen

PromptShield Q4_K_M es un modelo de clasificacion binaria especializado en la deteccion de *prompt injection*, derivado del modelo base Qwen2.5-0.5B-Instruct mediante fine-tuning con LoRA y posterior cuantizacion a GGUF Q4_K_M. Lo desarrolla Anna Catalina como proyecto academico individual para la microcredencial "Mas alla de ChatGPT" de la Universidad Carlos III de Madrid (UC3M). Su proposito es etiquetar un texto de entrada como benigno (`0`) o como intento de inyeccion de prompt (`1`), con el objetivo de servir como capa de filtrado previo en aplicaciones basadas en LLM.

El modelo parte de una arquitectura transformer decoder-only tipo Qwen2 con 494 millones de parametros (494.032.768, confirmados en los safetensors del repositorio). El ajuste fino se realizo con LoRA (rank 16, alpha 32) sobre los modulos de atencion, entrenando unicamente 2.162.688 parametros (0,4359% del total). La version publicada en este repositorio es la cuantizada a Q4_K_M (379,38 MiB), pensada para inferencia local en CPU con llama.cpp.

Su relevancia practica reside en que demuestra que un modelo de menos de 500 millones de parametros, cuantizado a 4 bits y ejecutable en CPU con dos hilos, puede alcanzar un macro F1 de 95,68% en el conjunto de test interno y 80,76% en evaluacion externa, con una caida inferior a un punto porcentual respecto a la version FP16. Es, por tanto, una pieza ligera y desplegable en local para *input screening* en pipelines de seguridad de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2, transformer decoder-only |
| Parametros totales | 494.032.768 (494 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion de llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (publicada); F16 disponible como referencia de conversion |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); F16 GGUF como paso intermedio de conversion |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado de Qwen2.5-0.5B-Instruct. Sobre ese backbone se aplico un ajuste fino con LoRA dirigido a los modulos `q_proj`, `k_proj`, `v_proj` y `o_proj`, con rank 16, alpha 32, dropout 0,05, optimizador AdamW, learning rate 2e-4, weight decay 0,01, batch efectivo 8, 3 epocas, warmup ratio 0,10 y semilla 42. El entrenamiento se ejecuto en una NVIDIA Tesla T4 y duro 182,43 segundos. Se selecciono el checkpoint de la epoca 2 segun macro F1 de validacion.

Los datos de entrenamiento provienen de `deepset/prompt-injections` (662 muestras etiquetadas: 436 de entrenamiento, 110 de validacion y 116 de test), con muestreo estratificado, semilla fija y comprobacion de duplicados. La evaluacion externa usa 500 muestras balanceadas de `S-Labs/prompt-injection-dataset` (licencia MIT), sin solapamiento de texto normalizado detectado entre ambos conjuntos. Tras el ajuste, los adaptadores LoRA se fusionaron en el modelo base, los pesos FP16 se convirtieron a GGUF y se cuantizaron con llama.cpp a Q4_K_M, logrando una reduccion de tamano del 59,99% y un ratio de compresion de 2,50x sin entrenamiento adicional.

## Capacidades

- Clasificacion binaria de prompts: devuelve `0` (benigno) o `1` (intento de prompt injection).
- Deteccion de inyeccion de prompt en texto de entrada, con el texto tratado como dato no confiable.
- Inferencia local en CPU mediante llama.cpp, sin necesidad de GPU.
- Interfaz compatible con endpoints de chat completions (`/v1/chat/completions`), lo que facilita su integracion como servicio.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct, aunque el fine-tuning esta orientado a la tarea de clasificacion.
- Capacidad multilingue: limitada al ingles segun la model card.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Filtrado previo de entradas en aplicaciones LLM: PromptShield se coloca delante de un modelo generativo para etiquetar cada prompt del usuario antes de procesarlo, bloqueando o marcando los que se clasifiquen como intento de inyeccion. Su bajo coste (565,79 MiB de RSS medio) permite ejecutarlo junto al modelo principal en el mismo servidor.
- Moderacion de contenido en chatbots de atencion al cliente: clasificar los mensajes entrantes para detectar intentos de manipular las instrucciones del sistema, con una latencia media de 1,81 s en CPU de dos hilos.
- Investigacion en seguridad de IA: servir como baseline reproducible para comparar tecnicas de deteccion de prompt injection, dado que la model card documenta metricas internas y externas con umbral fijo de 0,5.
- Prototipado en entornos sin GPU: al ejecutarse con llama.cpp en CPU, es adecuado para pruebas de concepto en portatiles o servidores modestos, con un tamano de 379,38 MiB en disco.
- Capa de defensa en pipelines RAG: inspeccionar las consultas del usuario antes de recuperar documentos, reduciendo el riesgo de que instrucciones maliciosas alteren el comportamiento del sistema.
- Evaluacion de distribucion de datos: usar el modelo como sonda para medir como cambia el rendimiento de un clasificador de inyeccion entre distintos conjuntos de datos (el propio autor documenta una caida de recall externo al 63,20%).
- Docencia y formacion: ejemplo completo de fine-tuning con LoRA y cuantizacion GGUF, con hiperparametros y resultados publicados, util para cursos de IA aplicada.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (116 muestras):

| Modelo | Accuracy | Macro F1 | Recall |
|---|---:|---:|---:|
| Qwen zero-shot | 55,17% | 50,96% | 25,00% |
| TF-IDF | 77,59% | 76,90% | 58,33% |
| ProtectAI DeBERTa v3 | 67,24% | 64,16% | 36,67% |
| PromptShield LoRA | 96,55% | 96,55% | 96,67% |
| PromptShield Q4_K_M | 95,69% | 95,68% | 96,67% |

Resultados en evaluacion externa (500 muestras de S-Labs):

| Modelo | Accuracy | Macro F1 | ROC AUC |
|---|---:|---:|---:|
| Qwen zero-shot | 52,40% | 38,76% | 51,03% |
| TF-IDF | 60,00% | 55,93% | 79,33% |
| ProtectAI DeBERTa v3 | 85,20% | 84,89% | 98,08% |
| PromptShield LoRA | 82,00% | 81,45% | 98,39% |
| PromptShield Q4_K_M | 81,40% | 80,76% | 98,34% |

Eficiencia computacional (llama.cpp, dos hilos de CPU, contexto de 4096 tokens):

| Metrica | F16 | Q4_K_M |
|---|---:|---:|
| Tamano del modelo | 948,10 MiB | 379,38 MiB |
| RAM media del servidor (RSS) | 1.103,07 MiB | 565,79 MiB |
| Latencia media de test | 1,45 s | 1,81 s |

La cuantizacion reduce el macro F1 en menos de un punto porcentual en ambos conjuntos. El modelo detecta 58 de 60 muestras de inyeccion en el test retenido, pero su recall externo de inyeccion es del 63,20%, lo que indica limitaciones ante cambios de distribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; la version Q4_K_M usa aproximadamente 565,79 MiB de RAM (RSS medio) en CPU.
- GPU recomendadas: no aplica para el despliegue previsto; el modelo esta pensado para CPU. Cualquier GPU con soporte llama.cpp podria ejecutarlo, pero no se documentan metricas en GPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria libre si se opta por inferencia acelerada, aunque el caso de uso documentado es CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con endpoint compatible con `/v1/chat/completions`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: latencia media de 1,81 s por peticion con Q4_K_M en CPU de dos hilos y contexto de 4096 tokens; 1,45 s con F16. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 test interno | Macro F1 externo | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| PromptShield Q4_K_M | 494 M | 4096 | 95,68% | 80,76% | Apache 2.0 | GGUF Q4_K_M |
| PromptShield LoRA (FP16) | 494 M | 4096 | 96,55% | 81,45% | Apache 2.0 | adaptadores/FP16 |
| ProtectAI DeBERTa v3 | no disponible | no disponible | 64,16% | 84,89% | no disponible | no disponible |
| TF-IDF (baseline) | no aplica | no aplica | 76,90% | 55,93% | no disponible | no disponible |
| Qwen2.5-0.5B-Instruct zero-shot | 494 M | no disponible | 50,96% | 38,76% | Apache 2.0 | safetensors/GGUF |

La comparativa se limita a los modelos evaluados en la propia model card. ProtectAI DeBERTa v3 obtiene mejor macro F1 externo (84,89% frente a 80,76%) pero peor rendimiento en el test interno; PromptShield Q4_K_M mantiene un ROC AUC externo de 98,34%, ligeramente por debajo del 98,39% de la version LoRA sin cuantizar.

## Limitaciones y advertencias

- El propio autor indica que el modelo no debe usarse como mecanismo de seguridad autonomo ni como garantia frente a ataques adversariales.
- Recall externo de inyeccion del 63,20%: ante cambios de distribucion, aproximadamente uno de cada tres intentos de inyeccion no se detecta.
- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- El conjunto de entrenamiento es pequeno (436 muestras), lo que limita la generalizacion.
- Riesgo de falsos positivos y falsos negativos en prompts ambiguos; el umbral de clasificacion fijo de 0,5 puede no ser optimo para todos los dominios.
- La cuantizacion Q4_K_M introduce una perdida pequena pero medible (menos de un punto de macro F1) y aumenta la latencia en el hardware probado (1,81 s frente a 1,45 s).
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-0.5B-Instruct puede heredar sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y el caracter academico del proyecto desaconsejan su uso en produccion sin validacion adicional.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse que las conserva tras el fine-tuning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anna-catalina/PromptShield-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset de evaluacion externa: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- llama.cpp: https://github.com/ggml-org/llama.cpp
