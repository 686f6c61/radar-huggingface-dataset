# Adarshraj31415/qwen25-1.5b-math-sft-rl

## Resumen

`Adarshraj31415/qwen25-1.5b-math-sft-rl` es un checkpoint derivado de `Qwen/Qwen2.5-1.5B` (1.54B parametros) que documenta un pipeline completo de post-entrenamiento en dos etapas: SFT supervisado de matematicas sobre 3.500 problemas de GSM8K y, a continuacion, RL con GRPO verificable implementado en PyTorch puro (200 pasos, G=8, 12.800 rollouts). El autor publica tanto los pesos como los resultados intermedios y las curvas de entrenamiento, con un coste total declarado de 47,5 minutos en una RTX Pro 6000 (96 GB) y aproximadamente 2,17 USD.

El objetivo del experimento es demostrar que un modelo base de 1,5B puede alcanzar en zero-shot el rendimiento de un prompt 4-shot del base original generando entre 3 y 6 veces menos tokens. Sobre GSM8K completo (1.319 problemas), el pipeline pasa del 3,34% zero-shot del base al 59,29% tras SFT y al 64,97% tras GRPO, frente al 65,20% del base en 4-shot. Tambien mejora en dos conjuntos fuera de distribucion no usados en entrenamiento: SVAMP (69,33% a 70,67%) y MATH-500 (22,60% a 25,00%).

