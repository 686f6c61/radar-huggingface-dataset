# Akdenizz/Marti-1-Nano-Base

## Resumen

Martı 1 Nano Base es un modelo de lenguaje fundacional de 242,26 millones de parámetros orientado al turco, desarrollado por Akdenizz y entrenado desde cero sobre aproximadamente 3.000 millones de tokens en turco. Emplea la arquitectura Qwen3ForCausalLM con `tie_word_embeddings=False` y un tokenizador BPE propio de 40.960 entradas diseñado específicamente para turco, con una fertilidad de 1,35 tokens por palabra.

El modelo se distribuye como base pretrained, sin ajuste por instrucciones ni alineamiento de seguridad, pensado para completado de texto y como punto de partida para SFT. Su relevancia radica en que demuestra que un modelo pequeño entrenado con un tokenizador nativo de turco y optimización híbrida Muon + AdamW puede superar en tareas gramaticales y de comprensión del turco a modelos multilingües de tamaño similar o mayor, como SmolLM2-360M o Qwen2.5-0.5B, con una ventana de contexto de 4.096 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, `tie_word_embeddings=False`) |
| Parámetros totales | 242,26 M (bfloat16) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (extensión progresiva en 3 fases: 1.024 → 2.048 → 4.096) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el autor muestra ejemplos en float16 y float32) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal denso con embeddings de entrada y salida no atados (`tie_word_embeddings=False`). El tokenizador es un BPE propio de 40.960 tokens entrenado para turco, con una fertilidad de 1,35 tokens por palabra, aproximadamente 2,9 veces más compacto que el de SmolLM2 (3,88) y 1,7 veces más que el de Qwen2.5 (2,35).

El entrenamiento se realizó desde cero sobre unos 3.000 millones de tokens en turco, en 22.880 pasos con un lote efectivo de 131.072 tokens por paso. Se utilizó un optimizador híbrido Muon + AdamW y un schedule de learning rate WSD (Warmup-Stable-Decay). La ventana de contexto se extendió de forma progresiva en tres fases (1.024 → 2.048 → 4.096 tokens). La pérdida de validación final fue de 2,4284, con una perplejidad de 11,34. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación y completado de texto en turco.
- Comprensión gramatical y morfológica del turco, con buen rendimiento en tareas de BLiMP turco (multiblimp_tur).
- Razonamiento básico y respuesta a preguntas de opción múltiple en turco (evaluado en turkishmmlu, xcopa_tr, xnli_tr).
- Base para ajuste supervisado (SFT) y desarrollo de modelos instruct o de agentes.
- No dispone de tool calling ni function calling de serie (el roadmap del autor lo sitúa en la futura versión Instruct/Agent).
- No dispone de modo de razonamiento explícito, visión, audio ni capacidades multimodales.
- Soporte multilingüe limitado al turco; no se documenta entrenamiento en otros idiomas.

## Casos de uso

- Completado de texto en turco para aplicaciones editoriales: el modelo puede generar continuaciones coherentes de párrafos o artículos en turco gracias a su tokenizador específico y a su ventana de 4.096 tokens.
- Punto de partida para SFT en dominios concretos: al ser un modelo base sin alineamiento, es adecuado para ajuste supervisado con datos propios de atención al cliente, documentación técnica o contenido legal en turco.
- Investigación sobre tokenización y eficiencia lingüística: su fertilidad de 1,35 tokens por palabra lo convierte en referencia para estudiar el impacto de tokenizadores nativos en modelos pequeños.
- Evaluación de arquitecturas y optimizadores en modelos pequeños: el uso de Muon + AdamW y WSD lo hace útil como caso reproducible para experimentos de entrenamiento.
- Prototipado de asistentes de escritura en turco: puede emplearse como base para sistemas de autocompletado o sugerencia de frases en herramientas de escritura.
- Clasificación y análisis de texto turco mediante fine-tuning: su rendimiento en xnli_tr y multiblimp_tur sugiere utilidad como encoder-base para tareas de comprensión en turco tras ajuste.
- Educación e investigación académica: modelo pequeño (242 M) entrenado desde cero, reproducible en GPU de consumo, adecuado para experimentos docentes sobre entrenamiento de LLM.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness, 0-shot, float16, GPU T4. Los resultados brutos están en la carpeta `eval_results/` del repositorio.

