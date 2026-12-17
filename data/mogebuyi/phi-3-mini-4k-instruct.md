# mogebuyi/Phi-3-mini-4k-instruct

## Resumen

Phi-3-mini-4k-instruct es un modelo de lenguaje de 3.800 millones de parametros (3,8B) desarrollado por Microsoft, publicado dentro de la familia Phi-3 y redistribuido en este repositorio de Hugging Face bajo el identificador `mogebuyi/Phi-3-mini-4k-instruct`. Es un modelo decoder-only tipo transformer, ajustado para instrucciones y orientado a entornos con recursos computacionales limitados, escenarios con restricciones de latencia y tareas que requieren razonamiento matematico y logico. Su ventana de contexto es de 4.096 tokens, de ahi el sufijo "4k".

El modelo se entreno sobre los datasets Phi-3, que combinan datos sinteticos con datos filtrados de webs publicas priorizando contenido de alta calidad y densidad de razonamiento. El post-entrenamiento incluyo ajuste supervisado (SFT) y optimizacion directa de preferencias (DPO) para mejorar el seguimiento de instrucciones y la seguridad. La actualizacion de junio de 2024 introdujo mejoras sustanciales en salida estructurada (JSON y XML) y en razonamiento, ademas de soporte explicito para la etiqueta de sistema.

