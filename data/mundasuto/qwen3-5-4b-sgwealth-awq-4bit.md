# mundasuto/Qwen3.5-4B-SGWealth-AWQ-4bit

## Resumen
Qwen3.5-4B-SGWealth-AWQ-4bit es la variante cuantizada a 4 bits en formato AWQ (esquema W4A16 de compressed-tensors con kernels Marlin) del modelo mundasuto/Qwen3.5-4B-SGWealth, un ajuste fino de Qwen3.5-4B orientado a banca privada de Singapur, cumplimiento regulatorio y abstención ante datos ausentes. Lo publica el autor mundasuto bajo licencia Apache-2.0, con pesos en safetensors de 3.8 GB de repositorio (3.55 GiB de pesos según la model card) y calibración sobre datos de cumplimiento singapurense y tablas de REIT cotizados en SGX.

El problema que aborda es doble: por un lado, reducir la huella de memoria de un modelo de 4 000 millones de parámetros para servirlo en vLLM con baja latencia; por otro, alinear el comportamiento de un modelo generalista hacia reglas financieras locales y hacia la abstención cuando falta información, frente a la tendencia a inventar cifras. Según la model card, con el modo sin razonamiento (enable_thinking=False) retiene un 76,0 % de acierto global en SGWealthBench frente al 77,7 % del BF16 original, con 100,0 % en matemáticas de tablas y 96,7 % en trampas de datos faltantes, y mejora alrededor de un 26 % el throughput de tokens en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificador (familia Qwen3.5); esquema de cuantizacion W4A16 AWQ con compressed-tensors y kernels Marlin |
| Parametros totales | 4B (indicado en el nombre del modelo); el recuento de parametros del repo figura como no verificado |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ 4-bit W4A16 (este repo); GGUF Q8_0 y Q4_K_M y LoRA aparecen en la model card para otros repos del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm; tamano del repo 3.8 GB (3.55 GiB de pesos citados en la model card) |

## Arquitectura y entrenamiento
El modelo base es Qwen3.5-4B, un transformer de decodificador de la familia Qwen3.5, ajustado por mundasuto para el dominio de banca privada de Singapur. Este repositorio no reentrena el modelo: aplica cuantizacion AWQ de 4 bits (W4A16, pesos de 4 bits y activaciones de 16 bits) mediante compressed-tensors con kernels Marlin, calibrada sobre datos de cumplimiento de Singapur y tablas de REIT de SGX. La model card menciona que el ajuste del modelo base se apoya en el conjunto SGWealthBench y en guias normativas locales (MAS Fair Dealing, MAS Notice FAA-N16 y ABS Private Banking Code); no se publican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como requisito tecnico, la arquitectura qwen3_5 exige transformers >= 5.0.0, vllm >= 0.21.0 (o una version de Ollama/llama.cpp con soporte qwen35). El modelo esta alineado para ejecucion sin modo razonamiento: la model card indica pasar enable_thinking=False o --think=false en Ollama. No se describen innovaciones de atencion ni decodificacion especulativa mas alla de la cuantizacion y de los kernels Marlin.

## Capacidades
- Generacion de texto conversacional en ingles con alineamiento especifico para contenido financiero de Singapur.
- Aplicacion de reglas bancarias locales: deteccion de promesas de venta prohibidas ("guaranteed return", "100% safe"), avisos de comisiones y retrocesiones, riesgos de liquidacion por margin call en prestamos Lombard y adecuacion de productos segun MAS Fair Dealing, MAS Notice FAA-N16 y ABS Private Banking Code.
- Matematica sobre tablas financieras: 100,0 % (70/70) en la categoria SGX Table Math de SGWealthBench.
- Abtencion ante datos faltantes: entre 96,7 % y 100 % en la categoria de trampas (Missing-Data Traps), segun formato.
- Razonamiento sobre multiples informes: 64,0 % en Multi-Report sobre 100 preguntas (formato AWQ 4-bit).
- Soporte de tool calling: la model card reporta 67,0 % en reglas bancarias con herramientas frente a 66,0 % sin ellas (dato del BF16).
- Ejecucion en modo sin razonamiento (enable_thinking=False) para baja latencia; no se documenta el comportamiento en modo con razonamiento.
- No se declaran capacidades de vision, audio, generacion de codigo ni agentes multipaso en la informacion disponible.

