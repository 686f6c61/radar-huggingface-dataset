# ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF

## Resumen

Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, publicada por el usuario ashe-li en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos, orientado a generación de texto conversacional en chino (con énfasis en chino tradicional) e inglés. La cuantización está pensada para ejecutarse en llama.cpp sobre GPUs de consumo de la serie RTX 40 con hasta 12 GB de VRAM, descargando los expertos enrutados a memoria RAM del sistema.

El modelo deriva de la línea Qwen4-Max-Astra, un modelo comunitario ajustado con LoRA sobre Qwen4 (Astra v2.0.0) y posteriormente modificado mediante el ajuste "Uncensored-Heretic" de OS-Software. La versión Q4_K_M reduce el peso a un único archivo de 36.08 GB, lo que permite ejecutar el modelo en estaciones de trabajo con 64 GB de RAM y una GPU consumer mediante la caché selectiva de expertos de llama.cpp. Es relevante ahora porque demuestra que un modelo MoE de 56.000 millones de parámetros puede servir en local con tasas de generación de entre 60 y 134 tokens/s en una RTX 4070 SUPER, dependiendo del tipo de tarea.

Las métricas publicadas por el autor muestran velocidades de 96,66 tokens/s en prosa en chino tradicional, 79,35 a 133,76 tokens/s en salida JSON estructurada (con decodificación especulativa MTP) y hasta 2.141 tokens/s de prefill en ventanas de 16.676 tokens usando 3 GiB de caché de expertos. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) Qwen4 |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | ~3.000 millones (A3B; dato del nombre del modelo base) |
| Longitud de contexto | 17.408 tokens en las configuraciones medidas por el autor (contexto máximo nativo no indicado) |
| Tipos de cuantización | Q4_K_M (este repositorio); el modelo base ofrece NVFP4, STQ-2.85-Apex, YASAKANI y DS4 según el autor original |
| Idiomas soportados | Chino (incluido tradicional, etiqueta zh-tw), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo único de 36,08 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de tipo Mixture of Experts de la familia Qwen4, con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos por token (variante A3B). El modelo base, Swift-Qwen4-35B-A3B-Uncensored-Heretic, proviene de OS-Software y aplica modificaciones de tipo "abliteración" o "heretic" sobre el ajuste Qwen4-Max-Astra. Según la model card, el flujo de construcción parte de BF16 en el que se fusionan cinco LoRA siguiendo la receta Astra v2.0.0 GGUF de chang416, y posteriormente se cuantiza a Q4_K_M.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otras. Tampoco se describe el proceso de abliteración del ajuste Uncensored-Heretic. La parte relevante y bien documentada del autor es la optimización de despliegue: uso de llama-server con `--n-cpu-moe 40` para descargar las 40 capas de expertos a RAM, caché selectiva de expertos en GPU de 3 a 6 GiB, decodificación especulativa con MTP (multi-token prediction, `--spec-type draft-mtp --spec-draft-n-max 3`) y ajuste de batch y micro-batch para prefill largo.

## Capacidades

