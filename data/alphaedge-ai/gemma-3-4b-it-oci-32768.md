# alphaedge-ai/gemma-3-4b-it-oci-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-oci-32768` es una version recortada (trimmed) de `google/gemma-3-4b-it`, publicada por el usuario alphaedge-ai, especializada en el idioma occitano. El recorte se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 262.144 a 32.768 tokens (una reduccion del 87,50%), lo que disminuye el numero total de parametros de 4.300.079.472 a 3.712.713.072 (un 13,66% menos) y reduce la huella de memoria del modelo.

El modelo conserva la arquitectura multimodal image-text-to-text de Gemma 3 (base instruct) y sigue siendo valido para generacion de texto y conversacion, pero su vocabulario esta optimizado para occitano, por lo que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes en el corpus de mineria. Es relevante para despliegues en entornos con recursos limitados que necesiten un modelo Gemma 3 4B mas ligero y orientado a una lengua minoritaria europea, con licencia Gemma y soporte de transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 3; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3.712.713.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el nombre del modelo; no se detalla en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no especificadas) |
| Idiomas soportados | Occitano (oc) como idioma principal; otros idiomas pueden degradarse |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it` y aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026). El proceso consiste en reducir el vocabulario del tokenizador a 32.768 tokens mediante mineria de tokens frecuentes en un corpus especifico, en este caso 70.426 textos del dataset `lbourdois/fineweb-2-trimming` orientados a occitano. Tras el recorte, se eliminan las filas correspondientes de la matriz de embeddings y de la capa de salida, lo que reduce el numero de parametros en un 13,66%.

No se proporcionan detalles sobre el entrenamiento adicional, el ajuste fino posterior al recorte ni sobre el uso de RLHF o DPO en esta variante; la model card indica que el modelo recortado deberia comportarse de forma similar al original con 32.768 tokens, pero advierte de que puede rendir peor en otros idiomas. La arquitectura subyacente es la de Gemma 3, documentada en el informe tecnico arXiv:2503.19786.

## Capacidades

- Generacion de texto y conversacion multi-turno en occitano.
- Capacidad multimodal image-text-to-text heredada de Gemma 3 4B IT (segun los tags del repositorio).
- Razonamiento y generacion de codigo, sujetos a la degradation derivada del recorte de vocabulario.
- Soporte de plantilla de chat (`apply_chat_template`) para uso conversacional.
- Compatibilidad con `text-generation-inference` y endpoints compatibles.
- Capacidades multilingues limitadas: el vocabulario recortado esta orientado a occitano, por lo que el soporte de otros idiomas puede verse afectado.
- No se documentan capacidades de tool calling, agentes o modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al ciudadano en occitano: el modelo puede gestionar conversaciones multi-turno con una ventana de hasta 32.768 tokens, adecuada para consultas administrativas o educativas en esta lengua.
- Traduccion y redaccion asistida en occitano: util para generar borradores, resumir textos o reescribir contenido en occitano con un modelo compacto desplegable en infraestructura modesta.
- Procesamiento de documentos largos en occitano: la ventana de 32.768 tokens permite analizar articulos, informes o transcripciones extensas sin fragmentacion agresiva.
- Despliegue en entornos con recursos limitados: al ser un 13,66% mas pequeno que el original, encaja mejor en GPUs de gama media o en servidores con VRAM restringida.
- Integracion en pipelines de text-generation-inference: el modelo es compatible con TGI y endpoints, lo que facilita su inclusion en servicios de inferencia existentes.
- Investigacion sobre trimming de vocabulario: sirve como caso practico para evaluar el impacto de la reduccion de vocabulario en lenguas de bajos recursos como el occitano.
- Aplicaciones educativas y de preservacion linguistica: generacion de materiales didacticos o asistencia en plataformas de aprendizaje del occitano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.712.713.072 parametros, en fp16 se situaria en torno a 7,4 GB de pesos, y en cuantizaciones de 8 bits o 4 bits aproximadamente la mitad o un cuarto, respectivamente (estimacion orientativa, no confirmada por la model card).
- GPU recomendadas: no especificadas; por tamano, GPUs consumer como RTX 3090, RTX 4090 o A10/A100 podrian alojar el modelo en fp16 o cuantizado.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 12-16 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion (no confirmado).
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles; no se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-oci-32768 | 3.712.713.072 | 32.768 tokens (segun nombre) | Occitano | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-it | 4.300.079.472 | No disponible en la informacion | Multilingue | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 | No disponible | No disponible | Segun idioma | Gemma Terms of Use | No disponible |

El modelo comparado mas directo es el original `google/gemma-3-4b-it`, del que esta variante reduce vocabulario y parametros a cambio de especializacion en occitano. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del occitano, ya que se eliminaron tokens poco frecuentes en el corpus de mineria.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B; no se documentan evaluaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- La longitud de contexto de 32.768 tokens se deduce del nombre del modelo, no de una especificacion explicita en la model card.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido.
- El modelo tiene pocas descargas (160) y 0 likes en el momento de la consulta, lo que puede indicar una validacion limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-oci-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
