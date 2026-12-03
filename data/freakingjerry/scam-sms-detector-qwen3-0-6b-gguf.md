# freakingjerry/scam-sms-detector-qwen3-0.6b-gguf

## Resumen

Scam SMS Detector for Pakistan es un ajuste fino del modelo Qwen3-0.6B orientado a clasificar mensajes SMS en tres categorias (estafa, sospechoso o seguro) y devolver un objeto JSON con la etiqueta, el tipo de estafa y una justificacion breve. Lo desarrolla Muhammad Ashar Sheraz (usuario freakingjerry en Hugging Face) con el objetivo de ofrecer una herramienta de deteccion de fraude que funcione completamente en local, sin enviar SMS privados a servicios en la nube. El modelo esta pensado para el contexto pakistani, con mensajes en roman urdu, ingles o mezcla de ambos.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con 596.049.920 parametros totales, y se ha adaptado mediante LoRA (rank 16, alpha 32) sobre una base cuantizada a 4 bits. Se distribuye principalmente como GGUF Q4_K_M (397 MB) para su uso con Ollama en CPU, aunque el repositorio tambien contiene pesos en safetensors. La longitud de contexto declarada en la configuracion de despliegue es de 1024 tokens.

Su relevancia es doble: por un lado, demuestra un flujo completo de ajuste fino ligero (Unsloth sobre una T4 gratuita de Colab, 168 segundos de entrenamiento) para una tarea de clasificacion especializada; por otro, la propia model card documenta de forma transparente que el modelo no supera a una linea base de palabras clave y que la cuantizacion degrada notablemente su precision, lo que lo convierte en un caso de estudio honesto sobre los limites de los ajustes finos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (configuracion de despliegue en Ollama) |
| Tipos de cuantizacion | GGUF Q4_K_M; base cargada en 4 bits para el entrenamiento |
| Idiomas soportados | ur (roman urdu), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, Ollama (Modelfile) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de la familia Qwen3 cargado en su revision `e86f5289a2ca40ab7114071959dc2079cf97cb3c` y cuantizado a 4 bits para el ajuste. Sobre el se aplico un adaptador LoRA con rank 16 y alpha 32, entrenado con Unsloth (version 2026.11.12) sobre torch 2.14.1, transformers 4.57.6, trl 0.22.2 y peft 0.21.2. La configuracion fue de 2 epocas, learning rate 2e-4, batch efectivo de 16 (8 con 2 pasos de acumulacion), longitud maxima de 512 tokens, semilla 42 y modo de razonamiento desactivado. El entrenamiento completo duro 168 segundos en una T4 gratuita de Colab, con perdida de validacion de 0.720 tras la primera epoca y 0.657 tras la segunda.

El dataset de entrenamiento consta de 725 mensajes sinteticos (653 de entrenamiento y 72 de validacion) generados por modelos profesor: las filas de estafa provienen de Qwen/Qwen3.8-27B via API de ModelScope, y las de sospechoso y seguro de Qwen3.7-Plus via chat.qwen.ai. Los numeros de telefono, enlaces y codigos de un solo uso se enmascaran como `[PHONE]`, `[LINK]` y `[OTP]` respectivamente. El conjunto de prueba son 100 mensajes sinteticos asistidos por IA y pendientes de revision humana, con tres familias de estafa deliberadamente excluidas del entrenamiento (bloqueo de SIM de PTA, devolucion de impuestos de FBR y estafas de criptomonedas). El dataset se publica bajo licencia CC BY 4.0.

## Capacidades

- Clasificacion de SMS en tres clases: `scam`, `suspicious` y `safe`.
- Generacion de salida estructurada en JSON con los campos `label`, `type` y `reason`.
- Comprension de roman urdu, ingles y mensajes mixtos.
- Deteccion de tipologias de fraude habituales en Pakistan: falsos avisos de BISP, bloqueo de carteras, mensajeria, premios y devoluciones de impuestos.
- Ejecucion completamente offline en CPU, sin dependencia de APIs externas.
- Integracion con Ollama mediante un Modelfile propio que incluye la plantilla de chat y el prompt de sistema.
- Interfaz local con Gradio que colorea el resultado en rojo, amarillo o verde.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de SMS en el movil de familiares mayores: el modelo se ejecuta en local con Ollama y clasifica cada mensaje entrante antes de que el usuario lo lea, marcando en rojo posibles estafas de BISP o premios. Es adecuado porque no requiere conexion y preserva la privacidad del contenido.
- Pasarela de triaje en aplicaciones de mensajeria: integrado en un backend, el modelo puede preclasificar lotes de SMS para que un operador humano revise solo los marcados como sospechosos, reduciendo el volumen de revision manual.
- Herramienta educativa de concienciacion: la interfaz Gradio permite mostrar a usuarios no tecnicos por que un mensaje concreto es fraudulento, gracias al campo `reason` de la respuesta.
- Prototipo de investigacion sobre clasificacion de fraude en roman urdu: el dataset y el adaptador publicados sirven como punto de partida para experimentos de ajuste fino en lenguas de bajos recursos.
- Demo de despliegue de LLM en CPU: el modelo ilustra un flujo completo de ajuste fino con Unsloth, exportacion a GGUF y ejecucion con Ollama en un portatil de gama media (i5-1135G7, 16 GB de RAM), con una latencia mediana de 2,71 segundos por SMS.
- Base para un clasificador mas robusto: dado que la linea base TF-IDF supera al modelo en precision global, el adaptador puede usarse como componente de un ensemble o como generador de justificaciones sobre un clasificador mas fiable.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba de 100 mensajes sinteticos, segun la model card:

