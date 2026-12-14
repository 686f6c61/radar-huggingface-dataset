# Mahesh720/my-chat-0.6b

## Resumen

my-chat-0.6b es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base Qwen/Qwen3-0.6B-Base, publicado por el usuario Mahesh720 en Hugging Face. Se trata de un experimento educativo: el autor describe el proceso como un ejercicio de aprendizaje sobre el funcionamiento de los LLM, realizado paso a paso en GPUs gratuitas de Kaggle. El objetivo no es competir con modelos de produccion, sino demostrar el flujo completo de ajuste de un modelo conversacional pequeno.

El modelo parte de la arquitectura Qwen3 en su variante de 0.6B parametros y aplica un ajuste supervisado con LoRA (r=16) sobre todas las proyecciones de atencion y MLP, incluyendo los tokens de chat como entrenables. El entrenamiento utiliza 8.000 conversaciones del dataset smoltalk (subconjuntos everyday-conversations y smol-magpie-ultra) en formato ChatML. El resultado es un asistente conversacional muy ligero, disenado para responder en ingles y con capacidad limitada de razonamiento.

Su relevancia es fundamentalmente didactica y de referencia: muestra como un modelo de 0.6B puede adaptarse para conversacion con recursos minimos, y publica metricas propias de evaluacion (seguimiento de instrucciones de longitud, memoria multi-turno y rendimiento con RAG). No obstante, sus propias limitaciones declaradas (alucinacion de hechos, razonamiento multi-paso debil, solo ingles) lo alejan de usos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), adaptador LoRA sobre atencion y MLP |
| Parametros totales | 0.6B (modelo base); parametros del adaptador LoRA no especificados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-0.6B-Base, un transformer decoder-only de la familia Qwen3. Sobre esa base se aplica un ajuste supervisado mediante LoRA con rango r=16, aplicado a todas las proyecciones de atencion y de las capas MLP, dejando entrenables tambien los tokens de chat. El entrenamiento se realizo sobre 8.000 conversaciones extraidas del dataset smoltalk (subconjuntos everyday-conversations y smol-magpie-ultra), formateadas en ChatML. El autor menciona ademas una variante DPO, pero la version subida al repositorio es la variante SFT (`my-chat-model`).

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros como tasa de aprendizaje o numero de epocas. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El formato de prompt es ChatML: `<|im_start|>user\n...<|im_end|>\n<|im_start|>assistant\n`, con parada en `<|im_end|>`.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno (ChatML).
- Seguimiento basico de instrucciones, con rendimiento limitado en restricciones exactas de longitud (7 de 18 prompts correctos en la prueba propia del autor).
- Memoria multi-turno parcial: 4 de 6 conversaciones evaluadas por el autor.
- Capacidad de uso con recuperacion aumentada (RAG): en rag-mini-wikipedia, la precision pasa de 0.15 en modo cerrado a 0.53 con recuperacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso (el autor lo califica explicitamente como debil).
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think) documentado.
- Multilingue: no; solo ingles.

## Casos de uso

- Prototipado educativo de asistentes conversacionales: sirve para estudiar el flujo completo de SFT con LoRA sobre un modelo pequeno, con recursos de GPU gratuitos, sin necesidad de infraestructura dedicada.
- Demostracion de RAG en entornos docentes: el salto de 0.15 a 0.53 en rag-mini-wikipedia lo convierte en un ejemplo practico para ilustrar como la recuperacion de documentos corrige la alucinacion en modelos pequenos.
- Chatbot de bajo coste para entornos controlados: al caber en GPUs de consumo y tener licencia Apache 2.0, puede desplegarse en pruebas internas de conversacion en ingles donde la exactitud factual no sea critica.
- Generacion de respuestas conversacionales breves: con una longitud media de 69 palabras por respuesta, encaja en escenarios de respuestas concisas tipo FAQ o asistencia ligera.
- Base para experimentos de alineacion: la variante DPO mencionada por el autor permite comparar SFT frente a DPO en tareas de seguimiento de instrucciones y longitud de respuesta.
- Evaluacion de tecnicas de cuantizacion y despliegue en hardware modesto: al ser un modelo de 0.6B, es util para probar pipelines de inferencia (llama.cpp, Ollama, vLLM) en equipos de consumo antes de escalar a modelos mayores.
- Componente de ensenanza en cursos de IA: su model card documenta metricas propias y limitaciones, lo que facilita usarlo como caso de estudio realista sobre las carencias de los modelos pequenos.

## Benchmarks y rendimiento

El autor publica unicamente evaluaciones propias, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica (evaluacion propia) | SFT | Variante DPO |
|---|---|---|
| Seguimiento exacto de numero de frases (18 prompts) | 7/18 | 1/18 |
| Longitud media de respuesta (palabras) | 69 | 108 |
| Memoria multi-turno (6 conversaciones) | 4/6 | 0/6 |
| RAG rag-mini-wikipedia (150 preguntas), closed-book | 0.15 | no disponible |
| RAG rag-mini-wikipedia (150 preguntas), con recuperacion | 0.53 | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo base es de 0.6B parametros y el repo ocupa 1.2 GB, por lo que en precision completa (fp16/bf16) cabria en GPUs de consumo con holgura, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 3060/4060/4090 y en GPUs de datacenter (A100, H100) sin problema, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0.6B, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no documentadas por el autor (no se mencionan vLLM, llama.cpp, Ollama ni TGI). Al ser un adaptador LoRA en safetensors, requeriria cargar el modelo base Qwen3-0.6B-Base y aplicar el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| my-chat-0.6b | 0.6B (base Qwen3) | no disponible | Apache 2.0 | en | Adaptador LoRA SFT educativo; metricas propias limitadas |
| Qwen3-0.6B (base y chat oficial) | 0.6B | no disponible en esta ficha | Apache 2.0 | multilingue | Modelo oficial de Alibaba; referencia directa del adaptador |
| SmolLM2-360M-Instruct | 0.36B | no disponible en esta ficha | Apache 2.0 | en (principalmente) | Alternativa pequena orientada a instrucciones |
| TinyLlama-1.1B-Chat | 1.1B | no disponible en esta ficha | Apache 2.0 | en | Modelo pequeno conversacional de referencia |

La comparativa se limita a modelos de la misma categoria (menos de 1.5B parametros, orientados a conversacion). No se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada, por lo que la comparacion se centra en parametros, licencia e idioma.

## Limitaciones y advertencias

- Solo 0.6B parametros: el autor advierte explicitamente que alucina hechos cuando no dispone de documentos que leer.
- Debil en restricciones exactas de longitud y en razonamiento multi-paso.
- Solo ingles; no soporta otros idiomas de forma fiable.
- No apto para asesoramiento medico, legal o financiero, segun el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B-Base debe verificarse por separado para confirmar compatibilidad.
- Riesgo de alucinacion elevado en uso sin RAG (precision closed-book de 0.15 en la prueba del autor).
- Modelo educativo con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- La variante DPO muestra peor rendimiento que la SFT en las metricas propias (1/18 en seguimiento de frases, 0/6 en memoria multi-turno), por lo que no se recomienda como sustituto.
- No se documentan cuantizaciones ni formatos de despliegue listos para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Mahesh720/my-chat-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset smoltalk (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
- Repositorio o demo: no disponible
