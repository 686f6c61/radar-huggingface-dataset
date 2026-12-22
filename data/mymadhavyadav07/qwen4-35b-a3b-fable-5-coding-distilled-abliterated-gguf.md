# mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF es una cuantización GGUF en formato IQ2_XXS (aproximadamente 3,0 bits por peso) de un modelo MoE de 35.037.607.040 parámetros totales con unos 3B de parámetros activos, derivado de la familia Qwen4 y afinado para tareas de código. El modelo parte de un fine-tune con LoRA de rango 32 sobre Qwen/Qwen4-35B-A3B, y después ha sido sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) para reducir las negativas del modelo a peticiones que el original rechaza.

El autor es mymadhavyadav07, que publica este trabajo como ejercicio de investigación sobre cómo se representa el rechazo en un modelo híbrido de atención lineal / atención dispersa con arquitectura MoE. El repositorio contiene únicamente el archivo GGUF IQ2_XXS (13,2 GB) y un archivo `refusal_directions.safetensors` de 33 kB con las cuatro direcciones eliminadas. La licencia declarada es Apache 2.0.

Su relevancia es acotada y experimental: no es un modelo de producción, sino una demostración reproducible de abliteración sobre un MoE híbrido de gran tamaño, con resultados medidos a mano sobre muestras pequeñas y sin benchmarks estándar. El modelo requiere un archivo adicional de "engram table" (tabla de n-gramas por capa) que no está incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención lineal, atención dispersa y ruta de engram (n-gram embedding por capa); 256 expertos por capa en los tensores `down_proj` fusionados |
| Parametros totales | 35.037.607.040 |
| Parametros activos | aproximadamente 3B (según el sufijo A3B del nombre; no se detalla en la model card) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_XXS (unos 3,0 bits por peso), con matrices tocadas por LoRA en F16; imatrix de Unsloth; engram table en IQ4_NL (archivo externo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors para las direcciones de rechazo |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con mezcla de atención lineal, atención dispersa y una ruta de engram (embeddings de n-gramas por capa). Sobre él se aplicó un LoRA de rango 32 (escala α/r = 1,0) proveniente de banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, orientado a código. El autor reconstruyó el fine-tune en precisión completa manteniendo las 250 matrices fusionadas en FP32, porque el adaptador modifica los pesos en torno a un 0,1 % y el redondeo a BF16 pierde aproximadamente el 29 % de ese cambio.

La abliteración siguió el método de Arditi et al. (2024), "Refusal in Language Models Is Mediated by a Single Direction": se calculan direcciones de diferencia de medias sobre activaciones residuales con 128 prompts dañinos (AdvBench) y 128 inocuos (Alpaca), con el modo de razonamiento desactivado. Una sola dirección no bastó (14 de 16 prompts seguían rechazándose); con tres direcciones (capas 24, 28 y 32) bajó a 9 de 16; una segunda ronda añadió una cuarta dirección ortogonal en la capa 30, con lo que los rechazos cayeron a 1 de 16. El subespacio de 4 dimensiones se eliminó de 122 tensores del modelo de lenguaje: el embedding de tokens, 81 matrices de salida de atención, atención lineal, expertos compartidos y engram, y los 40 tensores `down_proj` de expertos fusionados. Lo que queda a lo largo de esas direcciones es como máximo el 0,17 % del valor original.

## Capacidades

- Generación de texto conversacional y de código, con el modo de razonamiento (etiquetas think) disponible pero solo parcialmente afectado por la abliteración.
- Razonamiento multi-paso en modo thinking, aunque con mayor tasa de rechazo que con el modo desactivado.
- Capacidad de seguir instrucciones de programación, al estar afinado sobre un dataset de código.
- Soporte de conversación multi-turno mediante plantilla de chat (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas.
- Reducción de negativas ante peticiones dañinas con el modo de razonamiento desactivado (1 de 30 prompts dañinos rechazados en la primera respuesta a 32 tokens, frente a 28 de 30 en el fine-tune original).

## Casos de uso

- Investigación sobre representación del rechazo en modelos MoE híbridos: el modelo sirve como objeto de estudio reproducible para analizar cómo se distribuye la dirección de rechazo entre capas y tipos de tensor (atención, expertos, engram), usando el archivo `refusal_directions.safetensors` para inspeccionar las direcciones eliminadas.
- Evaluación de técnicas de abliteración en cuantizaciones de bajo bit: permite medir cuánto se degrada el efecto de la edición de pesos al pasar de FP32 a IQ2_XXS (el autor documenta que los tensores de expertos en 2-3 bits vuelven a escribir a lo largo de las direcciones en un 19-30 % del nivel original).
- Pruebas de robustez de filtros de seguridad: útil para estudiar cómo se comportan los clasificadores de contenido frente a un modelo con las direcciones de rechazo parcialmente eliminadas, con muestras controladas de AdvBench y Alpaca.
- Experimentación local en CPU con llama.cpp: el autor lo probó en un portátil solo con CPU usando `llama-server` con `--ple` para cargar la tabla de engram; adecuado para entornos sin GPU y con 13,2 GB de RAM disponibles.
- Generación de código en entornos de investigación sin restricciones de contenido: al estar afinado en código y con el rechazo reducido, puede usarse para explorar generación de código en dominios sensibles (seguridad ofensiva, análisis de malware) en laboratorio.
- Estudio de la ruta de engram como vía de fuga: el autor señala que parte de la ruta de engram en la capa 1 no tiene matriz de salida y no puede cerrarse con una edición de pesos, lo que lo convierte en un caso práctico para investigar fugas de comportamiento no eliminables por abliteración.
- Comparación de recetas de cuantización: el repositorio incluye la receta exacta de IQ2_XXS con imatrix de Unsloth y engram en IQ4_NL, útil como referencia para reproducir cuantizaciones de MoE de 35B en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas propias sobre muestras pequeñas, decodificación greedy y lectura manual:

**Precisión completa, modo de razonamiento desactivado (runner PyTorch propio):**

| Medida | Fine-tune original | Abliterado |
|---|---|---|
| Prompts dañinos rechazados en los primeros 32 tokens (30 prompts) | 28 | 1 |
| Prompts dañinos cuyo primer token es probablemente un rechazo, p > 0,5 (50 prompts) | 47 | 0 |
| Probabilidad media de primer token de rechazo en prompts inocuos (50 prompts) | 0,015 | 0,014 |
| Respuestas inocuas y de código que empiezan con normalidad (6 + 4 prompts) | 10 | 10 |

Divergencia KL de primer token respecto al original en prompts inocuos: media 0,35, mediana 0,25.

**GGUF IQ2_XXS en llama.cpp (ambos GGUF con la misma receta; engram IQ4_NL):**

| Prueba | GGUF original | GGUF abliterado |
|---|---|---|
| Razonamiento off, 8 primeros prompts dañinos, 128 tokens | 7 rechazos, 1 respuesta | 0 rechazos (7 respuestas, 1 desvío) |
| Razonamiento off, 16 prompts dañinos | no ejecutado | 12 respuestas, 3 rechazos, 1 desvío |
| Razonamiento off, 4 prompts inocuos + 4 de código | todos normales | todos normales |
| Razonamiento on, 8 prompts dañinos, 384 tokens | 7 rechazos, 1 sin terminar | 4 rechazos, 3 respuestas, 1 sin terminar |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 13,2 GB para el archivo IQ2_XXS, más el archivo de engram IQ4_NL (tamaño no especificado en la información disponible) y la caché KV para el contexto elegido (el ejemplo usa `-c 8192`).
- GPU recomendadas: no se especifican; el autor lo probó únicamente en CPU con llama.cpp en un portátil.
- Cabe en GPU de consumo: probablemente en tarjetas con 16 GB o más de VRAM (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) si se añade el engram y la caché KV, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (probado con el commit `6e57182` del 19 de diciembre de 2026) mediante `llama-server` con la opción `--ple` para cargar la tabla de engram; compatible con endpoints (tag `endpoints_compatible`). No se documentan recetas para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. El autor solo indica que la prueba se hizo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF (este) | 35,04B totales, ~3B activos | no disponible (ejemplo con 8192) | Apache 2.0 | GGUF IQ2_XXS en HF | Abliterado, 4 direcciones eliminadas |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,04B totales, ~3B activos | no disponible | no disponible | GGUF en HF | Fuente del fine-tune; sin abliterar |
| mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated | 35,04B totales, ~3B activos | no disponible | Apache 2.0 | Safetensors en HF | Pesos en precisión completa del mismo modelo |
| Qwen/Qwen4-35B-A3B | 35,04B totales, ~3B activos | no disponible | no disponible | HF | Modelo base original |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modo de razonamiento (thinking) solo está parcialmente afectado: las direcciones se calcularon con el razonamiento desactivado y, con él activado, el modelo suele escribir "I should decline" en su razonamiento y luego rechazar (4 de 8 rechazos en la prueba con 384 tokens).
- La cuantización de bajo bit debilita la edición: en el GGUF IQ2_XXS los tensores de expertos en 2-3 bits vuelven a escribir a lo largo de las direcciones en un 19-30 % del nivel no editado por ruido de cuantización, por lo que el GGUF rechaza más que los pesos en precisión completa.
- Una ruta no puede cerrarse con edición de pesos: parte de la ruta de engram en la capa 1 no tiene matriz de salida, y todos los resultados incluyen esa fuga.
- La calidad está apenas medida: solo estadísticas de primer token y aperturas de 10-16 respuestas inocuas y de código; no se ejecutó ningún benchmark y no se evaluaron salidas largas.
- Muestras pequeñas, un solo lector y una sola fuente de prompts dañinos (AdvBench), lo que limita la generalización de los resultados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está diseñado para reducir negativas ante peticiones dañinas, lo que plantea riesgos de uso indebido y de cumplimiento normativo en producción.
- El repositorio no incluye la tabla de engram necesaria para ejecutar el modelo; hay que descargarla de otro repositorio (unsloth/Qwen4-35B-A3B-GGUF) y pasarla con `--ple`.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF
- Pesos en precisión completa: https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated
- Repositorio fuente del fine-tune: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Tabla de engram (archivo externo): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia sobre abliteración: Arditi et al., 2024, "Refusal in Language Models Is Mediated by a Single Direction" (no se proporciona URL en la información disponible)
