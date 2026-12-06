# jgchaparro/Llama-Leonida

## Resumen

Leonida es un modelo de traducción bidireccional entre griego moderno y tsakonio, una lengua helénica en peligro crítico de desaparición que se habla en la península del Peloponeso y que desciende en gran medida del dórico laconio antiguo. Lo desarrolla jgchaparro en el marco del proyecto Tsakonian Digital, y se construye mediante un ajuste fino supervisado seguido de aprendizaje por refuerzo (GRPO) sobre el modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, una adaptación al griego de Llama 3.1 8B realizada por el ILSP (Athena Research Center) con vocabulario griego ampliado.

El modelo resuelve un problema muy concreto: la traducción automática de una lengua de bajos recursos para la que no existen sistemas comerciales. Con 8.202.227.712 parámetros y un único modelo que cubre ambas direcciones de traducción, Leonida alcanza chrF++ de 83,8 y BLEU de 71,3 en el benchmark interno Bench V2.2, y chrF++ de 71,4 y BLEU de 53,3 en el benchmark más exigente Bench V3. Es relevante ahora porque demuestra que un ajuste fino relativamente contenido (19.004 pares de frases más una fase de RL con 2.132 pares adicionales) sobre un modelo abierto de 8B puede producir traducciones de calidad en una lengua con poquísimos datos digitales.

La arquitectura subyacente es un transformer decoder-only tipo Llama 3.1, con la licencia Llama 3.1 heredada del modelo base. El modelo se distribuye en tres formatos: pesos completos en 16 bits (safetensors), archivos GGUF cuantizados (Q8_0, Q5_K_M, Q4_K_M) y un adaptador LoRA sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, adaptado al griego por ILSP como Llama-Krikri) |
| Parametros totales | 8.202.227.712 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 768 tokens como maximo) |
| Tipos de cuantizacion | 16 bits (bf16, pesos completos); GGUF Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | griego moderno (el) y tsakonio; etiqueta de idioma declarada: el |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (modelo fusionado 16-bit); GGUF; adaptador LoRA |

## Arquitectura y entrenamiento

Leonida parte de ilsp/Llama-Krikri-8B-Instruct-v1.5, un Llama 3.1 8B adaptado al griego por el ILSP con entrenamiento adicional en griego y un vocabulario griego extendido. El ajuste se realizó con Unsloth mediante LoRA en bf16 con rango 64, alpha 64, aplicado a las capas de atención y MLP. La optimización usó tasa de aprendizaje 0,0002 con decaimiento coseno y 3 % de warmup, AdamW de 8 bits, batch efectivo de 16, longitud máxima de secuencia de 768 tokens y hasta 3 épocas (7.128 pasos), calculando la pérdida solo sobre la respuesta del modelo.

El entrenamiento tuvo dos fases. La primera fue un ajuste fino supervisado sobre 19.004 pares de frases tsakonio-griego, cada uno usado en ambas direcciones (38.008 ejemplos), procedentes principalmente del sitio tsakonika.online de Panos Marneris y de otras fuentes abiertas. La selección de checkpoint se hizo cada 750 pasos evaluando 400 ejemplos de validación con chrF++, y el mejor checkpoint alcanzó chrF++ de 80,78 en validación. La segunda fase aplicó Group Relative Policy Optimization (pérdida Dr. GRPO, sin término KL) continuando el adaptador de la fase 1, sobre 2.132 pares adicionales (4.045 prompts en ambas direcciones) que la primera fase nunca vio. Para cada prompt se muestrearon 8 traducciones a temperatura 0,9, con una recompensa compuesta por mitad chrF++ de frase y mitad (1 − TER), más una bonificación por coincidencia exacta y penalizaciones automáticas por errores de puntuación, números, mayúsculas y diacríticos. Se realizaron 400 actualizaciones de 16 prompts con tasa de aprendizaje 0,00001, y el adaptador publicado corresponde a la actualización 350, con chrF++ de validación de 81,30.

Una particularidad técnica destacable es la dependencia de la ortografía Kostakis del tsakonio, con diacríticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈). Los textos en otras ortografías se convirtieron y revisaron durante la preparación de los datos, y el modelo rinde peor con grafías alternativas.

## Capacidades

