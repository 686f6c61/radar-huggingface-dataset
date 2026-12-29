# cyttic/exp44-crnn-mishneh-ft-k9-f2

## Resumen

`exp44-crnn-mishneh-ft-k9-f2` es un modelo de reconocimiento de texto manuscrito (HTR) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) entrenada con pérdida CTC para leer líneas de escritura manuscrita hebrea sefardí del siglo XV. Concretamente, es el ajuste fino (finetune) del modelo previo `cyttic/exp44-crnn-mishneh-pre-k9-f2` sobre el segundo manuscrito de prueba del método de "páginas sin etiquetar" (experimento 44), ejecución `d_f2_ft_s42`, semilla 42, pliegue (fold) 2.

El modelo se ha entrenado con 669 líneas transcritas procedentes de 9 páginas del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, 15th c., escritura sefardí). Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025, y las imágenes del proyecto "Ktiv" de la British Library y la National Library of Israel. Sobre las páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy) obtiene un CER de 0.0353 y un WER de 0.1558.

Su relevancia es acotada pero concreta: es un modelo de nicho para digitalización de manuscritos hebreos históricos, con licencia MIT y pesos en safetensors, de tamaño muy reducido (unos 5,33 millones de parámetros según los metadatos del Hub), lo que permite ejecutarlo en hardware muy modesto. No obstante, el propio autor no publica las imágenes ni los conjuntos sintéticos, y no hay pipeline declarado ni resultados de benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/HTR por lineas, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura hebrea sefardi; el Hub no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, un esquema clasico en reconocimiento de texto manuscrito por lineas: capas convolucionales para extraer caracteristicas de la imagen de la linea, seguidas de capas recurrentes que modelan la secuencia temporal y una cabeza de clasificacion decodificada con CTC sin necesidad de alineamiento caracter a caracter. No se dispone de detalle sobre el numero de capas, el tipo de celda recurrente ni las dimensiones internas.

El entrenamiento parte de `cyttic/exp44-crnn-mishneh-pre-k9-f2` (pretraining/etapa previa) y se realiza un ajuste fino con 669 lineas transcritas de 9 paginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, 15th c., escritura sefardi). Las transcripciones son del grupo de hebreo de la HTR Winter School 2025 (coordinado por Bianca Plattner), bajo licencia CC BY-SA 4.0. No se indica si hubo aumentacion de datos, datos sinteticos, RLHF ni ninguna otra tecnica de optimizacion en el proceso de finetune.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre escritura hebrea sefardi medieval.
- Decodificacion CTC de secuencia completa por linea de imagen.
- Modelo extremadamente compacto (5,33 M de parametros), apto para inferencia en CPU.
- No dispuesto: generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo thinking, audio ni multilingue.
- No es un modelo conversacional ni un LLM: su salida es una transcripcion de la linea de imagen de entrada.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas de imagen a texto para proyectos de preservacion y acceso (bibliotecas, archives, investigadores de estudios judaicos).
- Transcripcion asistida para edicion critica: los investigadores pueden pasar imagenes de lineas del *Mishneh Torah* Or. 10037 y obtener una transcripcion base con CER ~3,5 % sobre las paginas de desarrollo.
- Pipelines de HTR en colecciones hebreas: integrar el modelo como etapa de reconocimiento de lineas dentro de un sistema mayor (deteccion de lineas + reconocimiento + postproceso).
- Procesos a gran escala en hardware modesto: al tener 5,33 M de parametros, puede ejecutarse en CPU para lotes masivos de imagenes sin GPU dedicada.
- Investigacion en HTR de bajo recurso: sirve como punto de partida o referencia para comparar metodos semisupervisados ("paginas sin etiquetar", experimento 44) en escrituras historicas.
- Prototipado de modelos de reconocimiento de escritura semitica: como base para experimentos de transferencia a otros corpus hebreos o sefardies con ajuste fino adicional.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre las paginas de desarrollo (2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0.0353 |
| WER | 0.1558 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. No se dispone de pruebas en MMLU, HumanEval, GSM8K ni similares, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (modelo de 5,33 M de parametros en safetensors, del orden de decenas de MB); no se proporciona cifra exacta.
- GPU recomendadas: no disponible; por tamano cabe en cualquier GPU consumer (integrada o dedicada) e incluso en CPU.
- Cabe en GPU consumer: si, con amplio margen (el tamano del repo es de 0.0 GB segun el Hub).
- Opciones de despliegue: no disponible; no hay pipeline declarado ni configuraciones publicadas de vLLM, llama.cpp, Ollama o TGI. Es previsible que requiera un script de inferencia propio basado en PyTorch/CTC.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (CRNN CTC para HTR hebreo).

## Limitaciones y advertencias

- Entrenado unicamente sobre 669 lineas transcritas de un unico manuscrito (Mishneh Torah Or. 10037); la generalizacion a otros manuscritos, autores, periodos o estilos de escritura hebrea no esta demostrada.
- CER de 0.0353 y WER de 0.1558 sobre solo 2 paginas de desarrollo (152 lineas): metrica con muestra pequena y en decodificacion greedy, por lo que la variabilidad puede ser alta.
- No se publican las imagenes ni los conjuntos sinteticos, por lo que no es posible reproducir exactamente el entrenamiento ni la evaluacion.
- Las transcripciones usadas provienen de material con licencia CC BY-SA 4.0; el modelo se publica con licencia MIT, pero conviene revisar las implicaciones de la licencia de los datos fuente.
- Riesgo de alucinacion/errores en caracteres hebreos poco frecuentes, signos diacriticos y abreviaturas; no se dispone de estudio especifico de sesgos.
- No es un modelo de proposito general: no genera texto, no razona, no soporta tool calling ni conversacion.
- El Hub no declara idiomas ni pipeline, lo que dificulta el uso directo con librerias de alto nivel.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f2
- Modelo previo (base del finetune): https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f2
- Repositorio de transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imagenes y contexto del manuscrito: proyecto "Ktiv" de la British Library / The National Library of Israel (Or. 10037).
