# Horizon-Labs/punctuation-restoration-base

## Resumen
`Horizon-Labs/punctuation-restoration-base` es un modelo de etiquetado de tokens especializado en restaurar puntuación en texto que ha perdido los signos, como transcripciones ASR, subtítulos, notas de voz, mensajes de chat u OCR. Desarrollado por Horizon-Labs sobre `jhu-clsp/mmBERT-base`, predice tras cada palabra uno de los signos `.`, `,`, `?`, `:`, `-` o ninguno, funcionando tanto con texto en minúsculas como con cualquier tipo de capitalización. Cubre 88 idiomas con una arquitectura ModernBERT multilingüe de codificador de 307 millones de parámetros y licencia Apache-2.0. Es relevante porque ofrece una alternativa abierta y de calidad competitiva a modelos como `oliverguhr/fullstop-punctuation-multilang-large` y `kredor/punctuate-all`, con etiquetas compatibles y fácil sustitución en pipelines existentes. Además incluye exportaciones ONNX cuantizadas (int8, 641 MB) para CPU y navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base, encoder transformer) |
| Parametros totales | 307.534.854 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa textos largos en fragmentos solapados con `punctuate.py`) |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, 641 MB); fp32 completo; soporte q8 en transformers.js |
| Idiomas soportados | 88 (multilingüe: es, en, de, fr, it, pt, ru, zh, ja, ar, hi, am, etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo se construye sobre `jhu-clsp/mmBERT-base`, un encoder tipo ModernBERT multilingüe que emplea attention alternada local y global con rotatoria de posiciones y FlashAttention, optimizado para eficiencia en secuencias de tokens. La tarea es token-classification: asigna una etiqueta a cada subtoken, tomando la etiqueta del último token de cada palabra como predicción final (`0` = sin signo). Las etiquetas coinciden con las de `oliverguhr/fullstop-punctuation-multilang-large` y `kredor/punctuate-all`, por lo que es un reemplazo directo en `deepmultilingualpunctuation`.

Los datos de entrenamiento proceden de `HuggingFaceFW/fineweb` y `HuggingFaceFW/fineweb-2`, con limpieza de puntuación en los textos de entrada para generar las etiquetas supervisadas. No se han publicado detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor indica que nunca entrenó sobre Europarl, a diferencia de modelos comparables, lo que lo hace adecuado como evaluación out-of-domain más exigente.

## Capacidades
- Restauración de puntuación (`.`, `,`, `?`, `:`, `-`) en texto sin marcas, en 88 idiomas.
- Manejo de texto en minúsculas (salida típica de ASR) y con capitalización original.
- Soporte de idiomas CJK (chino y japonés) sin segmentación de palabras mediante `punctuate.py`, con signos específicos (`，。？：`).
- Puntuación localizada: `।` en hindi y bengalí, `، ؟` en escritura árabe, `;` para preguntas en griego, `። ፣` en amharí.
- Integración con pipelines de `transformers`, ONNX Runtime, transformers.js y `deepmultilingualpunctuation`.
- Procesamiento de textos largos en fragmentos solapados mediante el helper incluido.
- No modifica mayúsculas ni palabras: solo inserta signos.

## Casos de uso
- Post-procesado de transcripciones ASR: al aplicar el modelo sobre la salida en minúsculas de un sistema de reconocimiento de voz, se añaden puntuación y pausas sin tocar el texto, gracias a su F1 de 0,891 en FLORES con texto en minúsculas.
- Subtitulado automático y limpieza de subtítulos SRT/VTT: el helper `punctuate.py` procesa textos largos en fragmentos solapados, ideal para mantener legibilidad sin editar manualmente cada línea.
- Enriquecimiento de notas de voz y mensajes de chat: aplicaciones de mensajería pueden insertar signos antes de mostrar el texto al usuario o de pasarlo a síntesis de voz para entonación correcta.
- Limpieza de texto OCR y scraping: documentos digitalizados o textos extraídos de la web que han perdido puntuación se normalizan para indexación, búsqueda semántica o resumen automático.
- Entrenamiento y ajuste de modelos de generación en lenguas minoritarias: al generar corpus puntuados en 88 idiomas a partir de datos en bruto, se mejora la calidad de datos para entrenar modelos downstream.
- Inferencia en navegador y edge: las exportaciones ONNX int8 (641 MB) permiten ejecutar la restauración de puntuación en cliente con transformers.js sin GPU, útil para herramientas de dictado web o extensiones.
- Aumento de calidad en traducción y resúmenes: pre-procesar entradas sin puntuación antes de alimentar un modelo de traducción o resumen mejora la segmentación de oraciones y la coherencia de la salida.

## Benchmarks y rendimiento

Puntuación F1 micro-promediada sobre cinco marcas (`. , ? : -`), con entrada sin puntuación, media sobre idiomas. Datos tomados de la model card:

| Modelo | Licencia | Idiomas | FLORES 12 EU (cased) | FLORES 12 EU (lower) | FLORES 88 (cased) | FLORES 88 (lower) | TED 25 (cased) | TED 25 (lower) | Europarl 12 (cased) | Europarl 12 (lower) |
|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo (307M) | Apache-2.0 | 88 | 0,922 | 0,891 | 0,847 | 0,804 | 0,795 | 0,722 | 0,881 | 0,839 |
| punctuation-restoration-small (140M) | Apache-2.0 | 88 | 0,920 | 0,883 | 0,842 | 0,796 | 0,786 | 0,706 | no disponible | no disponible |

La model card original compara también con `punctuate-all` y los modelos fullstop, pero los valores completos de esa tabla no se incluyen íntegros en la información proporcionada. El autor señala que `punctuate-all` y los modelos fullstop fueron entrenados sobre Europarl, por lo que esa columna es in-domain para ellos y no para este modelo.

## Requisitos de hardware
- VRAM estimada en fp32: aproximadamente 1,2 GB (307 millones de parámetros).
- VRAM estimada en ONNX int8 cuantizado: alrededor de 641 MB de disco, con uso de memoria inferior a 1 GB en inferencia CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3050, RTX 4090, A10, L4, A100, H100). El modelo es pequeño y funciona con holgura en GPU consumer.
- Cabe en GPU consumer sin problemas, incluso en GPUs integradas o CPU moderna gracias a las exportaciones ONNX.
- Opciones de despliegue: `transformers` (pipeline token-classification), ONNX Runtime, transformers.js, `deepmultilingualpunctuation`, y servidores compatibles con la API de Hugging Face Endpoints. No se menciona despliegue específico con vLLM, TGI o llama.cpp, que no están orientados a este tipo de encoder de clasificación de tokens.
- Latencia y throughput: no disponibles. La cuantización int8 mantiene la misma etiqueta que fp32 en el 99,93 % de tokens según el autor, lo que permite usarla sin pérdida práctica de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento (FLORES 12 EU cased) |
|---|---|---|---|---|---|
| horizon-labs/punctuation-restoration-base | 307M | no disponible | 88 | Apache-2.0 | 0,922 |
| oliverguhr/fullstop-punctuation-multilang-large | no disponible | no disponible | multilingüe (12 principales) | no disponible | no disponible en la información proporcionada |
| kredor/punctuate-all | no disponible | no disponible | 12 idiomas | no disponible | no disponible en la información proporcionada |

