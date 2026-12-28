# cyttic/exp44-crnn-mishneh-ft-k2-f1-seed44

## Resumen
`exp44-crnn-mishneh-ft-k2-f1-seed44` es un checkpoint experimental de reconocimiento de texto manuscrito (HTR) en hebreo, publicado por el usuario `cyttic`. Se trata de un modelo CRNN con cabeza CTC (lector de lineas de manuscrito) afinado a partir de `cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44`, semilla 44 y fold 1, dentro de una serie de experimentos denominada exp44 sobre el metodo de paginas sin etiquetar.

El modelo se entrena con solo 153 lineas transcritas de 2 paginas de un manuscrito concreto: el *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardi). Resuelve el problema de reconocer lineas de escritura hebrea historica en un regimen de datos muy escasos, y es relevante como ejemplo reproducible de ajuste fino con pocas etiquetas y evaluacion por CER/WER.

Por su tamano (unos 5,33 millones de parametros) y su caracter experimental, no es un modelo de uso general: su valor esta en documentar resultados de un metodo y en servir de punto de partida para otros experimentos de HTR hebrea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de lineas, no de contexto autorregresivo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible como dato del Hub; entrenado sobre texto hebreo manuscrito |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una red neuronal convolucional recurrente (CRNN) con cabeza de Connectionist Temporal Classification (CTC), orientada a reconocimiento de texto de linea completo sin segmentacion previa de caracteres. Los metadatos del Hub indican 5.329.926 parametros en pesos completos y un repositorio de tamano 0,0 GB.

El entrenamiento descrito es un ajuste fino (finetune) desde el checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44`, con semilla 44 y fold 1, dentro de la ejecucion `a_f1_ft_s44` del experimento exp44. Los datos de entrenamiento son 153 lineas transcritas de 2 paginas del *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardi). Las transcripciones provienen de la HTR Winter School 2025, grupo de hebreo, y las imagenes del proyecto Ktiv (British Library / National Library of Israel). La model card indica que ni las imagenes de lineas ni los conjuntos sinteticos se publican en el repositorio. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Reconocimiento de texto manuscrito en lineas de escritura hebrea sefardi (siglo XV), con salida de transcripcion en caracteres.
- Decodificacion CTC de secuencia completa, sin segmentacion manual de caracteres.
- Ajuste fino con muy pocos datos etiquetados (153 lineas), util para manuscritos con transcripciones escasas.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision general ni modos de pensamiento.
- No se documentan capacidades multilingues genericas: el dominio es la escritura hebrea del manuscrito citado.

## Casos de uso
- Investigacion en HTR con pocas etiquetas: sirve como linea base reproducible para medir el efecto del ajuste fino sobre 153 lineas transcritas, comparando CER y WER en el conjunto de desarrollo.
- Procesamiento de manuscritos hebreos historicos en proyectos de biblioteca digital: se puede aplicar a lineas ya segmentadas de manuscritos sefardies para obtener transcripciones preliminares que despues se revisan manualmente.
- Catalogacion asistida en archivos: generar transcripciones iniciales de lineas y reducir el tiempo de tecleado en fondos con escritura hebraica cursiva.
- Revision de metodos de transcripcion: el modelo documenta un resultado concreto (CER 0,0451 y WER 0,2087 en modo greedy sobre 2 paginas de desarrollo) para comparar con otros enfoques de reconocimiento.
- Reproducibilidad de experimentos: al publicar los pesos en safetensors, otro grupo puede reentrenar o afinarlo con nuevas paginas del mismo manuscrito y la misma semilla.
- Docencia y formacion en HTR: ejemplo practico de CRNN+CTC para grupos que trabajan con la metodologia de la HTR Winter School.

## Benchmarks y rendimiento
Los unicos resultados publicados en la informacion disponible son del conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Desarrollo (2 paginas, 152 lineas) | CER | 0,0451 |
| Desarrollo (2 paginas, 152 lineas) | WER | 0,2087 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como dato publicado; con 5,33 millones de parametros el peso en precision completa ocupa decenas de MB, y la memoria real depende de la libreria de inferencia y del tamano de la linea de entrada.
- GPU recomendadas: no disponibles como dato publicado; por el tamano del modelo, cualquier GPU de consumo moderna es suficiente.
- Cabida en GPU de consumo: si, por el numero de parametros; no hay especificaciones de referencia del autor.
- Opciones de despliegue: no documentadas en la informacion disponible; el formato safetensors permite cargarlo con frameworks de inferencia que soporten CRNN+CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye datos de modelos comparables.

## Limitaciones y advertencias
- Sesgo de dominio: entrenado con 153 lineas de 2 paginas de un unico manuscrito; el rendimiento fuera de ese estilo de escritura sefardi no esta documentado.
- Riesgo de alucinacion: en un modelo CTC no hay generacion libre, pero pueden aparecer transcripciones incorrectas o caracteres espurios; el WER de 0,2087 en desarrollo indica una tasa apreciable de errores por palabra.
- Limitaciones de contexto o idioma: no hay contexto autorregresivo; el modelo procesa lineas, no parrafos ni documentos completos. No se documenta soporte para otros idiomas.
- Restricciones de licencia: la licencia del modelo es MIT, pero las transcripciones de origen son CC BY-SA 4.0, lo que debe tenerse en cuenta al redistribuir datos derivados.
- Disponibilidad de datos: las imagenes de lineas y los conjuntos sinteticos no se publican, lo que dificulta reproducir exactamente el entrenamiento.
- Advertencia de produccion: el repositorio aparece con 0 descargas y 0 likes y con fecha de creacion 2026-12-28; es un checkpoint experimental, no un modelo validado para produccion.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f1-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1-seed44
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
