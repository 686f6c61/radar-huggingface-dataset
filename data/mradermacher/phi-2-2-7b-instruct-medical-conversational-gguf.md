# mradermacher/Phi-2-2.7B-Instruct-Medical-Conversational-GGUF

## Resumen

Phi-2-2.7B-Instruct-Medical-Conversational-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Joycean0301/Phi-2-2.7B-Instruct-Medical-Conversational, un ajuste fino de Phi-2 orientado a conversaciones de dominio medico. El modelo original parte de Phi-2, un transformer de 2.779.683.840 parametros desarrollado por Microsoft Research, y ha sido especializado mediante instrucciones y datos conversacionales de tematica sanitaria. Esta version ha sido cuantizada por mradermacher para facilitar su ejecucion en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta ficha radica en que permite desplegar un asistente conversacional medico de ~2,8B parametros en equipos modestos: las cuantizaciones Q4_K_M ocupan 1,8 GB y las Q8_0 alcanzan 3,1 GB, lo que habilita inferencia local en GPU de consumo o incluso CPU. El modelo esta etiquetado unicamente en ingles y no dispone de licencia declarada en el repositorio, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Phi-2 de Microsoft) |
| Parametros totales | 2.779.683.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, IQ3_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-2, un transformer denso de 2.779.683.840 parametros. La informacion disponible no detalla la configuracion interna (numero de capas, dimensiones de atencion, tipo de atencion) ni los datos de entrenamiento del ajuste fino medico. El autor del modelo base, Joycean0301, ha realizado un ajuste de instrucciones orientado a conversaciones medicas sobre Phi-2, pero la model card proporcionada no documenta el corpus, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO.

La contribucion tecnica de este repositorio es la cuantizacion estatica en GGUF realizada por mradermacher, con 15 variantes de precision que cubren desde Q2_K (1,2 GB) hasta f16 (5,7 GB). Las cuantizaciones IQ (IQ3_XS, IQ3_S, IQ3_M, IQ4_XS) emplean esquemas de cuantizacion por importancia que, segun la model card, suelen ofrecer mejor calidad que cuantizaciones no IQ de tamano similar. No se han publicado cuantizaciones ponderadas (imatrix) para este modelo en el momento de la consulta.

## Capacidades

- Generacion de texto conversacional en ingles con enfoque en tematica medica.
- Respuesta a instrucciones y dialogos multi-turno (por el ajuste Instruct).
- Razonamiento basico y respuesta a preguntas de dominio sanitario.
- Capacidad multilingue limitada: solo se declara ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de pensamiento explicito.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como API.

## Casos de uso

- Asistente conversacional medico en local: el modelo puede gestionar dialogos en ingles sobre sintomas, terminologia clinica y educacion sanitaria, ejecutandose en una GPU de consumo gracias a las cuantizaciones Q4_K_M (1,8 GB) y Q8_0 (3,1 GB), sin enviar datos sensibles a la nube.
- Prototipado de chatbots de triaje informativo: con 2,8B parametros y cuantizacion Q5_K_M (2,1 GB), es viable desplegar un asistente de primera linea en entornos de investigacion para evaluar respuestas sobre dolencias comunes antes de escalar a modelos mayores.
- Educacion y simulacion de pacientes: investigadores pueden usar el modelo para generar dialogos sinteticos de consulta medica en ingles, utiles para entrenar o evaluar sistemas de clasificacion de sintomas.
- Inferencia en CPU o equipos sin GPU: la variante Q2_K (1,2 GB) permite ejecutar el modelo en portatiles modestos mediante llama.cpp, adecuado para demos y pruebas de concepto.
- Integracion en pipelines con Hugging Face Endpoints: el tag endpoints_compatible indica que puede servirse como API, lo que facilita su inclusion en aplicaciones web de consulta medica informativa.
- Evaluacion comparativa de ajustes finos medicos: al ser una cuantizacion de un fine-tune concreto, sirve como referencia para medir el impacto de la cuantizacion en la calidad de respuestas clinicas frente al modelo original en precision completa.
- Generacion de material divulgativo sanitario: el modelo puede redactar explicaciones en ingles sobre enfermedades y tratamientos para revision humana, siempre con supervision profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB (Q2_K) hasta 3,1 GB (Q8_0); la version f16 requiere unos 5,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4_K_M o superiores; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) son compatibles, aunque el modelo es demasiado pequeno para aprovechar estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; las cuantizaciones Q2_K y Q3 permiten incluso ejecucion parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; tambien es posible servir el modelo original en transformers con vLLM o TGI si se dispone del checkpoint no cuantizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-2-2.7B-Instruct-Medical-Conversational-GGUF | 2,78B | no disponible | no disponible | GGUF | Fine-tune medico en ingles, 15 cuantizaciones |
| Phi-2 (Microsoft) | 2,78B | 2.048 tokens (segun documentacion publica de Phi-2) | MIT (segun documentacion publica de Phi-2) | safetensors, GGUF | Modelo base generalista |
| Gemma-2B | 2,5B | 8.192 tokens (segun documentacion publica de Gemma) | Gemma Terms of Use | safetensors, GGUF | Modelo generalista de Google |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens (segun documentacion publica de TinyLlama) | Apache 2.0 | safetensors, GGUF | Alternativa mas ligera, menos capacidad |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta consulta; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un fine-tune medico en ingles, es previsible sesgo hacia terminologia y practicas clinicas de paises angloparlantes.
- Riesgo de alucinacion: alto en dominio medico; un modelo de 2,8B parametros puede generar afirmaciones clinicas incorrectas o inventadas, por lo que no debe usarse como fuente de decision sanitaria sin supervision profesional.
- Limitaciones de contexto o idioma: solo se declara ingles; no se especifica la longitud de contexto, que en Phi-2 suele ser limitada (2.048 tokens segun documentacion publica), lo que restringe conversaciones largas.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial es permisible; debe consultarse con el autor del modelo base antes de cualquier despliegue productivo.
- Caveat para produccion: el modelo no documenta soporte de tool calling, agentes ni filtros de seguridad; en un contexto sanitario seria necesario anadir capas de moderacion, avisos legales y validacion humana.
- La cuantizacion Q2_K y Q3 puede degradar notablemente la calidad de las respuestas; se recomienda Q4_K_M o superior para aplicaciones sensibles.
- No hay cuantizaciones ponderadas (imatrix) disponibles, lo que limita la calidad maxima alcanzable en tamanos pequenos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Phi-2-2.7B-Instruct-Medical-Conversational-GGUF
- Modelo base: https://huggingface.co/Joycean0301/Phi-2-2.7B-Instruct-Medical-Conversational
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Phi-2-2.7B-Instruct-Medical-Conversational-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
