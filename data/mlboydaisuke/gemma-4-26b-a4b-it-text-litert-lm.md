# mlboydaisuke/gemma-4-26B-A4B-it-text-litert-lm

## Resumen

Gemma 4 26B-A4B-it-text-litert-lm es una conversión del modelo google/gemma-4-26B-A4B-it-qat-q4_0-unquantized al formato LiteRT-LM, optimizada para ejecutar chat de texto en la GPU de un Mac con Apple Silicon. La publica el usuario mlboydaisuke, no Google, y se distribuye bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) de 26 mil millones de parámetros totales con 4 mil millones activos por token, según indican los tags y el nombre del checkpoint.

El interés de esta ficha es práctico: permite ejecutar localmente un modelo de la familia Gemma 4 en hardware de consumo Apple (M4 Max) sin depender de la nube, con un pico de memoria medido de 15,9 GB en el ejemplo del autor. El fichero empaquetado ocupa 14,2 GB y contiene únicamente el decodificador de texto, con firmas de prefill de 128, 512 y 1024 tokens.

La información disponible es limitada: la model card se centra en el procedimiento de exportación y en las instrucciones de ejecución, y no aporta datos sobre composición del dataset, idiomas soportados ni resultados de benchmarks. Esta ficha lo refleja explícitamente donde corresponde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según tags y nombre del checkpoint |
| Parámetros totales | 26B (según nombre del modelo base) |
| Parámetros activos | 4B (según nombre del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa 2048 tokens de salida máxima) |
| Tipos de cuantización | INT8 canal a canal en 30 proyecciones de router; INT4 en bloques de 32 en expertos enrutados y resto de capas fully connected |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM) |
| Tamaño del fichero | 14.234.330.656 bytes (14,2 GB) |
| SHA256 | 8ea568646d6e813c48add3af1cda5f5a664d187b667270f59ee18156f3b8073e |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B parámetros totales y 4B activos, según la nomenclatura del checkpoint. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el sufijo "it" del nombre sugiere ajuste por instrucciones, pero no se confirma en la información disponible.

La conversión a LiteRT-LM se realizó con LiteRT Torch a partir de los pesos BF16 del checkpoint Google (revisión f1e06dc520982d9b9edd76859fdb7ab209449949), exportando solo el decodificador de texto con firmas de prefill de 128, 512 y 1024 tokens. La cuantización aplicada es INT8 canal a canal para las 30 proyecciones de router e INT4 en bloques de 32 para los expertos enrutados y el resto de capas fully connected. Un detalle técnico relevante: las 5 capas de atención global del checkpoint usan una proyección compartida para claves y valores; la exportación copia la proyección de clave en la de valor, de modo que en el grafo de decodificación estas capas pasan también por el compuesto `odml.qkv_norm_rope`.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation) y el ejemplo de chat de la model card.
- Razonamiento y respuesta a preguntas simples (el ejemplo responde "Tokyo" a la capital de Japón).
- Solo texto: el fichero contiene únicamente el decodificador de texto, sin torre de visión ni audio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Chat local en Mac con Apple Silicon: el fichero está pensado para ejecutarse con `litert-lm run` sobre la GPU de un M4 Max, con un pico de memoria de 15,9 GB, lo que permite conversaciones privadas sin conexión a servicios externos.
- Prototipado de asistentes de texto en escritorio: al ser un único fichero de 14,2 GB descargable con `hf download`, se puede integrar en herramientas de escritorio para pruebas de prompting y evaluación cualitativa.
- Evaluación de modelos MoE en hardware de consumo: sirve para medir latencia y consumo de memoria de un MoE de 26B/4B activos en GPU Apple, comparando con alternativas densas del mismo rango.
- Demostraciones offline en portátiles: útil en entornos sin red o con requisitos de privacidad, donde no se puede enviar texto a APIs externas.
- Pruebas de cuantización INT4/INT8: el fichero permite validar el impacto de la cuantización por bloques de 32 en la calidad de las respuestas frente al checkpoint original.
- Integración en pipelines de LiteRT-LM: sirve como referencia para exportar otros checkpoints con LiteRT Torch y validar la delegación completa de los grafos de prefill y decode a la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento medido es el pico de memoria de 15,9 GB en una ejecución con Apple M4 Max y 128 GiB de RAM, con delegación completa de los grafos de prefill y decode a la GPU (verificado con `--verbose`).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,9 GB de pico medido en Apple M4 Max con 128 GiB; el fichero pesa 14,2 GB.
- GPU recomendadas: Apple Silicon (el autor valida M4 Max); no hay datos para otras GPU.
- ¿Cabe en GPU de consumo? Sí, en Mac con Apple Silicon y memoria unificada suficiente (el ejemplo usa 128 GiB, aunque el pico real es de 15,9 GB).
- Opciones de despliegue: LiteRT-LM 0.20.1 (requiere Python 3.10 o superior; el ejemplo usa Python 3.14), con backend GPU y flags `--backend gpu --cache no --top-k 1 --max-num-tokens 2048`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-text-litert-lm | 26B | 4B | no disponible | Apache 2.0 | .litertlm | Hugging Face |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B | 4B | no disponible | no disponible en esta ficha | safetensors (checkpoint original) | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una conversión de terceros (mlboydaisuke), no una publicación oficial de Google; la calidad y el soporte dependen del autor.
- Solo texto: no incluye visión ni audio, aunque el modelo base pueda tener otras modalidades.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano.
- Longitud de contexto no documentada; el ejemplo limita la salida a 2048 tokens.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Google antes de desplegar en producción.
- Requiere LiteRT-LM 0.20.1 y Python 3.10+; el flujo validado es específico de macOS con Apple Silicon.
- El proceso de exportación copia la proyección de clave en la de valor en las 5 capas de atención global, un detalle que puede afectar a la fidelidad respecto al checkpoint original.

## Enlaces

- [Hugging Face: mlboydaisuke/gemma-4-26B-A4B-it-text-litert-lm](https://huggingface.co/mlboydaisuke/gemma-4-26B-A4B-it-text-litert-lm)
- [Modelo base: google/gemma-4-26B-A4B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized)
- [Descarga de Python 3.14 para macOS](https://www.python.org/downloads/macos/)