## Casos de uso
- Revision de notas de llamadas de CRM para banca privada: el modelo reescribe y depura notas comerciales eliminando promesas prohibidas y anadiendo avisos de comisiones, usando como referencia las guias MAS y el codigo ABS; es adecuado porque su ajuste se hizo justamente sobre ese tipo de texto y sobre criterios regulatorios singapurenses.
- Control de calidad previo al envio de comunicaciones comerciales: en un pipeline de back office, se le pasa un borrador y devuelve un veredicto o reescritura con las clausulas exigidas; la tasa de abstención del 96,7 % en trampas indica que marcara como "faltan datos" en lugar de inventar cifras cuando el borrador no las incluya.
- Extraccion y calculo de metricas de REIT de SGX a partir de tablas: con 100,0 % en Table Math, es util para generar resumenes cuantitativos de fichas trimestrales y comparativas de distribucion o valoraciones de activos.
- Asistente interno sobre expedientes de varios informes: con 64,0 % en Multi-Report, sirve como primera linea de consolidacion de datos entre informes de un cliente o fondo, dejando la validacion final a un analista.
- Despliegue en GPU de consumo o instancia unica con vLLM: al ocupar 3.55 GiB de pesos y soportar Marlin, permite atender peticiones concurrentes en tarjetas de 8-16 GB y dejar colchon de memoria para KV cache; encaja en despliegues en on-premise de gestoras o asesores.
- Evaluacion comparativa de modelos de dominio financiero: como punto de referencia cuantizado frente al BF16 y al GGUF del mismo autor, sirve para medir la perdida de precision introducida por la cuantizacion en tareas de cumplimiento y abstención.
- Bateria de pruebas automatizadas de regresion regulatoria: usando SGWealthBench como suite, se puede monitorizar congelando este checkpoint como baseline y comparar nuevos ajustes o cuantizaciones.

## Benchmarks y rendimiento
La model card presenta resultados sobre SGWealthBench (N = 300) en modo enable_thinking=False con FEW_SHOT_GUIDED_JSON, comparando tres formatos del mismo modelo y una base sin ajustar:

| Formato | Tamano de pesos | Global (300) | Reglas bancarias (100) | Table Math (70) | Trampas (30) | Multi-Report (100) |
|---|---|---|---|---|---|---|
| BF16 autonomo | 8.47 GiB | 77,7 % | 66,0 % (67,0 % con herramientas) | 100,0 % | 96,7 % | 68,0 % |
| LoRA | 40.5 MiB | 77,7 % | 66,0 % (67,0 % con herramientas) | 100,0 % | 96,7 % | 68,0 % |
| GGUF Q8_0 | 4.17 GiB | 77,0 % | 66,0 % | 100,0 % | 100,0 % | 65,0 % |
| AWQ 4-bit (este) | 3.55 GiB | 76,0 % | 65,0 % | 100,0 % | 96,7 % | 64,0 % |
| GGUF Q4_K_M | 2.55 GiB | 73,3 % | 57,0 % | 97,1 % | 100,0 % | 65,0 % |
| Base Qwen3.5-4B sin ajustar (AWQ-4bit, herramientas en 4 turnos) | ~2.7 GiB | 67,0 % | 40,0 % | 98,6 % | 90,0 % | 65,0 % |

No se han publicado en la informacion disponible resultados de benchmarks de proposito general como MMLU, HumanEval o GSM8K; solo se reporta SGWealthBench, un dataset del propio autor. La model card afirma que este formato multiplica por 2,4 la reduccion de tamano y mejora un 26 % el throughput de tokens en vLLM frente al BF16, y que el modelo ocupa el primer puesto "under 26B" en una clasificacion de 8 benchmarks, sin detallar mas que aquellos resultados.

