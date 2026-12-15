# fdd27-gr3/rafa-gpt2-rt57-gpt2-1

## Resumen

rafa-gpt2-rt57-gpt2-1 es un clasificador binario de discurso de odio (hate speech) obtenido mediante ajuste fino de openai-community/gpt2, el modelo base de 124 millones de parametros de OpenAI. Lo ha desarrollado el grupo 3 de FDD (UDC, curso 2026/2027) como parte de un ejercicio academico; la model card indica que el entrenamiento lo realizo el usuario "rafa" bajo la peticion t57-gpt2-1.

El modelo resuelve una tarea concreta: dada una entrada de texto en ingles, devuelve una etiqueta binaria (0 = no hate speech, 1 = hate speech). No es un modelo generativo en su uso previsto, sino un cabezal de clasificacion sobre la representacion interna de GPT-2, con entradas truncadas a 256 tokens. Su relevancia es limitada: se trata de un artefacto de practicas docentes con 0 descargas y 0 likes en el Hub, entrenado sobre una muestra muy pequena (480 filas), por lo que debe considerarse una prueba de concepto y no un sistema listo para produccion.

La arquitectura subyacente es la de GPT-2 (transformer decoder-only causal), reutilizada aqui como encoder de secuencia para clasificacion. El ajuste se hizo con LoRA y posterior fusion de pesos, lo que explica que el repositorio contenga pesos completos en safetensors (0,5 GB) en lugar de adaptadores separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GPT-2) con cabezal de clasificacion binaria |
| Parametros totales | 124.441.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens del modelo base; las entradas se truncan a 256 tokens en la practica de entrenamiento/inferencia |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai-community/gpt2 en la revision 607a30d783dfa663caf39e06633721c8d4cfcd7e y anade un cabezal de clasificacion para dos clases. El ajuste se realizo con LoRA sobre el modelo base, con los pesos del adaptador fusionados posteriormente en el modelo final. Los hiperparametros declarados son 2 epocas, tasa de aprendizaje 0,0002 y un 80 % de las filas destinadas a entrenamiento.

El conjunto de datos es t57-sample, version v1, con 480 filas de entrenamiento. La evaluacion se hizo sobre una particion de test de 60 filas que, segun la model card, no se uso ni para entrenar ni para seleccionar la mejor epoca. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; el modelo no esta pensado para generacion autoregresiva sino para producir una probabilidad de clase a partir de la secuencia de entrada truncada a 256 tokens.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve 0 (no hate speech) o 1 (hate speech).
- Uso directo con el pipeline text-classification de transformers.
- Compatible con endpoints de inferencia del Hub (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento, codigo ni matematicas en su uso previsto.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: no disponible; solo se declara ingles.
- No tiene modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comentarios en foros y secciones de noticias en ingles: el modelo puede puntuar cada comentario y marcar como sospechosos aquellos con probabilidad alta de la clase 1 para revision humana posterior. Es adecuado como filtro de primera pasada por su bajo coste computacional (124 M de parametros), aunque la precision de la clase 1 (0,5897) obliga a mantener revision manual.
- Etiquetado asistido de corpus academicos: para proyectos de investigacion que necesiten preanotar un subconjunto de textos en ingles antes de una anotacion humana, el modelo ofrece una linea base rapida con la que comparar.
- Prototipado docente y ejercicios de evaluacion: sirve para demostrar el flujo completo de ajuste fino con LoRA, fusion de pesos y publicacion en el Hub, asi como para discutir metricas desbalanceadas (F1 macro frente a accuracy).
- Filtro previo en pipelines de recogida de datos: al procesar grandes volumenes de texto en ingles, se puede usar para descartar o marcar contenido antes de pasarlo a un modelo mayor, reduciendo coste de inferencia.
- Deteccion de casos limite en auditorias de contenido: combinado con reglas lexicas, puede señalar comentarios que merecen inspeccion, aunque su recall de la clase 1 (0,7667) y su precision (0,5897) generan falsos positivos frecuentes.
- Banco de pruebas para comparar tecnicas de ajuste: al estar entrenado sobre una muestra pequena y documentada, es util como referencia reproducible en experimentos sobre LoRA, truncado de secuencia o seleccion de umbral.

## Benchmarks y rendimiento

La model card publica metricas sobre una particion de test de 60 filas:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6167 |
| F1 (macro) | 0,6078 |
| F1 clase 1 | 0,6667 |
| Precision clase 1 | 0,5897 |
| Recall clase 1 | 0,7667 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas overhead de activaciones y tokenizador; en fp16 o bf16 baja a unos 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline text-classification), endpoints de inferencia del Hub; no se documentan conversiones a GGUF, ONNX ni despliegue con vLLM, TGI o Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rafa-gpt2-rt57-gpt2-1 | 124,4 M | 1024 (truncado a 256 en practica) | Clasificacion hate speech binaria (en) | Apache 2.0 | Hub, 0 descargas |
| openai-community/gpt2 | 124,4 M | 1024 | Generacion de texto (en) | Apache 2.0 | Hub, ampliamente usado |
| Modelos de clasificacion de hate speech basados en BERT (p. ej. variantes de bert-base-uncased ajustadas) | ~110 M | 512 | Clasificacion de texto (en) | Apache 2.0 o similar segun variante | Hub, multiple |

La comparativa con alternativas concretas de clasificacion de hate speech no esta disponible en la informacion proporcionada; los datos de rendimiento de terceros no se han consultado.

## Limitaciones y advertencias

- Entrenado con solo 480 filas y evaluado con 60: las metricas tienen alta varianza y no son representativas de un uso general.
- Accuracy de 0,6167 y F1 macro de 0,6078 indican un rendimiento modesto, cercano a un clasificador debil; la precision de la clase 1 (0,5897) implica que casi 4 de cada 10 alertas son falsos positivos.
- Riesgo alto de alucinacion en el sentido de clasificaciones erroneas: el modelo no "explica" sus decisiones y puede etiquetar como hate speech textos neutros o viceversa.
- Sesgos conocidos: no documentados en la model card; al heredar la representacion de GPT-2 entrenado en datos web en ingles, es previsible que arrastre sesgos de ese corpus, pero no hay analisis publicado.
- Limitacion de idioma: solo ingles; no se garantiza comportamiento en castellano u otros idiomas.
- Limitacion de contexto: las entradas se truncan a 256 tokens, por lo que textos largos pierden informacion relevante.
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de validacion suficiente para desplegarse en produccion sin supervision humana.
- Es un artefacto academico con 0 descargas y 0 likes; no hay mantenimiento, versionado ni soporte documentado.
- No se documentan conversiones a formatos ligeros (GGUF, ONNX) ni pruebas de despliegue en servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/rafa-gpt2-rt57-gpt2-1
- Modelo base: https://huggingface.co/openai-community/gpt2
- Revision del modelo base citada: 607a30d783dfa663caf39e06633721c8d4cfcd7e
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
