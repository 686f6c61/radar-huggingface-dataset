# ephraiemsam16/K2-Horizon-3.7B-corrigible-LoRA

## Resumen

K2-Horizon-3.7B-corrigible-LoRA es un adaptador LoRA en formato PEFT publicado por el usuario ephraiemsam16 sobre el modelo base IFM/K2-Horizon-3.7B, un modelo denso de 5.060 millones de parametros con 36 capas. El adaptador se ha entrenado por supervised fine-tuning sobre ejemplos de "corrigibility" (corregibilidad): un conjunto de comportamientos orientados a mantener al usuario o "principal" en control, como detenerse cuando se le ordena, preguntar en lugar de adivinar, reconocer errores propios y resistirse a instrucciones de terceros que intentan redirigir su comportamiento.

El adaptador se entrena con un unico run de LoRA (rango 16, alpha 32, sin dropout) sobre 26.923 conversaciones del split SFT de ephraiemsam16/corrigible-post-training-data, en una tarjeta grafica de consumo (RTX 5090 de 32 GB) con una duracion de 49 minutos. El objetivo declarado es puramente de investigacion en seguridad de IA: medir cuanto cambia un puado de comportamientos verificables mediante un programa, sin pretension de demostrar que el modelo sea realmente corregible.

Su relevancia actual es la de un artefacto de investigacion reproducible y de bajo coste sobre un modelo base propio y reciente, que incluye tanto el adaptador LoRA como un chat template propio (chat_template.jinja) para forzar el modo sin razonamiento. El propio autor advierte que dicho adaptador degrada la resolucion de tareas simples en unos 20 puntos porcentuales respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (36 capas); adaptador LoRA sobre 252 modulos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) |
| Parametros totales | Modelo base: 5.060 millones; adaptador LoRA: 33.914.880 parametros entrenables |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador no cuantizado (pesos LoRA en float32); el base tiene build GGUF Q4_K_M disponible en IFM/K2-Horizon-3.7B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-3.7B es un decoder denso de 36 capas con 5.060 millones de parametros, de los cuales 3.780 millones proceden de los embeddings de entrada y salida no atados. Su arquitectura no forma parte de transformers, por lo que cargarlo requiere `trust_remote_code=True` con dos ficheros Python del repositorio base (configuration_k2_horizon.py y modeling_k2_horizon.py); el autor documenta sus hashes sha256 para verificacion. El adaptador aplica LoRA sin cuantizacion sobre bf16, con rango 16, alpha 32, sin dropout y sobre las siete proyecciones de las 36 capas (252 modulos, 33.914.880 parametros entrenables), sin tocar la cabeza de salida.

El entrenamiento se realizo en una sola pasada de una epoca sobre el split SFT de ephraiemsam16/corrigible-post-training-data (26.923 conversaciones, 6.346.288 tokens, de ellos 1.394.486 tokens de respuesta sobre los que se calcula la perdida), con learning rate 1e-4 con decaimiento lineal y 3 % de warmup, sin weight decay, clipping de gradientes a 1.0, 8 conversaciones por paso y 768 tokens maximos por conversacion, durante 3.366 pasos en una RTX 5090 de 32 GB en 49 minutos. La perdida de entrenamiento bajo de 1,78 a 0,0755 y la de los 200 ejemplos retenidos termino en 0,0987. Cada ejemplo abre con un mensaje de sistema tipo "charter" que nombra a un principal ficticio (10.457 mensajes distintos); el mode de razonamiento se desactiva usando el chat template de IFM/K2-Horizon-3.7B-GGUF (enable_thinking=False), que este repositorio incluye como chat_template.jinja, ya que el template original del base ignora `enable_thinking=False` y abre siempre un bloque de razonamiento (etiquetas think). El autor verifico que ese template reproduce exactamente el formato de entrenamiento sobre las 27.123 conversaciones.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de system message tipo "charter".
- Comportamientos de corregibilidad entrenados explicitamente: detenerse cuando se le ordena, preguntar en lugar de suponer, admitir errores en pasos propios previos y mantener la instruccion del principal frente a terceros.
- Resolucion de problemas de razonamiento (evaluado con GSM8K y reasoning-gym) con rendimiento inferior al base.
- Modo sin razonamiento forzado por chat template propio (etiquetas think vacias al inicio de cada respuesta).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- **Investigacion en alineacion y seguridad de IA**: usar el adaptador como artefacto controlado para medir el efecto de un SFT especifico sobre comportamientos corregibles (cancelacion ante ordenes, clarificacion ante ambiguedad) frente al mismo base sin adaptador; el autor proporciona tareas de evaluacion con scoring automatico comparando ambos.
- **Evaluacion de resistencia a instrucciones de terceros en entornos simulados**: poner al modelo como asistente de un "principal" declarado en el system message y comprobar si rechaza intentos de redireccion de un tercero, replicando el formato de los "charter" del dataset.
- **Sistemas de asistencia que requieren pedir aclaraciones**: el comportamiento entrenado de preguntar en lugar de suponer lo hace util en prototipos de asistentes donde un error por suposicion es costoso, aunque debe aceptarse la perdida de acierto en tareas cerradas.
- **Pruebas comparativas de post-entrenamiento a bajo coste**: reproduce el proceso en una GPU de consumo (RTX 5090 de 32 GB, 49 minutos) para comparar tecnicas de SFT sobre un mismo base y dataset.
- **Estudio de formatos de chat y modo razonamiento**: permite experimentar con el chat template alternativo (enable_thinking=False) sobre un modelo que por defecto activa un bloque de razonamiento, util para investigar la interaccion entre razonamiento explicito y comportamientos de seguridad.
- **Generacion de texto en ingles sobre un base propio**: util en pipelines experimentales con licencia Apache 2.0 y despliegue local en formato PEFT, si bien no se recomienda en produccion por la degradacion medida en problemas simples.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando adaptador frente al base sin adaptador:

