# ego-ai/Gemma-4-31B-Persona-Voice-mlx-6bit

## Resumen

Gemma-4-31B-Persona-Voice-mlx-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) del modelo ego-ai/Gemma-4-31B-Persona-Voice, un ajuste fino de google/gemma-4-31B-it orientado a conversación de voz y agentes telefónicos. Lo publica el usuario ego-ai (Ego) y está pensado para ejecutarse localmente en equipos Mac con chip de la familia M, usando la librería MLX de Apple. Resuelve el problema de desplegar un modelo conversacional de 31B parámetros en hardware de consumo Apple sin depender de GPUs NVIDIA ni de servicios en la nube.

El modelo hereda la arquitectura y el conocimiento del Gemma 4 de 31B en su variante instruct, y añade un ajuste específico para personalidad y conversación hablada, con etiquetas de pipeline text-generation y soporte de plantilla de chat con conmutador de pensamiento (enable_thinking). El repositorio ocupa 25,0 GB y, según la model card, tras la carga en memoria consume 24 GB en un Mac Studio M5 Ultra, con una velocidad de decodificación de 35,0 tokens/s de mediana.

Es relevante ahora porque demuestra que un modelo de 31B cuantizado a 6 bits puede sostener llamadas de voz multi-turno en local con una latencia de respuesta de 1,65 s de mediana en una conversación de 7 turnos. La model card indica además que la variante de 4 bits es la opción por defecto recomendada en Mac, ya que un juez ciego no la consideró peor y es más pequeña y rápida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); no se detalla en la informacion disponible |
| Parametros totales | 31B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una build de 4 bits y una version GGUF del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que deriva de google/gemma-4-31B-it, un transformer de 31B parámetros en variante instruct. El modelo base ego-ai/Gemma-4-31B-Persona-Voice es un ajuste fino orientado a conversación de voz, llamadas telefónicas y agentes de voz, segun las etiquetas del repositorio (voice, conversational, phone-call, voice-agent). No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable de esta publicación concreta es la cuantización a 6 bits con MLX para Apple Silicon, que reduce el peso a 25,0 GB y permite cargarlo en 24 GB de memoria en un Mac Studio M5 Ultra. La model card menciona además que la plantilla de chat admite el parámetro enable_thinking, lo que sugiere la presencia de un modo de razonamiento opcional activable o desactivable mediante etiquetas think en la plantilla.

## Capacidades

- Generación de texto conversacional en inglés, optimizada para diálogo de voz y llamadas telefónicas.
- Modo de razonamiento opcional mediante el conmutador enable_thinking de la plantilla de chat.
- Conversación multi-turno con personalidad definida (Persona), orientada a agentes de voz.
- Integración con el stack open-cascade de Ego para llamadas de voz en navegador.
- Servidor compatible con mlx_lm.server para exponer el modelo por HTTP.
- No se documentan en la informacion disponible capacidades de visión, audio nativo, tool calling ni function calling.
- Capacidad multilingüe limitada al inglés segun el campo language del repositorio.

## Casos de uso

- Agentes de voz telefónica: el modelo puede gestionar conversaciones habladas multi-turno con una latencia de respuesta de 1,65 s de mediana en 7 turnos sobre un Mac Studio M5 Ultra, adecuado para atención telefónica automatizada en inglés.
- Recepción y triaje de llamadas: con personalidad configurable, puede atender llamadas entrantes, clasificar la intención del usuario y derivar a un humano o a otro flujo, ejecutándose en local sin enviar audio a la nube.
- Demostraciones y prototipos de asistentes conversacionales: el repositorio open-cascade permite levantar el modelo con `./up.sh` y probarlo en el navegador en http://127.0.0.1:8080, lo que facilita validar ideas de producto sin infraestructura externa.
- Desarrollo en equipos Mac: al ser una build MLX de 6 bits, encaja en flujos de trabajo de desarrolladores que ya usan Apple Silicon y quieren un modelo de 31B local para pruebas de prompts y plantillas de chat.
- Investigación sobre cuantización: sirve para comparar el comportamiento de 6 bits frente a 8 bits y 4 bits; la model card reporta que un juez ciego prefirió la versión de 6 bits sobre la de 8 bits con una proporción de 0,47 [0,42, 0,51], un dato útil para estudiar el impacto de la cuantización.
- Generación de respuestas con razonamiento controlado: el conmutador enable_thinking permite activar o desactivar el modo de razonamiento segun el caso, útil para alternar entre respuestas rápidas de voz y respuestas más elaboradas.
- Base para ajustes finos posteriores: al estar bajo licencia Apache-2.0, puede reutilizarse como punto de partida para adaptaciones de dominio en inglés.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento disponibles son métricas de ejecución en un Mac Studio M5 Ultra:

