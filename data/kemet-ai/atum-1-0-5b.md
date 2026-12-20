# kemet-ai/atum-1-0.5b

## Resumen

Atum 1 (Semi AI) es un modelo de lenguaje de 0,5B de parámetros desarrollado por Kemet AI, resultado de un ajuste fino con LoRA sobre Qwen 2.5 0.5B Instruct. Está diseñado específicamente para la aplicación Semi AI, con el objetivo de ofrecer respuestas cortas y directas, siendo honesto sobre aquello que no puede verificar. El modelo soporta inglés y árabe.

Con 494.032.768 parámetros totales y un tamaño de repositorio de 2,0 GB, Atum 1 se posiciona como un modelo compacto orientado a despliegues ligeros. Su entrenamiento se realizó sobre 250 ejemplos curados, lo que indica un ajuste muy acotado a un dominio y estilo de respuesta concretos.

La relevancia de este modelo radica en su enfoque en un caso de uso específico (asistente conversacional breve y honesto) sobre una base conocida y bien documentada como Qwen 2.5 0.5B Instruct, lo que facilita su integración y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y arabe (segun model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Atum 1 se basa en la arquitectura Qwen2, un transformer decoder-only, y parte del modelo preentrenado y ajustado Qwen 2.5 0.5B Instruct. Sobre esta base se aplicó un ajuste fino con LoRA (Low-Rank Adaptation) utilizando 250 ejemplos curados, y posteriormente se fusionaron los pesos adaptadores en el modelo final.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación principal declarada por el autor es el enfoque en respuestas cortas y directas, junto con una actitud honesta respecto a lo que el modelo no puede verificar, orientado a la aplicación Semi AI.

## Capacidades

- Generación de texto en inglés y árabe.
- Respuestas cortas y directas, optimizadas para un estilo conversacional breve.
- Comportamiento declarado de honestidad sobre limitaciones ("honest about what it cannot check").
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de información sobre capacidades de visión, audio, modo de razonamiento (thinking) u otras modalidades.
- No se dispone de información sobre capacidades específicas de código o matemáticas más allá de las heredadas de Qwen 2.5 0.5B Instruct.

## Casos de uso

- Asistente conversacional breve en la aplicación Semi AI: el modelo está entrenado explícitamente para dar respuestas cortas y directas, lo que lo hace adecuado para interfaces de chat donde se prioriza la concisión sobre la exhaustividad.
- Atención al cliente en inglés y árabe: al soportar ambos idiomas, puede gestionar consultas simples en entornos bilingües, con la ventaja de que el modelo declara ser honesto cuando no puede verificar una respuesta.
- Despliegue en dispositivos con recursos limitados: con 0,5B de parámetros y pesos en safetensors, el modelo puede ejecutarse en hardware modesto, incluyendo GPUs de consumo o entornos edge.
- Prototipado rápido de asistentes especializados: al estar basado en Qwen 2.5 0.5B Instruct y ajustado con LoRA, sirve como punto de partida para experimentar con ajustes finos adicionales sobre un dominio concreto.
- Filtrado o clasificación de consultas simples: su tamaño reducido permite usarlo como primer nivel en pipelines donde se necesita una respuesta rápida antes de derivar a un modelo mayor.
- Evaluación de técnicas de ajuste fino con LoRA: el modelo documenta un caso concreto de 250 ejemplos curados, lo que lo convierte en una referencia para estudiar el impacto de ajustes finos pequeños en modelos de 0,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 494 millones de parámetros, en fp16 se estiman aproximadamente 1 GB de pesos, y en cuantización de 4 bits alrededor de 0,3-0,5 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4070 o superiores, así como con Apple Silicon.
- Cabe en GPU de consumo: sí, por su tamaño de 0,5B de parámetros, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser safetensors con arquitectura Qwen2, es compatible con frameworks como transformers, vLLM, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión), aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atum 1 (Semi AI) | 494.032.768 | no disponible | no disponible | Hugging Face (kemet-ai/atum-1-0.5b) |
| Qwen 2.5 0.5B Instruct | ~0,5B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica de Qwen) | Hugging Face (Qwen) |
| SmolLM2 360M Instruct | ~360M | no disponible en esta ficha | Apache 2.0 (segun documentacion publica) | Hugging Face (HuggingFaceTB) |

Nota: los datos de Qwen 2.5 0.5B Instruct y SmolLM2 360M Instruct provienen de conocimiento general y no de la información proporcionada en esta búsqueda; se incluyen como referencia comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen 2.5 0.5B Instruct, hereda los sesgos de su modelo base, pero no se documentan específicamente.
- Riesgo de alucinación: el modelo declara ser "honesto sobre lo que no puede verificar", pero no se aportan métricas de evaluación que cuantifiquen su tasa de alucinación.
- Limitaciones de contexto o idioma: solo se declaran inglés y árabe; no se especifica la longitud de contexto soportada.
- Restricciones de licencia para uso comercial: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido.
- Caveats para producción: el ajuste se realizó sobre solo 250 ejemplos curados, lo que limita la generalización fuera del dominio de la aplicación Semi AI; no hay benchmarks publicados que respalden su rendimiento; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kemet-ai/atum-1-0.5b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
