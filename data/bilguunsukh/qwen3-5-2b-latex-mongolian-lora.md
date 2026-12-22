# bilguunsukh/qwen3.5-2b-latex-mongolian-lora

## Resumen

`bilguunsukh/qwen3.5-2b-latex-mongolian-lora` es un adaptador LoRA sobre el modelo base Qwen3.5-2B, desarrollado por el usuario bilguunsukh, que traduce en ambos sentidos entre fórmulas matemáticas en LaTeX y su lectura hablada en mongol. Resuelve un problema muy concreto: la conversión fiable de notación matemática a lenguaje natural en mongol y viceversa, una tarea para la que los modelos generalistas rinden de forma irregular en un idioma de bajos recursos como el mongol.

El adaptador se construye con PEFT sobre Qwen3.5-2B (2.000 millones de parámetros, licencia Apache-2.0) y se entrenó durante una época sobre 895.174 pares bidireccionales generados por reglas a partir del dataset `bilguunsukh/latex-mongolian-math`, derivado de MathBridge. El resultado es un especialista estrecho pero muy preciso en su dominio: reproduce casi perfectamente las reglas de lectura con las que fue entrenado. Es relevante ahora porque demuestra que un adaptador de bajo coste (entrenado en una única RTX 4070 de 12 GB en 9,5 horas) puede cubrir una necesidad educativa y de accesibilidad lingüística muy específica con precisión superior al 99 % en la dirección LaTeX → mongol.