| Sistema | Precision exacta (3 clases) | Estafas detectadas | Falsas alarmas | Salida invalida | Estafas no vistas detectadas |
|---|---:|---:|---:|---:|---:|
| Linea base de palabras clave (TF-IDF) | 87,0% | 84,4% | 2,5% | 0% | 80,0% |
| Qwen3-0.6B base | 50,0% | 100% | 82,5% | 2,0% | no disponible |
| + LoRA (Colab, antes de exportar) | 84,0% | 91,1% | 10,0% | 0% | 80,0% |
| + LoRA, Q4_K_M en portatil | 70,0% | 77,8% | 12,5% | 0% | 80,0% |

Rendimiento de inferencia medido en un Intel Core i5-1135G7 con 16 GB de RAM, solo CPU: mediana de 2,71 segundos por SMS y 63,2 tokens/s. El modelo cuantizado nunca respondio `suspicious` en las 15 muestras de esa clase del conjunto de prueba.

## Requisitos de hardware

- VRAM/RAM: el archivo GGUF Q4_K_M ocupa 397 MB y requiere 539 MB cargado en Ollama 0.40.19; cabe holgadamente en cualquier equipo con 4 GB de RAM libre.
- GPU: no requiere GPU. El autor lo probo exclusivamente en CPU (Intel Core i5-1135G7). Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria la inferencia, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, aunque el caso de uso previsto es CPU.
- Despliegue: Ollama con el Modelfile incluido (importante mantener la plantilla de chat, ya que Ollama no la importa del GGUF), llama.cpp para el archivo GGUF, y safetensors con transformers/PEFT para el adaptador sin cuantizar.
- Latencia: mediana de 2,71 s por SMS y 63,2 tokens/s en CPU; contexto configurado a 1024 tokens y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento documentado |
|---|---|---|---|---|---|
| freakingjerry/scam-sms-detector-qwen3-0.6b-gguf | 596 M | 1024 | Apache 2.0 | Clasificacion de SMS de estafa (roman urdu/ingles) | 70% precision Q4_K_M; 84% sin cuantizar |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible en la informacion | Apache 2.0 | LLM generalista | 50% precision en la tarea; 82,5% de falsas alarmas |
| Linea base TF-IDF de palabras clave | no aplica | no aplica | no disponible | Clasificacion por palabras clave | 87% precision; 2,5% de falsas alarmas |

No se dispone de datos de otros modelos especializados en deteccion de estafas SMS en roman urdu para una comparacion directa.

## Limitaciones y advertencias

- La linea base de palabras clave (TF-IDF) supera al modelo en precision global (87% frente a 70%) y en falsas alarmas (2,5% frente a 12,5%).
- La cuantizacion Q4_K_M degrada gravemente el rendimiento: se pasa del 84% al 70% de precision, y el modelo cuantizado nunca emite la etiqueta `suspicious`.
- El conjunto de prueba es sintetico, asistido por IA y sin revision humana, por lo que las metricas pueden no reflejar el rendimiento en SMS reales.
- Falla en estafas no vistas: un aviso de bloqueo de SIM de PTA se clasifica como seguro.
- Las advertencias bancarias reales que mencionan un telefono oficial a veces se marcan como estafa (80% de precision en el subconjunto de mensajes seguros dificiles).
- Las justificaciones pueden ser incorrectas aunque la etiqueta sea correcta, o resultar extranas.
- El enmascaramiento de enlaces impide distinguir dominios oficiales de falsos.
- Las filas de estafa y de no estafa provienen de modelos profesor distintos, lo que introduce sesgos sistematicos.
- Aproximadamente el 92% de las filas generadas de la clase sospechosa contienen un numero de telefono, lo que puede sesgar la deteccion.
- El autor advierte explicitamente de que no debe usarse para decidir que un mensaje es seguro.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakingjerry/scam-sms-detector-qwen3-0.6b-gguf
- Dataset: https://huggingface.co/datasets/freakingjerry/scam-sms-pk
- Repositorio del proyecto: https://github.com/asharr-1shera23z/scam-sms-detector
- Notebook de ajuste fino: https://github.com/junaiddshaukat/finetune-anywhere
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
