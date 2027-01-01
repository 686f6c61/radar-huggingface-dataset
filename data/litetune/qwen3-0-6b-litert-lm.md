# litetune/qwen3-0.6b-litert-lm

## Resumen

Qwen3-0.6B para LiteRT-LM es una conversión cuantizada del modelo Qwen/Qwen3-0.6B (0,6 mil millones de parámetros) preparada por litetune para ejecutarse en el entorno LiteRT-LM 0.21.0 de Google, orientado a inferencia on-device. El repositorio incluye un paquete `model.litertlm` para CPU y cuatro compilaciones específicas para las NPU de los SoC Qualcomm Snapdragon SM8550, SM8650, SM8750 y SM8850, lo que permite desplegar el modelo en teléfonos Android de gama alta sin necesidad de servidores externos.

El modelo base Qwen3-0.6B es un transformer de 0,6B parámetros con una ventana de contexto de 32.768 tokens y un modo dual que alterna razonamiento (etiquetas think) y respuesta directa. La conversión mantiene la licencia Apache 2.0 del original y añade cuantización dinámica de pesos a int8 con activaciones en punto flotante de 32 bits (`dynamic_wi8_afp32`). Es relevante ahora porque permite ejecutar un modelo con capacidad de razonamiento y tool calling en hardware móvil con NPU dedicada, con velocidades de decodificación de entre 41 y 74 tokens por segundo según el SoC.

La verificación realizada por litetune sobre 1.000 muestras del dataset `dair-ai/emotion` indica que la cuantización no degrada la precisión de forma estadísticamente significativa (30,9 % frente a 31,4 % del original en float32).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 0,6B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | int8 dinámico de pesos con activaciones fp32 (`dynamic_wi8_afp32`); builds NPU compilados con QAIRT 2.53.0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-0.6B (revisión `c1899de2`) es un transformer decoder-only de 0,6B parámetros con una ventana de contexto de 32.768 tokens. Qwen3 incorpora un modo dual de razonamiento: el modelo puede operar en modo "thinking", en el que genera una cadena de razonamiento interna, o en modo "non-thinking" con respuesta directa. La model card de esta conversión no detalla la composición del dataset de entrenamiento ni si el modelo original empleó RLHF o DPO.

La conversión a LiteRT-LM se realizó con litetune 0.13.1 (`litetune convert litertlm`). Para los builds NPU, los archivos se compilaron con `litert-lm-builder 0.22.0.dev20261221` y `ai-edge-litert 2.6.0.dev20261221`, con una longitud de prefill de 128 tokens, caché KV de 1.024 posiciones y calibración sobre prompts de hasta 891 tokens renderizados. Cada carpeta NPU incluye un `convert.json` con los parámetros de compilación y hashes sha256. La cuantización `int8/` ocupa 771 MB; los builds NPU rondan los 781 MB.

## Capacidades

- Generación de texto en modo directo o con razonamiento encadenado (etiquetas think), este último devuelto en `reply.channels["thought"]`.
- Razonamiento multi-paso y modo thinking activable mediante `ThinkingConfig`.
- Soporte de plantilla de chat aplicada automáticamente por el runtime LiteRT-LM.
- Ejecución en CPU (Apple M5 Pro, teléfonos, etc.) y en NPU Qualcomm Snapdragon (SM8550, SM8650, SM8750, SM8850).
- Capacidad de conversación multi-turno gestionada por `Engine.create_conversation`.
- No se documenta en la model card soporte de tool calling, visión ni audio para esta conversión.

## Casos de uso

- Asistentes conversacionales on-device en aplicaciones Android: el modelo cabe en 771 MB (int8) y se ejecuta en CPU o NPU de teléfonos Galaxy S23 Ultra en adelante, permitiendo conversaciones multi-turno con 32.768 tokens de contexto sin conexión a servidor.
- Clasificación de texto y análisis de sentimiento en tiempo real: tal como demuestra la prueba con `dair-ai/emotion`, el modelo responde instrucciones de etiquetado con categorías cerradas, adecuado para moderación de contenido o triaje de mensajes en el propio dispositivo.
- Generación de resúmenes y respuestas breves en aplicaciones de notas o correo móviles: con velocidades de 41 a 74 tokens/s en NPU, es viable generar respuestas de una o dos frases con baja latencia percibida.
- Automatización de respuestas en asistentes de voz o chatbots embebidos: el bundle incluye la plantilla de chat y un runtime ligero (`litert-lm run`), lo que simplifica la integración en apps Flutter, iOS, Android o web.
- Prototipado de pipelines de razonamiento ligero en dispositivos con recursos limitados: el modo thinking permite obtener cadenas de razonamiento separadas del texto final, útil para depuración de decisiones en aplicaciones educativas o de ayuda a la decisión.
- Evaluación comparativa de cuantizaciones y backends (CPU frente a NPU) en un mismo dispositivo: los `convert.json` y los scripts de `litetune verify` permiten reproducir las métricas de precisión y rendimiento por SoC.

