# ego-ai/Gemma-4-31B-Persona-Voice-mlx-6bit

## Resumen

Gemma-4-31B-Persona-Voice-mlx-6bit es una cuantización en 6 bits, en formato MLX, del modelo ego-ai/Gemma-4-31B-Persona-Voice, un ajuste de Gemma 4 de 31B orientado a conversación de voz y agentes telefónicos. Lo publica el usuario ego-ai (Ego) y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería MLX, con un tamaño de repositorio de 25,0 GB y 30.697.345.280 parámetros almacenados en safetensors.

El modelo hereda la arquitectura y el entrenamiento del base (google/gemma-4-31B-it), sobre el que se ha aplicado un ajuste fino orientado a personas conversacionales y llamadas telefónicas. La model card indica que la versión de 6 bits es opcional: el autor recomienda por defecto la build de 4 bits para Mac, ya que un juez ciego de modelos no encontró diferencias de calidad significativas y aquella es más pequeña y rápida.

Su relevancia práctica radica en que permite desplegar un agente de voz conversacional de 31B en hardware de consumo de Apple (Mac Studio), con una velocidad de decodificación reportada de 35 tokens/s y una latencia de respuesta de 1,65 s en llamadas de siete turnos. La licencia Apache-2.0 facilita su uso comercial, si bien la voz TTS por defecto de open-cascade es solo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4; detalles no disponibles) |
| Parametros totales | 30.697.345.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); existe build de 4 bits y variantes GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de que deriva de Gemma 4 (google/gemma-4-31B-it) y que es un transformer de aproximadamente 31B parámetros. El modelo base ego-ai/Gemma-4-31B-Persona-Voice es un ajuste fino orientado a personas conversacionales y a interacción telefónica, aunque la model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal de esta publicación es la cuantización a 6 bits en formato MLX para Apple Silicon, que reduce el peso a 25,0 GB y permite cargar el modelo con 24 GB de memoria tras la carga. El autor reporta que, en una evaluación con juez ciego de modelos, la versión de 6 bits fue preferida en un 0,47 de los casos (IC [0,42, 0,51]), lo que sugiere una calidad estadísticamente comparable a la de 8 bits. Se recomienda desactivar el modo de razonamiento mediante el argumento de plantilla de chat correspondiente.

## Capacidades

- Generación de texto conversacional orientada a diálogo multi-turno.
- Agentes de voz y llamadas telefónicas: el modelo está ajustado para mantener personas conversacionales en contextos de atención telefónica.
- Integración con pipelines de voz: se usa junto con TTS (open-cascade) para construir agentes de voz completos.
- Soporte de plantilla de chat con control del modo de razonamiento (se puede desactivar el thinking).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y capacidades de agente autónomo: no documentadas explícitamente.
- Visión o audio nativo: no disponible; el modelo es de text-generation.

## Casos de uso

- Agentes de atención telefónica: el modelo puede gestionar conversaciones multi-turno con personas definidas, integrándose en open-cascade para llamadas de voz con latencia de respuesta de 1,65 s en siete turnos.
- Recepcionista virtual: desplegado en un Mac Studio, puede atender llamadas entrantes con una persona configurada, manteniendo el contexto de la conversación durante varios turnos.
- Pruebas de concepto de agentes de voz en local: al ejecutarse en Apple Silicon con MLX, permite prototipar asistentes conversacionales sin depender de infraestructura cloud.
- Demostraciones interactivas en navegador: la página de prueba de Ego permite pegar un prompt y lanzar una llamada, útil para evaluar el comportamiento conversacional antes de integrarlo.
- Investigación sobre personas y estilo conversacional: sirve para estudiar cómo un ajuste fino de 31B mantiene coherencia de persona en diálogos largos.
- Evaluación de cuantizaciones en Apple Silicon: la comparación entre builds de 4, 6 y 8 bits permite medir el compromiso entre calidad y velocidad en hardware de consumo.
- Integración en productos de voz con licencia permisiva: al ser Apache-2.0, puede incorporarse en aplicaciones comerciales, siempre que se sustituya la voz TTS por defecto por una de licencia compatible (por ejemplo, TTS_VOICE=aiden).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Memoria tras la carga | 24 GB |
| Velocidad de decodificacion | 35,0 tokens/s (mediana) |
| Latencia de respuesta (llamada de 7 turnos) | 1,65 s (mediana) |
| 6 bits frente a 8 bits (juez ciego) | 6 bits preferido 0,47 [0,42, 0,51] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24 GB tras la carga del modelo de 6 bits.
- Hardware recomendado: Apple Silicon con al menos 32 GB de memoria unificada; las mediciones se realizaron en un Mac Studio M5 Ultra.
- GPU de consumo: no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; para NVIDIA habría que usar las variantes GGUF del modelo base.
- Opciones de despliegue: mlx_lm.server, open-cascade (repositorio de Ego) y las builds GGUF del modelo base para llama.cpp u Ollama.
- Latencia y throughput: 35,0 tokens/s de decodificación y 1,65 s de latencia de respuesta en llamadas de siete turnos en Mac Studio M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice-mlx-6bit | 30,7B | no disponible | MLX safetensors | Apache-2.0 | Hugging Face |
| Gemma-4-31B-Persona-Voice-mlx-4bit | ~31B | no disponible | MLX | Apache-2.0 | Hugging Face (recomendada por el autor) |
| Gemma-4-31B-Persona-Voice-GGUF | ~31B | no disponible | GGUF | Apache-2.0 | Hugging Face (modelo base) |
| google/gemma-4-31B-it | ~31B | no disponible | safetensors | Gemma (no Apache-2.0) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la preferencia del juez ciego entre 6 y 8 bits.

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Gemma 4 hereda los del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo conversacional y puede generar respuestas inventadas.
- Licencia: Apache-2.0 permite uso comercial, pero la voz TTS por defecto de open-cascade (Breeze) es solo de investigación y no comercial; para uso comercial debe seleccionarse TTS_VOICE=aiden u otra voz con licencia compatible.
- Privacidad: la página de prueba de Ego graba y conserva las llamadas (audio, palabras y tiempos), lo que debe tenerse en cuenta antes de usarla con datos reales.
- Contexto: la longitud de contexto no está documentada, lo que limita la planificación de conversaciones muy largas.
- Formato: al ser MLX, no es directamente portable a GPUs NVIDIA; para ello deben usarse las variantes GGUF.
- Calidad de la cuantización: el autor indica que la build de 4 bits es la opción por defecto en Mac, lo que sugiere que la de 6 bits no aporta una mejora clara de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-6bit
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Build GGUF (card principal): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Build MLX de 4 bits: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
