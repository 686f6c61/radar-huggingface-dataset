# KokoAdvice/Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt

## Resumen

Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt es un empaquetado cuantizado en NVFP4 del modelo Qwen4-35B-A3B, concretamente el finetuning «Swift» sin censura («uncensored») y con decensurado aplicado mediante la técnica Heretic, publicado por el usuario KokoAdvice. Se distribuye en el formato propietario `.basalt` para el motor de inferencia Basalt (repositorio en GitHub de jesdga95), no como pesos estándar safetensors o GGUF.

El modelo sigue una arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, tomando como base el modelo Qwen4-35B-A3B de Qwen. El pack se ha generado en un único paso de conversión desde BF16 a NVFP4 con redondeo de búsqueda de escala por mínimos cuadrados (SSR), sin checkpoints intermedios, e incluye la torre de visión, tokenizer original (248.320 ids) y borradores de decodificación especulativa integrados (MTP y DFlash2).

Su relevancia práctica radica en dos factores. Por un lado, el empaquetado ocupa 43,6 GB y permite ejecutar un MoE de 35B en una RTX 5070 Ti con velocidades de decodificación de entre 301 y 518 tokens por segundo y una tasa de acierto de caché de expertos del 98–99 %. Por otro, el modelo ha sido decensurado, lo que lo orienta a casos de uso donde se necesita eliminar rechazos por contenido sensible, algo que el autor documenta con pruebas explícitas de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de vision, MTP y DFlash2 integrados |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo, «A3B») |
| Longitud de contexto | hasta 860.160 tokens según el comando `serve` del autor |
| Tipos de cuantizacion | NVFP4 (expertos) + i8 (cabeza) + q8_0 (dense/MTP/PLE), con round scale search (SSR) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, no safetensors/GGUF) |
| Tamaño del repositorio | 46,8 GB (pack de 43,6 GB) |
| Pipeline | image-text-to-text |
| Libreria | basalt |
| Modelo base | OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic |
| Descargas | 333 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos. El autor no detalla el número de expertos ni la configuración exacta de atención, pero sí indica que el modelo incluye una torre de visión, un borrador MTP (multi-token prediction) y otro borrador DFlash2 para decodificación especulativa, además de una tabla PLE (probablemente positional learned embedding o per-layer embedding) cuantizada a q8_0. El chat sigue el protocolo interno `qwen4` del motor Basalt.

El empaquetado cuantizado parte del checkpoint BF16 de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic y se convierte directamente a NVFP4 en una sola etapa, con redondeo de búsqueda de escala (SSR) aplicado a los expertos y cabeza de salida en int8. El autor reporta un error de peso del 8,13 % para esta conversión, comparado con un 8,56 % del checkpoint de RadixArk, un 9,13 % del checkpoint oficial de NVIDIA, un 9,06 % de GPTQ con estadísticas de activación y un 9,88 % del redondeo ingenuo. La conversión se realizó con el conversor estándar de Basalt 0.9.0, tarda 4.659,5 segundos solo con CPU y requiere unos 150 GB de disco libre. No se documenta el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), ni el procedimiento exacto de la técnica Heretic de decensurado.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo (`--reasoning-effort max`) que produce respuestas extensas y razonadas.
- Generación de código, con pruebas verificadas que producen un archivo HTML autocontenido de 25.651 bytes con SVG y JavaScript embebidos.
- Capacidades matemáticas: 74/75 aciertos en las pruebas del autor.
- Capacidades de código: 28/30 aciertos en las pruebas del autor.
- Soporte multimodal image-text-to-text, con torre de visión incluida.
- Soporte de function calling y tool calling verificada: el modelo emite una llamada y completa conteos entre 1 y 200 sin entrar en bucle.
- Comportamiento sin rechazos ante descripciones gráficas, contenido médico, roleplay hostil y peticiones reformuladas para provocar rechazo (dos de tres muestras hedged en este último caso).
- Decodificación especulativa integrada con borradores MTP y DFlash2.
- Capacidad de contexto extensa, verificada hasta 849.275 tokens durante el prefill.
- Idiomas: no disponible.

## Casos de uso

- **Investigación de seguridad y alineación**: el modelo permite estudiar de forma controlada la eliminación de rechazos y los modos de fallo de un modelo decensurado, útil para laboratorios que analizan comportamientos adversarios. Las pruebas documentadas del autor sirven como referencia de partida.
- **Generación interactiva de código y artículos visuales**: con contexto de hasta 860K tokens y velocidades de 429–446 tok/s en código, puede generar aplicaciones HTML/SVG autocontenidas (como el ejemplo del pelícano ciclista) dentro de un bucle de edición en un IDE o cuaderno.
- **Razonamiento matemático y resolución de problemas**: el 74/75 en las pruebas de matemáticas, unido a la decodificación a 516–518 tok/s en modo matemático, permite usarlo en pipelines de verificación de soluciones y tutoría.
- **Agentes con tool calling en producción**: la verificación de función con conteos estables de 1 a 200 sin bucles permite integrarlo en flujos de automatización, como ejecución de herramientas internas o extracción de datos estructurados desde APIs.
- **Procesamiento multimodal de documentos**: con torre de visión y contexto largo, puede recibir capturas o escaneos y extraer información de documentos extensos en una sola pasada, aprovechando los 12.380 tok/s de prefill a 262K tokens.
- **Roleplay creativo y narrativa sin restricciones**: el decensurado y la ausencia de rechazos en roleplay hostil lo hacen adecuado para generación de ficción o diálogo donde los filtros convencionales interrumpen la narrativa, con la advertencia legal y ética correspondiente.
- **Entrenamiento y evaluación de inferencia especulativa**: los borradores MTP y DFlash2 integrados permiten comparar técnicas de decodificación especulativa y medir ratios de aceptación en un entorno reproducible con Basalt.
- **Despliegue local de bajo coste en GPU de consumo**: al caber en una RTX 5070 Ti con 99 % de caché de expertos, sirve para prototipos y desarrollos donde no se dispone de A100/H100.