- Generación de texto conversacional en chino tradicional e inglés.
- Generación de código en Python, validada en las pruebas del autor con el benchmark struct (subconjunto de Basalt v0.8.0).
- Salida estructurada en JSON; el autor informa de 133,76 tokens/s con verificación 200/200 de esquema, orden de campos, tipos y valores.
- Procesamiento de contexto largo: prefill de 16.676 tokens en 7,79 s con la configuración de "长文加速版" (3 GiB de caché de expertos, batch 8192).
- Modo de razonamiento opcional (`--reasoning off` aparece en los comandos; el modelo base incluye etiquetas think en la línea Qwen).
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`) para integrarse en pipelines existentes.
- Uso en flujos de agente local integrado con Claude Code (recomendado explícitamente por el autor).
- Ajuste "Uncensored" que reduce restricciones de contenido respecto al modelo base, según el nombre del modelo.

## Casos de uso

- Atención al cliente automatizada en chino tradicional: el modelo puede mantener conversaciones multi-turno con hasta 17.408 tokens de ventana, lo que permite cargar manuales y procedimientos completos junto al histórico de la conversación.
- Generación de código en local para desarrolladores sin conexión a servicios en la nube: los 60–67 tokens/s en Python permiten integrarlo en editores y asistentes de programación sobre una única RTX 4070 SUPER.
- Generación de datos estructurados JSON a alta velocidad: 133,76 tokens/s con decodificación especulativa MTP validada campo a campo hace viable la producción masiva de registros para pipelines ETL o datasets sintéticos.
- Análisis de documentos largos (16.000 tokens): el prefill de 7,79 s permite resumir o extraer información de contratos, informes o artículos sin necesidad de GPU de gama empresarial.
- Agente local con Claude Code: el autor documenta el emparejamiento con Claude Code para funciones de agente en la máquina del usuario, usando los endpoints compatibles del servidor llama.cpp.
- Ejecución en entornos Windows con 64 GB de RAM: la descarga de expertos a RAM permite que una máquina de escritorio típica ejecute un MoE de 56B, útil para pruebas, investigación y prototipado sin costes de API.
- Experimentación con modelos "uncensored": investigadores que quieran evaluar el efecto de la abliteración sobre seguridad y calidad pueden desplegar esta versión en local con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor publica únicamente métricas de rendimiento de inferencia (tokens/s, segundos de prefill y pico de VRAM/RAM), no puntuaciones de calidad en MMLU, HumanEval, GSM8K ni similares.

| Métrica medida por el autor | Configuración | Resultado |
|---|---|---|
| Tasa de generación, prosa en chino tradicional | 加速版, 6 GiB caché expertos, RTX 4070 SUPER 12 GB, 64 GB RAM | 96,66 tokens/s |
| Tasa de generación, respuestas cortas | 加速版 | 82,02 tokens/s |
| Tasa de generación, Python | 加速版 | 67,39 tokens/s |
| Tasa de generación, JSON estructurado | 5 GiB caché, MTP con 3 tokens predichos | 132,17–133,76 tokens/s |
| Prefill de 16.676 tokens | 3 GiB caché, batch 8192/8192 | 7,79 s (2.141 tokens/s) |
| Prefill de 16.676 tokens | 5 GiB caché, batch 4096/4096 | 10,20–10,24 s |
| Prefill de 16.676 tokens | 5 GiB caché, batch 2048/512 | 36,51–36,52 s |
| Pico de VRAM (prosa, 加速版) | 6 GiB caché | 9,07 GiB |
| Pico de VRAM (JSON, 5 GiB caché, MTP) | 5 GiB caché | 9,81–9,93 GiB |
| Pico de RAM del servidor | — | 20,20–20,22 GiB |

## Requisitos de hardware

- VRAM estimada: entre 7,90 y 10,60 GiB de pico total del sistema según la configuración, con reducción del tamaño del archivo cuantizado en RAM/VRAM al usar `--n-cpu-moe 40` (expertos en RAM).
- RAM del sistema: en torno a 20 GiB de conjunto de trabajo del servidor y 64 GB recomendados en la máquina de pruebas; el archivo GGUF ocupa 36,08 GB en disco.
- GPU recomendadas: la única verificada experimentalmente es la RTX 4070 SUPER 12 GB; el autor declara no haber validado el resto de la serie RTX 40. El autor original cita RTX 5060 8 GB con las cuantizaciones NVFP4 y STQ-2.85-Apex.
- Cabe en GPU consumer con 12 GB de VRAM si se descargan los expertos a RAM; con una RTX 5060 de 8 GB el autor original logra 102,8 tokens/s en conv y 237,2 en struct con STQ-2.85-Apex (fórmula distinta, no directamente comparable).
- Despliegue: llama.cpp (llama-server b13385) es el motor validado; no se documentan otras pruebas con vLLM, Ollama o TGI para esta cuantización.
- Latencia y throughput: entre 60 y 134 tokens/s de generación según tarea y 2.141 tokens/s de prefill con la configuración optimizada; el throughput de prefill cae a 408 tokens/s en configuraciones conservadoras (batch 2048/512).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF (este) | 56,38B / ~3B | 17.408 (config. medida) | 96,66 t/s prosa zh; 133,76 t/s JSON | Apache 2.0 | GGUF Q4_K_M |
| audreyt/Qwen4-Max-Astra | no disponible | no disponible | no disponible | no disponible | YASAKANI, DS4 |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (base) | no disponible (nombre indica 35B-A3B) | no disponible | no disponible | no disponible | no disponible |
| Qwen4-Max-Astra v2.0.0 cuantización original (RTX 5060 8 GB) | 35B-A3B, STQ-2.85-Apex | 16K medido | 102,8 conv; 237,2 struct; 95,9 prose t/s | no disponible | STQ-2.85-Apex |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste "Uncensored-Heretic" sobre el modelo base, es esperable la eliminación total o parcial de los mecanismos de seguridad del modelo original, lo que debe tenerse en cuenta en despliegues de producción expuestos a usuarios finales.
- Riesgo de alucinación: no evaluado; los benchmarks de calidad no se han publicado.
- Limitaciones de contexto: el contexto máximo oficial del modelo no está documentado; las pruebas del autor usan 17.408 tokens y avisan de que el prefill de 16.676 tokens requiere 7,79–37,39 s según la configuración, lo que afecta a la latencia en tareas con documentos largos.
- Idiomas: oficialmente chino (con etiqueta zh-tw) e inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, cuya licencia específica no se cita en la información disponible; conviene verificar términos del modelo base y del Qwen4 original.
- Los números de velocidad provienen de una sola máquina (Ryzen 7 5700X3D, 64 GB RAM, RTX 4070 SUPER 12 GB, llama.cpp b13385); el propio autor indica que no ha validado todas las RTX 40 ni los requisitos mínimos.
- Las pruebas no verifican calidad de respuestas ni integridad JSON en la mayoría de configuraciones; solo dos ejecuciones con MTP validan esquema.
- No se documenta soporte de tool calling estructurado ni function calling nativo más allá de la etiqueta `endpoints_compatible`.

## Enlaces

- Hugging Face: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Receta de cuantización Astra v2.0.0 GGUF: https://github.com/chang416/Qwen4-Max-Astra/blob/v2.0.0/docs/GGUF.md
- Repositorio Astra Qwen4-Max-Astra: https://github.com/chang416/Qwen4-Max-Astra
- Página README del repositorio original: https://github.com/chang416/Qwen4-Max-Astra/blob/4721eb879c29220c8e8a2015a0f4b2782e21a09b/README.md
- Port de attreyu (唐鳳): https://huggingface.co/audreyt/Qwen4-Max-Astra
- llama.cpp documentación de caché de expertos MoE: https://github.com/ggml-org/llama.cpp/blob/b13385/docs/moe-cache.md
- Benchmarks Basalt v0.8.0: https://github.com/jesdga95/basalt/tree/v0.8.0/data/bench
- Implementación de prefill en Basalt: https://github.com/jesdga95/basalt/blob/v0.8.0/src/models/qwen4exp/prefill/ahead.cpp
