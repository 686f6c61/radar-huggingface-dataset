# bit2vec/bitsseal

## Resumen

Bits es una arquitectura de embedding de entrada propuesta por Jia Xu (bit2vec) y presentada en el paper "Can Bits Seal Language?" en NeurIPS 2026. El modelo publicado en este repositorio no es un modelo de propósito general, sino un conjunto de 66 checkpoints de investigación de Qwen2.5-7B entrenados desde cero sobre C4 en inglés, con el objetivo de comparar dos variantes de embedding de entrada: la tabla de embedding estándar y el codificador Bits. En lugar de mantener una tabla de embedding de 545,0 M de parámetros (una fila por token del vocabulario), Bits mapea cada token de entrada a una cadena fija de 256 bits generada de forma determinista y la transforma en un vector mediante una red feed-forward compartida de 1,97 M de parámetros.

La relevancia del trabajo es doble. Por un lado, reduce los parámetros de embedding de entrada en un factor de 277× (de 545,0 M a 1,97 M) manteniendo o mejorando la perplejidad en el conjunto de validación de C4: 38,8 ± 0,4 frente a 41,3 ± 1,4 en el punto de 1B tokens, con los 30 checkpoints comparados a favor de Bits. Por otro lado, el paper argumenta una mejora de privacidad frente a ataques de inversión de gradientes en escenarios de aprendizaje federado, ya que al no existir una fila de parámetro asociada a la identidad de cada token, el atacante no puede leer directamente la contribución de un token concreto.

Es importante subrayar que los checkpoints son modelos de investigación entrenados con solo 1B tokens (0,14 tokens por parámetro) y los propios autores indican explícitamente que no están convergidos ni pensados para uso downstream. El repositorio ocupa 969,4 GB por contener las 66 ejecuciones completas (Bits y tabla estándar, tres semillas, once checkpoints cada una).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-7B (transformer decoder-only) entrenado desde cero; variante de embedding de entrada Bits o tabla estándar |
| Parametros totales | 7B (arquitectura Qwen2.5-7B); embedding de entrada: 1,97 M en Bits frente a 545,0 M en la tabla estándar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (arquitectura Qwen2.5-7B, contexto nativo de 32.768 tokens en la familia Qwen2.5, no confirmado para estos checkpoints) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (entrenado exclusivamente sobre C4 English) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), cargables con transformers mediante el paquete `bitsseal[hf]` |

## Arquitectura y entrenamiento

La arquitectura base es Qwen2.5-7B, un transformer decoder-only con atención causal estándar, entrenado desde cero sobre C4 en inglés durante 1B tokens. La innovación reside exclusivamente en la capa de embedding de entrada. En la variante Bits, cada token del vocabulario se mapea a una cadena fija de 256 bits generada de forma determinista a partir de la semilla de entrenamiento; esa cadena se transforma en el vector de embedding mediante una red feed-forward compartida con dimensiones 256 → 512 → 3584, que suma 1,97 M de parámetros. No existe tabla de embedding ni parámetro alguno ligado a la identidad del token. Los códigos binarios no se almacenan en el checkpoint: se regeneran a partir de la semilla leída del nombre de la carpeta (`s42_bits`, `s43_bits`, `s44_bits`), de modo que la reproducibilidad depende de esa convención de nombres.