## Benchmarks y rendimiento

| Prueba | Resultado | Fuente |
|---|---|---|
| Error de peso NVFP4 SSR (esta conversión) | 8,13 % | Model card del autor |
| Error de peso NVFP4 RadixArk | 8,56 % | Model card del autor |
| Error de peso NVFP4 NVIDIA oficial | 9,13 % | Model card del autor |
| Error de peso NVFP4 GPTQ con stats | 9,06 % | Model card del autor |
| Error de peso NVFP4 redondeo ingenuo | 9,88 % | Model card del autor |
| Error de peso MXFP8 (hermano) | 2,66 % | Model card del autor |
| Matemáticas | 74/75 | Pruebas del autor (Basalt 0.10.0) |
| Código | 28/30 | Pruebas del autor (Basalt 0.10.0) |
| Aciertos de caché de expertos | 98,3–99,3 % | RTX 5070 Ti |
| Uso de PCIe | 0,0 % | RTX 5070 Ti |
| Prefill a 3.850 tokens | 10.638 tok/s | RTX 5070 Ti |
| Prefill a 261.989 tokens | 12.380 tok/s | RTX 5070 Ti |
| Prefill a 849.275 tokens | 5.610 tok/s | RTX 5070 Ti |
| Decode prosa | 301–304 tok/s | RTX 5070 Ti |
| Decode código | 429–446 tok/s | RTX 5070 Ti |
| Decode matemáticas | 516–518 tok/s | RTX 5070 Ti |

No se han publicado resultados de benchmarks MMLU, HumanEval, GSM8K u otros estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: la model card no indica un requisito de VRAM explícito del pack, pero el despliegue de referencia usa `--resident-budget-gib 34` (34 GB de presupuesto residente), lo que sugiere entre 34 y 40 GB de memoria total ocupable por GPU+RAM.
- GPU recomendada del autor: RTX 5070 Ti (16 GB VRAM), funcionando con caché de expertos y 64 GB de RAM del sistema (43,6 GB de pack + tabla de n-gramas en RAM).
- Otras GPU con más de 40 GB de VRAM (A100 80 GB, H100 80 GB) podrían sostener el modelo residente sin offload a RAM, aunque no hay mediciones publicadas.
- Despliegue: motor Basalt 0.9.0 en el comando `serve` (`basalt.exe serve` en el ejemplo; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`).
- Latencia/throughput documentados: prefill 10.638–12.380 tok/s hasta ~262K tokens y 5.610 tok/s a 849K; decode 301–518 tok/s según dominio; todo medido en RTX 5070 Ti.
- Requisitos de construcción: conversión CPU-only de 4.659,5 s y ~150 GB de disco libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / error | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt (este) | 35B totales / 3B activos | hasta ~860K en `serve` | NVFP4 SSR, 8,13 % error | Apache-2.0 | HF, 333 descargas |
| Qwen4-35B-A3B-Uncensored-MXFP8-Basalt (mismo autor) | 35B / 3B | no disponible | MXFP8, 2,66 % error | Apache-2.0 | HF (sibling pack) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | BF16 (sin cuantizar) | Apache-2.0 | HF (modelo base) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | checkpoint NVFP4, 8,56 % error | no disponible | HF (borrador DFlash2) |

Nota: los resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) no están disponibles para ninguno de estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está explícitamente **decensurado** mediante la técnica Heretic y finetuning «Swift»; suprime rechazos en peticiones sensibles (contenido violento, médico, roleplay hostil). No debe usarse en producción orientada a usuario sin moderación adicional.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar publicados que permitan estimar fiabilidad fuera de las pruebas del autor.
- Idiomas soportados: no disponible; no se garantiza calidad multilingüe.
- Se ha eliminado parte del alineamiento del modelo base; puede generar contenido ofensivo, inseguro o sensiblemente erróneo en temas médicos y legales.
- El formato de pesos `.basalt` es propietario del motor Basalt; no es directamente compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estándar, lo que limita portabilidad.
- El pack pesa 43,6 GB en disco y requiere 64 GB de RAM del sistema en la configuración medida; sin suficiente RAM, el offload a RAM/PCIe degrada el rendimiento.
- La licencia Apache-2.0 heredada de Qwen4-35B-A3B puede requerir revisión de los términos del modelo base si el autor original impone condiciones adicionales de uso; la model card no las detalla.
- El modelo está empaquetado en fecha 2026-12-19 y la documentación técnica es escasa (sin detalle de número de expertos, entrenamiento ni idiomas).
- El ejemplo de visualización (`images/pelican-cyclist.gif`) y el HTML generado (25.651 bytes) dependen de la generación en una sola pasada con `--reasoning-effort max`; resultados en otros prompts o configuraciones no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt
- Modelo base (decensurado): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Pack hermano MXFP8: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
