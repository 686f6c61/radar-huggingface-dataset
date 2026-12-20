# jgchaparro/Llama-Leonida-1_old

## Resumen

Leonida es un modelo de traducción bidireccional entre griego moderno y tsakonio, una lengua helénica en peligro crítico de extinción hablada en el Peloponeso y descendiente del dórico lacónico antiguo. Lo desarrolla jgchaparro en el marco del proyecto Tsakonian Digital, y se construye mediante ajuste fino supervisado y aprendizaje por refuerzo (GRPO) sobre el modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, una adaptación al griego de Llama 3.1 8B realizada por el ILSP (Athena Research Center) con vocabulario griego ampliado.

Con 8.202.227.712 parámetros y un tamaño de repositorio de 16,4 GB en precisión de 16 bits, el modelo traduce en ambas direcciones con un único checkpoint. La versión publicada en este repositorio corresponde a la actualización GRPO 350 de una ejecución anterior (antes llamada jgchaparro/Llama-Leonida); el autor indica que existe una versión más reciente, jgchaparro/Llama-Leonida, con chrF++ 84,80 en el benchmark TDB, disponible también como adaptador LoRA y en GGUF.

Su relevancia radica en que aborda un caso extremo de baja recursos: 19.004 pares de frases para el ajuste supervisado y 2.132 pares adicionales para el refuerzo, procedentes principalmente del sitio tsakonika.online de Panos Marneris, con resultados de chrF++ 83,8 y BLEU 71,3 en el benchmark Bench V2.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B adaptado al griego por ILSP) |
| Parámetros totales | 8.202.227.712 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de secuencia en entrenamiento: 768 tokens) |
| Tipos de cuantización | 16 bits en este repositorio; Q8_0, Q5_K_M y Q4_K_M en el repositorio GGUF asociado |
| Idiomas soportados | Griego moderno (el) y tsakonio (escritura de Kostakis) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de ilsp/Llama-Krikri-8B-Instruct-v1.5, un Llama 3.1 8B con entrenamiento adicional en griego y vocabulario griego extendido. El ajuste se realizó con Unsloth mediante LoRA en bf16, rango 64, alpha 64, aplicado a las capas de atención y MLP. La optimización usó tasa de aprendizaje 0,0002 con decaimiento coseno y 3 % de warmup, AdamW de 8 bits, lote efectivo de 16, longitud máxima de 768 tokens y hasta 3 épocas (7.128 pasos), con la pérdida calculada solo sobre la respuesta del modelo. La selección de checkpoint se hizo cada 750 pasos evaluando 400 ejemplos de validación (200 pares retenidos por dirección, decodificación greedy) con chrF++; el mejor checkpoint alcanzó chrF++ 80,78 en validación.

La segunda etapa aplicó Group Relative Policy Optimization (pérdida Dr. GRPO, sin término KL) sobre el adaptador de la etapa 1, con 8 muestras por prompt a temperatura 0,9. La recompensa combina mitad chrF++ de frase y mitad (1 − TER), más un bonus por coincidencia exacta, con penalizaciones automáticas por errores de puntuación, números, mayúsculas y diacríticos no presentes en la referencia; las salidas vacías, copias de la fuente, longitudes muy dispares o truncadas puntúan 0. Se ejecutaron 400 actualizaciones de 16 prompts con tasa 0,00001, evaluando cada 50 actualizaciones; el adaptador publicado corresponde a la actualización 350, con chrF++ 81,30 en validación.

Los datos de entrenamiento son 19.004 pares tsakonio–griego usados en ambas direcciones (38.008 ejemplos), más 2.132 pares adicionales (4.045 prompts) para el refuerzo, retenidos de la primera etapa. La parte tsakonia se normalizó a la ortografía de Kostakis con diacríticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).

## Capacidades