- Traducción bidireccional griego moderno ↔ tsakonio con un único modelo.
- Salida limitada a la traducción, sin explicaciones ni texto adicional, cuando se usa el prompt recomendado.
- Manejo de la ortografía Kostakis del tsakonio, incluidos diacríticos combinantes.
- Generación determinista recomendada (do_sample=False) para traducción.
- Capacidades heredadas del modelo base Llama-Krikri 8B Instruct (comprensión y generación de griego), aunque el ajuste está orientado a traducción.
- Soporte de tool calling y function calling: no documentado para este modelo.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas a griego y tsakonio en la práctica.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Digitalización y traducción de archivos de tsakonio: el modelo puede procesar textos escritos en ortografía Kostakis y devolver su equivalente en griego moderno, lo que facilita la catalogación y el estudio de materiales históricos y etnográficos.
- Herramientas de aprendizaje del tsakonio: integrado en una aplicación de estudio, permite a hablantes de griego moderno obtener traducciones de referencia y comparar con sus propias producciones, apoyándose en la calidad medida en Bench V2.2 (chrF++ 83,8).
- Preservación lingüística y corpus paralelos: el modelo puede generar borradores de traducción que después se revisan manualmente para ampliar corpus alineados, dado que su entrenamiento partió de solo 19.004 pares y cada nuevo par revisado alimenta futuras iteraciones.
- Investigación en lenguas de bajos recursos: sirve como caso de estudio reproducible de ajuste fino más GRPO sobre un modelo de 8B con datos escasos, con checkpoints y métricas de validación documentados.
- Traducción asistida en publicaciones y materiales divulgativos: para revistas, museos o asociaciones culturales que quieran publicar textos bilingües griego-tsakonio con revisión humana posterior.
- Despliegue local sin conexión: la variante GGUF Q4_K_M cabe en un portátil, lo que permite usar el traductor en entornos con conectividad limitada o en trabajo de campo con comunidades hablantes.
- Normalización de grafías: al convertir textos en otras ortografías a la Kostakis, puede apoyar la consolidación de criterios ortográficos en la documentación del tsakonio.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | TER |
|---|---|---|---|
| Bench V2.2 | 83,8 | 71,3 | 16,7 |
| Bench V3 | 71,4 | 53,3 | 29,4 |

Evolución durante la fase de GRPO (validación, 400 ejemplos):

| Actualización | chrF++ validación | TER | Tsakonio → griego chrF++ | Griego → tsakonio chrF++ |
|---|---|---|---|---|
| 0 (fase 1) | 80,78 | 20,23 | 81,31 | 80,29 |
| 50 | 80,92 | 20,20 | 81,56 | 80,32 |
| 100 | 80,95 | 20,12 | 81,50 | 80,44 |
| 150 | 81,12 | 19,91 | 81,67 | 80,60 |
| 200 | 81,23 | 19,76 | 81,76 | 80,74 |
| 350 (publicado) | 81,30 | no disponible | no disponible | no disponible |

No se han publicado comparaciones con otros sistemas de traducción para tsakonio en la información disponible.

## Requisitos de hardware

- Pesos completos en bf16: aproximadamente 16,4 GB de VRAM o memoria unificada; requiere GPU con al menos 24 GB (RTX 3090, RTX 4090, A100, H100) o ejecución con device_map="auto" repartiendo entre GPU y CPU.
- GGUF Q8_0: en torno a 8-9 GB; cabe en GPUs consumer de 12 GB o más.
- GGUF Q5_K_M: en torno a 5,5-6 GB; apto para GPUs de 8 GB.
- GGUF Q4_K_M: en torno a 4,5-5 GB; según el autor, se ejecuta en un portátil.
- Despliegue: transformers para los pesos completos; llama.cpp, Ollama y LM Studio para los GGUF; el adaptador LoRA requiere cargar ilsp/Llama-Krikri-8B-Instruct-v1.5 y aplicar el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida | 8,2B | no disponible | Traducción griego ↔ tsakonio | llama3.1 | Hugging Face (safetensors, GGUF, LoRA) |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 | 8B | no disponible | LLM general en griego | no disponible en la información | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K (según la familia Llama 3.1) | LLM general multilingüe | llama3.1 | Hugging Face |

No se conocen otros sistemas públicos de traducción automática para tsakonio en la información disponible, por lo que la comparación directa de calidad en esta tarea no es posible.

## Limitaciones y advertencias

- El modelo solo traduce entre griego moderno y tsakonio; no es un traductor general ni un asistente conversacional.
- Rinde peor con textos en ortografías del tsakonio distintas de la Kostakis.
- Entrenado con un corpus pequeño (19.004 pares más 2.132 pares de RL), lo que limita la cobertura de vocabulario, registros y dominios; es probable que falle en terminología especializada o construcciones poco representadas.
- Riesgo de alucinación y de traducciones plausibles pero incorrectas, especialmente fuera del dominio de los datos de entrenamiento; se recomienda revisión humana en usos críticos.
- Las métricas publicadas (chrF++ 83,8 en Bench V2.2 frente a 71,4 en Bench V3) muestran una variación notable según el conjunto de evaluación, lo que sugiere sensibilidad a la distribución de los datos.
- Licencia Llama 3.1: el uso comercial está sujeto a los términos de la Llama 3.1 Community License, incluida la política de uso aceptable y los requisitos de atribución; conviene revisarlos antes de un despliegue en producción.
- El modelo no documenta soporte de tool calling, agentes ni otras capacidades del modelo base que puedan haberse degradado con el ajuste.
- La información sobre longitud de contexto efectiva y sobre latencia/throughput no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida
- GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Adaptador LoRA: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente principal de datos (Panos Marneris): https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