La model card indica que las etiquetas son idénticas a las de `fullstop-punctuation-multilang-large` y `punctuate-all`, lo que facilita la sustitución directa. Este modelo amplía la cobertura a 88 idiomas y no fue entrenado sobre Europarl, por lo que su rendimiento en ese dominio es más representativo de un escenario real fuera de distribución.

## Limitaciones y advertencias
- Solo inserta puntuación: no modifica mayúsculas ni palabras. Para texto en minúsculas que además requiera truecasing, el autor recomienda `multilingual-punctuation-truecase-base`.
- Los benchmarks no cubren todos los idiomas por separado; el rendimiento puede variar significativamente entre lenguas de bajos recursos dentro de los 88 soportados.
- Como cualquier modelo de clasificación de tokens, puede producir alucinaciones de puntuación en textos con estructura atípica (listas, código, tablas, XML/HTML), donde los signos podrían alterar el significado o romper formatos.
- No se han publicado detalles sobre sesgos, calidad por idioma ni evaluación de robustez ante dominios específicos (legal, médico, técnico).
- La licencia Apache-2.0 permite uso comercial sin restricciones significativas, pero conviene revisar la licencia del modelo base `jhu-clsp/mmBERT-base` (también Apache-2.0 según los metadatos).
- El uso mediante `deepmultilingualpunctuation` requiere `transformers` 4.x, ya que esa librería usa el parámetro `grouped_entities` eliminado en transformers 5.
- La cuantización int8 no es exactamente idéntica al fp32 en el 0,07 % de los tokens, aunque la diferencia es marginal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/punctuation-restoration-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Versión small: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo truecasing complementario: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/punctuation-restoration
- Paquete compatible: https://github.com/oliverguhr/deepmultilingualpunctuation
- Modelo comparable: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
- Modelo comparable: https://huggingface.co/kredor/punctuate-all