## Benchmarks y rendimiento

La model card no incluye MMLU, HumanEval ni GSM8K. Solo se publica una prueba de precisión sobre 1.000 oraciones de `dair-ai/emotion` (clasificación en seis emociones, coincidencia exacta, thinking desactivado):

| Modelo | Precisión | Cambio vs. original |
|---|---|---|
| Original (float32, Transformers) | 31,4 % | — |
| `int8/` | 30,9 % | -0,5 puntos (sin diferencia clara) |

Rendimiento medido en NPU Snapdragon (mediana sobre las 1.000 filas):

| Build | Teléfono | Precisión | Original misma ejecución | Cambio | ms por prompt | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|---|---|
| `npu-SM8850/` | Galaxy S26+ | 32,5 % | 32,0 % | +0,5 puntos (sin diferencia clara) | 207 | 1.304 | 74 |
| `npu-SM8750/` | Galaxy S25 Ultra | 32,5 % | 32,0 % | +0,5 puntos (sin diferencia clara) | 213 | 1.272 | 73 |
| `npu-SM8650/` | Galaxy S24 | 33,1 % | 32,0 % | +1,1 puntos (claramente superior) | 280 | 949 | 61 |
| `npu-SM8550/` | Galaxy S23 Ultra | 33,1 % | 32,0 % | +1,1 puntos (claramente superior) | 373 | 758 | 41 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 771 MB para el bundle `int8/` en CPU; entre 780 y 782 MB para cada build NPU. El repositorio completo ocupa 7,0 GB por incluir todas las variantes.
- GPU recomendadas: no se documentan builds para GPU dedicadas; los backends soportados son CPU y NPU Qualcomm Snapdragon.
- Cabe en hardware consumer: sí, en teléfonos con SoC Snapdragon SM8550 o superior (Galaxy S23 Ultra, S24, S25 Ultra, S26+). En CPU, probado en Apple M5 Pro.
- Opciones de despliegue: LiteRT-LM 0.21.0 (`litert_lm.Engine`, `litert-lm run --from-huggingface-repo`), y SDKs de litetune para apps Android, iOS, web y Flutter.
- Latencia y throughput estimados: 207–373 ms por prompt y 41–74 tokens/s de decodificación en NPU según el SoC; para CPU no se publican cifras concretas en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad y notas |
|---|---|---|---|---|---|
| `litetune/qwen3-0.6b-litert-lm` | 0,6B | 32.768 | int8 (`dynamic_wi8_afp32`) y builds NPU Snapdragon | Apache 2.0 | Bundle LiteRT-LM; descargas: 90; pensado para inferencia on-device |
| `Qwen/Qwen3-0.6B` (original) | 0,6B | 32.768 | float32, bf16, fp16 en safetensors | Apache 2.0 | Requiere Transformers o runtimes de servidor; no portable directo a NPU móvil |
| Otras conversiones GGUF de Qwen3-0.6B | 0,6B | 32.768 | Q2 a Q8 en GGUF | Apache 2.0 | Ejecutables con llama.cpp/Ollama en CPU y GPU consumer |

No se dispone de datos comparativos de benchmarks estándar entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del modelo base; Qwen3-0.6B es un modelo de tamaño reducido y es propenso a errores en tareas de razonamiento complejo o generación larga.
- Riesgo de alucinación: inherente a modelos de 0,6B; no se han publicado tasas medidas en esta conversión.
- La verificación se limita a una única tarea (clasificación de emociones) sobre 1.000 muestras; otras capacidades no han sido evaluadas de forma pública en esta conversión.
- Idiomas soportados: no disponible en esta model card, aunque el modelo base Qwen3 declara multilingüismo; conviene validar idiomas concretos antes de producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe respetarse igualmente.
- Los builds NPU están compilados para SoC concretos (SM8550, SM8650, SM8750, SM8850); no funcionarán en otros chips. Cada carpeta incluye sha256 para verificar integridad.
- Los archivos NPU se compilaron con versiones de desarrollo (`0.22.0.dev20261221`, `ai-edge-litert 2.6.0.dev20261221`); la estabilidad futura de estas dependencias no está garantizada.
- La caché KV compilada es de 1.024 posiciones y el prefill de 128 tokens, muy por debajo del contexto máximo de 32.768; conversaciones largas pueden requerir recompilación del bundle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/qwen3-0.6b-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Página del modelo en litetune.dev: https://litetune.dev/models/qwen3-0-6b
- Proyecto litetune en GitHub: https://github.com/DenisovAV/litetune
- Documentación de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Documentación de verificación (`verify`): https://github.com/DenisovAV/litetune/blob/main/docs/verify.md (enlace referenciado en la model card, ruta truncada en el texto disponible)
- Dataset de evaluación: https://huggingface.co/datasets/dair-ai/emotion
