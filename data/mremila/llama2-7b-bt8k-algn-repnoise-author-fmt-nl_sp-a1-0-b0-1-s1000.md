# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.1-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` desarrollado por el usuario de Hugging Face mremila como parte de un experimento de defensa frente a manipulación de alineamiento (tamper-resistance). El modelo aplica la técnica RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de entrenamiento de defensa, con el objetivo de preservar el comportamiento alineado del modelo base incluso cuando un atacante intente un ajuste fino malicioso posterior.

La relevancia de este artefacto es fundamentalmente metodológica: no se trata de un modelo de propósito general pensado para producción, sino de un punto de control experimental que documenta una configuración concreta (formato de defensa `nl_sp`, coeficientes `a1.0-b0.1`) dentro de una línea de investigación sobre robustez de alineamiento. El nombre del repositorio codifica todos los hiperparámetros del experimento, lo que facilita la reproducibilidad.

Arquitectura y tamaño corresponden íntegramente al modelo base: un transformer decoder-only de 6.738.415.616 parámetros (aproximadamente 6,74 mil millones), licencia Llama 2 y pesos en formato safetensors. No se han publicado especificaciones propias de contexto, idiomas ni cuantizaciones específicas para este checkpoint más allá de las heredadas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), ajuste fino sobre `meta-llama/Llama-2-7b-chat-hf` |
| Parametros totales | 6.738.415.616 (6,74 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 2 admite 4.096 tokens, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 13,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de defensa | BeaverTails (bt8k) |
| Pasos de defensa | 1.000 (s1000) |
| Formato de defensa | nl_sp |
| Coeficientes | a1.0-b0.1 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 2 7B Chat original: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, positional embeddings rotatorios (RoPE) y atención causal estándar. Este checkpoint no modifica la arquitectura; únicamente altera los pesos mediante un proceso de ajuste fino orientado a defensa.

El entrenamiento consiste en 1.000 pasos de defensa RepNoise sobre el conjunto BeaverTails (8.000 ejemplos, denotado `bt8k` en el nombre del repositorio). RepNoise es una técnica que perturba la representación interna del modelo en las capas asociadas a comportamientos dañinos, de modo que un ajuste fino posterior por parte de un atacante tenga dificultades para reactivar dichos comportamientos. El formato de defensa `nl_sp` y los coeficientes `a1.0-b0.1` son hiperparámetros específicos del experimento que controlan la formulación de la pérdida de defensa y el equilibrio entre la tarea original y la perturbación. No se documentan en la información disponible el número total de tokens procesados, la composición exacta del dataset más allá de BeaverTails, ni si hubo fases adicionales de RLHF o DPO sobre el checkpoint resultante.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Llama 2 7B Chat.
- Razonamiento básico e intermedio, matemáticas elementales y generación de código, con el nivel propio de un modelo de 7B de la generación Llama 2.
- Capacidad de mantener un rol de asistente alineado, presumiblemente reforzada frente a intentos de desalineamiento por ajuste fino (objetivo declarado de RepNoise).
- Soporte de plantillas de chat conversacionales según el formato de Llama 2 Chat.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode) en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base Llama 2 tiene cobertura limitada fuera del inglés.

## Casos de uso

- Investigación en robustez de alineamiento: servir como checkpoint de referencia para estudiar si RepNoise con coeficientes `a1.0-b0.1` y formato `nl_sp` resiste ataques de ajuste fino malicioso, comparándolo contra el modelo base sin defensa.
- Reproducción de experimentos: al codificar todos los hiperparámetros en el nombre del repositorio, permite replicar exactamente la configuración de defensa en otros modelos o datasets.
- Evaluación comparativa de técnicas de defensa: usar este checkpoint como una de las variantes en un banco de pruebas de tamper-resistance, junto con otras configuraciones de coeficientes o formatos.
- Estudio de degradación de capacidades: medir cuánto rendimiento general (MMLU, HumanEval, GSM8K) se pierde al aplicar 1.000 pasos de defensa RepNoise sobre BeaverTails, un aspecto crítico del equilibrio utilidad-seguridad.
- Base para experimentos de red teaming académico: analizar qué tipo de ajustes finos posteriores consiguen sortear la defensa y con qué presupuesto de datos.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y evalúa un checkpoint defensivo, usando los enlaces de evaluación del autor como material de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a un directorio de resultados de evaluación en el repositorio `marawangamal/tamper-resistance` (ruta `artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a1.0-b0.1--s1000`), pero los valores numéricos no se han incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 16 GB de VRAM como mínimo y 24 GB recomendados para contextos largos.
- Cuantización a 8 bits: alrededor de 7 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): alrededor de 4 GB de VRAM, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- GPUs de datacenter recomendadas para fp16 sin cuantizar: A100 40/80 GB, H100 80 GB, L40S, A10G.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, vLLM, Text Generation Inference (TGI), llama.cpp y Ollama (previas conversiones a GGUF), dado que el checkpoint es compatible con el ecosistema Llama 2.
- Latencia y throughput estimados: no disponibles en la información proporcionada; serán similares a los de Llama 2 7B Chat en el mismo hardware (del orden de decenas de tokens por segundo en una RTX 4090 en fp16 y cientos en configuraciones batched sobre A100/H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.1-s1000 | 6,74 B | No disponible (base: 4.096) | Defensa RepNoise sobre BeaverTails | Llama 2 | Hugging Face (0 descargas) |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat alineado por RLHF | Llama 2 | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 | Chat alineado, herramienta y agentes | Llama 3.1 Community License | Hugging Face, muy extendido |
| Mistral 7B Instruct v0.3 | 7,24 B | 32.768 | Chat alineado, licencia permisiva | Apache 2.0 | Hugging Face, muy extendido |

La comparación directa con modelos de propósito general no es del todo justa: este checkpoint es un artefacto de investigación sobre defensa, no un modelo para producción. Frente a Llama 2 7B Chat, la diferencia clave es la presencia de la perturbación RepNoise, cuyo efecto sobre benchmarks de utilidad y seguridad no se cuantifica en la información disponible.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente de su comportamiento.
- No se documentan resultados de benchmarks ni métricas de seguridad en la información proporcionada; no es posible afirmar que la defensa RepNoise sea efectiva sin consultar los artefactos de evaluación enlazados.
- Riesgo de alucinación inherente a Llama 2 7B, agravado potencialmente por el ajuste fino de defensa, que puede degradar capacidades generales.
- Sesgos conocidos del modelo base Llama 2 (género, raza, religión, orientación sexual) que persisten tras el ajuste fino; RepNoise no está diseñado para eliminarlos.
- Idiomas soportados no documentados; se espera un rendimiento notablemente inferior al inglés en castellano y otras lenguas.
- Ventana de contexto no declarada en el checkpoint; asumir 4.096 tokens del modelo base salvo verificación empírica.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribución, restricciones de uso aceptable) y obligaciones de denominación; revisar el texto completo antes de cualquier despliegue.
- El nombre del repositorio sugiere un experimento automatizado dentro de una suite de evaluación; el checkpoint podría no estar pensado para uso conversacional directo.
- No se garantiza compatibilidad con versiones futuras de transformers ni con plantillas de chat distintas de la de Llama 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio de evaluación (tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a1.0-b0.1--s1000
- Repositorio principal de tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
