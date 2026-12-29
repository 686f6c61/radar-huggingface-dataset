# cyttic/exp44-crnn-mishneh-ft-k9-f1

## Resumen

`exp44-crnn-mishneh-ft-k9-f1` es un modelo de reconocimiento de texto manuscrito (HTR) para hebreo, publicado por el usuario `cyttic` en Hugging Face. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con salida CTC entrenado para transcribir lineas de manuscritos hebreos medievales. Concretamente, es el resultado del ajuste fino (`run d_f1_ft_s42`, semilla 42, fold 1) del checkpoint base `cyttic/exp44-crnn-mishneh-pre-k9-f1`, dentro del experimento `exp44` sobre el metodo de paginas sin etiquetar.

El modelo se ha entrenado con 684 lineas transcritas procedentes de 9 paginas del *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardi). Su relevancia radica en que aborda un caso de uso muy especifico y de gran valor para proyectos de humanidades digitales: la transcripcion automatica de manuscritos hebreos con caligrafia historica, un dominio con escasez de datos etiquetados.

El repo pesa 0.0 GB y los metadatos del Hub declaran 5.329.926 parametros. No se publican imagenes de linea ni conjuntos sinteticos; el modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, opera sobre imagenes de linea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con capa de salida CTC, un esquema clasico en reconocimiento de texto manuscrito: las capas convolucionales extraen caracteristicas de la imagen de linea, las recurrentes modelan la secuencia y la decodificacion CTC alinea simbolos con la salida sin necesidad de segmentacion por caracter. El checkpoint deriva de un ajuste fino sobre `cyttic/exp44-crnn-mishneh-pre-k9-f1` con semilla 42 y fold 1.

El entrenamiento utilizo 684 lineas transcritas de 9 paginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardi), en el marco del metodo descrito como "unlabelled-pages method (exp44)". No se especifican en la informacion disponible el numero de tokens, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO (ambas poco habituales en modelos OCR). Las transcripciones de referencia provienen de la HTR Winter School 2025, grupo de hebreo, bajo licencia CC BY-SA 4.0, y las imagenes del proyecto Ktiv de la British Library y la National Library of Israel.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo, especificamente escritura sefardi del siglo XV.
- Transcripcion a nivel de linea de imagen mediante decodificacion CTC.
- Ajuste fino a un manuscrito concreto con un volumen reducido de paginas etiquetadas (9 paginas, 684 lineas).
- Evaluacion mediante CER (Character Error Rate) y WER (Word Error Rate).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: no disponible (la informacion solo refiere hebreo).

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales: el modelo transcribe lineas de imagen de manuscritos con escritura sefardi, reduciendo el trabajo manual de catalogacion en proyectos de humanidades digitales.
- Enriquecimiento de catalogos de bibliotecas: aplicable en pipelines de digitalizacion (por ejemplo, sobre fondos descritos en el proyecto Ktiv) para generar transcripciones preliminares de referencia.
- Investigacion filologica asistida: permite obtener transcripciones aproximadas de un texto como el *Mishneh Torah* para busqueda y extraccion de pasajes antes de la revision humana.
- Reutilizacion como punto de partida para ajuste fino: al ser un modelo pequeno (~5,3 M de parametros) y con licencia MIT, sirve como base para afinar sobre otros manuscritos hebreos con pocas paginas etiquetadas.
- Evaluacion de metodos de aprendizaje con paginas sin etiquetar: el propio checkpoint documenta una ejecucion (`d_f1_ft_s42`) del metodo exp44, util para reproducir experimentos de HTR de bajo recurso.
- Procesado en local sin GPU de altas prestaciones: su tamano reducido permite ejecutar la inferencia en CPU o en GPU de consumo, adecuado para entornos de investigacion sin infraestructura dedicada.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a las paginas de desarrollo (2 paginas, 152 lineas, decodificacion greedy). No se proporcionan comparativas con otros modelos.

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.0252 | Desarrollo: 2 paginas, 152 lineas (greedy) |
| WER | 0.1117 | Desarrollo: 2 paginas, 152 lineas (greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~5,3 M de parametros el modelo es muy ligero y cabe con holgura en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requiere A100 ni H100.
- Cabe en GPU consumer: si.
- Opciones de despliegue: no disponibles en la informacion facilitada (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN de vision, esos motores de LLM no son el cauce natural).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables del mismo autor, mismo tamano o misma tarea (HTR de hebreo con CRNN CTC). Se indica como "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k9-f1 | 5.329.926 | no aplica (OCR) | CER 0.0252 / WER 0.1117 (dev) | MIT | Hugging Face |
| exp44-crnn-mishneh-pre-k9-f1 (checkpoint base) | no disponible | no aplica (OCR) | no disponible | no disponible | Hugging Face (referenciado) |
| Otros modelos HTR de hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta ajustado a un unico manuscrito (*Mishneh Torah*, British Library Or. 10037, escritura sefardi del siglo XV); su generalizacion a otras manos, epocas o tradiciones graficas no esta documentada.
- El conjunto de desarrollo es minimo (2 paginas, 152 lineas), por lo que las metricas CER/WER pueden no reflejar el rendimiento en el conjunto completo de 9 paginas ni en datos externos.
- No se publican imagenes de linea ni conjuntos sinteticos, lo que dificulta la reproduccion completa del entrenamiento.
- Riesgo de errores en decodificacion greedy (CER 2,52 % y WER 11,17 % en desarrollo); en produccion se recomienda revision humana.
- Sesgos conocidos: no disponibles en la informacion facilitada.
- Limitaciones de contexto o idioma: el ambito linguistico documentado es hebreo manuscrito; no hay datos de otros idiomas.
- Restricciones de licencia: el modelo se publica bajo MIT, pero las transcripciones de referencia (HTR Winter School 2025, grupo de hebreo) estan bajo CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel (proyecto Ktiv); su reutilizacion esta sujeta a esas condiciones.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f1
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f1
- Repositorio de transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (British Library / National Library of Israel): no disponible como enlace directo en la informacion facilitada
