# Infatoshi/phonon-refiner-1.7b

## Resumen

Phonon refiner 1.7B es un modelo de corrección de transcripciones de voz desarrollado por Infatoshi como componente del proyecto Phonon, una aplicación local de dictado por voz. El modelo recibe la transcripción cruda generada por un motor ASR (Parakeet TDT 0.6B v2) y la reescribe para producir el texto que el hablante realmente pretendía escribir: corrige palabras mal reconocidas y términos técnicos, elimina muletillas y falsos arranques, y aplica el formato correspondiente al modo de escritura activo de la aplicación.

Se trata de un fine-tune de LiquidAI/LFM3-1.7B, un modelo de 1.728.801.536 parámetros, con licencia LFM Open License v1.0 y entrenado exclusivamente con datos de texto sintéticos públicos y limpios (sin audio TTS ni datos personales). El único mecanismo de personalización es la línea de vocabulario incluida en el prompt.

Su relevancia actual reside en que demuestra un enfoque de postprocesado ASR puramente textual, desacoplado del motor de reconocimiento, con evaluación sobre voz real (incluido inglés con acento) y con soporte para decodificación especulativa mediante un drafter DFlash2 que alcanza 4,5 tokens aceptados por paso en Apple M4 Max.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de LiquidAI/LFM3-1.7B; pesos en MLX y GGUF) |
| Parámetros totales | 1.728.801.536 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX g64 con atención a 6 bits y embeddings a 8 bits); GGUF Q4_K_S con embeddings y head a 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (MLX), GGUF, drafter GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base LiquidAI/LFM3-1.7B. La información disponible no detalla la arquitectura interna del modelo base (tipo de bloque, mecanismos de atención o diseño híbrido), por lo que este dato queda como no disponible. Los pesos se distribuyen en dos formatos cuantizados a partir del mismo modelo fusionado en bf16: una versión MLX 4-bit g64 (con atención a 6 bits y embeddings a 8 bits) y una versión GGUF Q4_K_S (con embeddings y head a 4 bits), ambas derivadas del mismo checkpoint.

El entrenamiento utilizó únicamente datos de texto sintéticos públicos y limpios, sin audio TTS y sin datos personales (ni dictados, ni diccionarios, ni reuniones). No se especifica el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La revisión documentada (Light v2c, clean-room) mejora respecto a la revisión anterior `en_v6_avg` (`2a2f6ef`) en dictado con énfasis, limpieza de disfluencias, números hablados, comandos de maquetación dictados, recuperación de mayúsculas en entidades, inglés con acento y estabilidad en clips ruidosos, manteniéndose compatible con el drafter especulativo DFlash2 incluido (4,5 tokens por paso en M4 Max, 49,95 % de aceptación de tokens borrador).

El prompt de inferencia está fijado exactamente al formato de entrenamiento: un turno de sistema con la instrucción de reescritura, la línea de modo de escritura, y opcionalmente líneas de vocabulario, texto en pantalla (primeras 350 palabras) y texto previo al cursor (últimas 40 palabras); un turno de usuario con la transcripción cruda; plantilla de chat con thinking desactivado (`enable_thinking: false`), decodificación greedy, sin penalización de repetición y un máximo de 1,5 veces los tokens de la transcripción más 32 tokens nuevos.

## Capacidades

- Reescritura de transcripciones ASR: corrige errores de reconocimiento y términos técnicos manteniendo el estilo de redacción y las mayúsculas del hablante.
- Eliminación de disfluencias: suprime muletillas, falsos arranques y repeticiones.
- Normalización de números hablados y comandos de maquetación dictados (por ejemplo, comandos de formato hablados).
- Procesamiento de autocorrecciones habladas (spoken self-corrections).
- Recuperación de mayúsculas en entidades (nombres propios, acrónimos, marcas) mediante la línea de vocabulario.
- Continuación sensible al contexto: usa el texto previo al cursor para ajustar mayúsculas iniciales cuando se continúa a mitad de frase.
- Adaptación al modo de escritura: cuatro modos definidos en `phonon_refiner.json`.
- Robustez ante inglés con acento (evaluado en seis grupos de acento) y ante clips ruidosos o cortos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking (este último se desactiva explícitamente).

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo recibe la transcripción cruda de Parakeet TDT 0.6B v2 y la convierte en texto limpio y formateado, integrándose como etapa de postprocesado en la app Phonon.
- Corrección de términos técnicos en entornos de desarrollo: con la línea de vocabulario se pueden inyectar nombres de API, identificadores y acrónimos para que el dictado los reproduzca con la grafía correcta.
- Redacción de correos y mensajes: el modo de escritura correspondiente aplica el formato adecuado al destino del texto, eliminando muletillas de la transcripción oral.
- Documentación técnica dictada: la recuperación de mayúsculas en entidades y la corrección de términos permiten generar texto utilizable en notas y documentación sin retoque manual.
- Continuación de frases a mitad de línea: la línea `Before cursor` con las últimas 40 palabras permite ajustar la mayúscula inicial y mantener la coherencia con el texto ya escrito en el editor.
- Limpieza de transcripciones en inglés con acento: el modelo está evaluado sobre 4.782 clips de seis grupos de acento, lo que lo hace adecuado para usuarios no nativos.
- Estabilización de clips ruidosos o cortos: la revisión reduce a 10 de 3.319 (0,30 %) los clips ruidosos o cortos que producen salida vacía, útil en entornos con micrófonos de calidad variable.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando la revisión Light v2c con la anterior `en_v6_avg` (`2a2f6ef`), con decodificación greedy del GGUF Q4_K_S:

