# mradermacher/Qwen3.5-2B-Uncensored-GGUF

## Resumen
Qwen3.5-2B-Uncensored-GGUF es la coleccion de cuantizaciones GGUF, generadas por mradermacher, del modelo hletrd/Qwen3.5-2B-Uncensored, una variante de 2B parametros derivada de la familia Qwen3.5 y sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo aprendidos en el ajuste por alineamiento. El modelo base conserva 1.942.653.248 parametros en pesos completos y esta pensado para inferencia local o en servidores modestos mediante llama.cpp, Ollama o vLLM con backend GGUF.

La relevancia de esta ficha radica en que ofrece, en un unico repositorio, 14 variantes de cuantizacion que van desde Q2_K (1,1 GB) hasta f16 (4,0 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que indican capacidades multimodales del modelo original. La licencia declarada en el Hub es Apache 2.0, y los metadatos del modelo solo listan el ingles ("en") como idioma soportado.

El pipeline de Hugging Face no esta declarado ("no disponible"), aunque la libreria asociada es transformers y los tags incluyen `vllm` y `endpoints_compatible`, lo que sugiere compatibilidad con despliegues gestionados. El modelo fue publicado el 23 de diciembre de 2026 y acumulaba 1.755 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); no se detallan capas ni atencion en la informacion disponible |
| Parametros totales | 1.942.653.248 (~1,94 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento
El modelo es una derivacion cuantizada de hletrd/Qwen3.5-2B-Uncensored, que a su vez parte de Qwen3.5-2B, un transformer denso de aproximadamente 2B parametros. Los ficheros mmproj (Q8_0 y f16) indican que el modelo base tiene un codificador multimodal que se conserva en la cuantizacion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion de los datos, ni si hubo RLHF o DPO. Si se indica que el modelo es "uncensored" y "abliterated", lo que en la practica significa que se ha aplicado una tecnica de ablacion sobre los pesos (normalmente en las direcciones de representacion asociadas al rechazo) para reducir los comportamientos de denegacion de respuesta. No se documenta ninguna innovacion tecnica adicional en la model card, mas alla de la metodologia de cuantizacion tipo `convert_type: hf` con version 2 del proceso de cuantizacion.

## Capacidades
- Generacion de texto conversacional en ingles, con soporte declarado de modo conversacional (`conversational`).
- Razonamiento y respuesta abierta sin los filtros de rechazo tipicos del modelo alineado original.
- Capacidades multimodales inferidas de la presencia de ficheros `mmproj` (proyeccion multi-modal), aunque no se especifica si cubre vision, audio u otro tipo de entrada.
- Compatibilidad declarada con `vllm` y con endpoints gestionados (`endpoints_compatible`).
- Cuantizaciones disponibles para despliegue en llama.cpp/Ollama; no se declara tool calling ni uso de agentes de forma explicita.
- No se documenta un modo de razonamiento explicito con etiquetas think ni modo de pensamiento en la informacion disponible.

## Casos de uso
- Inferencia local en portatil o mini-PC: las cuantizaciones Q4_K_S y Q4_K_M (1,3-1,4 GB) permiten ejecutar el modelo en CPU o GPU integrada, lo que lo hace util para prototipado y ajuste de prompts sin coste de API.
- Desarrollo de chatbots conversacionales sin filtros: el mode "uncensored" resulta adecuado para entornos de investigacion sobre comportamiento conversacional, red teaming y analisis de sesgos, donde se necesita observar respuestas sin denegaciones.
- Evaluacion de cuantizaciones: el repositorio ofrece 14 variantes, lo que permite medir el impacto en perplejidad y calidad entre Q2_K y f16 en una misma familia de modelos, util para estudios de compresion.
- Despliegue con vLLM o endpoints compatibles: los tags `vllm` y `endpoints_compatible` permiten integrar el modelo en infraestructura gestionada tipo Hugging Face Inference Endpoints o backends GGUF, util para pruebas de carga de baja latencia.
- Generacion de texto en aplicaciones de bajo coste: con 1,94B parametros y un fichero de 1,4 GB en Q4_K_M, el modelo cabe en GPU consumer y puede servir tareas de clasificacion, resumen y reescritura en ingles en produccion ligera.
- Pruebas de multimodalidad: los ficheros mmproj permiten cargar el modelo con soporte de imagen en llama.cpp (por ejemplo con el binario `llama-mtmd-cli`), util para validar pipelines multimodales pequenos en local.
- Base para ajuste fino: el modelo base en formato transformers (hletrd/Qwen3.5-2B-Uncensored) se puede descargar y fine-tunear con LoRA, y despues convertir a GGUF con llama.cpp para distribuir versiones personalizadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM aproximada para inferencia (VRAM minima, el modelo y el KV cache suman mas): Q2_K ~1,1 GB; Q3_K_M ~1,2 GB; Q4_K_M ~1,4 GB; Q6_K ~1,7 GB; Q8_0 ~2,2 GB; f16 ~4,0 GB. Sumar ~0,5-0,8 GB si se usa el fichero mmproj para multimodalidad.
- GPUs recomendadas: el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En servidor, A100, H100, L40S o T4 lo ejecutan sin problema; para 2B parametros no se necesita hardware de gama alta.
- Cabe en consumer GPU: si, desde una RTX 3050/4060 con la cuantizacion Q4_K_M o superior. Las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse incluso en CPU o en GPU integrada.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), vLLM con backend GGUF, Hugging Face Transformers para el modelo base, y endpoints compatibles. Para multimodalidad en llama.cpp se requieren los ficheros `mmproj`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia general para 2B parametros cuantizados en Q4_K_M, cabe esperar decenas de tokens por segundo en GPU consumer, pero no hay mediciones documentadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-GGUF (este) | ~1,94B | no disponible | no disponible | apache-2.0 | GGUF en HF (14 cuantizaciones) |
| hletrd/Qwen3.5-2B-Uncensored (modelo base) | ~1,94B | no disponible | no disponible | apache-2.0 | pesos Hugging Face / transformers |
| Qwen3.5-2B (modelo original, no verificado en la informacion) | ~1,94B | no disponible | no disponible | apache-2.0 segun el Hub | no disponible |
| Qwen2.5-1.5B-Instruct (referencia de la familia anterior) | ~1,54B | 32K aproximado (no verificado) | no disponible | apache-2.0 | GGUF y HF |