- Traducción bidireccional griego moderno ↔ tsakonio con un único modelo.
- Salida restringida a la traducción, sin texto adicional, cuando se usa el prompt de sistema recomendado.
- Lectura y escritura de la ortografía de Kostakis con diacríticos combinantes; otras ortografías traducen peor.
- Conversación mediante plantilla de chat de Llama 3.1.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de material tsakonio: traducción automática de textos de tsakonika.online y de archivos comunitarios al griego moderno para su catalogación y difusión.
- Preservación lingüística y documentación: generación de glosas griegas para corpus orales transcritos en ortografía de Kostakis, acelerando el trabajo de lingüistas.
- Herramientas educativas para hablantes y aprendices: ejercicios de traducción en ambas direcciones con salida limpia, adecuada para integrarse en interfaces de aprendizaje.
- Publicación bilingüe de contenidos culturales: traducción de carteles, notas de prensa y materiales de museo entre griego y tsakonio en el Peloponeso.
- Investigación en lenguas de bajos recursos: línea base reproducible para experimentar con SFT y GRPO sobre un corpus pequeño (19.004 pares) y comparar metodologías.
- Despliegue local en portátil: la cuantización Q4_K_M permite ejecutar traducciones sin conexión en equipos de campo o en comunidades con conectividad limitada, usando llama.cpp, Ollama o LM Studio.
- Traducción de subtítulos y transcripciones: procesamiento por lotes de segmentos cortos (la ventana de entrenamiento es de 768 tokens), adecuado para diálogos y frases sueltas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| Bench V2.2 | chrF++ | 83,8 |
| Bench V2.2 | BLEU | 71,3 |
| Bench V2.2 | TER | 16,7 |
| Validación (etapa 1, mejor checkpoint) | chrF++ | 80,78 |
| Validación (etapa 2, actualización 350) | chrF++ | 81,30 |
| TDB (versión más reciente, jgchaparro/Llama-Leonida) | chrF++ | 84,80 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en 16 bits (bf16): aproximadamente 16,4 GB de pesos, más overhead de activaciones; se recomienda GPU con 24 GB o más.
- Cuantización Q4_K_M: el autor indica que el archivo Q4_K_M funciona en un portátil; el peso ronda los 4-5 GB, ejecutable en GPUs consumer de 8 GB.
- Cuantizaciones Q8_0 y Q5_K_M: aptas para GPUs de 8-12 GB según el archivo.
- GPU recomendadas: A100, H100 o L40S para 16 bits en producción; RTX 4090 (24 GB) para 16 bits en un solo dispositivo; RTX 3060/4060 (8-12 GB) con Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (GGUF); vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1_old (este) | 8,2 B | no disponible | chrF++ 83,8 / BLEU 71,3 (Bench V2.2) | llama3.1 | safetensors; GGUF y LoRA en repositorios separados |
| jgchaparro/Llama-Leonida | 8,2 B (base común) | no disponible | chrF++ 84,80 (TDB) | llama3.1 | safetensors, LoRA, GGUF |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 | 8 B | no disponible | no disponible | llama3.1 | safetensors (modelo base, sin especialización en tsakonio) |

No se dispone de otros modelos comparables especializados en tsakonio en la información proporcionada.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor recomienda usar jgchaparro/Llama-Leonida, su LoRA o su GGUF para trabajo nuevo; esta versión corresponde a la actualización 350 de una ejecución anterior.
- Solo cubre griego moderno y tsakonio; no es un modelo multilingüe general.
- Dependencia de la ortografía de Kostakis: textos en otras ortografías traducen peor.
- Ventana de entrenamiento de 768 tokens: las entradas largas pueden degradar la calidad o truncarse.
- Corpus muy pequeño (19.004 pares en SFT y 2.132 en RL): riesgo de sobreajuste a las fuentes de entrenamiento (principalmente tsakonika.online) y de alucinación fuera de dominio.
- El tsakonio es una lengua de bajos recursos con variación dialectal; la cobertura de variantes no está documentada.
- Licencia llama3.1: existen restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar en producción.
- Riesgo de errores en diacríticos combinantes y en números o puntuación, aunque el entrenamiento con GRPO penaliza estos fallos.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/jgchaparro/Llama-Leonida-1_old
- Versión más reciente: https://huggingface.co/jgchaparro/Llama-Leonida
- Adaptador LoRA (versión reciente): https://huggingface.co/jgchaparro/Llama-Leonida-lora
- GGUF (versión reciente): https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Repositorio de esta versión: https://huggingface.co/jgchaparro/Llama-Leonida-1
- GGUF de esta versión: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- LoRA de esta versión: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente principal de datos: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
