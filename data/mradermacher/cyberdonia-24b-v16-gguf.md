# mradermacher/Cyberdonia-24B-v16-GGUF

## Resumen

Cyberdonia-24B-v16-GGUF es la version cuantizada en formato GGUF del modelo Cyberdonia-24B-v16, publicado por el usuario 24B-Suite. La cuantizacion la realiza mradermacher, un conocido empaquetador de pesos GGUF para modelos open source, y esta pensada para su uso con llama.cpp y ecosistemas compatibles (Ollama, LM Studio, entre otros).

El modelo cuenta con 23.572.403.200 parametros (aproximadamente 23,6 mil millones), lo que lo situa en la categoria de modelos de ~24B. Segun los metadatos del Hub, esta etiquetado como conversacional, con el ingles como unico idioma declarado, y su licencia no esta especificada en la informacion disponible.

Es relevante ahora porque permite ejecutar localmente un modelo de 24B con cuantizaciones que van desde 9,0 GB (Q2_K) hasta 25,2 GB (Q8_0), facilitando su despliegue en equipos de consumo con suficiente VRAM, sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia 24B-Suite; solo se documenta como transformador por la libreria transformers) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original, no disponible en este repo) |

## Arquitectura y entrenamiento

La model card de esta version GGUF no proporciona detalles sobre la arquitectura interna ni el proceso de entrenamiento del modelo original. La unica informacion tecnica disponible indica que deriva del modelo base 24B-Suite/Cyberdonia-24B-v16, que los pesos originales se convierten desde formato Hugging Face (`convert_type: hf`) y que las cuantizaciones estaticas se generan con `quantize_version: 2` y `output_tensor_quantised: 1`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. Tampoco se confirma si la arquitectura es un transformer denso estandar o alguna variante hibrida.

## Capacidades

- Generacion de texto y conversacion multi-turno: el tag `conversational` y la libreria `transformers` sugieren un uso como modelo de chat, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no disponible (no se documenta en la informacion proporcionada).
- Matematicas: no disponible.
- Vision o audio: no disponible; no hay referencias a capacidades multimodales.
- Tool calling y function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Capacidades especiales (modo thinking, etc.): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un equipo con GPU de consumo usando cuantizaciones Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB), ofreciendo un asistente de chat sin conexion a la nube.
- Prototipos de chat con llama.cpp o Ollama: los archivos GGUF se cargan directamente en estas herramientas, lo que permite construir rapidamente demos de conversacion en local.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye todos los niveles de cuantizacion, util para medir el impacto de la cuantizacion en calidad y velocidad sobre el modelo 24B original.
- Integracion en aplicaciones de escritorio con LM Studio: el formato GGUF es el estandar de facto en estas aplicaciones, facilitando su incorporacion a interfaces graficas de usuario.
- Investigacion sobre modelos de ~24B en hardware limitado: sirve de caso de estudio para cargar un modelo de 23,6B en GPUs de 24 GB (Q4_K_S/Q4_K_M) o de 16 GB (Q3_K_L/IQ4_XS).
- Despliegue en entornos sin internet: al ejecutarse en local con llama.cpp, resulta adecuado para entornos aislados donde se exige confidencialidad de datos, siempre que los usuarios trabajen en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas un margen para el contexto y buffers. Orientativamente: ~9 GB para Q2_K, ~14-15 GB para Q4_K_M, ~17 GB para Q5_K_M y ~25-26 GB para Q8_0.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizaciones Q4_K_S, Q4_K_M o inferiores; en GPUs de 16 GB con Q3_K_L o IQ4_XS; en GPUs de 12 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros clientes compatibles con GGUF. La model card no menciona vLLM ni TGI para esta version cuantizada (ambos suelen requerir pesos safetensors o formatos propietarios como AWQ/GPTQ).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyberdonia-24B-v16-GGUF | ~23,6B | no disponible | Q2_K a Q8_0, IQ4_XS | no disponible | Hugging Face (mradermacher) |
| Modelos ~24B con GGUF publicados por mradermacher | ~24B | no disponible | similares | variable | Hugging Face |
| Modelo base 24B-Suite/Cyberdonia-24B-v16 | ~23,6B | no disponible | no disponible (pesos originales) | no disponible | Hugging Face |

No se dispone de una comparativa cuantitativa fiable con alternativas concretas (como Mistral 24B o Qwen 24B) porque la informacion proporcionada no incluye benchmarks ni datos de arquitectura del modelo. Los modelos comparables seria, por tamano, otros modelos de ~24B con cuantizaciones GGUF disponibles en el Hub.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles, aunque al estar entrenado solo en ingles es esperable un sesgo hacia ese idioma y su cultura.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay documentacion especifica sobre mitigacion o evaluacion.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo en ingles; no se documenta la longitud de contexto soportada.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si se permite el uso comercial. Antes de usarlo en produccion, conviene consultar la licencia del modelo base 24B-Suite/Cyberdonia-24B-v16.
- Calidad de las cuantizaciones bajas: la model card advierte que Q3_K_M es de "lower quality"; Q2_K y Q3_K_S degradan notablemente la calidad y no se recomiendan para tareas exigentes.
- Uso en produccion: al no haber benchmarks publicados ni datos de arquitectura, el rendimiento tecnicamente verificable es incierto; conviene validar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Cyberdonia-24B-v16-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v16
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Cyberdonia-24B-v16-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Cyberdonia-24B-v16-GGUF
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de ejemplo de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
