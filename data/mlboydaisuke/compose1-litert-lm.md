# mlboydaisuke/compose1-LiteRT-LM

## Resumen

Compose1 LiteRT-LM es una conversión del modelo opencompose/compose1 al formato `.litertlm` de LiteRT-LM, realizada por el usuario mlboydaisuke. El modelo original es un transformer de arquitectura Llama con 123 millones de parámetros, entrenado desde cero para ofrecer respuestas cortas de una o dos frases. Esta versión aplica cuantización dinámica int8 sobre los pesos de las capas totalmente conectadas, con el objetivo de ejecutar el modelo en dispositivos móviles y de consumo sin necesidad de GPU dedicada.

La relevancia de esta ficha radica en que ejemplifica el flujo de despliegue on-device de modelos pequeños mediante LiteRT-LM, la runtime de Google AI Edge. El archivo resultante ocupa unos 127,8 MB y se ha validado en CPU de Android (Pixel 8a y Galaxy S26) y en CPU de sobremesa. No obstante, conviene subrayar que el modelo base es deliberadamente diminuto y fue entrenado con un presupuesto de tokens reducido, por lo que sus respuestas son fluidas pero frecuentemente inexactas, tal y como advierte la propia model card del autor original.

Esta conversión no aporta capacidades nuevas respecto al modelo base: su interés es exclusivamente práctico, como referencia de empaquetado y cuantización para inferencia local. No debe confundirse con un modelo de propósito general ni emplearse en producción sin una evaluación rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base compose1) |
| Parametros totales | 123 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo original; LiteRT-LM fija por defecto 4096 tokens en este archivo |
| Tipos de cuantizacion | int8 dinámico (simétrico, por canal) en pesos de capas FC; activaciones float32 (`dynamic_wi8_afp32`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (127.819.312 bytes) |

## Arquitectura y entrenamiento

El modelo base compose1 emplea una arquitectura transformer de tipo Llama con 123 millones de parámetros, entrenada desde cero. La model card original indica que se entrenó con un presupuesto de tokens reducido, lo que explica que sus respuestas sean gramaticalmente fluidas pero a menudo incorrectas en contenido. No se dispone de información detallada sobre la composición del dataset, el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO.

La conversión a LiteRT-LM cuantiza a int8 los pesos de las 85 operaciones totalmente conectadas del grafo de decodificación mediante la receta `dynamic_wi8_afp32` de ai-edge-quantizer 0.9.0. Las activaciones permanecen en float32, lo que permite un cómputo híbrido entero en CPU. El archivo se generó a partir de la revisión `032fbc447375c6024f6ed4b9060d219dc00986d5` del modelo original, y su tokenizer es idéntico byte a byte al de dicha revisión. Esta versión sustituye a un archivo anterior de cuantización solo de pesos que provocaba un fallo de segmentación en la GPU del Pixel 8a.

## Capacidades

- Generación de texto breve: respuestas de una o dos frases, orientadas a preguntas simples y directas.
- Formato de chat: aplica automáticamente el formato ChatML del modelo al pasar una pregunta simple por `--input_prompt`.
- Inferencia on-device: ejecución en CPU y GPU de dispositivos Android mediante LiteRT-LM v0.19.0.
- Ejecución en CPU de sobremesa: validada en macOS ARM64 y Linux x86-64.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Pruebas de integración de LiteRT-LM: sirve como modelo de referencia para validar el pipeline de descarga, conversión y ejecución de la runtime en macOS, Linux y Android antes de desplegar modelos mayores.
- Demostraciones de inferencia on-device: útil para mostrar en un taller o prototipo cómo un modelo de 123 M de parámetros responde en tiempo real en un teléfono sin conexión a la nube.
- Benchmark de cuantización int8: permite comparar la fidelidad de las respuestas cuantizadas frente a las float32 del modelo original, con resultados documentados de coincidencia en 14 de 16 prompts en Linux.
- Aplicaciones de respuesta ultra-corta: escenarios donde basta una frase genérica, como un chatbot de pruebas de humo o un placeholder en una interfaz de usuario en desarrollo.
- Educación sobre arquitecturas transformer pequeñas: el modelo y su proceso de conversión ilustran el ciclo completo desde el entrenamiento hasta el despliegue móvil con cuantización.
- Validación de delegados GPU en Android: la model card documenta que el delegado GPU procesó los 503 nodos de `prefill_128` y los 482 nodos de `decode`, lo que lo convierte en una prueba útil para verificar la aceleración por GPU en dispositivos concretos.
- No es adecuado para atención al cliente real, generación de código en producción ni tareas que requieran precisión factual, dado el bajo presupuesto de entrenamiento del modelo base.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad de inferencia en CPU de dispositivos móviles:

| Dispositivo | Runtime | Prefill | Decode |
|---|---|---|---|
| Pixel 8a, CPU | LiteRT-LM v0.19.0 | 166 tokens, 197,06 tokens/s | 63 tokens, 31,23 tokens/s |
| Galaxy S26, CPU | LiteRT-LM v0.19.0 | 166 tokens, 750,53 tokens/s | 63 tokens, 44,68 tokens/s |

En cuanto a fidelidad respecto al modelo original en float32, la model card documenta que en Linux (Intel Core Ultra 9 386H y Xeon Platinum 8488C) coincidieron 14 de 16 respuestas en cada una de tres ejecuciones en procesos nuevos. En Pixel 8a y Galaxy S26 coincidieron 3 de 4 prompts en CPU y 1 de 4 en GPU. Las discrepancias se localizaron en tokens generados concretos (posición 8 para "neighbor" y "map", posición 24 para "rain"), donde la respuesta cuantizada eligió el segundo token mejor puntuado del modelo float32, con diferencias de logit de 0,038, 0,130 y 0,115 respectivamente.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 123 M de parámetros cuantizado a int8, el archivo pesa 127,8 MB; la inferencia en CPU no requiere VRAM dedicada.
- GPU recomendadas: no se especifican; la model card solo documenta ejecución en CPU de Pixel 8a, Galaxy S26, Apple Silicon y procesadores Intel, además de una prueba en la GPU de los dos teléfonos.
- Cabe en cualquier dispositivo de consumo: teléfonos Android, Macs con Apple Silicon y equipos Linux x86-64.
- Opciones de despliegue: LiteRT-LM v0.19.0 (`litert_lm_main` y `litert-lm-api` 0.18.0 en Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 166 tokens a 197-750 tokens/s y decode de 63 tokens a 31-44 tokens/s en CPU móvil, según la tabla anterior.
- No probado: NPU, iPhone y GPU de otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| compose1-LiteRT-LM (este) | 123 M | 512 (original); 4096 por defecto en LiteRT-LM | Apache 2.0 | `.litertlm` int8 | Hugging Face |
| opencompose/compose1 | 123 M | 512 | Apache 2.0 | safetensors (float32) | Hugging Face |
| Modelos pequeños tipo Llama 3.2 1B | 1.240 M | 128 K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparación con alternativas de la misma categoría (modelos on-device de menos de 500 M de parámetros) no está disponible en la información proporcionada. El modelo base compose1 es la referencia directa más fiable, ya que este archivo es una conversión cuantizada del mismo.

## Limitaciones y advertencias

- Precisión factual baja: el modelo base se entrenó con un presupuesto de tokens reducido y la model card original advierte que sus respuestas son fluidas pero frecuentemente inexactas.
- Contexto limitado: el modelo original tiene 512 tokens de contexto; aunque LiteRT-LM fija 4096 por defecto, no se ha verificado el comportamiento cerca o por encima de 512 tokens. Si la runtime devuelve `RESOURCE_EXHAUSTED`, hay que acortar la entrada.
- Multi-turno no probado: la model card indica que no se ha evaluado el chat multi-turno, la NPU, el iPhone ni la GPU de otros dispositivos. En una prueba con otro modelo pequeño y LiteRT-LM 0.19.1, dos mensajes cortos fallaron en la misma conversación tras un error de contexto.
- Riesgo de alucinación: elevado, coherente con el tamaño y el entrenamiento del modelo base.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en producción sin evaluación previa.
- Fidelidad de la cuantización: aunque la mayoría de respuestas coinciden con float32, se han documentado divergencias en tokens concretos; no debe asumirse equivalencia exacta con el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/compose1-LiteRT-LM
- Modelo base: https://huggingface.co/opencompose/compose1
- Revisión del modelo base usada en la conversión: https://huggingface.co/opencompose/compose1/tree/032fbc447375c6024f6ed4b9060d219dc00986d5
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Release v0.19.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/download/v0.19.0/litert_lm_main.macos_arm64
