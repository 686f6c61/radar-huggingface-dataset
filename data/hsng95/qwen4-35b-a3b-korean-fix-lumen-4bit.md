# hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit

## Resumen

Qwen4-35B-A3B-Korean-Fix-Lumen-4bit es una cuantización en 4 bits del merge comunitario Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16, distribuida por el usuario hsng95 y empaquetada específicamente para Lumen, un servidor y aplicación local de modelos para Mac con Apple silicon. Se trata de una variante del modelo MoE Qwen4-35B-A3B de la familia Qwen, al que se le han aplicado dos adaptadores LoRA para corregir la fuga de caracteres chinos y texto extranjero en las respuestas en coreano.

El problema que resuelve es concreto: el modelo original mezcla hanja y caracteres chinos en respuestas en coreano con alta frecuencia. Según las mediciones del autor, con el razonamiento desactivado las respuestas en coreano con caracteres chinos bajan de 30 de 48 a 0 de 48, y de 17 de 24 a 0 de 24 con el razonamiento activado, sin degradar el rendimiento (KMMLU: 111 aciertos frente a 106) ni la velocidad de decodificación (39,5 frente a 40,0 tok/s con 6 GB de expertos en memoria).

Es relevante ahora para desarrolladores que necesiten un modelo multimodal (texto e imagen) de 35B con activación dispersa que quepa y funcione con fluidez en un Mac de Apple silicon con memoria unificada moderada, aprovechando el intercambio bajo demanda de los pesos de expertos desde SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de visión separada en BF16 |
| Parametros totales | 35B (denominación del modelo; recuento de parámetros no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según la denominación del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín con group size 64 en pesos de texto; las dos puertas de cada capa en 8-bit; torre de imagen en BF16 sin cambios |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout propio de Lumen; visión en `vision.safetensors`) |

Datos adicionales: pipeline `image-text-to-text`, tamaño del repositorio 32,1 GB, peso de expertos 18,1 GB, torre de visión opcional con 0,9 GB adicionales de memoria, y requisito de 33 GB de espacio libre en disco. Modelo base: `Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16` (revisión `0a46007d`).

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con cómputo disperso, y sobre él se aplicaron dos adaptadores LoRA en el merge intermedio realizado por Bibek: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` sobre las capas de atención y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` sobre la cabeza de salida. El objetivo de esos adaptadores es corregir la fuga de idioma (language leak), es decir, la aparición de hanja, chino u otro texto extranjero en respuestas en coreano. No se especifica en la documentación disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

La conversión a este formato la realiza `scripts/convert_qwen4.py` del repositorio lumen-rs e implica: cuantización afín en 4 bits con group size 64 para los pesos de texto, puertas de cada capa en 8-bit, división en dos de las matrices de expertos fusionadas, renombrado de tensores al esquema que lee Lumen, conservación sin cambios de la torre de imagen en BF16 y exclusión de la cabeza de draft (no se incluye decodificación especulativa). Los cinco archivos de pesos que difieren del build 4-bit sin corregir se listan en `MODIFICATIONS.md`. No hay innovaciones adicionales de arquitectura documentadas (sin attention linear, SSM ni decodificación especulativa).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo de razonamiento opcional activable por petición (por ejemplo, `"reasoning_effort": "high"`); desactivado por defecto.
- Comprensión de imágenes (image-text-to-text), desactivada por defecto y activable con `LUMEN_VISION=1` (0,9 GB extra de memoria).
- Respuestas en coreano con corrección específica de la fuga de caracteres chinos.
- Generación en inglés (el modelo está etiquetado para `ko` y `en`).
- Capacidad de ejecución con intercambio de expertos bajo demanda entre memoria y SSD.
- No hay datos documentados sobre tool calling, function calling, uso de agentes, matemáticas o código; las sesiones de agente largas no han sido probadas según el autor.

## Casos de uso

- Atención al cliente en coreano en local: permite desplegar un asistente multimodal en un Mac sin exponer datos a la nube, con respuestas en coreano libres de hanja, lo que evita el efecto de mezcla de idiomas en producción.
- Clasificación y descripción de imágenes en coreano: con `LUMEN_VISION=1` se pueden procesar capturas, escaneos o fotos y devolver descripciones en coreano sin fugas a chino.
- Traducción y redacción técnica ko-en: el modelo está etiquetado para ambos idiomas y el arreglo de cabeza de salida reduce el texto extranjero espurio en las respuestas coreanas.
- Asistente de análisis de documentos coreanos con razonamiento opcional: para tareas de extracción y síntesis de informes puede activarse `reasoning_effort` alto sólo en las consultas que lo requieran, manteniendo la latencia baja en el resto.
- Prototipado de aplicaciones de IA generativa en Apple silicon: el servidor `lumen-server` puede lanzarse sin interfaz para integrarse en un flujo local de desarrollo o pruebas.
- Evaluación de calidad lingüística en coreano: útil como referencia base para medir fuga de idioma y KMMLU en pipelines internos de validación de modelos.
- Uso educativo y de investigación: permite estudiar técnicas de LoRA para corrección de leakage de idioma en modelos MoE sin necesitar GPUs de datacenter.

