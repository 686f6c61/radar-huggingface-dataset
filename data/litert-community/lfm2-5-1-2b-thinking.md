# litert-community/LFM2.5-1.2B-Thinking

## Resumen

LFM2.5-1.2B-Thinking es la variante de razonamiento del modelo insignia de arquitectura híbrida conv-attention de Liquid AI. El modelo original, desarrollado por LiquidAI, trabaja los problemas dentro de un bloque `` antes de emitir la respuesta final, lo que lo hace adecuado para tareas de razonamiento matemático y lógico en entornos con recursos limitados. Esta ficha concreta corresponde a la conversión realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), el runtime on-device de Google (antes TensorFlow Lite), pensado para inferencia en dispositivos edge como móviles, Raspberry Pi o portátiles.

La relevancia de esta versión radica en que empaqueta el modelo en cuantizaciones int8 e int4 listas para ejecutarse con el runtime LiteRT-LM, con tamaños de entre 736 MB y 1,25 GB por fichero. La model card reporta métricas medidas en dispositivo real: en una Galaxy S26 con CPU y el fichero int8 se alcanzan 35,5 tok/s de decodificación con un TTFT de 600 ms, mientras que en una Raspberry Pi 5 con 4 hilos se obtienen 7,1 tok/s (int8) y 9,2 tok/s (int4).

El modelo base tiene 1.200 millones de parámetros y una ventana de contexto declarada de 4096 tokens en la caché KV de esta conversión. La licencia del modelo base es la LFM Open License v1.0, que impone restricciones específicas para uso comercial. Esta conversión no es un modelo nuevo: es una redistribución cuantizada del modelo de LiquidAI para el ecosistema LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida conv-attention (familia LFM2.5 de Liquid AI); conversión a LiteRT-LM |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (caché KV máxima en esta conversión) |
| Tipos de cuantizacion | int8 dinámico (lineales + embedding, convs en float); int4 blockwise-32 + OCTAV en lineales, embedding int8, convs en float |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm-open-license-v1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM); ficheros int8, int4, int4_gpu, int8_gpu, int8_v0200, int4_v0200 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Thinking emplea una arquitectura híbrida que combina capas convolucionales (ShortConv) con mecanismos de atención, una seña de identidad de la familia LFM2 de Liquid AI. Esta conversión concreta preserva esa arquitectura y la exporta mediante `litert-torch` (antes `ai-edge-torch`) al formato `.litertlm`. La model card indica que una conversión de un modelo PyTorch sin modificar con `litert_torch.convert` coincidió con el original hasta 4e-7 en una Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05), lo que da una idea de la fidelidad numérica del pipeline de conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta conversión es la gestión del canal de pensamiento: el fichero declara el canal `thought` en sus metadatos, de modo que LiteRT-LM transmite el razonamiento por un canal separado (`thought`), la aplicación puede mostrarlo u ocultarlo de forma nativa y el pensamiento pasado se elimina automáticamente del contexto multi-turno. Las recetas de cuantización incluyen detalles como int4 blockwise-32 con OCTAV en las capas lineales y convoluciones mantenidas en float para preservar precisión.

## Capacidades

- Generación de texto con modo de razonamiento explícito: el modelo produce cadenas de pensamiento dentro de `` antes de la respuesta final.
- Razonamiento matemático y resolución de problemas en varios pasos (la model card verifica GSM8K con CoT 0-shot).
- Razonamiento lógico y aritmético con presupuesto de tokens ampliado (la evaluación usa max-tokens 2048).
- Gestión nativa del canal de pensamiento: streaming separado del razonamiento y eliminación automática del pensamiento previo en conversaciones multi-turno.
- Soporte de plantilla de chat completa embebida en el fichero, incluyendo tanto la forma de string como la forma de content-parts de la versión 0.18.
- Ejecución on-device en CPU (todos los ficheros) y en GPU con LiteRT-LM 0.20.0 (ficheros `_v0200`, `_int4_gpu` e `_int8_gpu`).
- Compatibilidad con backend GPU vía WebGPU en macOS con litert-lm 0.20.0 desde PyPI.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento matemático en el móvil: integrado en una app Android mediante LiteRT-LM con el fichero int8, el modelo resuelve problemas aritméticos y de lógica mostrando el razonamiento en un panel desplegable gracias al canal `thought` separado, con 35,5 tok/s de decodificación en CPU de Galaxy S26.
- Tutor educativo offline en dispositivos de bajo coste: desplegado en una Raspberry Pi 5 con 4 hilos, el modelo ofrece explicaciones paso a paso de problemas de matemáticas sin conexión a internet, con 7,1 tok/s en int8 y 9,2 tok/s en int4.
- Verificación de cadenas de razonamiento en pipelines de evaluación: al emitir el pensamiento por un canal independiente, un script puede capturar y auditar la traza de razonamiento por separado de la respuesta final, útil para investigación en interpretabilidad.
- Prototipado de asistentes conversacionales multi-turno en edge: la eliminación automática del pensamiento pasado del contexto permite mantener conversaciones fluidas dentro de los 4096 tokens de ventana sin que el historial de razonamiento consuma presupuesto.
- Demos de razonamiento en portátiles Mac: con litert-lm 0.20.0 desde PyPI y backend GPU WebGPU, se puede ejecutar el modelo en un M4 Max para validar flujos de razonamiento antes de portar la app a móvil.
- Aplicaciones iOS con presupuesto de contexto ajustado: configurando `maxNumTokens` a 1024, el modelo puede integrarse en apps de iPhone para tareas de razonamiento corto, aunque la model card advierte que un valor mal configurado rompe la creación del motor.
- Evaluación comparativa de runtimes on-device: sirve como referencia para medir latencia y throughput entre LiteRT-LM, otros runtimes y distintas cuantizaciones sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card para GSM8K (greedy, 0-shot CoT, max-tokens 2048, n=100, mismo script de evaluación para todas las filas):

