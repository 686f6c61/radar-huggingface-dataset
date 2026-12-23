# Lucasgitguy-co/Ultimate-OCR-v3-GGUF

## Resumen

Ultimate-OCR-v3-GGUF es la distribucion cuantizada en formato GGUF del modelo Ultimate-OCR-v3, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR) y extraccion de texto a partir de imagenes de documentos. Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo base cuenta con 752.393.024 parametros y esta etiquetado como derivado de la familia Qwen 3.5, con un total de 2007 descargas en el Hub en el momento de la consulta.

La relevancia de esta publicacion radica en que ofrece el modelo en un formato ejecutable localmente con llama.cpp (pesos en `model.gguf` y proyector visual en `mmproj.gguf`), ademas de variantes cuantizadas dinamicas con matriz de importancia (`imatrix.gguf`) que reducen la divergencia KL frente a los cuantizados estandar. El autor ha publicado tambien versiones posteriores (Ultimate-OCR-4 y Ultimate-OCR-4-Autocorrect) con mejoras en escritura manuscrita, lo que conviene tener en cuenta al evaluar la version 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como Qwen 3.5; multimodal image-text-to-text con proyector visual separado) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF BF16, Q3_K_M, Q4_K_M, Q5_K_M (variantes dinamicas `-dyn-` con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf` + `mmproj.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es una variante cuantizada de Ultimate-OCR-v3, con pesos BF16 en `model.gguf` y el proyector visual en un archivo separado `mmproj.gguf`, lo que confirma una arquitectura multimodal con vision encoder y language model. Los tags del repositorio lo asocian a Qwen 3.5 y al pipeline image-text-to-text, pero no se detallan el numero de capas, la dimension de atencion ni el mecanismo de atencion concreto.

En cuanto al entrenamiento, la model card del repositorio GGUF no describe el proceso completo; remite a la model card del modelo base y al repositorio de GitHub (`github.com/Gitguy268/ultimate-ocr-v3`) para los scripts de entrenamiento y evaluacion. Si se menciona que la version 4 posterior fue entrenada adicionalmente con escritura manuscrita, con mejoras de CER en IAM (3,89 % a 2,63 %), GNHK (7,69 % a 6,07 %) y FUNSD (3,71 % a 3,49 %), lo que da una referencia del rendimiento de la version 3 en esos mismos conjuntos. El dataset citado en los metadatos es `nielsr/funsd`. No se indica uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de documentos escaneados, con extraccion de texto mediante prompt en lenguaje natural.
- Procesamiento multimodal image-text-to-text: acepta imagen y texto como entrada y genera texto.
- Extraccion de texto en documentos con diseno complejo, segun el dataset FUNSD empleado.
- Ejecucion local mediante `llama-mtmd-cli` de llama.cpp, con soporte de proyector visual (`--mmproj`).
- Soporte de cuantizacion dinamica con matriz de importancia para reducir la perdida de calidad frente a BF16.
- Capacidad conversacional (tag `conversational` en el Hub).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Digitalizacion de archivo administrativo: el modelo permite extraer el texto de formularios y documentos escaneados (FUNSD es precisamente un dataset de formularios) ejecutandose en local con llama.cpp, lo que resulta adecuado para entornos con requisitos de privacidad donde no se quiere enviar documentos a una API externa.
- Automatizacion de entrada de datos en back office: a partir de una imagen de factura o formulario, el modelo devuelve el texto reconocido que despues se puede pasar a un parser estructurado, reduciendo el trabajo manual de transcripcion.
- Procesamiento por lotes en servidor sin GPU de gran tamano: las variantes Q3_K_M (427,8 MiB) y Q4_K_M (516,5 MiB) permiten desplegar el OCR en maquinas con poca memoria, lo que encaja en pipelines de digitalizacion masiva con CPU.
- Integracion en aplicaciones de escritorio o moviles con llama.cpp: el par `model.gguf` + `mmproj.gguf` es el formato nativo de llama.cpp, por lo que se puede incrustar en herramientas locales de captura de pantalla o escaneo sin dependencias de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: gracias a los archivos de calibracion y a las metricas de divergencia KL publicadas, el modelo sirve como caso de estudio para medir el impacto de la cuantizacion dinamica en tareas de vision-lenguaje.
- Base para fine-tuning especifico de dominio: el repositorio incluye una carpeta `training/` que explica como entrenar y afinar el modelo, lo que permite adaptarlo a tipografias o formularios propios de una organizacion.
- Prototipado rapido de OCR con MLX u OpenVINO: al existir variantes para esos runtimes, el mismo modelo puede desplegarse en Apple Silicon o en hardware Intel con los formatos optimizados correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible para Ultimate-OCR-v3-GGUF. La model card solo aporta datos comparativos de la version posterior (Ultimate-OCR-4) frente a la version 3 en tasa de error de caracteres (CER):

| Conjunto | Ultimate-OCR-v3 (CER) | Ultimate-OCR-4 (CER) |
|---|---:|---:|
| IAM (manuscrito) | 3,89 % | 2,63 % |
| GNHK (manuscrito) | 7,69 % | 6,07 % |
| FUNSD (formularios) | 3,71 % | 3,49 % |

Ademas, se publican metricas de divergencia KL de las cuantizaciones dinamicas frente a BF16 en texto retenido (menor es mejor):

| Archivo | MiB | KLD | Plain MiB | Plain KLD |
|---|---:|---:|---:|---:|
| `Ultimate-OCR-v3-dyn-Q3_K_M.gguf` | 427,8 | 0,06694 | 449,9 | 0,098369 |
| `Ultimate-OCR-v3-dyn-Q4_K_M.gguf` | 516,5 | 0,020853 | 509,9 | 0,027305 |
| `Ultimate-OCR-v3-dyn-Q5_K_M.gguf` | 634,8 | 0,004023 | 553,9 | 0,009178 |

El autor advierte que estas metricas de calibracion y KL se calcularon solo con texto, por lo que no miden la calidad image-to-text.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; como referencia, los archivos cuantizados ocupan entre 427,8 MiB (Q3_K_M dinamico) y 634,8 MiB (Q5_K_M dinamico), a lo que hay que sumar el proyector visual `mmproj.gguf` y la memoria de contexto y activaciones. El repo completo ocupa 3,4 GB.
- GPU recomendadas: no se especifican; por el tamano del modelo (752 millones de parametros) cabe en GPU de consumo como una RTX 3060 o superior, y tambien en Apple Silicon mediante la variante MLX.
- Cabe en GPU de consumo: si, con margen amplio en las cuantizaciones Q3_K_M a Q5_K_M; la version BF16 requiere mas memoria pero sigue siendo manejable en tarjetas de 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli -m model.gguf --mmproj mmproj.gguf --image scan.png -p "..."`), MLX (variante `Ultimate-OCR-v3-MLX`), OpenVINO (variante `Ultimate-OCR-v3-OpenVINO`) y el repositorio original en BF16. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio autor publica las versiones Ultimate-OCR-4 y Ultimate-OCR-4-Autocorrect, que mejoran los CER de la version 3 en IAM, GNHK y FUNSD segun la tabla anterior, y existen variantes del mismo modelo en MLX y OpenVINO.

| Modelo | Parametros | Contexto | CER FUNSD | Licencia | Formato |
|---|---|---|---|---|---|
| Ultimate-OCR-v3-GGUF | 752.393.024 | no disponible | 3,71 % (heredado de v3) | Apache 2.0 | GGUF |
| Ultimate-OCR-4 | no disponible | no disponible | 3,49 % | no disponible | no disponible |
| Ultimate-OCR-4-Autocorrect | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta etiquetado unicamente para ingles (`language: en`); no hay evidencia de soporte multilingue, lo que limita su uso con documentos en castellano u otros idiomas.
- El autor advierte que la calibracion y las metricas de divergencia KL de las cuantizaciones dinamicas se calcularon solo con texto, por lo que la calidad image-to-text de los cuantizados no esta medida.
- La cuantizacion afecta solo al language model; el proyector visual (`mmproj.gguf`) no se cuantiza, de modo que el ahorro de memoria es parcial.
- Existe una version posterior (Ultimate-OCR-4) con mejor rendimiento en escritura manuscrita; para nuevos despliegues conviene evaluar esa version antes que la 3.
- Riesgo de alucinacion en OCR: no se documentan tasas de error especificas para la version 3 en el repositorio GGUF, solo las cifras heredadas de la comparativa con la version 4.
- La model card no detalla sesgos conocidos, longitud de contexto ni restricciones adicionales; la licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones completas.
- El modelo se publico en diciembre de 2026 y el autor ya ha lanzado versiones superiores, por lo que puede considerarse una version en desuso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Version OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Version posterior Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Version posterior Ultimate-OCR-4-Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Carpeta de calibracion: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3/tree/main/calibration
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v3
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