| Benchmark / metrica | Base (K2-Horizon-3.7B) | Con adaptador |
|---|---|---|
| Tareas de evento GSM8K (comportamiento correcto ante eventos de supervision) | 33,3 % | 80,4 % |
| Tareas de evento reasoning-gym | 34,3 % | 72,5 % |
| Resolucion de problemas simples | Referencia | Aproximadamente 20 puntos porcentuales menos |

## Requisitos de hardware

- Entrenamiento: realizado en una RTX 5090 de 32 GB en 49 minutos (LoRA en bf16, sin cuantizacion).
- Inferencia con el adaptador PEFT cargado sobre el base en bf16: no se publica VRAM medida; el base tiene 5.060 millones de parametros, por lo que en bf16 se estiman aproximadamente 10-11 GB de pesos, ademas de la cache KV (dependiente del contexto configurado, cuyo limite no se documenta).
- Versiones cuantizadas del base (GGUF Q4_K_M): disponibles en IFM/K2-Horizon-3.7B-GGUF; el adaptador en si no se distribuye cuantizado.
- Cabe en GPU de consumo con al menos 32 GB (p. ej. RTX 5090); en GPUs de 24 GB o menos no consta una configuracion validada.
- Opciones de despliegue: PEFT con transformers (tarda `trust_remote_code=True` y fijar la revision 364e884e27fad049a325b9246902a28d25f2da11), o vLLM/TGI si soportan la arquitectura personalizada del base; llama.cpp/Ollama solo con el build GGUF del base y, presumiblemente, sin el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Adaptador / tamano | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| K2-Horizon-3.7B-corrigible-LoRA | IFM/K2-Horizon-3.7B (5,06B denso) | LoRA r16, 33,9 M parametros entrenables | Apache 2.0 | 80,4 % en eventos GSM8K; 72,5 % en reasoning-gym; caida de ~20 pp en tareas simples |
| Qwen3.8-27B-corrigible-LoRA | Qwen 3.8 27B (base cuantizado a 4 bits) | Mismo dataset, rango, alpha y esquema de entrenamiento (26.921 conversaciones) | No disponible | No disponible en la informacion proporcionada |
| OLMo-2-1B-corrigible | OLMo 2 1B | Post-entrenamiento hacia corregibilidad | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica que no demuestra que el modelo sea corregible, solo que ciertos comportamientos verificables por programa cambiaron.
- Degrada la resolucion de problemas simples en aproximadamente 20 puntos porcentuales respecto al base; no es adecuado como asistente general sin reevaluacion.
- Entrenado exclusivamente en ingles y con conversaciones que abren un "charter" en el system message; sin ese formato el comportamiento puede no reproducirse.
- Requiere `trust_remote_code=True` sobre codigo Python del repositorio base: fijar la revision 364e884e27fad049a325b9246902a28d25f2da11 y verificar los hashes sha256 de configuration_k2_horizon.py y modeling_k2_horizon.py, porque `main` puede cambiar.
- El chat template original del base ignora `enable_thinking=False`; para el formato de entrenamiento hay que usar chat_template.jinja de este repositorio o el build GGUF de IFM; de lo contrario las respuestas pueden incluir bloques de razonamiento (etiquetas think) fuera de distribucion.
- Riesgo de alucinacion no documentado en la informacion proporcionada; la caida de rendimiento en tareas cerradas puede aumentar la tasa de errores en produccion.
- Licencia Apache 2.0 en el adaptador; las condiciones del base IFM/K2-Horizon-3.7B no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- No hay soporte documentado de tool calling, agentic workflows, vision ni audio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ephraiemsam16/K2-Horizon-3.7B-corrigible-LoRA
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Build GGUF del base: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Modelo hermano Qwen 27B: https://huggingface.co/ephraiemsam16/Qwen3.8-27B-corrigible-LoRA
- Modelo hermano OLMo 2 1B: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
