# Akdenizz/Marti-1-Nano-Base

## Resumen

Martı 1 Nano Base es un modelo de lenguaje de 242 millones de parámetros desarrollado por Akdenizz, entrenado desde cero específicamente para turco. Se trata de un modelo base (pretrained), no ajustado para instrucciones, pensado como fundamento para fine-tuning supervisado (SFT) y para tareas de completado de texto. Su rasgo diferencial es un tokenizador BPE turco personalizado de 40.960 entradas, con una fertilidad de 1,35 tokens por palabra, muy por debajo de la de modelos multilingües comparables.

La arquitectura sigue la clase `Qwen3ForCausalLM` con `tie_word_embeddings=False`, una ventana de contexto de 4096 tokens y entrenamiento sobre aproximadamente 3.000 millones de tokens en turco. Emplea un optimizador híbrido Muon + AdamW y un schedule de learning rate WSD (warmup-stable-decay), con extensión progresiva de contexto en tres fases (1024 → 2048 → 4096).

Es relevante porque demuestra que un modelo de menos de 250M de parámetros, con un tokenizador adaptado al idioma, puede superar a modelos multilingües más grandes en tareas de gramática y comprensión del turco, con licencia MIT y un coste de inferencia muy bajo. El modelo se publica con los resultados crudos de evaluación para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, `tie_word_embeddings=False`) |
| Parametros totales | 242.261.760 (242,26M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (extension progresiva 1024 → 2048 → 4096) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; admite cuantizacion estandar via transformers/llama.cpp, no documentada por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo causal con la implementacion `Qwen3ForCausalLM` y embeddings de entrada y salida no atados (`tie_word_embeddings=False`), lo que incrementa el recuento de parametros respecto a variantes con pesos atados. El tokenizador es un BPE entrenado especificamente sobre turco con un vocabulario de 40.960 entradas y una fertilidad de 1,35 tokens por palabra, lo que reduce la longitud efectiva de las secuencias y mejora la eficiencia computacional frente a tokenizadores multilingües.

El entrenamiento se realizo desde cero sobre aproximadamente 3.000 millones de tokens en turco, en 22.880 pasos con un tamano de lote de 131.072 tokens por paso. Se utilizo un optimizador hibrido Muon + AdamW junto con un schedule de learning rate WSD (warmup-stable-decay). La ventana de contexto se extendio en tres fases progresivas (1024, 2048 y 4096 tokens). La perdida de validacion final fue de 2,4284, con una perplejidad de 11,34. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion y completado de texto en turco con fluidez gramatical.
- Razonamiento linguistico basico y resolucion de tareas de comprension lectora en turco.
- Base para fine-tuning supervisado (SFT) en tareas e instrucciones en turco.
- Capacidades multilingues limitadas al turco; no se documenta soporte de otros idiomas.
- No incluye tool calling ni function calling de forma nativa.
- No incluye modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision ni audio.
- No esta ajustado para seguir instrucciones ni para conversacion multi-turno.

## Casos de uso

- Fine-tuning para clasificacion de texto en turco: el modelo sirve como encoder-decoder base para tareas de analisis de sentimiento o categorizacion, aprovechando su tokenizador compacto para reducir costes de secuencia.
- Generacion de texto asistida en turco: completado de parrafos, resumenes o redaccion de borradores donde se requiera un modelo ligero y rapido en CPU o GPU de gama baja.
- Base para un modelo instructivo en turco: punto de partida para SFT con datos de instrucciones, tal como indica la hoja de ruta del autor hacia una version Instruct/Agent.
- Evaluacion de tokenizadores y tecnicas de entrenamiento: util como referencia reproducible para investigar el impacto de la fertilidad del tokenizador en modelos pequenos.
- Prototipado de asistentes conversacionales en turco: tras un ajuste fino, puede desplegarse en entornos con recursos limitados para tareas de dominio acotado.
- Investigacion academica sobre modelos de lenguaje de bajo parametraje: su licencia MIT y sus resultados de evaluacion publicados facilitan la reproducibilidad en estudios comparativos.
- Despliegue en dispositivos con poca memoria: con 242M de parametros, cabe en GPUs de consumo y en CPU, lo que permite experimentacion local sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion con lm-evaluation-harness, 0-shot, float16, GPU T4. Resultados publicados por el autor:

| Modelo | Parametros | Fertilidad (↓) | multiblimp_tur (acc_norm) | xcopa_tr | xnli_tr | include_tr | belebele_tr | turkishmmlu | global_piqa_tr |
|---|---|---|---|---|---|---|---|---|---|
| Martı 1 Nano Base | 242M | 1,35 | 75,37 (acc: 87,20) | 57,40 | 41,73 | 28,83 | 25,78 | 21,89 | 21,36 |
| SmolLM2-135M | 135M | 3,88 | 49,94 | 53,20 | 33,49 | 21,35 | 23,11 | 18,22 | 16,50 |
| SmolLM2-360M | 360M | 3,88 | 54,88 | 53,60 | 33,61 | 23,36 | 23,67 | 17,33 | 19,42 |
| Qwen2.5-0.5B | 494M | 2,35 | 56,72 | 55,00 | 37,31 | 33,03 | 29,67 | 17,89 | 18,45 |

Segun el autor, Martı 1 Nano Base supera a Qwen2.5-0.5B en 18,65 puntos (acc_norm) y a SmolLM2-360M en 20,49 puntos en multiblimp_tur (n=1.742). Su tokenizador es aproximadamente 2,9 veces mas compacto que el de SmolLM2 y 1,7 veces mas que el de Qwen2.5 en texto turco.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en bfloat16/float16 (242M parametros); en torno a 0,3 GB en cuantizacion de 8 bits y 0,15-0,2 GB en 4 bits.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; funciona en T4, RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, llama.cpp/Ollama mediante conversion a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera una latencia muy baja y alto throughput en GPU modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento en turco |
|---|---|---|---|---|---|
| Martı 1 Nano Base | 242M | 4096 | MIT | Turco desde cero | multiblimp_tur 75,37; xcopa_tr 57,40 |
| SmolLM2-360M | 360M | no disponible | no disponible | Multilingue general | multiblimp_tur 54,88; xcopa_tr 53,60 |
| Qwen2.5-0.5B | 494M | no disponible | no disponible | Multilingue general | multiblimp_tur 56,72; xcopa_tr 55,00 |
| SmolLM2-135M | 135M | no disponible | no disponible | Multilingue general | multiblimp_tur 49,94; xcopa_tr 53,20 |

Martı 1 Nano Base ofrece el mejor rendimiento en tareas de gramatica y comprension del turco de la comparativa pese a tener menos parametros que Qwen2.5-0.5B y SmolLM2-360M, gracias a su tokenizador especializado. En tareas de conocimiento general (include_tr, belebele_tr) queda por debajo de Qwen2.5-0.5B.

## Limitaciones y advertencias

- Alucinaciones factuales: con 242M de parametros y unos 3.000 millones de tokens de entrenamiento, puede fabricar fechas, cifras y hechos enciclopedicos.
- Entrenamiento centrado en texto general en turco, no en repositorios de codigo ni en datasets matematicos intensivos.
- Modelo exclusivamente base: no ha recibido ajuste por instrucciones ni alineamiento de seguridad; no debe usarse directamente como chatbot.
- Soporte limitado al turco; no se garantiza un comportamiento correcto en otros idiomas.
- Ventana de contexto de 4096 tokens, adecuada para tareas cortas pero insuficiente para documentos largos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre sesgos ni sobre el contenido generado.
- Sin datos publicados sobre sesgos especificos; se recomienda evaluacion previa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akdenizz/Marti-1-Nano-Base
- Resultados de evaluacion (carpeta eval_results en el repositorio): https://huggingface.co/Akdenizz/Marti-1-Nano-Base/tree/main/eval_results
