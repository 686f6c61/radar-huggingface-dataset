# mexicio/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una version "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario mexicio en Hugging Face. La tecnica de abliteration elimina la direccion de activacion responsable de las negativas del modelo, de modo que este deja de responder con rechazos ante peticiones que el modelo original declinaria. El modelo base es un transformer de 27.320.697.856 parametros (unos 27,3 mil millones) con arquitectura de atencion hibrida y capacidades multimodales de imagen a texto, segun los tags del repositorio.

El repositorio se distribuye principalmente en formato GGUF para su uso con llama.cpp y ofrece multiples variantes de cuantizacion, incluidas versiones de 2 bits y ternarias orientadas a ejecucion en dispositivo. La model card documenta recetas de despliegue con contexto de hasta 1.048.576 tokens mediante escalado YaRN sobre una ventana original de 262.144 tokens. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, muestra el estado del arte en tecnicas de cuantizacion agresiva (ternaria, 2 bits) aplicadas a modelos de 27B; por otro, ilustra los riesgos de los derivados "uncensored", que eliminan las barreras de seguridad del modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano total es de 865,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (hibrida de atencion completa y lineal, segun tags "hybrid-attention"); incluye modulo visual y MTP |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con escalado YaRN (rope-scale 4) |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, ternaria (Q2_K/Q3_K derivados de PTQ1), IQ2-mix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para vision); el modelo base en safetensors |
| Tamano del repositorio | 865,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida, segun el tag "hybrid-attention" del repositorio, e incluye un modulo visual (pipeline image-text-to-text) y un modulo MTP (multi-token prediction) que la model card indica que no ha sido modificado durante la abliteration. El proceso de abliteration se aplica sobre las matrices de proyeccion de atencion y de la MLP (token_embd, output, ffn_down, ssm_out, attn_output), calculando una direccion de rechazo y proyectando los pesos fuera de ella. La model card senala que en las versiones mas recientes solo se ablacionan las capas 17 a 52 (indexacion base 0), mientras que las 15 primeras capas se conservan intactas para preservar el rendimiento original; en las variantes Underdog-Saluki, Swift, Ternary, GSQ-RCO y UD-DW solo se ablacionan las capas 22 a 52.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones de decodificacion especulativa mas alla de la mencion al modulo MTP. La cuantizacion presenta una particularidad tecnica: los pesos objetivo de la abliteration se convierten a Q8_0 en las versiones por debajo de Q8_0 (sufijo K_L) y a BF16 en la version Q8_0_L, por lo que el tamano de Q2_K_L puede superar al de Q3_K o Q4_K. Las variantes ternarias requieren el fork PrismML-Eng/llama.cpp y no funcionan con llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (--jinja en llama-server).
- Procesamiento de imagen a texto (pipeline image-text-to-text) mediante el archivo mmproj separado.
- Razonamiento de multiples pasos y cadenas de pensamiento, heredado del modelo base Qwen3.8.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no verificadas en esta ficha).
- Soporte de tool calling y function calling a traves de la plantilla de chat de Qwen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": el modelo no aplica rechazos de seguridad tras la abliteration.
- Contexto largo de hasta 1.048.576 tokens con YaRN, adecuado para documentos extensos.
- Ejecucion en dispositivo (on-device) gracias a las variantes de 2 bits y ternarias.

## Casos de uso

- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto via YaRN, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos en una sola pasada.
- Analisis de imagenes en pipelines de investigacion: el modulo mmproj permite enviar capturas, diagramas o documentos escaneados junto a instrucciones de texto para extraccion de informacion estructurada.
- Despliegue en hardware de consumo: las variantes Q2_K_L, UD-IQ1_S y ternarias reducen el modelo a un rango que cabe en GPU consumer y en dispositivos con memoria limitada, util para prototipos locales sin infraestructura cloud.
- Investigacion sobre seguridad y alineacion: al ser un derivado abliterated, sirve para estudiar como la eliminacion de la direccion de rechazo afecta a las respuestas, comparando con el modelo base en tareas de red teaming controlado.
- Generacion de codigo en entornos aislados: la integracion con llama-server y la plantilla Jinja permiten montar un servidor local compatible con la API de OpenAI para asistentes de programacion sin conexion externa.
- Experimentacion con cuantizacion extrema: las variantes ternarias y de 2 bits del repositorio permiten medir la degradacion de calidad frente a BF16 en tareas concretas, con kernels especificos del fork PrismML.
- Atencion al cliente en idiomas no ingleses: no recomendado sin validacion previa, ya que no se documentan los idiomas soportados ni la calidad tras la abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 54,6 GB solo para pesos (27,3 mil millones de parametros a 2 bytes), mas cache KV; la receta de la model card usa 2x RTX 6000 Pro con -ngl 99 y cache K/V en BF16.
- VRAM estimada para Q8_0_L: en torno a 27-29 GB, viable en una RTX 4090 de 24 GB solo con offload parcial o en A100 40 GB.
- VRAM estimada para Q4_K_L: aproximadamente 14-16 GB, cabe en RTX 4090, RTX 4080 y RTX 3090.
- VRAM estimada para Q2_K_L y UD-IQ1_S: en torno a 7-9 GB, viable en GPU consumer de gama media y en equipos con 8-12 GB de VRAM.
- Variantes ternarias: requieren el fork PrismML-Eng/llama.cpp; llama.cpp estandar no las ejecuta.
- Opciones de despliegue: llama.cpp (llama-server), llama-cpp-python, Ollama (para las variantes GGUF estandar), vLLM y TGI solo para el modelo base en safetensors, no para los GGUF.
- Contexto de 1M tokens: la receta oficial usa --rope-scaling yarn --rope-scale 4 --yarn-orig-ctx 262144, con cache K/V en BF16; el consumo de memoria de la cache crece de forma proporcional al contexto y puede dominar el presupuesto de VRAM en ventanas muy largas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF (este) | 27,3 B | 262.144 nativos / 1.048.576 con YaRN | Apache 2.0 | GGUF | Derivado uncensored, multimodal, multiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3 B | 262.144 nativos | Apache 2.0 | safetensors | Modelo original con alineacion de seguridad |
| unsloth/Qwen3.8-27B-GGUF | 27,3 B | 262.144 nativos | Apache 2.0 | GGUF | Cuantizaciones UD estandar del base, sin abliteration |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3 B | 262.144 nativos | Apache 2.0 | GGUF | Repositorio original de huihui-ai del que deriva este |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: la abliteration elimina los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o sesgado sin filtro; no apto para produccion orientada al publico sin moderacion externa.
- La abliteration es una tecnica "cruda" y de prueba de concepto, segun la propia model card; puede degradar capacidades del modelo base y aumentar la tasa de alucinacion.
- Solo se ablacionan determinadas capas (17-52 o 22-52 segun la variante), por lo que el comportamiento puede ser inconsistente entre tipos de peticion.
- No se documentan los idiomas soportados ni la calidad multilingue tras la abliteration.
- Las variantes ternarias requieren un fork especifico de llama.cpp; no hay soporte en la cadena estandar.
- La cuantizacion K_L no es estandar: los tamanos de archivo no siguen el orden habitual (Q2_K_L puede ser mayor que Q3_K).
- El repositorio ocupa 865,3 GB; descargar todas las variantes es inviable en la mayoria de entornos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del contenido generado recae en el usuario.
- El modelo base Qwen3.8-27B no ha sido verificado de forma independiente en esta ficha; los datos de arquitectura e idiomas proceden de los tags del repositorio.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado por la cuantizacion agresiva en las variantes de 2 bits y ternarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mexicio/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Cuantizaciones unsloth del base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variante Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Variante Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Variante Ternary Bonsai: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Variante GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Herramienta de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