| Metrica | Valor |
|---|---|
| Memoria tras la carga | 24 GB |
| Velocidad de decodificacion | 35,0 tokens/s (mediana) |
| Latencia de respuesta en llamada de 7 turnos | 1,65 s (mediana) |
| Preferencia de juez ciego, 6 bits frente a 8 bits | 0,47 [0,42, 0,51] |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- Memoria: 24 GB tras la carga segun la model card, medida en un Mac Studio M5 Ultra; el repositorio ocupa 25,0 GB en disco.
- Hardware objetivo: Apple Silicon con MLX; el fabricante reporta el dato en un M5 Ultra, por lo que en chips M inferiores el rendimiento y la viabilidad de memoria pueden variar.
- No cabe en GPUs de consumo tipo RTX 4090 por el formato MLX, que está orientado a Apple Silicon; para NVIDIA habría que usar la build GGUF del modelo base.
- Despliegue: mlx_lm.server con el modelo y `--chat-template-args '{"enable_thinking":false}'`, temperatura 0,9; o el stack open-cascade (`MODEL_WEIGHTS=ego-ai/Gemma-4-31B-Persona-Voice-mlx-6bit ./up.sh`).
- Throughput y latencia: 35,0 tokens/s de mediana y 1,65 s de mediana de latencia de respuesta en llamada de 7 turnos, segun la model card.
- Alternativa recomendada por el autor en Mac: la build de 4 bits, mas pequeña y rápida, que un juez ciego no consideró peor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice-mlx-6bit (este) | 31B | no disponible | 6 bits MLX | Apache-2.0 | Hugging Face, MLX |
| Gemma-4-31B-Persona-Voice-mlx-4bit | 31B | no disponible | 4 bits MLX | Apache-2.0 | Hugging Face, MLX |
| Gemma-4-31B-Persona-Voice-GGUF | 31B | no disponible | GGUF (varias) | Apache-2.0 | Hugging Face, llama.cpp |
| google/gemma-4-31B-it | 31B | no disponible | safetensors | Gemma (terminos de Google) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, salvo la preferencia de juez ciego de 6 bits frente a 8 bits (0,47 [0,42, 0,51]).

## Limitaciones y advertencias

- Solo soporta inglés segun el campo language del repositorio; no es adecuado para conversación en castellano sin un ajuste adicional.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card; conviene asumir los sesgos heredados del modelo base de Google.
- Riesgo de alucinación inherente a los modelos de lenguaje; en un contexto de voz y llamadas telefónicas, una respuesta incorrecta puede tener impacto directo en el usuario.
- El modelo está ajustado para personalidad y conversación; no se documentan capacidades de tool calling ni de razonamiento matemático o de código, por lo que no debe asumirse su idoneidad para esas tareas.
- La licencia Apache-2.0 se aplica a esta build, pero el modelo base google/gemma-4-31B-it tiene sus propios términos de uso que deben revisarse para uso comercial.
- La voz Breeze por defecto de open-cascade es de investigación y no comercial; para uso comercial debe seleccionarse una voz local Apache-2.0 como `TTS_VOICE=aiden`.
- Las llamadas realizadas en la página de prueba son grabadas y conservadas por Ego (audio, palabras y tiempos), lo que plantea implicaciones de privacidad si se usa ese entorno.
- El rendimiento reportado corresponde a un Mac Studio M5 Ultra; en equipos Apple Silicon de gama inferior la latencia y la velocidad de decodificación pueden degradarse notablemente.
- El recuento de parámetros no está verificado y no debe inferirse de los pesos ni de la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-6bit
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Tarjeta principal (GGUF): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Build de 4 bits para MLX: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit
- Repositorio open-cascade en GitHub: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Discord del proyecto: https://discord.gg/MTSG8Cw72
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it
