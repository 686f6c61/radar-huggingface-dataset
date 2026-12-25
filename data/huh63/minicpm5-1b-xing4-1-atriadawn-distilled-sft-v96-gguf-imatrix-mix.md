# hUh63/MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v96-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v96-GGUF-imatrix-mix es una publicación de pesos cuantizados en formato GGUF de un ajuste fino supervisado (SFT) sobre el modelo XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, que a su vez deriva de openbmb/MiniCPM5-1B. Lo publica el usuario hUh63 y el objetivo declarado es acotado: el modelo base responde problemas aritméticos verbales con una conclusión de una sola línea, y los niveles de cuantización pequeños perdían razonamiento multi-paso. Esta versión emite una cadena corta explícita de pasos antes de la línea final `答案是N`.

El modelo tiene 1.080.632.832 parámetros (aproximadamente 1,08 mil millones), un tamaño de repositorio de 5,8 GB y se distribuye en cinco niveles de cuantización (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, una matriz de importancia (imatrix) y precisión mixta por tensor. La relevancia práctica es que ofrece un modelo de ~1B parámetros ejecutable en CPU, móviles y máquinas pequenas con llama.cpp, con niveles de cuantización ajustados individualmente para no degradar el rendimiento en GSM8K respecto al modelo base.

La publicación es muy reciente (creada el 25 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y está orientada a generación de texto en chino e inglés bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de MiniCPM5-1B; la model card no describe la arquitectura interna) |
| Parametros totales | 1.080.632.832 (~1,08 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (durante la recolección de imatrix se usaron ventanas de 2048 tokens; el entrenamiento SFT usó longitud máxima de secuencia 900) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M (con `output.weight` en q8_0), Q4_K_M (con `output.weight` en q8_0) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de ficheros publicados:

| Fichero | Tipo de cuantizacion | Tratamiento extra de tensores | Tamano |
|---|---|---|---|
| `MiniCPM5-1B-Xing4.1-SFT-v96.F16.gguf` | F16 (referencia) | — | 2,17 GB |
| `MiniCPM5-1B-Xing4.1-SFT-v96.Q8_0.gguf` | Q8_0 | — | 1,15 GB |
| `MiniCPM5-1B-Xing4.1-SFT-v96.Q6_K.gguf` | Q6_K | — | 892 MB |
| `MiniCPM5-1B-Xing4.1-SFT-v96.Q5_K_M.gguf` | Q5_K_M | `output.weight` → q8_0 | 835 MB |
| `MiniCPM5-1B-Xing4.1-SFT-v96.Q4_K_M.gguf` | Q4_K_M | `output.weight` → q8_0 | 737 MB |
| `imatrix.gguf` | Matriz de importancia usada en todos los niveles | — | 2,8 MB |
| `chat_template_nothink.jinja` | Plantilla de chat recomendada (sin bloque de pensamiento) | — | 9 KB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, capas o dimensiones). Lo que sí se documenta es el proceso de ajuste fino y de cuantización. El ajuste consiste en un SFT con LoRA de rango 32 y alpha 64, fusionado de vuelta en los pesos base. El dataset tiene 567 muestras: 420 provenientes del split de entrenamiento de `openai/gsm8k` (con las anotaciones de calculadora `<<...>>` eliminadas y la respuesta reescrita para terminar en `答案是N`), ordenadas por longitud y muestreadas para cubrir cadenas multi-paso; 80 problemas verbales escritos a mano en chino e inglés que cubren las familias de fallo detectadas en evaluación (mitad de un material, compra y reventa con porcentaje, conversión de unidades por decenas, ratio de edades, desplazamiento en dos tramos, pérdida por unidad a lo largo del tiempo, distancia entre dos paradas, precio × cantidad − coste y fracción de un resto); y 57 muestras de retención (chat corto, seguimiento de instrucciones y QA factual) para evitar el colapso del comportamiento general. El entrenamiento se realizó durante 1 época, 567 pasos, con AdamW, tasa de aprendizaje 3e-7 con decaimiento coseno completo hasta 6e-8, tamaño de lote 1 y longitud máxima de secuencia 900. El split de evaluación de GSM8K (50 ítems) es disjunto de todos los datos de entrenamiento.

La cuantización se generó exportando los pesos originales a F16 con `convert_hf_to_gguf.py` y recolectando una matriz de importancia con `llama-imatrix` sobre un corpus mixto chino/inglés (código, diálogo, escritura técnica y prosa de manual) de 12 segmentos × 14 ventanas × 2048 de contexto, es decir, 344.064 tokens, procesando la capa de salida y los tokens especiales. La matriz bruta se reponderó por familia de tensores: `ffn_down` ×1,25, `attn_output` ×1,20 y el resto ×1,0. Los niveles Q5_K_M y Q4_K_M mantienen `output.weight` en q8_0; según el autor, subir también `token_embd`, `attn_q/k/v`, `ffn_down`, `attn_output` y `output` a q6_K en el nivel de 5 bits (813 MB) bajaba GSM8K a 25/50, por debajo del nivel base, porque las escalas de grupo de 5 bits ya no encajaban con los tensores promocionados de este checkpoint. Por el contrario, aplicar el mismo tratamiento de un solo tensor a Q6_K resultó contraproducente (24/50), de modo que Q6_K se publica sin ese ajuste.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento aritmético multi-paso con cadena de pasos corta explícita antes de la conclusión final en formato `答案是N`.
- Resolución de problemas verbales de aritmética: porcentajes, conversiones de unidades, ratios, desplazamiento, coste y beneficio, fracciones de un resto.
- Seguimiento de instrucciones y QA factual básico, preservado mediante las 57 muestras de retención del SFT.
- Conversación corta de chat.
- Plantilla de chat específica sin bloque de pensamiento (`chat_template_nothink.jinja`); la model card no indica que el modelo emita etiquetas think y recomienda la plantilla sin ellas.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento agéntico multi-paso fuera del dominio aritmético.

## Casos de uso

- Resolución de problemas aritméticos verbales en local: el modelo está ajustado específicamente para emitir pasos intermedios y una conclusión `答案是N`, por lo que encaja en aplicaciones educativas o de corrección automática que necesitan trazas de razonamiento verificables en un dispositivo sin GPU.
- Tutoría de matemáticas de primaria y secundaria en chino e inglés: al mostrar la cadena de pasos antes de la respuesta, el modelo permite generar explicaciones paso a paso para problemas de porcentajes, ratios y conversiones de unidades, ejecutándose en móvil con el fichero Q5_K_M de 835 MB.
- Clasificación y extracción de respuestas en pipelines de evaluación: el formato fijo `答案是N` facilita el parseo automático de salidas sin necesidad de un LLM juez, útil para construir benchmarks o corregir exámenes.
- Prototipado en CPU sin GPU: con 737 MB (Q4_K_M) o 835 MB (Q5_K_M), el modelo cabe en máquinas con poca memoria y se ejecuta con llama.cpp u Ollama, lo que permite hacer pruebas de concepto de generación de texto en entornos de desarrollo sin acelerador.
- Filtrado y preprocesado de datasets aritméticos: el modelo puede usarse para generar o verificar cadenas de razonamiento sobre problemas de GSM8K antes de entrenar modelos mayores, dado que su entrenamiento se hizo precisamente sobre ese formato.
- Asistente de chat corto en aplicaciones embebidas o de borde: las 57 muestras de retención mantienen un comportamiento básico de chat e instrucciones, suficiente para diálogos breves en dispositivos con recursos limitados donde no cabe un modelo mayor.
- Comparación de estrategias de cuantización: la publicación incluye la imatrix, los comandos exactos de `llama-quantize` y resultados por nivel, lo que la convierte en una referencia práctica para ingenieros que quieran replicar precisión mixta por tensor en modelos de ~1B.

## Benchmarks y rendimiento

GSM8K, 50 ítems reservados, decodificación greedy, una sola ejecución, misma plantilla (`chat_template_nothink.jinja`), presupuesto de 192 tokens para el conjunto aritmético:

| Nivel | Base | v96 | Delta |
|---|---|---|---|
| F16 | 30/50 | 28/50 | −2 (prueba emparejada 5 vs 3, p = 0,73) |
| Q8_0 | 27/50 | 28/50 | +1 |
| Q6_K | 28/50 | 29/50 | +1 |
| Q5_K_M | 28/50 | 31/50 | +3 |
| Q4_K_M | 24/50 | 27/50 | +3 |

Suite ampliada con Q6_K (765 ítems puntuados):

| Benchmark | Items | Puntuacion |
|---|---|---|
| MMLU | 200 | 67 (0,335) |
| C-Eval | 127 | 56 (0,441) |
| ARC-Challenge | 100 | 33 (0,330) |
| HellaSwag | 100 | 22 (0,220) |
| TruthfulQA-MC1 | 50 | 25 (0,500) |
| GSM8K | 50 | 29 (0,580) |
| PIQA | 50 | 23 (0,460) |
| OpenBookQA | 50 | 21 (0,420) |
| Winogrande | 50 | 2 (0,040) |
| Overall | 765 | 274 (0,358) |

El autor advierte que Winogrande se incluye por completitud pero no es una señal utilizable a este tamano de modelo (a nivel de azar o por debajo). No se publican comparativas frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según el fichero: F16 unos 2,17 GB de pesos; Q8_0 1,15 GB; Q6_K 892 MB; Q5_K_M 835 MB; Q4_K_M 737 MB. Hay que sumar la memoria del contexto (no documentada; la recolección de imatrix usó ventanas de 2048 tokens) y el overhead del runtime.
- Cabe en GPU de consumo: los ficheros de 737 MB a 1,15 GB entran holgadamente en cualquier GPU con 4 GB o más de VRAM, incluidas RTX 3060, RTX 4060 y RTX 4090. La model card no nombra GPU concretas recomendadas.
- También está pensado para CPU y móviles: el autor recomienda Q5_K_M para "teléfonos y máquinas pequenas" como mejor relación precisión/tamano medida.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (compatible con GGUF), y cualquier runtime que cargue GGUF. La model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (50 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (v96, Q5_K_M) | ~1,08 B | No disponible | 31/50 (0,620) | Apache 2.0 | GGUF en Hugging Face |
| Modelo base XiaoDev/MiniCPM5-1B-Xing4.1-…-Distilled | ~1,08 B | No disponible | 28/50 en Q5_K_M (30/50 en F16) | No disponible en esta ficha | Hugging Face |
| openbmb/MiniCPM5-1B (origen de la cadena) | ~1,08 B (derivado) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables fuera de los que el autor reporta para el modelo base en la misma evaluación. No se han incluido otros modelos de la categoría por falta de información en la fuente.

## Limitaciones y advertencias

- Modelo de 1,08 B parámetros: los resultados de la suite ampliada son bajos en términos absolutos (Overall 0,358; HellaSwag 0,220; Winogrande 0,040). No es adecuado para tareas de conocimiento general, sentido común o razonamiento complejo.
- Riesgo de alucinación: no se documentan evaluaciones específicas de fidelidad factual más allá de TruthfulQA-MC1 (25/50). El ajuste se centró en aritmética y el comportamiento general solo se preservó con 57 muestras de retención.
- El SFT usó únicamente 567 muestras, 420 de ellas de GSM8K: el modelo puede sobreajustarse al formato `答案是N` y a las familias de problemas cubiertas, y generalizar mal fuera de ellas.
- Idiomas: solo chino e inglés según los metadatos; no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto no documentada; el entrenamiento usó secuencias de hasta 900 tokens y la imatrix ventanas de 2048, por lo que no hay garantía de comportamiento correcto en contextos largos.
- La plantilla de chat recomendada es la específica `chat_template_nothink.jinja`; usar otras plantillas puede degradar el formato de salida.
- El nivel F16 obtiene 28/50 frente a 30/50 del base, diferencia que el autor atribuye a ruido (p = 0,73); el fichero F16 se presenta como referencia para generar las cuantizaciones, no como objetivo de despliegue.
- La evaluación es de una sola ejecución con decodificación greedy sobre 50 ítems de GSM8K y entre 50 y 200 ítems por benchmark: las diferencias de ±1 a ±3 ítems no son estadísticamente significativas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento (GSM8K) tienen sus propias condiciones que conviene revisar antes de un despliegue en producción.
- Publicación con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-Xing4.1-AtriaDawn-Distilled-SFT-v96-GGUF-imatrix-mix
- Modelo base: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo origen de la cadena: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset citado en el entrenamiento: `openai/gsm8k` (no se proporciona URL en la fuente)