## Benchmarks y rendimiento

Comparación publicada por el autor frente al build 4-bit sin corregir (`hsng95/Qwen4-35B-A3B-Lumen-4bit`), con los mismos prompts, semillas y ajustes:

| Metrica | 4-bit sin corregir | Este modelo |
|---|---|---|
| Respuestas en coreano con caracteres chinos, razonamiento desactivado | 30 de 48 | 0 de 48 |
| Respuestas en coreano con caracteres chinos, razonamiento activado | 17 de 24 | 0 de 24 |
| Respuestas en coreano con texto extranjero espurio, razonamiento desactivado | 37 de 48 | 2 de 48 |
| Respuestas en coreano con texto extranjero espurio, razonamiento activado | 20 de 24 | 6 de 24 |
| KMMLU (180 preguntas) | 106 correctas | 111 correctas |
| Decodificación con 6 GB de expertos en memoria | 40,0 tok/s | 39,5 tok/s |

Rendimiento de decodificación medido en el build sin corregir (velocidad casi idéntica según la tabla anterior), en un Mac M3 Max con 36 GB de memoria:

| Expertos en memoria | Decodificación |
|---|---|
| Todos (18,1 GB) | 71 a 73 tok/s |
| 12 GB | 42 a 43 tok/s |
| 8 GB | aproximadamente 34 tok/s |
| 4,6 GB | aproximadamente 24,5 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Mac con Apple silicon, macOS 14 o posterior, y 33 GB de espacio libre en disco (32,1 GB de repositorio).
- Lumen 0.25.0 o superior, que lee el layout de tensores propio de esta conversión. No se ha probado con mlx-lm ni con otras herramientas.
- Memoria total para un prompt corto: aproximadamente 2,4 GB más que la memoria asignada a expertos (por ejemplo, con los 18,1 GB de expertos completos se estima alrededor de 20,5 GB). Para un prompt de 8.000 tokens, aproximadamente 5,4 GB más.
- Si no hay memoria suficiente para todos los expertos, Lumen mantiene una parte en RAM y lee el resto desde SSD; la velocidad de decodificación cae según la tabla de rendimiento hasta aproximadamente 24,5 tok/s con 4,6 GB en memoria.
- La torre de visión añade 0,9 GB de memoria al activar `LUMEN_VISION=1`.
- No hay datos de VRAM para GPUs NVIDIA, ni soporte documentado para vLLM, llama.cpp, Ollama o TGI. No hay latencia medida para prompts largos ni para modelos con menos ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit | 35B MoE (A3B) | no disponible | ko, en | Apache 2.0 | 4-bit, corregido, solo Lumen |
| hsng95/Qwen4-35B-A3B-Lumen-4bit | 35B MoE (A3B) | no disponible | ko, en (etiquetado por herencia) | Apache 2.0 | Build sin corregir: 30 de 48 respuestas coreanas con caracteres chinos |
| Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16 | 35B MoE (A3B) | no disponible | ko, en | Apache 2.0 | Versión BF16 completa, base de esta cuantización |
| Qwen/Qwen4-35B-A3B | 35B MoE (A3B) | no disponible | no disponible | Apache 2.0 | Modelo original sin adaptadores de corrección |

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para Lumen; el layout de tensores es propio y no se ha probado con mlx-lm u otras herramientas de inferencia.
- No se admite entrada de vídeo.
- Con el razonamiento activado siguen apareciendo palabras en inglés en algunas respuestas en coreano: 6 de 24 según el autor.
- Los caracteres chinos seguirán apareciendo si el usuario los solicita explícitamente.
- Las sesiones de agente largas y los idiomas distintos del coreano no se han probado.
- Una respuesta con muestreo puede entrar en un bucle infinito de una misma palabra o carácter; Lumen 0.25.0 y posteriores cortan ese bucle automáticamente.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La corrección de la fuga de idioma es empírica y medida por el autor en un número relativamente pequeño de respuestas (48 y 24 en función de la configuración).
- La diferencia en KMMLU (111 frente a 106 correctas) es demasiado pequeña para concluir superioridad.
- No es una versión oficial de Qwen; el crédito corresponde al equipo de Qwen, a Baguvics y LPFchan por los adaptadores, y a Bibek por el merge.
- No hay información documentada sobre sesgos, riesgo de alucinación cuantificado ni comportamiento en inglés distinto del etiquetado.

## Enlaces

- Hugging Face: https://huggingface.co/hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit
- Modelo base (BF16): https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16/tree/0a46007de508961055d7d53bf6296dfe11667c8c
- Build 4-bit sin corregir: https://huggingface.co/hsng95/Qwen4-35B-A3B-Lumen-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador de atención: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador de cabeza de salida: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio Lumen: https://github.com/rabbitson87/lumen-rs
- Última versión de Lumen: https://github.com/rabbitson87/lumen-rs/releases/latest
- Script de conversión: https://github.com/rabbitson87/lumen-rs/blob/main/scripts/convert_qwen4.py