| Medida | Anterior (`2a2f6ef`) | Esta revisión (Light v2c) |
|---|---:|---:|
| Comandos de maquetación hablados, peor modo (150 ítems x 4 modos) | 97,3 % | 98,7 % |
| Trampas de palabras comando literales activadas erróneamente (200 ítems) | 0,0 % | 0,0 % |
| Números hablados, peor modo (300 ítems x 4 modos) | 96,7 % | 99,0 % |
| Autocorrecciones habladas, peor modo (96 ítems x 4 modos) | 95,8 % | 96,9 % |
| WER en dictado con énfasis (240 clips) | 7,60 % | 6,97 % |
| WER en limpieza de disfluencias (250 clips) | 11,06 % | 7,62 % |
| Inglés real con acento, 6 grupos (4.782 clips, WER macro) | 9,92 % | 9,87 % |
| Recuerdo medio de entidades STD/VOC/SCR/CLU (552 utts, 1.493 términos) | 88,2 % | 88,5 % |
| Inserciones falsas en condición negativa (552 utts) | 0,7 % | 0,7 % |
| Clips ruidosos y cortos con salida vacía (3.319 clips) | 18 (0,54 %) | 10 (0,30 %) |
| Entradas limpias y con acento no vacías con salida vacía (16.995 filas) | 0 | 0 |
| Concordancia de mayúsculas en continuación antes del cursor con `en_v6_avg` (398 filas) | 98,2 % (gold) | 99,75 % (0 repeticiones en cola) |

Además, en 50 prompts de dictado con forma real en los cuatro modos sobre Apple M4 Max, la decodificación especulativa con el drafter incluido coincide con la salida greedy no especulativa en 50 de 50 casos, a 4,5 tokens aceptados por paso (49,95 % de aceptación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el GGUF Q4_K_S ocupa 988.453.504 bytes (aproximadamente 0,99 GB) y el safetensors MLX 4-bit ocupa 1.133.072.561 bytes (aproximadamente 1,13 GB).
- GPU recomendadas: no disponible. La model card documenta ejecución en Apple M4 Max mediante MLX y mediante el motor nativo con llama.cpp.
- Compatibilidad con GPU de consumo: el tamaño de los pesos cuantizados (en torno a 1 GB) sugiere que cabe en GPU de consumo, aunque no se proporcionan requisitos oficiales.
- Opciones de despliegue: motor nativo de Phonon, llama.cpp (formato GGUF) y MLX en Apple Silicon. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 4,5 tokens aceptados por paso con decodificación especulativa DFlash2 en M4 Max; no se publican cifras de latencia absoluta ni throughput en tokens por segundo.
- El drafter especulativo DFlash2 ocupa 214.803.168 bytes (aproximadamente 0,21 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phonon refiner 1.7B | 1.728.801.536 | no disponible | LFM Open License v1.0 | Hugging Face (MLX y GGUF) | Fine-tune especializado en postprocesado de dictado |
| LiquidAI/LFM3-1.7B | 1,7 B (aproximado) | no disponible | no disponible | Hugging Face | Modelo base del que deriva el refiner |
| Alternativas de postprocesado ASR | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta soporte multilingüe.
- El modelo está diseñado exclusivamente para reescribir transcripciones de dictado; su uso fuera de ese dominio no está evaluado.
- Riesgo de inserciones falsas en condiciones negativas: 0,7 % en 552 utterances.
- Puede producir salidas vacías en clips ruidosos o cortos: 0,30 % de 3.319 clips en la revisión actual.
- El recuerdo de entidades es del 88,5 % de media, por lo que algunos términos pueden no recuperarse correctamente.
- La licencia LFM Open License v1.0 impone condiciones específicas; debe revisarse el archivo `LICENSE` antes de un uso comercial.
- El prompt debe respetarse exactamente como en el entrenamiento (turno de sistema, líneas de contexto, thinking desactivado, decodificación greedy, sin penalización de repetición); desviarse de ese formato puede degradar la calidad.
- No se documentan sesgos específicos del modelo; al ser un fine-tune sobre un modelo base, puede heredar sesgos de este.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Infatoshi/phonon-refiner-1.7b
- Repositorio del proyecto Phonon: https://github.com/Infatoshi/phonon
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