Es relevante ahora porque ofrece un equilibrio poco comun entre tamano reducido (3,8B parametros, ~7,6 GB en pesos completos) y rendimiento competitivo frente a modelos de hasta 13B en benchmarks de sentido comun, comprension del lenguaje, matematicas y codigo, con licencia MIT que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3, codigo personalizado `phi3`) |
| Parametros totales | 3.821.079.552 (3,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (variante 4K) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existe variante GGUF publicada por Microsoft) |
| Idiomas soportados | Ingles y frances (segun metadatos del Hub y model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,6 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only denso de 3,8B parametros con codigo de modelado personalizado (`custom_code`, arquitectura `phi3`). No emplea mezcla de expertos ni arquitecturas hibridas SSM. El entrenamiento utiliza los datasets Phi-3, que segun la model card incluyen datos sinteticos y datos filtrados de sitios web publicos, con enfasis en propiedades de alta calidad y densidad de razonamiento. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

El post-entrenamiento combina ajuste supervisado (SFT) y optimizacion directa de preferencias (DPO) para mejorar el seguimiento de instrucciones y las medidas de seguridad. La version de junio de 2024 anadio datos adicionales de post-entrenamiento que produjeron mejoras notables en instrucciones complejas, calidad de conversacion multi-turno, soporte explicito de la etiqueta de sistema y razonamiento. No se documentan en la informacion proporcionada innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento logico y matematico, con mejoras notables en la actualizacion de junio de 2024 (GPQA de 23,7 a 30,6; MMLU de 68,8 a 70,9).
- Generacion de codigo (etiqueta `code` en el Hub).
- Salida estructurada en JSON y XML, con mejoras sustanciales en la actualizacion (JSON de 11,5 a 52,3; XML de 14,4 a 49,8).
- Seguimiento de instrucciones y conversacion multi-turno.
- Soporte explicito de la etiqueta de sistema (`<|system|>`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de 4.096 tokens, suficiente para dialogos de soporte de longitud media, y su bajo coste computacional permite desplegarlo en infraestructura modesta.
- Generacion de codigo en entornos con recursos limitados: su tamano de 3,8B permite ejecutarlo en GPU de consumo, lo que lo hace adecuado para asistentes de codigo locales o integrados en IDE sin depender de la nube.
- Extraccion de datos estructurados: la mejora en salida JSON y XML (mas del 50% de acierto en benchmarks internos) lo hace util para pipelines de extraccion de entidades, generacion de respuestas de API y transformacion de texto a formatos estructurados.
- Razonamiento matematico en aplicaciones educativas: su rendimiento en tareas de logica y matematicas lo hace adecuado para tutores automaticos o generadores de problemas resueltos paso a paso.
- Clasificacion y enrutamiento de consultas: con 4K de contexto y baja latencia, puede usarse como clasificador o router en sistemas multi-agente que deciden que modelo o herramienta atender cada peticion.
- Prototipado rapido de aplicaciones de IA generativa: la licencia MIT y el tamano reducido facilitan experimentacion y despliegue en entornos de investigacion o desarrollo sin costes de licencia.
- Traduccion y generacion de texto en ingles y frances: el soporte bilingue permite tareas de generacion y transformacion de texto en ambos idiomas.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre la version original y la actualizacion de junio de 2024:

| Benchmark | Original | Actualizacion junio 2024 |
|---|---|---|
| Instruction Extra Hard | 5,7 | 6,0 |
| Instruction Hard | 4,9 | 5,1 |
| Instructions Challenge | 24,6 | 42,3 |
| JSON Structure Output | 11,5 | 52,3 |
| XML Structure Output | 14,4 | 49,8 |
| GPQA | 23,7 | 30,6 |
| MMLU | 68,8 | 70,9 |
| Promedio | 21,9 | 36,7 |

No se han publicado en la informacion disponible resultados de benchmarks como HumanEval o GSM8K, ni comparativas numericas directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,6 GB en precision completa (fp32) segun el tamano del repo; en fp16/bf16 se reduce a unos 7,6 GB de pesos en memoria, y en cuantizacion de 4 bits puede bajar a unos 2-3 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: tarjetas con al menos 8-16 GB de VRAM para precision completa o media; GPU de centro de datos como A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: transformers (integrado desde la version 4.41.2), vLLM, llama.cpp y Ollama mediante la variante GGUF publicada por Microsoft, TGI y ONNX (existe variante ONNX oficial).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-3-mini-4k-instruct (este repo) | 3,8B | 4.096 | MIT | Hugging Face (copia comunitaria) |
| Phi-3-mini-128k-instruct | 3,8B | 128.000 | MIT | Hugging Face (oficial Microsoft) |
| Phi-3.5-mini-instruct | 3,8B | No disponible en la informacion | MIT | Hugging Face (oficial Microsoft) |
| Phi-3-small-8k-instruct | No disponible en la informacion | 8.192 | MIT | Hugging Face (oficial Microsoft) |

La principal diferencia frente a la variante 128K es la ventana de contexto (4K frente a 128K). Frente a Phi-3.5-mini-instruct, esta version es anterior en la familia. No se dispone en la informacion proporcionada de datos de rendimiento comparativos entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; la model card advierte de que los modelos no estan disenados ni evaluados para todos los propositos downstream y recomienda evaluar y mitigar precision, seguridad y equidad antes de usos de alto riesgo.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; la model card no cuantifica tasas de alucinacion.
- Limitaciones de contexto o idioma: la ventana de 4.096 tokens limita tareas que requieran contexto largo; el soporte multilingue se limita a ingles y frances segun los metadatos, aunque la model card indica que el modelo esta pensado para uso comercial e investigacion en ingles.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones adicionales; la model card enlaza a la licencia oficial de Microsoft.
- Caveats para produccion: la model card indica que el modelo no esta especificamente disenado ni evaluado para todos los propositos downstream; se recomienda evaluar en la aplicacion concreta antes de desplegar. Este repositorio es una copia comunitaria con 0 descargas y 0 likes, por lo que conviene verificar la integridad de los pesos frente al repositorio oficial de Microsoft.
- El modelo usa codigo personalizado (`custom_code`), lo que puede requerir versiones especificas de transformers (integrado desde 4.41.2) o confianza en codigo remoto al cargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mogebuyi/Phi-3-mini-4k-instruct
- Repositorio oficial de Microsoft: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Variante 128K: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Variante GGUF: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf
- Variante ONNX: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-onnx
- Phi-3.5-mini-instruct: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Phi-3.5-MoE-instruct: https://huggingface.co/microsoft/Phi-3.5-MoE-instruct
- Phi-3.5-vision-instruct: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- Portal Phi-3: https://azure.microsoft.com/en-us/products/phi-3
- Blog de Microsoft: https://aka.ms/Phi-3Build2024
- Informe tecnico: https://aka.ms/phi3-tech-report
- Phi-3 en Azure AI Studio: https://aka.ms/phi3-azure-ai
- Phi-3 Cookbook: https://github.com/microsoft/Phi-3CookBook
- Demo: https://aka.ms/try-phi3
- Licencia: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/resolve/main/LICENSE
