# FataLabs/Morgana-Base

## Resumen

Morgana-Base es un modelo de lenguaje decoder-only de tipo Llama, entrenado desde inicialización aleatoria por Fata Research Labs (FataLabs) y publicado como pesos abiertos bajo licencia Apache 2.0. Con aproximadamente 109,5 millones de parámetros, tamaño oculto de 768, 12 capas, 12 cabezas de atención y un vocabulario BPE de 32.000 tokens, se posiciona como un modelo base pequeno orientado a experimentación e investigación más que a producción como asistente.

El modelo fue entrenado sobre unos 2.000 millones de tokens con una mezcla aproximada del 50 % en inglés, 30 % en mandarín y 20 % en código, usando 2 GPU Tesla T4 en Kaggle en tres iteraciones documentadas. No tiene ajuste por instrucciones ni ajuste de seguridad: es un modelo base que predice continuaciones de texto y no debe desplegarse como chatbot sin evaluación y salvaguardas propias.

Su relevancia actual radica en la transparencia del proceso: la model card documenta curvas de perplejidad por iteración, una sonda de memorización con umbrales fijados antes de la ejecución y la atribución de licencias de cada fuente de datos, lo que lo convierte en un caso útil para estudiar entrenamiento reproducible a baja escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 109.529.856 (~109,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) y mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 438.131.648 bytes) |

## Arquitectura y entrenamiento

Morgana-Base es un transformer decoder-only de estilo Llama con hidden size 768, 12 capas, 12 cabezas de atención y vocabulario de 32.000 tokens BPE. Los pesos finales corresponden al paso de entrenamiento 7.630 y se publican en float32 dentro de un único archivo `model.safetensors` de unos 438 MB. No se documentan innovaciones como decodificación especulativa, atención lineal ni mezcla de expertos.

El entrenamiento partió de inicialización aleatoria sobre 2 GPU Tesla T4 en Kaggle y se organizó en tres iteraciones con evaluación intermedia. La iteración 1 cubrió 0,862 mil millones de tokens en inglés y mandarín (perplejidad en held-out: 25,94 en inglés y 125,96 en mandarín) y, al fallar las preguntas factuales en few-shot, se reanudó añadiendo datos de código. La iteración 2 llegó a 1,674 mil millones de tokens (perplejidad 22,52 en inglés, 106,48 en mandarín y 1,88 en código); la iteración 3 alcanzó 2.000.158.720 tokens con perplejidad de log en el paso 7.000 de 21,92 en inglés, 102,11 en mandarín y 1,86 en código. La evaluación final con muestra pequena (n=16) dio 20,70 en inglés, 151,58 en mandarín y 1,59 en código. La mezcla de datos fue aproximadamente 50 % inglés (FineWeb-Edu y PG-19), 30 % mandarín (HPLT v2.0 `zho_Hans`) y 20 % código (StarCoderData), con una pequena porción semilla sintética generada con GLM-4.7-Flash. No hubo RLHF ni DPO.

## Capacidades

- Generación de texto por continuación autoregresiva en inglés y mandarín.
- Predicción de código, con perplejidad baja en código (1,59 en la evaluación final), aunque el propio autor advierte que esto se debe en parte a la alta repetitividad del código y no constituye evidencia de buena generación.
- Razonamiento y conocimiento factual muy limitados: en few-shot, el modelo respondió correctamente a la capital de Francia ("Paris") pero no a la capital de Japón ("Tokyo"), y en formato Q/A puede copiar una respuesta previa ("Seoul").
- No soporta tool calling ni function calling.
- No soporta comportamiento de agente ni razonamiento multi-paso.
- No dispone de modo de pensamiento, visión ni audio.
- No tiene ajuste por instrucciones ni ajuste de seguridad.

## Casos de uso

