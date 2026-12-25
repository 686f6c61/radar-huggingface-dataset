# ajensenwaud/Hy4.1-flash-EXL3-3.5-MLX4

## Resumen

Hy4.1-flash-EXL3-3.5-MLX4 es una cuantización comunitaria del modelo Hy4.1-flash de Tencent, publicada por el usuario ajensenwaud. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts), adaptado para ejecutarse en Apple Silicon mediante el motor TensorFold y el formato MLX. El objetivo es reducir el peso del modelo hasta 104 GiB para que quepa en un único MacBook Pro con chip M5 Max (40 núcleos GPU) y 128 GB de memoria unificada, manteniendo una ventana de contexto de 1M tokens.

La cuantización combina EXL3 de 3,5 bits de media (matrices de 3 y 4 bits) para los expertos del MoE con MLX 4-bit para el resto de pesos de texto, mientras que el drafter (modelo de decodificación especulativa) y la torre de visión se mantienen en bf16 sin cuantizar. El pack está pensado para un caso de uso muy concreto: inferencia local multimodal con contexto ultra largo en hardware de consumo Apple. No es un reemplazo directo del modelo original en servidores NVIDIA, y requiere una rama no fusionada de TensorFold para cargarse.

Es relevante ahora porque demuestra que un MoE multimodal de gran escala puede ejecutarse en un portátil con 1M de contexto y velocidades de decodificación de decenas de tokens por segundo, a costa de una pérdida medible de calidad en conocimiento (MMLU) y de una dependencia fuerte de un motor experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con drafter para decodificación especulativa; base tencent/Hy4.1-flash |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 3,5 bits de media para expertos (matrices de 3 y 4 bits); MLX 4-bit para el resto de pesos de texto; bf16 para drafter y torre de imagen |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (license: other, license_name: tencent-hy-license) |
| Formato de pesos | MLX/EXL3 (compatible con TensorFold); tamano del pack: 104 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de tencent/Hy4.1-flash, un modelo MoE multimodal que procesa imagen y texto y genera texto. El pack cuantizado no cambia la arquitectura, solo el formato de los pesos: los expertos del MoE se comprimen con EXL3 a 3,5 bits de media, el resto de pesos de texto pasan a MLX 4-bit y se preservan en bf16 tanto el drafter (usado para decodificación especulativa) como la torre de visión. El resultado ocupa 104 GiB y está diseñado para cargarse con 1M de contexto en un M5 Max de 128 GB.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO; la model card del pack no los menciona y la información proporcionada no los incluye. La innovación técnica destacable de este pack es la combinación de EXL3 para expertos con MLX 4-bit para el resto, más el uso del drafter en bf16 para decodificación especulativa, que permite velocidades de decodificación de 30-68 tok/s en contexto largo sobre un solo portátil. La carga requiere una rama específica de TensorFold (`hy41-flash-exl3`) que no está fusionada en main; otros cargadores EXL3 o MLX no leen este formato.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Razonamiento y conocimiento general, con MMLU de 81,8 % en el pack cuantizado.
- Razonamiento matemático: GSM8K de 94 %.
- Generación de código: HumanEval de 95,0 %.
- Modo "thinking" (etiquetas think): activado por defecto y funcional; desactivado presenta problemas conocidos en TensorFold.
- Contexto ultra largo de hasta 1M tokens, con velocidades de lectura de prompt sostenidas (589-866 tok/s según contexto).
- Decodificación especulativa mediante drafter en bf16.
- Soporte de visión con imágenes JPEG (requiere libjpeg-turbo 3.1.4.1) y WebP (requiere libwebp); no soporta vídeo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de repositorios y documentos largos en local: con 1M de contexto y 589-866 tok/s de lectura de prompt, el modelo puede ingerir codebases completas o libros técnicos en un MacBook Pro y responder preguntas sobre ellos sin dividir el contexto.
- Asistente de programación offline en Apple Silicon: HumanEval del 95 % y velocidades de 66-68 tok/s escribiendo código permiten usar el modelo como copiloto local sin conexión ni coste de API.
- Procesamiento de documentación con imágenes: al combinar visión y contexto largo, se pueden pasar capturas, diagramas o páginas escaneadas junto con texto extenso para extraer información estructurada.
- Investigación y análisis de papers con figuras: el modelo puede leer un artículo completo con sus gráficos y responder preguntas cruzadas entre texto e imagen en una sola ventana de contexto.
- Resolución de problemas matemáticos y razonamiento paso a paso: el modo thinking activado por defecto y GSM8K del 94 % lo hacen adecuado para tutoría o verificación de cálculos en local.
- Prototipado de agentes multimodales en local: útil para desarrolladores que quieran experimentar con flujos de agente que reciben imágenes y texto antes de desplegar en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: el pack incluye métricas frente a la versión MLX 4-bit completa, por lo que sirve como referencia para estudiar el impacto de EXL3 en calidad.

## Benchmarks y rendimiento

