# jonardi/Ion-1.7B-GGUF

## Resumen

Ion-1.7B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.728 millones de parametros con arquitectura tri-hibrida de 24 capas y una ventana de contexto de 256K tokens. Lo desarrolla el usuario jonardi y se distribuye en formato GGUF cuantizado, pensado para ejecucion local en hardware de gama media y dispositivos edge mediante llama.cpp, LM Studio u Ollama.

El modelo busca corregir dos problemas del LFM3-1.7B original: el exceso de razonamiento (overthinking) en tareas de codigo y matematicas, y un tono corporativo excesivamente seco. Para ello emplea una destilacion de 11.216 ejemplos verificados procedentes de ukisai/Swift-Qwen4-35B-A3B, un LoRA anti-olvido (r=48, alpha=96) y un merge aritmetico de pesos con escala 0.70, preservando las capacidades nativas de llamada a herramientas en XML, la abstencion y el recuerdo factual del modelo base.

Su relevancia actual radica en que ofrece un asistente conversacional con inteligencia emocional y soporte de tool calling en un paquete de 1,1 GB (Q4_K_M) que cabe en GPUs de 4 GB o incluso en CPU, manteniendo el contexto largo de 256K del LFM3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrida (13 convoluciones cortas con compuerta, 5 atenciones de ventana deslizante, 6 atenciones globales; 24 capas) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Q4_K_M (1,10 GB), Q8_0 (1,85 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamano del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del LiquidAI/LFM3-1.7B: un transformer tri-hibrido de 24 capas que combina 13 capas de convolucion corta con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla reduce el coste computacional frente a un transformer de atencion completa, lo que permite sostener una ventana de 256K tokens en un modelo de 1,73B de parametros pensado para edge.

El ajuste fino se realizo por destilacion desde ukisai/Swift-Qwen4-35B-A3B (licencia Apache-2.0), con 11.216 filas verificadas y sin contaminacion: 3.236 de Python verificado, 3.157 de matematicas verificadas, 1.624 de inteligencia emocional (32 emociones) y conversacion informal, 1.129 de terminal/Bash, 1.039 de tool calling en XML nativo y abstencion, 942 de identidad "Ion" sin system prompt y 89 de STEM de posgrado. El post-entrenamiento uso un LoRA (r=48, alpha=96) sobre todas las capas tri-hibridas (q_proj, k_proj, v_proj, o_proj, in_proj, out_proj, w1, w2, w3) entrenado en 2x T4 con DDP, seguido de un barrido de merge aritmetico de pesos en cuatro escalas (1,00, 0,85, 0,70, 0,55), del cual se selecciono 0,70. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional con tono natural y sin system prompt obligatorio.
- Razonamiento y resolucion de problemas matematicos (GSM8K).
- Generacion de codigo Python (MBPP) y tareas de terminal/shell/Bash.
- Llamada a herramientas (tool calling) en formato XML nativo, con 100% de acierto segun la model card.
- Abstencion de llamadas a herramientas cuando no procede (100% en la evaluacion del autor).
- Modo de razonamiento controlable mediante la bandera enable_thinking (True/False).
- Inteligencia emocional y conversacion informal (32 emociones modeladas).
- Recuerdo factual del mundo en modo sin razonamiento.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Asistente local de programacion: el modelo genera y corrige scripts Python y comandos de terminal en un portatil con GPU de 4 GB gracias a su cuantizacion Q4_K_M de 1,10 GB, con un consumo de tokens reducido (741 tokens de media en MBPP-20 frente a 984 del modelo base).
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con matiz emocional y tono cercano, apoyandose en la ventana de 256K tokens para mantener contexto extenso de la conversacion.
- Agentes con tool calling en pipelines locales: su 100% de acierto en llamadas XML nativas y en abstencion permite integrarlo en flujos de agentes que invocan funciones externas sin necesidad de infraestructura en la nube.
- Autenticacion de identidad y asistente personal sin system prompt: el modelo mantiene una identidad consistente ("Ion") sin instrucciones de sistema, adecuado para demos y prototipos de asistentes de escritorio.
- Soporte emocional y companion apps: la modelizacion de 32 emociones y los ejemplos de banter lo hacen apto para aplicaciones de bienestar o chat informal con respuestas empaticas.
- Automatizacion de terminal y administracion de sistemas: sus 1.129 ejemplos de Bash y comandos de shell lo orientan a tareas de scripting y diagnostico en entornos locales.
- Evaluacion y prototipado de modelos edge: sirve como referencia para investigadores que necesitan un modelo pequeno con contexto largo (256K) y bajo consumo de VRAM para experimentacion sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre splits de test no vistos (0% contaminacion), con max_new_tokens=1024 y repetition_penalty=1.1:

| Metrica | LFM3-1.7B base | Ion-1.7B v1 | Ion-1.7B v2 | Delta vs base |
|---|---:|---:|---:|---:|
| Composite global | 58,75 | 65,00 | 68,75 | +10,00 pp |
| MBPP-20 (Python no visto) | 5,0% (984,5 tok) | 10,0% (957,6 tok) | 40,0% (741,4 tok) | +35 pp (8x) y 25% menos tokens |
| GSM8K-20 (matematicas no vistas) | 30,0% (926,6 tok) | 50,0% (422,4 tok) | 35,0% (183,8 tok) | +5 pp y 5,04x menos tokens |
| Tool calling XML nativo | 100,0% | 100,0% | 100,0% | Sin olvido |
| Abstencion de tool calling | 100,0% | 100,0% | 100,0% | Sin olvido |
| Hechos del mundo (enable_thinking=False) | 100,0% | 100,0% | 100,0% | Sin olvido |
| Cumplimiento limpio sin razonamiento | 100,0% (156,1 tok) | 100,0% (130,0 tok) | 100,0% (58,5 tok) | 2,67x respuestas mas cortas |
| Tiempo total de evaluacion | 370,4 s | 351,5 s | 254,3 s | 1,46x mas rapido |

Nota: en GSM8K, v2 obtiene 35,0% frente al 50,0% de v1, pero con 5,04x menos tokens generados (183,8 frente a 422,4), lo que el autor presenta como ganancia de eficiencia. Los datos provienen unicamente del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M (1,10 GB de pesos) y 2,5-3 GB con Q8_0 (1,85 GB), incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en gama alta (A100, H100, RTX 4090) el modelo queda sobredimensionado para la GPU, pero puede servir para servir multiples instancias.
- Compatibilidad con GPU consumer: si, cabe en GPUs de 4 GB o superiores y tambien en CPU.
- Opciones de despliegue: llama.cpp (CLI con -cnv), LM Studio, Ollama (via Modelfile). Requiere un runtime llama.cpp compatible con LFM3.
- Latencia y throughput: no se publican cifras de tokens por segundo. La model card reporta un tiempo total de evaluacion de 254,3 s para el conjunto de pruebas completo (1,46x mas rapido que el modelo base) y una reduccion de 2,67x en longitud de respuesta en modo sin razonamiento.
- Ajustes recomendados: temperature 0,3-0,6, repeat_penalty 1,1, top_p 0,95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Ion-1.7B (v2) | 1,73B | 256K | LFM 1.0 | GGUF | Fine-tune de LFM3-1.7B con destilacion y LoRA |
| LiquidAI/LFM3-1.7B | 1,73B | 256K | LFM 1.0 | safetensors/GGUF | Modelo base; MBPP 5%, GSM8K 30% segun el autor |
| Ion-1.7B v1 | 1,73B | 256K | LFM 1.0 | GGUF | Version anterior; GSM8K 50%, MBPP 10% |
| ukisai/Swift-Qwen4-35B-A3B | 35B (MoE) | no disponible | Apache-2.0 | no disponible | Profesor de destilacion, mucho mayor |

No se dispone de datos comparativos frente a otros modelos de ~1,7B (Qwen, Llama, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo destilado de un profesor de 35B, puede heredar sesgos de ese modelo.
- Riesgo de alucinacion: el autor reporta 100% en recuerdo factual sobre su propio conjunto de evaluacion, pero no hay verificacion independiente; como todo modelo de 1,7B, el riesgo de alucinacion persiste en dominios no cubiertos.
- Idioma: solo ingles segun los metadatos del Hub; no se garantiza rendimiento en castellano u otros idiomas.
- Licencia: LFM Open License v1.0 (etiquetada "other"), con terminos especificos que deben revisarse antes de uso comercial; no es una licencia permisiva estandar como Apache-2.0 o MIT.
- Evaluacion limitada: los benchmarks se basan en conjuntos muy pequenos (MBPP-20, GSM8K-20) y autoinformados por el autor, sin replicacion externa.
- Requiere runtime compatible con LFM3 en llama.cpp; versiones antiguas de llama.cpp o LM Studio pueden no cargar el modelo correctamente.
- El modelo no es MoE ni multimodal: no soporta vision ni audio.
- En GSM8K, la version v2 rinde por debajo de v1 (35% frente a 50%), por lo que la eleccion de version depende del caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/jonardi/Ion-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Profesor de destilacion: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo companion from-scratch: https://huggingface.co/jonardi/Ion-25M
- Licencia: archivo LICENSE en el repositorio de Hugging Face
