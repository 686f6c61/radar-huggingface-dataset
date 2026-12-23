# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF

## Resumen
Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF es la cuantizacion en formato GGUF realizada por mradermacher del modelo Qwen4-35B-A3B-Heretic-NoRefusal-Balance, una variante "abliterated" (sin rechazo) del modelo base Qwen4-35B-A3B de arquitectura MoE. El modelo original tiene 56.376.690.560 parametros totales en el checkpoint, con 35B de parametros totales y A3B (3B activos) segun la nomenclatura, y ha sido modificado mediante tecnicas de ablation de rango arbitrario ("arbitrary-rank-ablation") sobre datasets como mlabonne/harmless_alpaca, mlabonne/harmful_behaviors y JailbreakBench/JBB-Behaviors para eliminar los mecanismos de rechazo.

La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF con imatrix (importancia matricial) en un amplio rango de niveles de compresion, desde IQ1_S (20,1 GB) hasta Q6_K y superiores, lo que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante llama.cpp y Ollama. El modelo es multimodal (vision) segun la model card, soporta conversacion multilingue en ingles y chino, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE, segun tags qwen4_moe) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL, entre otras |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 56.376.690.560 parametros totales registrados en los metadatos del Hub y una nomenclatura comercial de 35B-A3B (35B totales, 3B activos). La variante "Heretic-NoRefusal-Balance" ha sido obtenida mediante tecnicas de ablation de rango arbitrario (arbitrary-rank-ablation) aplicadas sobre el modelo original, utilizando los datasets mlabonne/harmless_alpaca, mlabonne/harmful_behaviors y JailbreakBench/JBB-Behaviors para localizar y neutralizar las direcciones de activacion asociadas al rechazo de peticiones.

La cuantizacion i1-GGUF de mradermacher emplea ficheros imatrix (importancia matricial) generados a partir del modelo base para mejorar la calidad de las cuantizaciones de baja precision. La model card indica que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico hermano (Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original de Qwen4 ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4, no detalladas en la informacion disponible).
- Capacidades multimodales de vision (la model card indica explicitamente "This is a vision model").
- Comportamiento sin rechazo ("uncensored", "abliterated") gracias a la ablation aplicada, lo que permite responder a peticiones que el modelo base rechazaria.
- Soporte de conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se dispone de informacion sobre tool calling, function calling, agentes o modo de razonamiento explicito en la documentacion proporcionada.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablation de direcciones de rechazo sobre el comportamiento del modelo, comparando respuestas con la version original de Qwen4.
- Evaluacion de jailbreaks y robustez: al estar entrenado/ablacionado con JailbreakBench/JBB-Behaviors, sirve como referencia para medir la eficacia de mecanismos de seguridad en modelos MoE.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2/IQ3 (22-31 GB) permiten ejecutar el modelo en GPUs de 24-32 GB o en configuraciones CPU+GPU con llama.cpp y Ollama.
- Generacion de texto creativo sin filtros: para aplicaciones de escritura creativa o roleplay donde se requiere ausencia de rechazos.
- Procesamiento multimodal en local: con los ficheros mmproj del repositorio estatico, el modelo puede realizar tareas de vision (descripcion de imagenes, VQA) en entornos sin conexion.
- Fine-tuning y experimentacion: el formato GGUF con imatrix permite generar cuantizaciones propias adaptadas a un hardware concreto, y el modelo base en transformers permite ajuste fino posterior.
- Analisis de sesgos y comportamientos no deseados: util como caso de estudio de los riesgos de las tecnicas de abliteration en modelos de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 20,1 GB (IQ1_S) y 36,7 GB (Q4_K_M) para los pesos; las cuantizaciones Q5_K_M, Q6_K y superiores requieren mas de 40 GB. Hay que anadir overhead de contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas (Q5/Q6); RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones IQ2/IQ3; GPUs de 32 GB (RTX 5090 o similar) para Q4_K_S.
- Cabe en consumer GPU: si, en cuantizaciones IQ1 a IQ3 en GPUs de 24 GB, y en Q4_K_S/M en GPUs de 32 GB o configuraciones con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; los ficheros mmproj permiten vision en llama.cpp. No se menciona soporte de vLLM o TGI para esta cuantizacion GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B activos (segun nomenclatura), el throughput deberia ser superior al de un modelo denso de 35B, pero no hay datos publicados en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF (imatrix) | Variante abliterated, vision, en/zh |
| Qwen4-35B-A3B-Heretic-NoRefusal-Balance (base) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors (transformers) | Modelo sin cuantizar del que deriva esta publicacion |
| Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF (estatico) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo autor, incluye mmproj |
| Qwen4-35B-A3B original | 56,4B totales / 3B activos | no disponible | Apache 2.0 (segun Qwen) | safetensors | Modelo base sin ablation de rechazo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo ha sido sometido a ablation de rechazo, por lo que puede generar contenido danino, ilegal o eticamente cuestionable; no es adecuado para despliegues de produccion sin filtros adicionales.
- La ablation puede degradar capacidades generales del modelo (razonamiento, factualidad) respecto al Qwen4 original; no hay benchmarks publicados que cuantifiquen esta perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos abliterated suelen mostrar mayor propension a respuestas no verificadas.
- Idiomas limitados a ingles y chino; no hay soporte documentado de espanol.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) tienen calidad degradada segun las notas del propio autor ("for the desperate", "very low quality").
- El tamano del repositorio es de 687,6 GB, lo que implica un coste de almacenamiento y descarga elevado si se quieren todas las variantes.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin rechazo puede incurrir en responsabilidades legales para el desplegador.
- No se dispone de informacion sobre sesgos especificos del modelo base Qwen4 ni sobre el efecto de la ablation en sesgos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF
- Modelo base sin cuantizar: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
