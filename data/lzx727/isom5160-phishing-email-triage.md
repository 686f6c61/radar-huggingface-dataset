# lzx727/isom5160-phishing-email-triage

## Resumen

El modelo `lzx727/isom5160-phishing-email-triage` es un clasificador de texto binario fine-tuneado a partir de DistilBERT, disenado para distinguir correos electronicos legitimos de correos de phishing. Lo desarrolla el usuario de Hugging Face lzx727 en el contexto de un proyecto academico del curso ISOM5160, y su proposito declarado es servir de motor de triaje en una aplicacion Streamlit que ayuda a analistas de un SOC (Security Operations Center) a clasificar correos reportados por los usuarios.

El modelo parte del checkpoint `aamoshdahal/email-phishing-distilbert-finetuned` y se reentrena sobre 15.294 correos provenientes de dos conjuntos de datos publicos: uno de correos clasicos de phishing y otro de correos generados por LLM. Con 66.955.010 parametros y una ventana de entrada truncada a 256 tokens, es un modelo ligero pensado para inferencia rapida y bajo coste, no para razonamiento complejo.

Su relevancia es fundamentalmente didactica y de referencia: demuestra como un DistilBERT pequeno puede alcanzar un F1 de 0,9921 en un conjunto de test de 3.849 correos, aunque el propio autor advierte que los correos modernos del test son generados por LLM y que las metricas son probablemente optimistas. No es un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | clasificacion de texto binaria (legitimate / phishing) |
| Modelo base | aamoshdahal/email-phishing-distilbert-finetuned |
| Tamano del repositorio | 0,5 GB |
| Descargas | 29 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer tipo DistilBERT, la version destilada de BERT con 6 capas y 66 millones de parametros. Se anade una cabeza de clasificacion sobre el token `[CLS]` para producir dos etiquetas: `legitimate` y `phishing`. El modelo no genera texto ni soporta instrucciones; es un clasificador puro.

El entrenamiento se realizo sobre 15.294 correos extraidos de `zefang-liu/phishing-email-dataset` y `Dizzzy0x00/LLMGen-Phishing-Email-Dataset`, durante 2 epocas, con learning rate 2e-05, batch size 16 y entradas truncadas a 256 tokens. La mejor epoca se selecciono por F1 sobre 1.700 correos de validacion. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tuning supervisado clasico. El conjunto de test consta de 3.849 correos reservados que no formaban parte del entrenamiento de ninguno de los modelos candidatos.

## Capacidades

- Clasificacion binaria de correos electronicos en `legitimate` o `phishing`.
- Deteccion de patrones de phishing en texto de correo: asuntos, cuerpo y metadatos textuales.
- Funcionamiento sobre correos clasicos y sobre correos generados por LLM (aunque con metricas optimistas en estos ultimos, segun el autor).
- Inferencia rapida en CPU y GPU gracias a su tamano reducido (66 M de parametros).
- Integracion sencilla en pipelines de `transformers` como `text-classification`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- No soporta generacion de texto ni conversacion multi-turno.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje de correos reportados por usuarios en un SOC: el modelo clasifica rapidamente cada correo reenviado como legitimo o phishing, permitiendo priorizar la cola de analisis. Es adecuado por su baja latencia y su alta recall (0,9903) en el conjunto de test.
- Filtrado previo en pasarelas de correo: como primera capa de deteccion antes de sistemas mas costosos, reduciendo el volumen que llega a los analistas.
- Etiquetado de datasets de seguridad: uso del modelo para pre-anotar grandes volumenes de correos y acelerar la construccion de corpus de entrenamiento.
- Educacion y formacion: simulaciones de phishing en entornos corporativos donde se necesita clasificar respuestas de empleados a campanas de concienciacion.
- Investigacion academica: linea base reproducible para comparar tecnicas de deteccion de phishing con modelos mas grandes.
- Prototipos y demos: integracion en aplicaciones Streamlit o notebooks para demostrar flujos de triaje sin infraestructura GPU.
- Deteccion de phishing generado por LLM: el modelo fue entrenado con un dataset de correos generados por LLM, por lo que puede emplearse para evaluar la robustez frente a ataques sinteticos, siempre con cautela por el sesgo optimista del test.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre 3.849 correos de test reservados:

| Version | Accuracy | Precision | Recall | F1 | FPR | Phishing no detectados | Falsas alarmas | Accuracy clasicos | Accuracy modernos |
|---|---|---|---|---|---|---|---|---|---|
| Preentrenado (base) | 0,9371 | 0,9054 | 0,9303 | 0,9177 | 0,0588 | 101 | 141 | 0,9864 | 0,7333 |
| Fine-tuneado (este modelo) | 0,9940 | 0,9938 | 0,9903 | 0,9921 | 0,0038 | 14 | 9 | 0,9929 | 0,9987 |

El autor advierte que los correos modernos del test son generados por LLM y que su accuracy (0,9987) es probablemente optimista. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66 M de parametros, ~268 MB de pesos); en fp16 aproximadamente 134 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GTX 1650 son mas que suficientes.
- Cabe en GPU consumer y en CPU: la inferencia en CPU es viable para volumenes moderados.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime, TorchScript, o servidores de inferencia ligeros. No es compatible con vLLM ni TGI en su modo generativo, pero si puede servirse con Text Embeddings Inference o FastAPI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por correo en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lzx727/isom5160-phishing-email-triage | 66,9 M | 256 tokens | Clasificacion phishing | no disponible | Hugging Face |
| aamoshdahal/email-phishing-distilbert-finetuned (base) | ~66 M | 512 tokens (BERT estandar) | Clasificacion phishing | no disponible | Hugging Face |
| DistilBERT base (Sanh et al.) | 66 M | 512 tokens | Clasificacion generica | Apache 2.0 | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de datos de benchmarks de los modelos competidores en la informacion proporcionada. El modelo base `aamoshdahal/email-phishing-distilbert-finetuned` es el referente directo y el punto de partida del fine-tuning.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo esta construido para ensenanza y no para uso en produccion.
- Las metricas de accuracy sobre correos modernos son optimistas porque esos correos fueron generados por LLM y probablemente comparten distribucion con el conjunto de entrenamiento.
- Ventana de contexto de solo 256 tokens: los correos mas largos se truncan, lo que puede perder senales de phishing en el cuerpo o en cabeceras.
- Solo soporta ingles; correos en otros idiomas no estan cubiertos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es un riesgo legal relevante.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de falsos negativos (14 phishing no detectados en test) y falsos positivos (9 falsas alarmas).
- Sesgos conocidos: no documentados en la model card; al entrenar sobre datasets publicos de phishing, puede heredar sesgos de composicion (tipos de remitente, dominios, estilos de redaccion).
- No afiliado a HSBC, segun el autor.
- El repositorio tiene muy pocas descargas (29) y ningun like, lo que sugiere poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lzx727/isom5160-phishing-email-triage
- Modelo base: https://huggingface.co/aamoshdahal/email-phishing-distilbert-finetuned
- Codigo del proyecto: https://github.com/lzx727/ISOM5160-phishing-triage
- Dataset clasico: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
- Dataset de correos generados por LLM: https://huggingface.co/datasets/Dizzzy0x00/LLMGen-Phishing-Email-Dataset