La comparativa con modelos de la misma categoria se basa en datos parciales: no se han publicado tablas comparativas de rendimiento en la informacion disponible. El elemento diferenciador de este repositorio es la variante "abliterated" y la disponibilidad de 12 cuantizaciones estaticas mas 2 ficheros mmproj, ademas de las variantes i1-imatrix en un repositorio separado.

## Limitaciones y advertencias
- Sesgos conocidos: al ser una variante "abliterated" sin alineamiento adicional documentado, el modelo puede reproducir sesgos, estereotipos o contenido sensible presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion: un modelo de 2B parametros tiene capacidad limitada de razonamiento factual; en tareas de conocimiento complejo es mas propenso a inventar datos que modelos de mayor tamano.
- Limitaciones de contexto: no se documenta la longitud de contexto en la model card; conviene verificar el valor en la configuracion del modelo base antes de usarlo en conversaciones largas.
- Limitaciones de idioma: el Hub solo declara ingles (`en`); el rendimiento en castellano no esta garantizado y no se ha evaluado.
- Restricciones de licencia: la licencia declarada es Apache 2.0, permisiva para uso comercial. Sin embargo, el modelo se distribuye como "uncensored" y puede generar contenido que incumpla politicas de uso aceptable en plataformas gestionadas; es responsabilidad del desplegador filtrar la salida.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_S pierden calidad notablemente; para produccion se recomienda Q4_K_M o superior salvo que la memoria sea critica.
- El proceso de abliteration puede degradar la utilidad general y aumentar la tasa de contenido inapropiado; conviene evaluar la coherencia antes de desplegar en aplicaciones orientadas al usuario final.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-GGUF
- Modelo base (pesos transformers): https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-2B-Uncensored-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