El entrenamiento se realizó en bf16 con AdamW, learning rate 3e-4, warmup del 2 %, decaimiento coseno y recorte de gradiente de 1,0, con lotes de 32.768 tokens por paso y tres semillas (42, 43, 44) para cada brazo. Cada ejecución guarda once checkpoints: uno cada 3.051 pasos (100M tokens) más el paso final 30.517. El conjunto de validación held-out es de 2,048 M tokens de C4 (`scripts/heldout_c4val_4000x512.pt`). La comparación es de eficiencia de muestra bajo un presupuesto idéntico: ambos brazos son idénticos salvo la capa de embedding de entrada.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de la arquitectura Qwen2.5-7B, pero con calidad limitada por el entrenamiento corto (1B tokens).
- Modelado de lenguaje y evaluación de perplejidad sobre C4 English, que es el uso principal documentado.
- Investigación en privacidad de embeddings: el paper evalúa resistencia a seis ataques de inversión de gradientes (TAG, LAMP, Inverting Gradients, entre otros) frente a seis codificadores base y cuatro defensas.
- Comparación controlada Bits frente a tabla estándar con tres semillas y once checkpoints por ejecución.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo thinking ni capacidades multilingües.
- El paper menciona experimentos en 32 tareas de seis modalidades (texto, datos genómicos y clínicos, código, logs de sistema, EEG y datos tabulares), pero esos resultados pertenecen al paper y no a los checkpoints publicados en este repositorio, que son solo de texto en inglés.

## Casos de uso

- Investigación en eficiencia de parámetros: comparar Bits frente a la tabla de embedding estándar en igualdad de condiciones (misma arquitectura, datos, semillas y pasos) para medir el impacto de eliminar la tabla de embedding en la perplejidad y en el número de parámetros.
- Estudio de privacidad en aprendizaje federado: usar los checkpoints Bits para reproducir los experimentos de inversión de gradientes del paper y evaluar cuántos tokens recupera un atacante (TAG recupera hasta 167× menos tokens según el paper) frente a tablas de subpalabras protegidas con DP-SGD, compresión de gradientes, InstaHide o DP federado.
- Reproducibilidad de resultados académicos: los 66 checkpoints con semillas 42, 43 y 44 y los logs de entrenamiento y evaluación permiten replicar las curvas de pérdida y perplejidad publicadas sin reentrenar.
- Línea base para nuevas arquitecturas de embedding: servir como referencia entrenada desde cero sobre C4 para comparar propuestas alternativas de codificación de tokens (hash, binario, aprendido) bajo el mismo presupuesto de cómputo.
- Análisis de curvas de escalado a corto plazo: los once checkpoints por ejecución (100M a 1B tokens) permiten estudiar la evolución de la perplejidad y de la pérdida durante el entrenamiento temprano.
- Docencia y divulgación: ilustrar cómo una red compartida de 1,97 M de parámetros puede sustituir una tabla de 545,0 M de parámetros sin degradar la perplejidad en un régimen de entrenamiento corto.

## Benchmarks y rendimiento

Perplejidad held-out sobre C4 validation (2,048 M tokens), media ± desviación estándar sobre tres semillas, menor es mejor:

| Punto | Bits | Tabla estándar |
|---|---:|---:|
| 1B tokens (media ± std) | 38,8 ± 0,4 | 41,3 ± 1,4 |
| Checkpoints con menor perplejidad (de 30) | 30 | 0 |

Perplejidad por semilla en el checkpoint de 1B tokens (paso 30.510):

| Semilla | Tabla estándar | Bits |
|---|---:|---:|
| s42 | 41,22 | 38,45 |
| s43 | 39,90 | 38,72 |
| s44 | 42,67 | 39,20 |

Evolución de la perplejidad held-out por semilla (extracto; la model card publica los once checkpoints):