Se trata de la versión v0.1, con un tamaño de repositorio de 0,1 GB y 11 descargas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only (Qwen3.5-2B) |
| Parámetros totales | No disponible (el adaptador LoRA tiene rango r=32, alpha=64; el modelo base tiene 2B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B; no se especifica en la información) |
| Tipos de cuantización | No disponible (los pesos del adaptador se distribuyen en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | Mongol (mn) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Librería | peft |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | bilguunsukh/latex-mongolian-math (MIT) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=32, alpha=64 y dropout 0,05 sobre todas las capas lineales del modelo base Qwen3.5-2B. El entrenamiento se realizó en una sola GPU RTX 4070 de 12 GB en precisión bf16 durante 9,5 horas, con tasa de aprendizaje 2e-4, tamaño de lote 32, longitud máxima de 256 tokens y cálculo de la pérdida únicamente sobre la respuesta. La mejor pérdida de validación alcanzada fue 0,0406.

Los datos de entrenamiento consisten en 895.174 pares (el dataset publicado más 112 filas de un libro de fórmulas no redistribuido), utilizados en ambas direcciones, lo que supone aproximadamente 1,79 millones de ejemplos durante una época. Un detalle crítico es que las lecturas en mongol se generaron mediante reglas, no por anotadores humanos: el modelo aprende y reproduce fielmente esas reglas, de modo que donde la redacción de las reglas difiere de la terminología de los libros de texto, también lo hace el modelo. No se menciona uso de RLHF ni DPO.

## Capacidades

- Traducción bidireccional LaTeX → mongol hablado y mongol hablado → LaTeX.
- Alta fidelidad a las reglas de lectura aprendidas: 100 % exacto en LaTeX → mongol sobre 1.000 fórmulas escolares.
- Generación de texto en el dominio restringido de fórmulas matemáticas (pipeline `text-generation`).
- Manejo de notación matemática escolar y de fórmulas tipo MathBridge.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al par LaTeX (lenguaje de marcado) y mongol.

## Casos de uso

- Accesibilidad educativa para estudiantes invidentes o con discapacidad visual en Mongolia: el modelo convierte fórmulas LaTeX en lecturas habladas en mongol que pueden pasarse a un sintetizador de voz, con una precisión exacta del 99,3 % en fórmulas reales de exámenes escolares.
- Digitalización de material didáctico en mongol: transcripción de lecturas habladas de fórmulas a LaTeX para reconstruir libros de texto o apuntes en formato editable, con un 96,6 % de coincidencia de lectura de vuelta en fórmulas de exámenes reales.
- Generación de contenido matemático localizado: creación de versiones en mongol de bancos de ejercicios y exámenes escritos originalmente en LaTeX, reduciendo el trabajo manual de traducción terminológica.
- Herramientas de autoría para profesores: integración en editores o asistentes que permitan al docente escribir la lectura hablada de una fórmula y obtener el LaTeX correspondiente para componer documentos.
- Investigación en procesamiento de lenguas de bajos recursos: uso como caso de estudio de adaptación LoRA de bajo coste (una RTX 4070, 9,5 horas) para tareas de traducción especializada en mongol.
- Sistemas de tutoría matemática en mongol: componente de traducción dentro de un asistente que explique fórmulas paso a paso, siempre que el contexto de uso se limite a la notación cubierta por las reglas de entrenamiento.
- Evaluación comparativa de adaptadores PEFT: referencia reproducible para medir el rendimiento de LoRA en tareas de traducción simbólica con datasets generados por reglas.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan la salida del modelo con la referencia generada por reglas (LaTeX comparado token a token, ignorando espacios), con decodificación greedy y una sola ejecución:

| Conjunto de prueba | LaTeX → mongol, exacto | Mongol → LaTeX, exacto | Mongol → LaTeX, se relee igual |
|---|---|---|---|
| 145 fórmulas reales de exámenes escolares | 99,3 % | 89,0 % | 96,6 % |
| 1.000 fórmulas de nivel escolar | 100,0 % | 99,0 % | 100,0 % |
| 1.000 fórmulas de MathBridge | 99,7 % | 82,1 % | 97,7 % |

La columna "se relee igual" indica que el LaTeX predicho, leído con las mismas reglas, reproduce exactamente la entrada en mongol; es decir, una fórmula correcta escrita de otra forma (por ejemplo, `a/b` en lugar de `\frac{a}{b}`). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,1 GB; el modelo base Qwen3.5-2B en bf16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits puede bajar a unos 2 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; el entrenamiento se realizó en una RTX 4070 de 12 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores; en cuantización de 4 bits podría caber en GPUs de 4 GB.
- Opciones de despliegue: la model card proporciona código con `transformers` y `peft` (`PeftModel.from_pretrained`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, aunque el modelo base Qwen3.5-2B admite esos ecosistemas.
- Latencia y throughput: no disponibles. El entrenamiento completo requirió 9,5 horas en una RTX 4070 para aproximadamente 1,79 millones de ejemplos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el adaptador se apoya en Qwen3.5-2B (2B parámetros, Apache-2.0), pero no se han publicado comparativas frente a otros adaptadores de traducción LaTeX-mongol ni frente a modelos generalistas evaluados en esta tarea.

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-2b-latex-mongolian-lora | Adaptador sobre 2B | No disponible | 99,3-100 % LaTeX → mongol (exacto) | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las lecturas en mongol se generaron por reglas, no por hablantes nativos: donde la redacción de las reglas no coincide con la terminología de los libros de texto, el modelo reproduce la redacción de las reglas.
- Errores típicos documentados: alcance de una raíz cuadrada ("3a b-гийн квадрат язгуур"), raíces dentro de raíces, signo menos delante de paréntesis y notación no vista durante el entrenamiento (por ejemplo, `\pmod`).
- En la dirección mongol → LaTeX la precisión exacta baja al 82,1 % en fórmulas de MathBridge y al 89,0 % en fórmulas reales de exámenes, aunque la tasa de "se relee igual" es del 97,7 % y 96,6 % respectivamente.
- El formato del prompt es crítico: el modelo se entrenó con exactamente dos plantillas y un espacio después de los dos puntos; desviarse de ellas degrada la salida.
- Para mongol → LaTeX es necesario aplicar `fix_font_words` de `lora_common.py` a la salida (por ejemplo, `\mathrm max` → `\mathrm{max}`), una convención aprendida de los datos.
- Dominio muy restringido: no es un modelo de propósito general ni un traductor de texto libre; su uso fuera de la traducción de fórmulas matemáticas no está respaldado por los datos.
- Licencia Apache-2.0 en el adaptador y en el modelo base; el dataset de entrenamiento es MIT (construido sobre MathBridge). No se documentan restricciones adicionales para uso comercial.
- Riesgo de alucinación en notación no vista durante el entrenamiento; se recomienda validación sintáctica del LaTeX generado en producción.
- Versión v0.1 con 11 descargas y 0 likes: ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bilguunsukh/qwen3.5-2b-latex-mongolian-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/bilguunsukh/latex-mongolian-math
