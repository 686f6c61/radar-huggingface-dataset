# kingjones777/Player-1-35B-A3B-SuperRoc-GGUF

## Resumen

Player-1-35B-A3B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo multimodal Player-1-35B-A3B (autor original: yyyang), publicada por kingjones777. Se trata de un build específico con cuantización ROCm-FP4 orientado a hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) y pensado para ejecutarse con el motor de inferencia local Super Roc, un fork de llama.cpp/ggml. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

El repositorio incluye dos ficheros: el modelo principal cuantizado (Q4_0-ROCmFP4-FAST-imatrix, ~18,8 GB) y un proyector multimodal en BF16 (mmproj, ~903 MB). El modelo base tiene 35B de parámetros totales con nomenclatura A3B, lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3B de parámetros activos, aunque la model card no detalla la arquitectura interna.

Su relevancia radica en ser una de las pocas builds GGUF optimizadas específicamente para aceleración ROCm-FP4 en APUs Strix Halo, con métricas de rendimiento publicadas (hasta 1860 tok/s de prompt processing y 170 tok/s de generación en contexto de 8K) y soporte de contexto de 131072 tokens en el motor Super Roc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE con ~3B activos, sin confirmar en la model card) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B; no confirmado) |
| Longitud de contexto | 131072 tokens (configurado en Super Roc) |
| Tipos de cuantizacion | Q4_0-ROCmFP4-FAST-imatrix (modelo); BF16 (mmproj multimodal) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura del modelo base ni el proceso de entrenamiento. La nomenclatura "35B-A3B" y la etiqueta base_model apuntan a un modelo de mezcla de expertos con 35B de parámetros totales y aproximadamente 3B activos por token, pero no se proporcionan detalles sobre número de capas, dimensión oculta, número de expertos, datos de entrenamiento, número de tokens ni si hubo RLHF o DPO.

La contribución técnica de este repositorio es la cuantización ROCm-FP4 (formatos desarrollados por el equipo ROCmFPX y Carlo Pasquale), integrada en el motor Super Roc, un fork de llama.cpp/ggml orientado a Strix Halo. Se incluye un proyector multimodal BF16 separado (mmproj) para habilitar la entrada de imágenes. La model card menciona también soporte de "thinking mode" activable por petición mediante chat_template_kwargs.enable_thinking, con etiquetas think.

## Capacidades

- Generación de texto multimodal: el pipeline image-text-to-text indica soporte de entrada de imagen junto con texto; la model card reporta "Vision: pass" en las pruebas realizadas.
- Razonamiento con modo thinking: activable por petición mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Tool calling / function calling: la model card reporta 7/8 en tool calls requeridas y 7/8 en automáticas.
- Generación de código: se reportan métricas específicas de generación de código (71,3 tok/s de media en dos prompts de código).
- Contexto largo: soporte configurado de hasta 131072 tokens en Super Roc, con prompt cache entre turnos (6961/6986 tokens cacheados en el turno 2).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el soporte de tool calling y thinking mode lo hace viable.

## Casos de uso

- Asistente de código local en estaciones de trabajo con APU Strix Halo: el modelo genera código a 71,3 tok/s y soporta tool calling, lo que permite integrarlo en flujos de edición de código con contexto de 131072 tokens para repositorios grandes.
- Análisis de documentos técnicos extensos: con 131072 tokens de contexto y perplexidad medida de 7,99 en un documento técnico inglés de 11K tokens (contexto 4096), es adecuado para resumir y responder preguntas sobre documentación larga sin fragmentar.
- Procesamiento de imágenes con descripción textual: el proyector mmproj BF16 habilita tareas de image-text-to-text como extracción de información de capturas, diagramas o documentos escaneados.
- Agentes con tool calling en local: la tasa de acierto de 7/8 en tool calls requeridas permite construir agentes que invocan APIs o funciones en entornos sin conexión a la nube.
- Chat multi-turno con caché de prompt: el prompt cache (6961/6986 tokens reutilizados en el turno 2) reduce la latencia en conversaciones largas, útil para atención al cliente o asistentes de soporte técnico.
- Inferencia privada en hardware de consumo profesional: al ejecutarse en una APU de 128 GB con licencia Apache-2.0, es apto para despliegues on-premise donde no se pueden enviar datos a servicios externos.
- Evaluación y benchmarking de cuantizaciones ROCm-FP4: el repositorio publica métricas reproducibles (perplexidad, tok/s, tool calls) que sirven para comparar configuraciones de cuantización en Strix Halo.

## Benchmarks y rendimiento

Métricas publicadas en la model card (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3, una petición a la vez, medidas el 2026-11-24):

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 1771,2 |
| Prompt tok/s (p8k) | 1860,6 |
| Generación tok/s (p1k) | 71,5 |
| Generación tok/s (p8k) | 170,33 |
| Generación de código tok/s | 71,3 (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Prompt cache turno 2 (cacheados / prompt) | 6961 / 6986 |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | off |
| Perplexidad (documento técnico inglés 11K tokens, contexto 4096) | 7,99 (control STRIX_LEAN sin protección: 8,06) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa ~18,8 GB en Q4_0-ROCmFP4 y el mmproj ~903 MB; con overhead de contexto de 131072 tokens se requiere memoria unificada del orden de 20-30 GB, aunque no se publica una cifra exacta.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, único hardware con el que se han publicado mediciones. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en APUs Strix Halo con memoria unificada; no se documenta compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: Super Roc (motor principal, con comando `superroc serve`), Lemonade (integrado vía `lemonade pull`/`lemonade chat`), y potencialmente llama.cpp/ggml al ser GGUF, aunque la cuantización ROCm-FP4 depende del soporte específico de Super Roc.
- Latencia y throughput estimados: prompt processing 1771-1860 tok/s, generación 71,5 tok/s a 1K de contexto y 170,33 tok/s a 8K, carga en 2 segundos, con una petición simultánea.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de comparación mencionado es el control "STRIX_LEAN" del mismo modelo (perplexidad 8,06 frente a 7,99 de esta cuantización), pero no se detallan sus características.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Player-1-35B-A3B-SuperRoc-GGUF | 35B (A3B) | 131072 | Apache-2.0 | Hugging Face (GGUF) |
| Player-1-35B-A3B (base) | 35B (A3B) | No disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni comportamiento en dominios sensibles.
- Riesgo de alucinación: no evaluado en la información disponible; la perplexidad de 7,99 en un documento técnico indica un ajuste razonable pero no sustituye una evaluación de factualidad.
- Idiomas soportados: no disponibles; todas las métricas publicadas corresponden a inglés técnico, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base yarnings de terceros (ROCmFPX, llama.cpp/ggml MIT) si se redistribuye.
- Dependencia de hardware: la cuantización ROCm-FP4 está optimizada para Strix Halo (gfx1151); en otras GPUs puede no funcionar o degradarse.
- Métricas con una sola petición simultánea: no hay datos de throughput con concurrencia, relevante para producción.
- El modo thinking está desactivado por defecto en el comando de ejemplo; su impacto en latencia y calidad no está cuantificado.
- El recuento de parámetros no está verificado por la plataforma; el tamaño exacto y la arquitectura MoE son inferencias de la nomenclatura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Player-1-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/yyyang/Player-1-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
