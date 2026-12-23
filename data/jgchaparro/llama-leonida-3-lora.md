# jgchaparro/Llama-Leonida-3-lora

## Resumen

Leonida es un adaptador LoRA para traducción bidireccional entre griego moderno y tsakonio, una lengua helénica en peligro crítico de desaparición según la UNESCO que se habla en el Peloponeso oriental y desciende en gran medida del dorio lacónico antiguo. Lo desarrolla jgchaparro en el marco del proyecto Tsakonian Digital y se monta sobre el modelo base `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B con preentrenamiento continuado en griego por el ILSP (Athena Research Center).

El adaptador resuelve un problema de recursos muy limitados: no existían traductores neuronales abiertos de calidad para tsakonio. Se entrenó en dos fases, primero con ajuste supervisado sobre 17.541 pares de frases y después con aprendizaje por refuerzo GRPO sobre 2.033 pares adicionales no vistos en la primera fase. En el conjunto de evaluación TDB obtiene chrF++ 84,80, BLEU 73,12 y TER 15,51 en decodificación greedy.

Su relevancia actual radica en que demuestra que un adaptador LoRA de rango 64 sobre un modelo de 8B puede alcanzar calidad de traducción útil para una lengua con datos escasos, usando exclusivamente corpus abiertos, y con una familia de variantes derivadas (modelo fusionado, GGUF Q8_0, destilados NLLB-200 y versiones reducidas) que cubren desde GPU de consumo hasta entornos muy ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,7 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de secuencia 768) |
| Tipos de cuantizacion | bf16 para el adaptador; existe variante GGUF Q8_0 del modelo fusionado |
| Idiomas soportados | griego moderno (el) y tsakonio |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF Q8_0 en el repositorio hermano Llama-Leonida-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un transformer decoder-only Llama 3.1 de 8.000 millones de parámetros con preentrenamiento continuado en griego. El adaptador LoRA se entrenó en bf16 con Unsloth, rango 64, alpha 64, sin dropout y sobre todas las proyecciones de atención y MLP. La optimización usó AdamW de 8 bits, tasa de aprendizaje 0,0002 con decaimiento coseno, 3 % de warm-up, weight decay 0,01, batch efectivo de 16, longitud máxima de secuencia de 768, hasta 3 épocas (6.579 pasos) y semilla 3407. La pérdida cubre únicamente la respuesta. La selección de checkpoint se hizo cada 750 pasos midiendo chrF++ greedy sobre 400 traducciones de validación (200 pares en ambas direcciones).

La segunda fase aplicó GRPO con la pérdida Dr. GRPO de TRL, sin término KL, continuando desde el adaptador de SFT. Para cada prompt se muestrearon 8 traducciones con temperatura 0,9. La recompensa combinaba mitad chrF++ de frase, mitad (1 − TER), más 0,2 por coincidencia exacta, con penalizaciones por defectos ausentes en la referencia (errores del linter de alineación, circunflejo incorrecto en τσ̑, repeticiones). Se descartaron 265 prompts cuyas 8 muestras de SFT recibían la misma recompensa, quedando 3.801. Los datos proceden íntegramente de fuentes abiertas: tsakonika.online (web de Panos Marneris) y publicaciones de Michael Deffner, convertidas a la ortografía Kostakis y revisadas. Los conjuntos de validación y benchmark son particiones separadas no usadas en ninguna fase.

## Capacidades

- Traducción bidireccional griego moderno → tsakonio y tsakonio → griego moderno en un único modelo.
- Salida limitada a la traducción, sin texto adicional, cuando se usa el prompt y la plantilla de chat recomendados.
- Lectura y escritura de la ortografía Kostakis con diacríticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Manejo de frases de 5 a 40 palabras en tsakonio, rango cubierto explícitamente en la fase de GRPO.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada: el modelo está especializado en el par griego–tsakonio; el griego moderno se beneficia del preentrenamiento del modelo base.

## Casos de uso

- Digitalización y traducción de textos históricos: traducción de publicaciones de Deffner y otros corpus tsakonios al griego moderno para su consulta por investigadores, aprovechando que el modelo lee la ortografía Kostakis.
- Herramientas de revitalización lingüística: aplicación web o móvil que permita a hablantes y aprendices de tsakonio obtener traducciones al griego moderno y viceversa, con la variante GGUF Q8_0 desplegada en local.
- Generación de material didáctico bilingüe: creación de pares de frases griego–tsakonio para escuelas y cursos comunitarios a partir de textos fuente en griego moderno.
- Etiquetado y ampliación de corpus: uso del modelo para preanotar traducciones que después revisan hablantes nativos, reduciendo el coste de construir nuevos conjuntos de datos.
- Integración en pipelines de traducción automática para lenguas minorizadas: sustitución o complemento de NLLB-200 en un sistema de traducción para el par griego–tsakonio, con la ventaja de que el adaptador se puede servir con vLLM o TGI sobre el modelo base.
- Investigación en aprendizaje por refuerzo para lenguas de bajos recursos: reproducción del pipeline SFT + GRPO con recompensas basadas en chrF++ y TER, usando los repositorios publicados como referencia metodológica.
- Despliegue en hardware modesto: la variante Leonida-D6 (decoder de 6 capas) y Leonida-Distilled (NLLB-200 1.3B) permiten servir traducción en CPU o GPU de gama baja cuando no hay acceso a una GPU capaz de mover el modelo de 8B.

## Benchmarks y rendimiento

| Metrica | Valor (greedy, conjunto TDB) |
|---|---|
| chrF++ | 84,80 [83,34, 86,23] |
| BLEU | 73,12 |
| TER | 15,51 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en el mismo conjunto TDB.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste despreciable; el modelo base de 8B en bf16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 8 bits alrededor de 8-9 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 (24 GB) también es suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización Q8_0 vía GGUF, en GPUs de 12 GB o incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers + PEFT para el adaptador; transformers sin PEFT con el modelo fusionado `jgchaparro/Llama-Leonida`; llama.cpp, Ollama y LM Studio con `jgchaparro/Llama-Leonida-GGUF` (Q8_0); vLLM y TGI son compatibles con el modelo fusionado aunque no se documentan explícitamente en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación greedy con `max_new_tokens=256` se usa en el ejemplo de la model card, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida (este adaptador) | 8B base + LoRA | no disponible | Traducción griego–tsakonio | llama3.1 | Hugging Face, adaptador PEFT |
| NLLB-200 1.3B (base de Leonida-Distilled) | 1,3B | no disponible | Traducción multilingüe general | CC-BY-NC 4.0 (no confirmado en la informacion) | Hugging Face |
| Llama-Krikri-8B-Instruct-v1.5 | 8B | no disponible | LLM griego de propósito general | llama3.1 | Hugging Face (ILSP) |

No se dispone de datos de benchmarks comparativos entre Leonida y estos modelos en la información proporcionada. Leonida se distingue por ser el único de la comparativa especializado en tsakonio; NLLB-200 no cubre tsakonio de forma fiable y Llama-Krikri es un modelo generalista sin entrenamiento específico en esa lengua.

## Limitaciones y advertencias

- El modelo solo lee y escribe correctamente la ortografía Kostakis; textos en otras ortografías del tsakonio se traducen peor.
- Requiere usar la plantilla de chat de Llama 3.1 y el prompt exacto documentado; fuera de ese formato la calidad de traducción puede degradarse.
- Riesgo de alucinación en frases fuera del rango de 5 a 40 palabras de tsakonio o en dominios no representados en el corpus de entrenamiento (textos de Marneris y Deffner).
- El corpus de entrenamiento es pequeño (17.541 pares SFT y 2.033 pares GRPO), por lo que la cobertura léxica y de registros es limitada.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la Llama 3.1 Community License antes de desplegar en producción.
- El adaptador depende del modelo base `ilsp/Llama-Krikri-8B-Instruct-v1.5`; no es un modelo autónomo salvo en las variantes fusionadas.
- No se documentan evaluaciones de sesgo ni de robustez frente a entradas adversarias.
- Los repositorios `Llama-Leonida-1`, `-1-lora` y `-1-GGUF` corresponden a una versión anterior y no al modelo descrito en el paper; hay que asegurarse de usar los repositorios correctos.

## Enlaces

- Adaptador LoRA (este modelo): https://huggingface.co/jgchaparro/Llama-Leonida-3-lora
- Modelo fusionado en 16 bits: https://huggingface.co/jgchaparro/Llama-Leonida
- Versión GGUF Q8_0: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Versión destilada (NLLB-200 1.3B): https://huggingface.co/jgchaparro/Leonida-Distilled
- Leonida Micro: https://huggingface.co/jgchaparro/Leonida-Micro
- Leonida D6: https://huggingface.co/jgchaparro/Leonida-D6
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Corpus tsakonika.online: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