| Modelo | Params | Fertilidad (↓) | multiblimp_tur (acc_norm) | xcopa_tr | xnli_tr | include_tr | belebele_tr | turkishmmlu | global_piqa_tr |
|---|---|---|---|---|---|---|---|---|---|
| Martı 1 Nano Base | 242M | 1,35 | 75,37 (acc: 87,20) | 57,40 | 41,73 | 28,83 | 25,78 | 21,89 | 21,36 |
| SmolLM2-135M | 135M | 3,88 | 49,94 | 53,20 | 33,49 | 21,35 | 23,11 | 18,22 | 16,50 |
| SmolLM2-360M | 360M | 3,88 | 54,88 | 53,60 | 33,61 | 23,36 | 23,67 | 17,33 | 19,42 |
| Qwen2.5-0.5B | 494M | 2,35 | 56,72 | 55,00 | 37,31 | 33,03 | 29,67 | 17,89 | 18,45 |

Martı 1 Nano Base supera a Qwen2.5-0.5B en multiblimp_tur por 18,65 puntos (acc_norm) y a SmolLM2-360M por 20,49 puntos. En include_tr y belebele_tr queda por debajo de Qwen2.5-0.5B.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,5 GB para los pesos (242 M × 2 bytes) más overhead de activaciones y caché KV; en float32, alrededor de 1 GB. El tamaño del repositorio en el Hub es de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor ejecuta la evaluación en una NVIDIA T4.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) y también en CPU con float32.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan conversiones a GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque lingüístico | Rendimiento destacado |
|---|---|---|---|---|---|
| Martı 1 Nano Base | 242M | 4.096 | MIT | Turco nativo (tokenizador propio) | multiblimp_tur 75,37; fertilidad 1,35 |
| SmolLM2-360M | 360M | No disponible | No disponible | Multilingüe general | multiblimp_tur 54,88; fertilidad 3,88 |
| Qwen2.5-0.5B | 494M | No disponible | No disponible | Multilingüe (incluye turco) | include_tr 33,03; belebele_tr 29,67 |

Martı 1 Nano Base es el más pequeño de los tres y el único con tokenizador específico de turco, lo que explica su ventaja en tareas gramaticales turcas. Qwen2.5-0.5B mantiene ventaja en tareas de conocimiento general y lectura comprensiva en turco (include_tr, belebele_tr), probablemente por su mayor tamaño y volumen de entrenamiento multilingüe.

## Limitaciones y advertencias

- Alucinación factual: con 242 M de parámetros y ~3.000 M de tokens de entrenamiento, el modelo puede fabricar fechas, cifras y datos enciclopédicos aunque genere turco fluido.
- Modelo solo base: no ha recibido ajuste por instrucciones ni alineamiento de seguridad; no debe usarse directamente como chatbot.
- Cobertura temática limitada: el preentrenamiento se centró en texto general en turco, no en repositorios de código ni en datasets matemáticos intensivos.
- Idioma único: solo se documenta turco; el rendimiento en otros idiomas no está evaluado y previsiblemente será deficiente.
- Contexto moderado: 4.096 tokens, insuficiente para tareas de contexto largo.
- Licencia MIT: permite uso comercial, pero al no haber alineamiento de seguridad, el despliegue en producción requiere filtros y evaluación propios.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni cuantizadas oficiales, lo que limita el despliegue en entornos sin transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akdenizz/Marti-1-Nano-Base
- Resultados de evaluación: carpeta `eval_results/` dentro del repositorio del modelo
- Reproducción de benchmarks: comando `lm_eval` documentado en la model card
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