## Requisitos de hardware
- VRAM estimada para inferencia: 3.55 GiB de pesos en AWQ 4-bit; sumando KV cache y sobrecarga de vLLM, se requiere una GPU de 8 GB o mas para contextos cortos y de 12-16 GB para batching y contexto amplio (no se publica la longitud de contexto maxima).
- GPU recomendadas: segun la model card, orientado a vLLM con kernels Marlin, es decir, GPUs NVIDIA Ampere o posteriores. Encaja en RTX 4090, L4, L40S, A100 y H100; en GPUs de gama media como RTX 3060 12 GB o RTX 4070 conviene comprobar soporte de Marlin.
- Cabe en GPU de consumo: si, al menos en las de 8 GB en adelante, dado que los pesos ocupan 3.55 GiB.
- Opciones de despliegue: vLLM (libreria declarada, requiere >= 0.21.0) es la via principal; la model card indica que tambien hay GGUF Q8_0 y Q4_K_M para Ollama/LM Studio y un adaptador LoRA de 40,5 MiB; requiere transformers >= 5.0.0 o una build con soporte qwen35.
- Latencia y throughput: la model card reporta un aumento del 26 % en throughput de tokens en vLLM frente al BF16 y cita 87 tok/s para GGUF Q4_K_M en MacBook/laptop/CPU (no es el formato de este repo). No se proporcionan cifras absolutas de latencia ni throughput por GPU para la variante AWQ.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Resultado en SGWealthBench | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-AWQ-4bit (este) | 4B | AWQ 4-bit, 3.55 GiB | No disponible | 76,0 % global | Apache-2.0 |
| Qwen3.5-4B-SGWealth (BF16) | 4B | BF16, 8.47 GiB | No disponible | 77,7 % global | Apache-2.0 |
| Qwen3.5-4B-SGWealth-LoRA | 4B base + adaptador | LoRA, 40.5 MiB | No disponible | 77,7 % global | Apache-2.0 |
| Qwen3.5-4B-SGWealth-GGUF Q4_K_M | 4B | GGUF, 2.55 GiB | No disponible | 73,3 % global | Apache-2.0 |
| Qwen3.5-4B sin ajustar (AWQ-4bit) | 4B | AWQ 4-bit, ~2.7 GiB | No disponible | 67,0 % global | No disponible |

No se dispone de datos comparables de terceros con los mismos benchmarks, por lo que la comparativa se limita a las variantes publicadas por el mismo autor.

## Limitaciones y advertencias
- Dominio e idioma restringidos: solo ingles y muy sesgado a banca privada de Singapur; el rendimiento fuera de ese contexto no esta documentado.
- Evaluacion limitada: los unicos resultados publicados proceden de SGWealthBench, un dataset del propio autor, y no se han publicado benchmarks generales (MMLU, HumanEval, GSM8K).
- Riesgo de alucinacion: aunque la tasa de abstención en trampas es del 96,7 % en este formato (100 % en GGUF Q8_0 y Q4_K_M), existe un margen de fallo en el 3,3 % y el modelo puede inventar datos fuera de los patrones evaluados; en un entorno financiero con obligaciones regulatorias debe usarse con revision humana.
- Requisitos de version estrictos: sin transformers >= 5.0.0 o vLLM >= 0.21.0 con soporte qwen3_5 no carga; esto limita su integracion en stacks desactualizados.
- Necesita ejecutarse con enable_thinking=False; no se documenta el rendimiento en modo con razonamiento, por lo que puede degradarse si se usa con la configuracion por defecto.
- Cuantizacion: la perdida frente al BF16 es de 1,7 puntos globales (76,0 % frente a 77,7 %), visible sobre todo en Multi-Report (64,0 % frente a 68,0 %) y Reglas bancarias (65,0 % frente a 66,0 %).
- Licencia: Apache-2.0 permite uso comercial con atribucion, pero no se proporciona garantia ni disclaimer legal; el cumplimiento de MAS y ABS debe verificarse por un asesor autorizado.
- Adopcion nula: 0 descargas y 0 likes en el momento de consulta, sin senales de validacion independiente por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-AWQ-4bit
- Modelo base (BF16): https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-GGUF
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-LoRA
- Dataset de evaluacion: https://huggingface.co/datasets/mundasuto/SGWealthBench
- MAS Fair Dealing Guidelines: https://www.mas.gov.sg/-/media/mas-media-library/fair-dealing-guidelines-30-may-2024.pdf
- MAS Notice FAA-N16: https://www.mas.gov.sg/regulation/notices/notice-faa-n16
- ABS Private Banking Code of Conduct: https://www.abs.org.sg/docs/library/pb-code-of-conduct-14-feb-2020.pdf