Datos publicados en la model card del pack (thinking off, greedy):

| Benchmark | Este pack (EXL3 3,5-bit + MLX 4-bit) | All 4-bit MLX |
|---|---|---|
| MMLU (600 preguntas) | 81,8 % | 84,0 % |
| GSM8K (100) | 94 % | 92 % |
| HumanEval (80) | 95,0 % | 92,5 % |

Velocidad en un M5 Max (40 núcleos GPU), greedy, una conversación, thinking off:

| Contexto | Escritura de código | Respuesta corta | Prosa | Lectura del prompt |
|---|---|---|---|---|
| 32K | 66 tok/s | 56 tok/s | 36 tok/s | 866 tok/s |
| 128K | 68 tok/s | 47 tok/s | 36 tok/s | 797 tok/s |
| 256K | 66 tok/s | 51 tok/s | 30 tok/s | 781 tok/s |
| 1M | 67 tok/s | 43 tok/s | 38 tok/s | 589 tok/s |

Memoria a 1M de contexto: 87,1 GiB tras la carga, con visión activada. El autor señala que la brecha en MMLU (2,2 puntos) es probablemente real por la pérdida de conocimiento de los expertos a 3 bits, mientras que GSM8K y HumanEval están dentro del margen de azar. No se ha comparado con el modelo a precisión completa porque no cabe en la máquina de pruebas.

## Requisitos de hardware

- Memoria: 104 GiB de pesos; 87,1 GiB en memoria tras la carga con 1M de contexto y visión activada. Se necesita un equipo con al menos 128 GB de memoria unificada.
- Hardware probado: un único MacBook Pro con M5 Max (40 núcleos GPU) y 128 GB.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) ni en GPUs de servidor de 80 GB en su forma actual.
- Despliegue: exclusivamente mediante TensorFold, rama `hy41-flash-exl3` (no fusionada), compilada con Zig 0.17.0 y la cadena de herramientas Metal de Xcode. Otros cargadores EXL3 o MLX no son compatibles.
- Comando de referencia: `TF_HY4_DRAFT_BITS=8 zig-out/native/bin/tensorfold-native serve /path/to/this/model --context 1048576 --vision`.
- Latencia y throughput: 43-68 tok/s en decodificación y 589-866 tok/s en lectura de prompt según contexto (ver tabla de rendimiento).
- Dependencias del sistema: libjpeg-turbo 3.1.4.1 para JPEG y libwebp para WebP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-EXL3-3.5-MLX4 (este pack) | no disponible | 1M | MMLU 81,8 %; HumanEval 95,0 % | Tencent Hy License 1.0 | Hugging Face, requiere TensorFold rama `hy41-flash-exl3` |
| Hy4.1-flash (all 4-bit MLX) | no disponible | 1M | MMLU 84,0 %; HumanEval 92,5 % | Tencent Hy License 1.0 | MLX estándar |
| tencent/Hy4.1-flash (original) | no disponible | no disponible | no disponible | Tencent Hy License 1.0 | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a la versión all 4-bit MLX del mismo modelo base: el pack EXL3 pierde 2,2 puntos en MMLU pero gana 2,5 puntos en HumanEval y 2 puntos en GSM8K (dentro del margen estadístico). No hay datos publicados frente a modelos de otros autores.

## Limitaciones y advertencias

- La carga está incompleta: la model card indica que faltan archivos de pesos ("Upload in progress"), por lo que el pack no es funcional hasta que se complete la subida.
- Requiere una rama no fusionada de TensorFold (`hy41-flash-exl3`); los cargadores EXL3 y MLX estándar no pueden leer estos pesos.
- Con thinking desactivado, TensorFold sigue instruyendo al modelo para que piense intensamente y las respuestas se degradan; el arreglo está en el PR TensorFold #11640. Con thinking activado (por defecto) funciona.
- No soporta vídeo. Las imágenes JPEG requieren libjpeg-turbo 3.1.4.1 y las WebP requieren libwebp.
- Pérdida de calidad medible en MMLU (81,8 % frente a 84,0 % del all 4-bit MLX), atribuida a los expertos a 3 bits.
- No se ha comparado con el modelo a precisión completa, por lo que se desconoce la degradación total frente al original.
- Licencia Tencent Hy License 1.0 con términos adicionales para servicios comerciales de API a gran escala (sección 10): revisar antes de uso comercial.
- El pack no está hecho ni respaldado por Tencent.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicar las precauciones habituales en producción.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de lo que herede el modelo base.
- Dependencia de un único entorno probado (M5 Max, 40 núcleos GPU, 128 GB); no hay datos de rendimiento en otras configuraciones.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ajensenwaud/Hy4.1-flash-EXL3-3.5-MLX4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Motor TensorFold (rama `hy41-flash-exl3`): https://github.com/ajensenwaud/TensorFold/tree/hy41-flash-exl3
- PR con el arreglo de thinking off: https://github.com/ashhart/TensorFold/pull/11640
