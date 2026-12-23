# jgchaparro/Llama-Leonida-lora

## Resumen

Leonida es un adaptador LoRA para traducción bidireccional entre griego moderno y tsakonio, una lengua helénica en peligro crítico de desaparición hablada en el Peloponeso oriental y descendiente en gran medida del dorio lacónico antiguo. Lo desarrolla el autor jgchaparro en el marco del proyecto Tsakonian Digital, y se publica sobre el modelo base `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B con preentrenamiento continuado en griego por el ILSP (Athena Research Center).

El modelo resuelve un problema de recursos muy limitados: la traducción automática de una lengua sin apenas corpus digital estandarizado. Para ello combina un ajuste supervisado (SFT) sobre 17.541 pares de frases en ambos sentidos con una segunda etapa de aprendizaje por refuerzo con GRPO sobre 2.033 pares adicionales no vistos en la primera fase. El adaptador ocupa 0,7 GB y se distribuye en formato PEFT/safetensors, con variantes fusionadas en 16 bits y en GGUF Q8_0 para despliegue local.

Su relevancia radica en que demuestra que un adaptador LoRA de rango 64 sobre un modelo de 8B puede alcanzar chrF++ 84,80 en un banco de pruebas específico (TDB) usando exclusivamente datos abiertos, lo que abre la puerta a la preservación digital de lenguas minorizadas con presupuestos de entrenamiento reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | 8B en el modelo base; adaptador LoRA de rango 64 (alpha 64) sobre proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud máxima de secuencia 768) |
| Tipos de cuantizacion | bf16 (adaptador y modelo fusionado); GGUF Q8_0 en el repositorio Llama-Leonida-GGUF |
| Idiomas soportados | griego moderno (el) y tsakonio; etiqueta de idioma declarada: el |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF Q8_0 en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA en bf16 entrenado con Unsloth sobre `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B con preentrenamiento continuado en griego. El adaptador tiene rango 64, alpha 64, sin dropout, y se aplica a todas las proyecciones de atención y MLP. La optimización usa AdamW de 8 bits, tasa de aprendizaje 0,0002 con decaimiento coseno, 3 % de warm-up, weight decay 0,01, batch efectivo de 16, longitud máxima de secuencia 768, hasta 3 épocas (6.579 pasos) y semilla 3407. La pérdida cubre únicamente la respuesta. La selección de checkpoint se realiza cada 750 pasos mediante chrF++ greedy sobre 400 traducciones de validación (200 pares en ambos sentidos).

El entrenamiento consta de dos etapas. La primera es SFT sobre 17.541 pares tsakonio-griego, cada uno usado en ambas direcciones (35.082 ejemplos). La segunda es aprendizaje por refuerzo con GRPO (pérdida Dr. GRPO de TRL, sin término KL) continuando el adaptador de SFT: para cada prompt se muestrean 8 traducciones a temperatura 0,9. La recompensa combina mitad chrF++ de frase, mitad (1 − TER), más 0,2 por coincidencia exacta, con penalizaciones por defectos que la referencia no comparte (errores del linter de alineación, circunflejo incorrecto en τσ̑, repeticiones). Se descartaron 265 prompts cuyas 8 muestras de SFT obtenían la misma recompensa, quedando 3.801. Todos los datos provienen de fuentes abiertas: tsakonika.online (web de Panos Marneris) y publicaciones de Michael Deffner, convertidas a la ortografía Kostakis y revisadas. Los conjuntos de validación y benchmark son splits separados no usados en ninguna etapa.

## Capacidades