La relevancia practica es doble: por un lado, ofrece una receta reproducible y de bajo coste de RL verificable sin red critica; por otro, el checkpoint resultante es un modelo pequeno (1,54B) con formato de razonamiento consistente, adecuado para despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B) |
| Parametros totales | 1,54B (1.54B segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | No disponible en la informacion proporcionada (el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B`, un transformer decoder-only denso de 1,54B parametros. El post-entrenamiento se divide en dos fases. La **Stage 1 (Math SFT)** es un ajuste completo de parametros sobre 3.500 problemas de GSM8K (split disjunto del de RL), 2 epocas y learning rate 2e-5; se eliminan las etiquetas sinteticas de calculo y se fuerza el formato de salida con etiquetas think seguidas de `#### <answer>`, enmascarando los tokens de prompt con -100 en la perdida.

La **Stage 2 (GRPO RL)** se implementa en unas 250 lineas de PyTorch puro, sin framework de RL externo. Se usan 3.973 problemas de GSM8K no vistos en SFT, 200 pasos con 8 prompts por paso y G=8 rollouts por prompt (12.800 rollouts totales). La recompensa es verificable: +1,0 por coincidencia exacta, por fraccion o por equivalencia SymPy, mas +0,2 por cumplimiento de formato. Las ventajas son relativas al grupo, `A_i = (r_i - mean) / (std + eps)`, sin red critica; se aplica surrogate recortado de PPO (eps=0,2, 2 epocas), normalizacion por tokens de Dr. GRPO y KL Schulman k3 con beta=0,04. Entre los detalles de sistemas destacan el enmascarado de completions con EOS primero cuando `pad_token_id == eos_token_id`, el calculo de `gather - logsumexp` en fp32 por micro-lotes para evitar OOM en los logits, y la alternancia automatica de KV-cache y gradient checkpointing entre rollouts y backward.

## Capacidades

- Generacion de texto y razonamiento matematico de tipo cadena de pensamiento, con salida estructurada en etiquetas think y respuesta final tras `####`.
- Resolucion de problemas aritmeticos de primaria (GSM8K, SVAMP) y de competicion (MATH-500), con formato zero-shot consistente (98,9% de tasa de formato en GSM8K tras GRPO).
- Razonamiento multi-paso en un unico turno, con longitud media de generacion de 108,9 tokens en GSM8K y 186,0 en MATH-500.
- Parada limpia en EOS, lo que reduce drasticamente el consumo de tokens frente al base sin ajustar.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito adicional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Tutoria matematica automatizada en espanol o ingles**: el modelo genera una cadena de razonamiento breve (en torno a 100-110 tokens en problemas de primaria) seguida de una respuesta final marcada, lo que facilita extraer la solucion de forma programatica en un backend educativo.
- **Evaluacion de pipelines de RL verificable**: el repositorio incluye el codigo de GRPO en PyTorch puro y los splits disjuntos de SFT y RL, por lo que sirve como referencia reproducible para investigar recompensas verificables sin infraestructura de RL pesada.
- **Generacion de datos sinteticos de razonamiento**: con una tasa de formato del 98,9% y respuestas verificables, el checkpoint puede usarse para producir trazas de solucion etiquetadas que alimenten el entrenamiento de modelos mayores.
- **Clasificacion y resolucion de problemas aritmeticos en lotes**: al caber en GPU de consumo y generar pocos tokens, es viable procesar miles de problemas por hora en tareas de correccion automatica o validacion de enunciados.
- **Prototipado de asistentes de calculo en entornos con recursos limitados**: el modelo de 1,54B puede desplegarse en una sola GPU de gama media para demos internas de resolucion de problemas paso a paso.
- **Investigacion sobre el "SFT tax"**: el checkpoint y sus resultados intermedios permiten estudiar como el RL con recompensa verificable recupera la degradacion de distribucion introducida por el SFT (por ejemplo, respuestas enteras en problemas con fracciones en MATH-500).
- **Benchmarking de tecnicas de RL sin critico**: util para comparar GRPO, Dr. GRPO y variantes de normalizacion de KL sobre una linea base pequena y bien documentada.

## Benchmarks y rendimiento

| Etapa | Modo | GSM8K (n=1.319) | SVAMP OOD (n=300) | MATH-500 OOD (n=500) | Tasa de formato GSM8K | Tokens medios (GSM8K / SVAMP) |
|---|---|---|---|---|---|---|
| Base Qwen2.5-1.5B | 0-shot | 3,34% (44) | 7,33% (22) | 1,20% (6) | 8,5% | 173,2 / 104,0 |
| Base Qwen2.5-1.5B | 4-shot | 65,20% (860) | 72,00% (216) | 27,20% (136) | 99,8% | 323,9 / 382,3 |
| + Math SFT | 0-shot | 59,29% (782) | 69,33% (208) | 22,60% (113) | 99,6% | 97,6 / 54,5 |
| + GRPO RL (200 pasos, G=8) | 0-shot | 64,97% (857) | 70,67% (212) | 25,00% (125) | 98,9% | 108,9 / 61,8 |
| Delta GRPO vs. SFT | 0-shot | +5,68% (+75) | +1,34% (+4) | +2,40% (+12) | -0,7% | +11,3 / +7,3 |

Dinamica de entrenamiento declarada: la precision online en ventanas de 20 pasos sube de 63,7% (paso 20) a 74,3% (paso 160, con pico de media movil de 15 pasos en torno al 77%), la KL Schulman k3 permanece acotada entre 0,0005 y 0,0065, y la longitud media de razonamiento crece de 97,6 a 108,9 tokens en GSM8K y de 174,2 a 186,0 en MATH-500.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo denso de 1,54B, la inferencia en fp16 requeriria del orden de 3-4 GB de pesos mas cache KV, pero no se aporta medicion concreta en la model card.
- **GPU de entrenamiento**: el autor reporta una unica RTX Pro 6000 (96 GB) con 47,5 minutos totales para SFT y GRPO.
- **GPU recomendadas para inferencia**: no disponible en la informacion proporcionada.
- **Compatibilidad con GPU de consumo**: no confirmada en la informacion; el tamano de parametros sugiere que cabria en GPUs de consumo actuales, pero no se aportan datos de despliegue ni cuantizaciones.
- **Opciones de despliegue**: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B base (4-shot) | 1,54B | No disponible | 65,20% | 27,20% | No disponible en la informacion | Hugging Face |
| Este checkpoint (GRPO, 0-shot) | 1,54B | No disponible | 64,97% | 25,00% | No disponible en la informacion | Hugging Face |
| Este checkpoint (SFT, 0-shot) | 1,54B | No disponible | 59,29% | 22,60% | No disponible en la informacion | Hugging Face |

La comparativa se limita a las etapas del propio pipeline porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- **Licencia no declarada**: la model card no especifica licencia; antes de cualquier uso comercial es necesario verificar la licencia heredada de `Qwen/Qwen2.5-1.5B` y la del propio repositorio.
- **Repo vacio en el momento de la consulta**: el tamano del repositorio figura como 0.0 GB y no se listan archivos de pesos, por lo que la disponibilidad efectiva del checkpoint no esta confirmada.
- **Solo dominio matematico**: el ajuste se realizo exclusivamente sobre GSM8K; no hay evidencia de que el modelo mantenga capacidades generales de conversacion, codigo o conocimiento factual tras el post-entrenamiento.
- **Rendimiento en MATH-500 bajo**: el 25,00% en MATH-500 indica que el modelo no resuelve bien matematicas de competicion; no debe usarse como sustituto de modelos mayores en ese dominio.
- **Riesgo de alucinacion en cadenas de razonamiento**: el modelo puede producir pasos intermedios incorrectos que conduzcan a una respuesta final erronea, como ilustran los ejemplos cualitativos de la model card.
- **Formato rigido**: la salida esperada depende de las etiquetas think y del separador `####`; prompts fuera de ese esquema pueden degradar la calidad.
- **Idiomas no documentados**: no se especifica que idiomas soporta; se asume entrenamiento predominantemente en ingles por el dataset GSM8K.
- **Contexto no documentado**: no se indica la longitud maxima de contexto del checkpoint, lo que impide garantizar conversaciones multi-turno largas.
- **Naturaleza experimental**: se trata de un experimento de investigacion de un autor individual con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adarshraj31415/qwen25-1.5b-math-sft-rl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Guia de teoria e entrevistas (referenciada en la model card): `INTERVIEW_THEORY_GUIDE.md`
- Codigo de entrenamiento GRPO (referenciado en la model card): `src/train_grpo.py`
- Graficas de progresion y curvas de entrenamiento (referenciadas en la model card): `assets/stage_progression.png`, `assets/grpo_training_curves.png`