| Configuracion | GSM8K (n=100) | Tamano del fichero |
|---|---|---|
| PyTorch bf16 (referencia) | 81% | no disponible |
| LiteRT int8 | 77% (−4 pt) | 1,24 GB |
| LiteRT int4 | 72% (−9 pt) | 736 MB |
| LiteRT int4_gpu | = int4 | 736 MB |
| LiteRT int8_gpu | 77% (= int8, medido cabeza a cabeza) | 1,24 GB |
| LiteRT int8_v0200 | no medido | 1,25 GB |
| LiteRT int4_v0200 | no medido | 737 MB |

Rendimiento medido en dispositivo:

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU (int8) | 35,5 tok/s | 357 tok/s | 600 ms |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU (int4) | no ejecutó (engine_create_failed) | — | — |
| Raspberry Pi 5, 4 hilos | LiteRT-LM 0.16.1 | CPU (int8) | 7,1 tok/s | 75 tok/s | 3,56 s |
| Raspberry Pi 5, 4 hilos | LiteRT-LM 0.16.1 | CPU (int4) | 9,2 tok/s | 55 tok/s | 4,78 s |

## Requisitos de hardware

- VRAM/RAM estimada: entre 736 MB (int4) y 1,25 GB (int8_v0200) de pesos; el consumo real de memoria debe sumar la caché KV de hasta 4096 tokens y el overhead del runtime.
- GPU recomendadas: no se especifican GPU de servidor (A100, H100, RTX 4090); el modelo está orientado a edge. En Mac M4 Max funciona el backend GPU de litert-lm 0.20.0 vía WebGPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque la model card no documenta ejecución en GPU de escritorio dedicada; el soporte GPU documentado es WebGPU en macOS y GPU móvil con LiteRT-LM 0.20.0.
- Dispositivos verificados: Galaxy S26 (CPU), Raspberry Pi 5 con 4 hilos (CPU), Mac M4 Max (GPU WebGPU con litert-lm 0.20.0).
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm` desde PyPI, requiere Python 3.10 o superior; integración Android vía `com.google.ai.edge.litert:litert`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; el TTFT varía entre 600 ms (Galaxy S26, int8) y 4,78 s (Raspberry Pi 5, int4).
- Advertencia de despliegue: en iOS hay que fijar `maxNumTokens` a 1024; un valor distinto rompe la creación del motor. En GPU, usar los ficheros `_v0200` con LiteRT-LM 0.20.0 (con 0.19.2 producen texto corrupto sin error y con código de salida 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| litert-community/LFM2.5-1.2B-Thinking (esta ficha) | 1,2B | 4096 | `.litertlm` | LFM Open License v1.0 | Razonamiento on-device con canal `thought` |
| litert-community/LFM2.5-1.2B-Instruct | 1,2B | no disponible | `.litertlm` | LFM Open License v1.0 (presumiblemente, misma familia) | Variante instruct sin modo de razonamiento explícito |
| LiquidAI/LFM2.5-1.2B-Thinking (modelo base) | 1,2B | no disponible | safetensors (presumiblemente) | LFM Open License v1.0 | Razonamiento en formato PyTorch original |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se incluye comparación de rendimiento entre ellos.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 no es una licencia de código abierto estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Ventana de contexto limitada a 4096 tokens en esta conversión, lo que restringe conversaciones largas y documentos extensos.
- El modo de razonamiento consume muchos tokens: la evaluación oficial usa max-tokens 2048, por lo que una configuración baja de tokens de salida puede truncar el pensamiento antes de llegar a la respuesta.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a un modelo de 1,2B parámetros; la cuantización int4 reduce además la precisión en 9 puntos sobre bf16 en GSM8K (72% frente a 81%).
- En GPU con LiteRT-LM 0.19.2 los ficheros `_v0200` generan texto corrupto sin emitir error y con código de salida 0; hay que usar LiteRT-LM 0.20.0.
- El CLI de litert-lm puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/` y reutilizarlas sin comprobar el tamaño, provocando fallos (bus error, código 138, o error `too large for file size`); hay que borrar el fichero y reintentar.
- En iOS, un valor de `maxNumTokens` distinto de 1024 rompe la creación del motor.
- Los ficheros `_v0200` no se han probado en teléfono con LiteRT-LM 0.20.0 ni en iOS.
- No hay información sobre sesgos conocidos ni sobre soporte de tool calling o uso como agente.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/litert-community/LFM2.5-1.2B-Thinking
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Variante instruct de la misma familia: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de compatibilidad edge (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int4/CARD.md
- Ficha de compatibilidad edge (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int8/CARD.md
- Benchmark de runtimes en Android (referencia de fidelidad de conversión): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