- Investigación sobre entrenamiento de modelos desde cero: el modelo sirve como referencia reproducible para estudiar la evolución de la perplejidad por iteración y el efecto de añadir datos de código a un corpus bilingüe.
- Experimentos de tokenización BPE: con vocabulario de 32.000 tokens y tokenizador publicado (`tokenizer.json`, `vocab.json`, `merges.txt`), es adecuado para comparar tokenizadores en corpus inglés, mandarín y código.
- Evaluación de memorización y privacidad: la sonda de memorización documentada (120 prompts, semilla fija 20261213, continuaciones greedy de 50 tokens) puede replicarse para validar metodologías de detección de reproducción literal.
- Fine-tuning de bajo coste en una sola GPU: con ~109,5 M de parámetros y pesos en float32, cabe en GPU de consumo para ajuste supervisado o LoRA sobre tareas concretas de dominio.
- Estudio de sesgos y seguridad en modelos base: al no tener ajuste de seguridad, permite medir el comportamiento crudo de un modelo pequeno ante prompts dañinos (el autor reporta repetición de prompt y texto repetitivo, no instrucciones accionables).
- Benchmark de infraestructura de inferencia: útil para probar pipelines con `transformers` y text-generation-inference en un modelo de huella reducida antes de escalar a modelos mayores.
- Generación de continuaciones de texto en inglés para tareas de completado de bajo riesgo, siempre con revisión humana y sin uso como fuente de hechos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las perplejidades reportadas por el autor:

| Metrica | Iteracion 1 | Iteracion 2 | Iteracion 3 (paso 7.000) | Evaluacion final (n=16) |
|---|---|---|---|---|
| Perplejidad inglés | 25,94 | 22,52 | 21,92 | 20,70 |
| Perplejidad mandarín | 125,96 | 106,48 | 102,11 | 151,58 |
| Perplejidad código | no disponible | 1,88 | 1,86 | 1,59 |
| Tokens acumulados | 0,862 B | 1,674 B | 2,000 B | 2,000 B |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,44 GB de pesos más overhead de activaciones y KV cache; el repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento se realizó en 2x Tesla T4.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria suficiente, dado el tamano reducido.
- Opciones de despliegue: `transformers` (soporte oficial), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles. No se documentan pesos GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Morgana-Base | ~109,5 M | 2.048 | en, zh | Apache 2.0 | Modelo base sin instrucciones; perplejidad final 20,70 en inglés |
| GPT-2 small | 124 M | 1.024 | en | MIT | Referencia histórica de modelo base pequeno; sin datos comparativos directos publicados aquí |
| SmolLM-135M | 135 M | 2.048 | en (principalmente) | Apache 2.0 | Alternativa moderna de tamano similar; no se dispone de comparación de benchmarks en esta ficha |
| Qwen2.5-0.5B | ~494 M | 32.768 | multilingüe | Apache 2.0 | Varias veces mayor; contexto y cobertura lingüística superiores |

La comparación cuantitativa con estos modelos no está disponible en la información proporcionada; los datos de GPT-2 small, SmolLM-135M y Qwen2.5-0.5B son referencia general de categoria y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Recuerdo factual en few-shot muy debil: la capital de Japón no se responde correctamente y en formato Q/A el modelo puede copiar una respuesta anterior ("Seoul").
- El mandarín es sustancialmente peor que el inglés, con perplejidades de 102-151 frente a 21-26 en inglés.
- La perplejidad baja en código (1,59) no implica buena generación de código; el autor lo atribuye a la repetitividad del corpus.
- Sin ajuste por instrucciones, sin comportamiento de chat y sin ajuste de seguridad; no debe desplegarse como asistente sin evaluación y salvaguardas propias.
- Riesgo de reproducción literal de texto duplicado o muy repetitivo: la sonda de memorización encontró casos de 49/50 y 50/50 tokens coincidentes en muestras de mandarín (marcas de tiempo de foro y avisos de copyright) y valores altos en código estructurado repetitivo.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia Apache 2.0 para los pesos y archivos de FataLabs, pero los datos de terceros (FineWeb-Edu con ODC-BY 1.0, PG-19, HPLT v2.0, StarCoderData bajo BigCode Terms of Use) conservan sus propias condiciones, incluida la opción de opt-out/takedown.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de adopción comunitaria ni mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/FataLabs/Morgana-Base
- Perfil de FataLabs: https://huggingface.co/Fata-Labs
- Perfil de Longu Xi (pesos): https://huggingface.co/Longu
- Perfil de Gabriel-FataLabs (tokenizador y model card): https://huggingface.co/Gabriel-FataLabs
