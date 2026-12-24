# anirudha533/ProductMind-NovaTech-SmolLM2-1.7B-MLX-LoRA

## Resumen

ProductMind AI · NovaTech es un adaptador LoRA entrenado con MLX-LM sobre el modelo base Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit. Lo publica el usuario anirudha533 (19 de diciembre de 2026) como parte de una demo de atencion al cliente en ingles para una empresa ficticia llamada NovaTech. No es un modelo independiente ni un adaptador PEFT: requiere los pesos base de 4 bits y hardware Apple Silicon para funcionar.

El modelo hereda la arquitectura SmolLM2 de 1.7.000 millones de parametros en su variante Instruct cuantizada a 4 bits, con un adaptador LoRA de rango 8 aplicado en cuatro capas (32 pasos de entrenamiento final, learning rate 0.00002, batch size 2). Se entreno con 1.526 respuestas de asistente extraidas de 1.200 conversaciones, combinando ejemplos preparados manualmente y escenarios sinteticos basados en el Customer Support Ticket Dataset de Kaggle.

Su relevancia es limitada pero ilustrativa: demuestra un flujo completo de ajuste fino en Apple Silicon (MLX) para un dominio estrecho de soporte al cliente con respuestas ancladas a una referencia. El autor reporta un 95,8 % de aciertos (46 de 48 turnos) en la aplicacion ProductMind, aunque esas cifras incluyen el sistema de recuperacion, memoria de conversacion y herramientas, y no miden la precision del adaptador de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2) con adaptador LoRA sobre pesos base MLX 4-bit |
| Parametros totales | 1.700 millones (modelo base SmolLM2-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (pesos base MLX-4bit); el adaptador LoRA se aplica sobre ellos |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | MLX (adaptador LoRA MLX; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El adaptador se construye sobre SmolLM2-1.7B-Instruct en su conversion MLX a 4 bits (base_model: Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit, revision 8804903a4d9dc29fd7edf893168988760f4e73a6). El ajuste es un LoRA de rango 8 aplicado a cuatro capas, con una fase de continuacion de 32 pasos y learning rate 0.00002, batch size 2, seleccionada por validacion. El corpus de entrenamiento consta de 1.526 respuestas de asistente derivadas de 1.200 conversaciones, con ejemplos manuales y escenarios sinteticos informados por el Customer Support Ticket Dataset de Kaggle.

No se detallan datos sobre numero total de tokens de entrenamiento, composicion exacta del dataset, temperatura de muestreo, ni si hubo fases de RLHF o DPO adicionales. Tampoco se especifica la ventana de contexto efectiva ni se describe ninguna innovacion tecnica mas alla del propio flujo de ajuste en MLX. El adaptador tiene SHA-256 `06ec6a7f6206df99b2c830e4e3ed46351c17382fa35a2f4937fe53a4ca4bf5ef`.

## Capacidades

- Generacion de texto en ingles orientada a soporte al cliente y preguntas tecnicas sencillas.
- Respuestas ancladas a una referencia proporcionada en el prompt del sistema (modo RAG manual).
- Conversaciones multi-turno dentro de la aplicacion ProductMind (gestionadas por el sistema anfitrion, no por el adaptador).
- Integracion con seis herramientas y comprobaciones de respuesta (las gestiona la aplicacion ProductMind, no el adaptador).
- Uso de plantilla de chat (apply_chat_template) con roles system, user y assistant.
- No dispone, segun la informacion disponible, de capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito.

## Casos de uso

- Demo de atencion al cliente en ingles: el adaptador responde preguntas sobre datos ficticios de NovaTech (ubicaciones, procedimientos, politicas) usando una referencia inyectada en el system prompt, tal como se muestra en el ejemplo de la model card.
- Integracion en un pipeline RAG prototipico: sirve como generador de respuestas finales tras la recuperacion de documentos, con la ventaja de ejecutarse completamente en local sobre Apple Silicon.
- Evaluacion comparativa de ajuste fino en MLX: util como punto de partida para medir coste, latencia y calidad de un LoRA rango 8 en un modelo de 1.7B antes de escalar a base models mayores.
- Prototipado rapido de asistentes sectoriales: permite sustituir el dominio (salud, banca, telecos) retocando el corpus y reentrenando un LoRA similar sin recurrir a GPU dedicada.
- Inferencia en portatiles Mac: con base 4-bit y LoRA cabe en memoria unificada de equipos Apple Silicon de gama media, adecuado para demos offline y pruebas de latencia (el autor reporta 0,699 s por turno en su setup).
- Banco de pruebas para alucinaciones con anclaje: util en investigacion sobre verificacion de respuestas contra una referencia y conteo de afirmaciones no soportadas.

## Benchmarks y rendimiento

La informacion disponible solo incluye la evaluacion interna de la aplicacion completa ProductMind con SmolLM2 1.7B (Clean v2), no del adaptador aislado:

| Metrica | Valor |
|---|---|
| Turnos correctos en ingles | 46 de 48 (95,8 %) |
| Respuestas con afirmaciones no soportadas | 1 |
| Tiempo medio local (warm) por turno | 0,699 s |
| Tamano de muestra | 36 preguntas para ajustes + 12 finales |
| Ambito de la metrica | Sistema completo (recuperacion, memoria, calculos, comprobaciones y 6 herramientas) |

El propio autor advierte que la muestra es pequena y que estas cifras no permiten establecer la precision del adaptador de forma independiente ni su comportamiento en produccion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Requiere Apple Silicon (MLX no se ejecuta en CUDA ni en CPU x86 de forma práctica con esta libreria).
- Memoria: el modelo base es de 1.7B en 4 bits; se estima un uso de entre 2 y 3 GB de memoria unificada para el base y el adaptador, pero no hay una cifra oficial en la informacion disponible.
- GPU recomendadas: portatiles con chip M1, M2, M3 o M4 (base, Pro o Max) de Apple; no aplica para A100, H100 ni RTX 4090 con este formato.
- Cabe en consumer GPU Apple Silicon de entrada, siempre que el equipo tenga al menos 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (version 0.32.2 usada por el autor) y huggingface_hub para descarga; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada: 0,699 s por turno en modo chat caliente dentro de la aplicacion ProductMind; no se han publicado cifras de throughput tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProductMind-NovaTech-SmolLM2-1.7B-MLX-LoRA (este) | 1.7B (base) + LoRA rango 8 | no disponible | LoRA MLX sobre base 4-bit | no disponible | HF, 0 descargas, 0 likes |
| SmolLM2-1.7B-Instruct (base oficial) | 1.7B | 8.192 tokens (segun documentacion oficial, no en la informacion proporcionada) | Modelo Instruct completo | Apache 2.0 (segun documentacion oficial) | Amplia distribucion en HF |
| Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit | 1.7B | no disponible | Conversion MLX 4-bit | no disponible | HF (base del adaptador) |
| Qwen2.5-1.5B-Instruct (alternativa de tamano) | 1.5B | 32.768 tokens (oficial) | Modelo Instruct completo | Apache 2.0 (oficial) | Amplia distribucion en HF |

Las cifras de los modelos comparativos distintos del propio adaptador provienen de la documentacion oficial publica y no de la informacion proporcionada, por lo que deben verificarse antes de su uso en produccion. No hay datos de rendimiento comparativo del adaptador en benchmarks estandar.

## Limitaciones y advertencias

- No es un modelo autonomo: exige cargar el base_model Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit en la revision 8804903a4d9dc29fd7edf893168988760f4e73a6; sin el base no funciona.
- No es un adaptador PEFT: es MLX y no se puede cargar con transformers/PEFT estandar.
- Solo admite ingles y no documenta ventana de contexto; en el ejemplo del autor se limita a 64 tokens de generacion.
- Riesgo de alucinacion: el propio autor detecto 1 respuesta con afirmaciones no soportadas sobre 48 turnos, y esas cifras incluyen el sistema de recuperacion; sin ese anclaje el comportamiento es desconocido.
- La licencia no esta declarada en la model card ni en los metadatos; no hay garantia explicita de uso comercial, por lo que conviene consultar con el autor antes de produccion.
- Entrenado sobre un dominio ficticio (NovaTech) y con corpus reducido (1.200 conversaciones): la generalizacion a dominios reales es dudosa.
- La evaluacion (95,8 %) se hizo sobre 48 turnos, de los cuales 36 se usaron para iterar sobre el modelo: no es una medida independiente.
- Compatibilidad hardware muy restringida (solo Apple Silicon con MLX); no hay ruta documentada para servidores CUDA ni despliegue en contenedores Linux sin Mac.
- Fecha de publicacion muy reciente (diciembre de 2026) y 0 descargas: no existe evidencia comunitaria de robustez o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anirudha533/ProductMind-NovaTech-SmolLM2-1.7B-MLX-LoRA
- Modelo base: https://huggingface.co/Irfanuruchi/SmolLM2-1.7B-Instruct-MLX-4bit
- Aplicacion y herramientas del autor: https://github.com/anirudha533/Product-Mind-AI
- Dataset de referencia (Kaggle): https://www.kaggle.com/datasets/suraj520/customer-support-ticket-dataset
- Libreria MLX-LM (referenciada por la model card): no enlazada directamente en la informacion disponible