| Tokens | Std s42 | Bits s42 | Std s43 | Bits s43 | Std s44 | Bits s44 |
|---:|---:|---:|---:|---:|---:|---:|
| 100M | 108,12 | 97,46 | 111,97 | 97,07 | 114,85 | 98,53 |
| 500M | 57,03 | 55,18 | 56,00 | 53,69 | 60,65 | 53,69 |
| 900M | 41,54 | 38,84 | 40,19 | 39,12 | 43,01 | 39,65 |
| 1B | 41,22 | 38,45 | 39,90 | 38,72 | 42,67 | 39,20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El paper reporta además experimentos en 32 tareas de seis modalidades y comparaciones de privacidad frente a seis ataques y diez métodos de referencia, pero sus cifras no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 14-16 GB para los pesos del modelo de 7B, más overhead de activaciones y caché KV según la longitud de contexto.
- En cuantización de 8 bits: unos 8 GB; en 4 bits: unos 4-5 GB (estimaciones para la arquitectura Qwen2.5-7B; el repositorio no publica pesos cuantizados).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en bf16) y GPUs con 12 GB o más si se cuantiza.
- Opciones de despliegue: el paquete oficial `bitsseal[hf]` con `load_checkpoint` devuelve un modelo causal de Hugging Face; al ser pesos safetensors en bf16, es compatible con transformers y, previsiblemente, con vLLM y TGI, aunque no se documenta soporte explícito. Para la variante Bits es necesario regenerar los códigos binarios a partir de la semilla, por lo que no basta con cargar el safetensors directamente.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 969,4 GB; `load_checkpoint` descarga solo la carpeta solicitada, lo que reduce el consumo a una fracción de ese tamaño por checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitsseal (Bits, Qwen2.5-7B) | 7B; embedding de entrada 1,97 M | no disponible | 1B tokens de C4 English, desde cero, 3 semillas | Apache 2.0 | Hugging Face, 66 checkpoints |
| Qwen2.5-7B (oficial) | 7B; embedding de entrada 545,0 M | 32.768 tokens (familia Qwen2.5) | Trillones de tokens, multilingüe, alineado con RLHF | Apache 2.0 (la mayoría de variantes) | Hugging Face, uso general |
| bitsseal (tabla estándar, brazo de control) | 7B; embedding de entrada 545,0 M | no disponible | 1B tokens de C4 English, desde cero, 3 semillas | Apache 2.0 | Hugging Face, 33 checkpoints |
| Modelos de 7B alineados tipo Llama 3.1 8B | 8B | 128.000 tokens | Trillones de tokens, multilingüe, alineado | Llama Community License | Hugging Face, uso general |

La comparación relevante es interna: Bits reduce el embedding de entrada en 277× y mejora la perplejidad held-out en 2,5 puntos absolutos de media a 1B tokens frente al brazo de control con tabla estándar. Frente a modelos de 7-8B de uso general, los checkpoints de bitsseal no son comparables en calidad downstream porque solo han visto 1B tokens y no han pasado por alineamiento.

## Limitaciones y advertencias

- Modelos no convergidos: entrenados con 0,14 tokens por parámetro; los autores indican explícitamente que no están pensados para uso downstream.
- Solo inglés: el entrenamiento se limita a C4 English; no hay capacidades multilingües documentadas.
- Sin alineamiento: no se documenta RLHF, DPO ni instrucción; el comportamiento esperado es el de un modelo base de lenguaje.
- Riesgo de alucinación y salidas incoherentes: al estar entrenados con un presupuesto de tokens muy reducido, la generación libre puede ser de baja calidad.
- Reproducibilidad dependiente de la semilla: los códigos binarios de la variante Bits se regeneran a partir del nombre de la carpeta; renombrar o mover carpetas rompe la correspondencia con la semilla.
- Tamaño del repositorio: 969,4 GB en total; es necesario descargar solo la carpeta del checkpoint deseado para no consumir almacenamiento innecesario.
- Sin cuantizaciones publicadas: no hay GGUF ni pesos de 4/8 bits en el repositorio; el despliegue en hardware modesto requiere cuantizar por cuenta propia.
- Resultados de privacidad del paper no verificables con los checkpoints por sí solos: requieren reproducir los ataques y el protocolo federado descritos en el paper.
- Licencia Apache 2.0: permite uso comercial, pero la naturaleza de investigación de los checkpoints hace desaconsejable su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bit2vec/bitsseal
- Paper (PDF): https://jiaxu.org/pdf/nips26bitsseal.pdf
- Repositorio de código: https://github.com/bit2vec/bitsseal
- Paquete PyPI: https://pypi.org/project/bitsseal
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/c4