- Traducción bidireccional griego moderno ↔ tsakonio con un único modelo.
- Lectura y escritura en la ortografía Kostakis con diacríticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Instrucciones mediante plantilla de chat de Llama 3.1 con system prompt y user prompt específicos; el modelo responde solo con la traducción.
- Generación determinista (greedy) y muestreo con temperatura (usado en GRPO a 0,9).
- Capacidades multilingües limitadas al par griego-tsakonio; el resto de capacidades del modelo base (razonamiento, código, tool calling) no están documentadas para este adaptador.
- No se documenta modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Preservación digital de lengua en peligro: traducción de textos de tsakonio a griego moderno para digitalizar y hacer accesibles publicaciones históricas de Deffner y Marneris, aprovechando que el modelo está entrenado específicamente sobre esas fuentes.
- Traducción de documentación administrativa o educativa al tsakonio: el modelo puede generar versiones en tsakonio de materiales en griego moderno, con chrF++ 84,80 en el banco TDB, para programas de revitalización lingüística.
- Herramienta de apoyo a hablantes y aprendices: integración en una interfaz web o aplicación que permita a estudiantes de tsakonio consultar traducciones bidireccionales con la ortografía Kostakis, que el modelo lee y escribe correctamente.
- Generación de corpus sintéticos para entrenar modelos más pequeños: las traducciones de Leonida se usan ya para entrenar Leonida-Distilled (NLLB-200 1.3B), Leonida-Micro y Leonida-D6, lo que permite crear modelos ligeros para hardware modesto.
- Investigación en lingüística computacional de lenguas minorizadas: el adaptador sirve como punto de partida para experimentos de SFT + GRPO en escenarios de bajos recursos, replicando el pipeline documentado.
- Análisis de variación ortográfica: el modelo traduce peor textos en ortografías distintas de la Kostakis, lo que puede usarse para detectar y normalizar variantes ortográficas en corpus históricos.
- Despliegue local sin conexión: mediante la variante GGUF Q8_0 (Llama-Leonida-GGUF) se puede ejecutar en llama.cpp, Ollama o LM Studio para traducción en campo o en entornos con conectividad limitada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TDB (greedy) | chrF++ | 84,80 [83,34; 86,23] |
| TDB (greedy) | BLEU | 73,12 |
| TDB (greedy) | TER | 15,51 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en bf16 ocupa 0,7 GB; el modelo base Llama 3.1 8B en bf16 requiere aproximadamente 16 GB de VRAM. En GGUF Q8_0 se reduce a unos 8-9 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para el modelo base en bf16; RTX 3090/4090 para GGUF Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 o GPUs con 24 GB o más para bf16; en GPUs con 12 GB o más usando GGUF Q8_0.
- Opciones de despliegue: transformers con PEFT (adaptador), transformers sin PEFT (modelo fusionado Llama-Leonida), llama.cpp / Ollama / LM Studio (GGUF Q8_0), vLLM y TGI no documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-lora | 8B base + LoRA r64 | no disponible | chrF++ 84,80 / BLEU 73,12 / TER 15,51 en TDB | llama3.1 | Hugging Face (PEFT) |
| Llama-Leonida (fusionado) | 8B | no disponible | mismo modelo que el adaptador | llama3.1 | Hugging Face (16-bit) |
| Llama-Leonida-GGUF | 8B | no disponible | mismo modelo, Q8_0 | llama3.1 | Hugging Face (GGUF) |
| Leonida-Distilled | NLLB-200 1.3B | no disponible | no disponible | no disponible | Hugging Face |
| Leonida-Micro | NLLB-200 1.3B con vocabulario tsakonio | no disponible | no disponible | no disponible | Hugging Face |
| Leonida-D6 | decoder de 6 capas | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con otros sistemas de traducción griego-tsakonio en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el corpus proviene de fuentes concretas (Marneris, Deffner) que pueden sesgar el dominio y el estilo.
- Riesgo de alucinación: el modelo está ajustado para responder solo con la traducción, pero no se documentan tasas de error ni evaluaciones de fidelidad fuera del banco TDB.
- Limitación ortográfica: el modelo lee y escribe la ortografía Kostakis; textos en otras ortografías se traducen peor, lo que restringe su uso sobre corpus no normalizados.
- Limitación de contexto: la longitud de contexto del modelo base no se documenta; el entrenamiento usó secuencias de hasta 768 tokens, por lo que textos largos pueden degradar la calidad.
- Restricciones de licencia: licencia llama3.1, que impone condiciones de uso comercial y de redistribución; es necesario revisar los términos de Llama 3.1 antes de uso en producción.
- Caveat de producción: el adaptador requiere cargar el modelo base `ilsp/Llama-Krikri-8B-Instruct-v1.5` y aplicar la plantilla de chat de Llama 3.1 con el system prompt específico; sin él, la salida puede no ser solo la traducción.
- Los repositorios `Llama-Leonida-1`, `-1-lora` y `-1-GGUF` contienen una versión anterior (GRPO update 350 de una ejecución previa) y no son el modelo del paper.
- El adaptador corresponde a la actualización GRPO 250; versiones posteriores o anteriores pueden diferir en rendimiento.
- Cobertura lingüística limitada al par griego-tsakonio; no se documentan capacidades de razonamiento, código o tool calling para este adaptador.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Modelo fusionado 16-bit: https://huggingface.co/jgchaparro/Llama-Leonida
- Versión GGUF Q8_0: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Leonida-Distilled: https://huggingface.co/jgchaparro/Leonida-Distilled
- Leonida-Micro: https://huggingface.co/jgchaparro/Leonida-Micro
- Leonida-D6: https://huggingface.co/jgchaparro/Leonida-D6
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente de datos tsakonika.online: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
