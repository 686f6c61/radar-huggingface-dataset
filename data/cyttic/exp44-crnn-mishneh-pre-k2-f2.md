# cyttic/exp44-crnn-mishneh-pre-k2-f2

## Resumen
`exp44-crnn-mishneh-pre-k2-f2` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario `cyttic` dentro del experimento `exp44`, dedicado al método de "paginas sin etiquetar". Se trata de una red neuronal recurrente convolucional (CRNN) con decodificacion CTC entrenada sobre 50.000 lineas sinteticas de escritura hebrea sefardi, con el objetivo de transcribir paginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV).

El modelo se publica como prueba de concepto de una metodologia de preentrenamiento desde cero (run `a_f2_pre_s42`, semilla 42, fold 2) en un escenario de bajos recursos: las imagenes reales y los conjuntos sinteticos no se publican y la evaluacion se limita a dos paginas de desarrollo (152 lineas) con metrica greedy. Su relevancia radica en que documenta un flujo completo de HTR para escritura hebrea historica, una combinacion linguistico-paleografica poco cubierta por los modelos generalistas, y en que expone de forma transparente metricas muy altas de error (CER 0,3527, WER 0,9602) que sirven como linea base para iteraciones posteriores.

Con 5.329.926 parametros, licencia MIT y pesos en safetensors, el modelo es pequeno y cabe en cualquier GPU de consumo, aunque su pipeline de inferencia (reconocimiento sobre recortes de linea) y la ausencia de datos de entrenamiento y de idioma declarados limitan su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (reconocimiento de lineas de imagen; longitud no disponible) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | hebreo (manuscrito historico, escritura sefardi); no declarado en metadatos |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una CRNN clasica para HTR: capas convolucionales que extraen caracteristicas de la imagen de linea, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida con perdida CTC, lo que permite alinear caracteres con la imagen sin segmentacion previa. El modelo se entrena desde cero (pretrain from scratch), sin inicializacion desde un modelo de vision o de lenguaje, dentro del run `a_f2_pre_s42` (semilla 42, fold 2) del experimento `exp44`.

Los datos de entrenamiento son 50.000 lineas sinteticas generadas localmente (conjunto `mt_glyph_a_f2_50k`), no publicadas. La evaluacion se realiza sobre dos paginas de desarrollo del manuscrito *Mishneh Torah* (British Library, Or. 10037) con transcripciones del grupo de hebreo de la HTR Winter School 2025. No se informa de numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades
- Reconocimiento de texto manuscrito hebreo en imagenes de linea (transcripcion a caracteres).
- Decodificacion CTC con alineacion implicita, sin necesidad de segmentar palabras o caracteres.
- Entrenamiento especifico para escritura sefardi del siglo XV (manuscrito *Mishneh Torah*).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking".
- No se declara capacidad multilingue: el modelo esta orientado al hebreo y su soporte de otros idiomas no esta documentado.
- No se declara vision general, audio ni otras modalidades fuera de la lectura de lineas de imagen.

## Casos de uso
- Transcripcion de manuscritos hebreos historicos: el modelo procesa recortes de linea y devuelve una transcripcion CTC, util como linea base en proyectos de digitalizacion de colecciones sefardies.
- Investigacion en HTR de bajos recursos: sirve como punto de partida (CER 0,3527 en dos paginas) para comparar metodologias de preentrenamiento sintetico frente a modelos preentrenados en vision.
- Generacion de datos sinteticos para entrenamiento: el flujo `mt_glyph_a_f2_50k` de 50.000 lineas sinteticas puede replicarse para aumentar corpus de escritura hebrea historica.
- Prototipado de pipelines de digitalizacion: al ser un modelo de 5,3 M de parametros, permite iterar rapido sobre preprocesado de imagenes y segmentacion de lineas antes de escalar a modelos mayores.
- Evaluacion comparativa de decodificadores CTC: util para medir el impacto de cambios en el vocabulario, normalizacion o aumento de datos sobre CER y WER.
- Docencia y formacion en HTR: ejemplo reproducible de CRNN CTC con licencia MIT y pesos abiertos para explicar el ciclo completo de entrenamiento y evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0,3527 | 2 paginas de desarrollo, 152 lineas |
| WER (greedy) | 0,9602 | 2 paginas de desarrollo, 152 lineas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parametros); no se proporcionan mediciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el repositorio solo contiene pesos safetensors, sin scripts de inferencia, configuracion de vLLM, llama.cpp, Ollama ni TGI documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento, ni licencia de alternativas). Se indica "no disponible" para la comparativa.

## Limitaciones y advertencias
- Metricas de error muy elevadas en la evaluacion publicada (CER 0,3527 y WER 0,9602 sobre 152 lineas), insuficientes para uso en produccion sin una revision humana.
- Evaluacion limitada a dos paginas de desarrollo de un unico manuscrito; no hay validacion en otros manuscritos ni en otras escrituras hebreas.
- Los datos de entrenamiento (conjunto sintetico `mt_glyph_a_f2_50k`) y las imagenes no se publican, por lo que no es posible reproducir el entrenamiento ni auditar el sesgo del corpus.
- El campo de idiomas no esta declarado en los metadatos; el soporte de hebreo se infiere de la model card, no de una especificacion formal.
- Riesgo de alucinacion y de transcripciones incorrectas en caracteres poco representados en el conjunto sintetico.
- Licencia MIT: permite uso comercial, pero las transcripciones de origen (HTR Winter School 2025) estan bajo CC BY-SA 4.0 y las imagenes pertenecen a The British Library / The National Library of Israel (proyecto Ktiv), con condiciones propias que deben respetarse.
- No se incluyen scripts de inferencia ni pipeline documentado; el integrador debe construir el preprocesado de lineas y la decodificacion CTC.
- Modelo experimental (prefijo `exp44`, run `a_f2_pre_s42`): sin garantias de mantenimiento ni de soporte.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (The National Library of Israel): no disponible en la informacion proporcionada
- The British Library, Or. 10037: no disponible en la informacion proporcionada
