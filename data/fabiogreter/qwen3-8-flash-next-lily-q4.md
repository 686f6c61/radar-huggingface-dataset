# fabiogreter/Qwen3.8-Flash-Next-lily-q4

## Resumen

Qwen3.8-Flash-Next-lily-q4 es una conversión a 4 bits del modelo Qwen/Qwen3.8-Flash-Next, publicada por el desarrollador fabiogreter. No es un modelo nuevo ni un fine-tuning: es un checkpoint cuantizado en un formato propietario (`qwen4_exp-affine-v1`) diseñado exclusivamente para cargarse en lily-qwen3.8-flash-next, un servidor de inferencia en Metal para Apple Silicon escrito en Rust. El objetivo es ejecutar un modelo de 180.790.880.624 parámetros (unos 180,8 mil millones) en un único Mac con 128 GB de memoria unificada, incluyendo visión y decodificación especulativa.

La arquitectura subyacente es un transformer híbrido de 48 capas que alterna atención completa cada cuatro capas con una red delta con compuerta (gated delta net) en las intermedias, y una capa MoE de 512 expertos con 10 activos por token. Mantiene un vocabulario de 248.320 tokens, un tamaño oculto de 2.560 y 262.144 posiciones de contexto. La conversión preserva la torre de visión en bf16 y cuantiza la cabeza de predicción multi-token, lo que permite decodificación especulativa con el propio checkpoint.

Su relevancia es acotada pero clara: demuestra que un modelo de esta escala puede servirse en hardware de consumo de gama alta (Apple Silicon) con una API compatible con OpenAI, a velocidades de decodificación de 79 a 87 tokens por segundo y prefill superior a 2.100 tokens por segundo. La contrapartida es que los pesos solo son legibles por ese motor concreto, con 23 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 48 capas, atencion completa cada 4 capas y gated delta net en las intermedias; MoE de 512 expertos |
| Parametros totales | 180.790.880.624 |
| Parametros activos | 10 expertos activos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 posiciones (el servidor arranca con `--max-seq 131072` en el ejemplo) |
| Tipos de cuantizacion | 4 bits con grupo 64 (expertos, atencion, embeddings, cabeza draft); 4 bits grupo 32 (tablas n-gram); 8 bits grupo 64 (gates MoE, mezclas hyper-connection, proyecciones de indice de atencion); bf16 sin cuantizar (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors con layout `qwen4_exp-affine-v1`; 56 archivos, 3.842 tensores; 98 GiB en disco (105,5 GB de repo) |

Otros datos tecnicos: 24 cabezas de consulta sobre 2 cabezas clave-valor, tamaño oculto de 2.560, vocabulario de 248.320 tokens, 16 tablas hash de embeddings n-gram con 320.001.536 filas en total. La torre de visión ocupa 0,9 GB y la cabeza draft 78 tensores.

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, de Alibaba Qwen. La arquitectura combina atención completa cada cuatro capas con gated delta net en las demás, un patrón híbrido que reduce el coste de atención en contextos largos manteniendo recuperación exacta periódica. La capa MoE tiene 512 expertos con 10 activos por token, lo que da una relación de activación de aproximadamente el 2 % de los expertos. Incluye además un mecanismo de hyper-connections (mezclas de entrada) y un indexador de atención dispersa que se mantiene en 8 bits por su sensibilidad al redondeo.

El checkpoint incorpora una cabeza de predicción multi-token (MTP) que se conserva cuantizada a 4 bits y que el servidor usa para decodificación especulativa, con una tasa de aceptación del 63 % en texto de documentación y código. También incluye 16 tablas de embeddings n-gram aprendidos (320 millones de filas) que el servidor lee a través de la caché de páginas en lugar de mantenerlas en memoria de GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. Esta ficha describe únicamente la conversión cuantizada; el autor no documenta reentrenamiento alguno.

## Capacidades

- Generación de texto conversacional y completado, expuesto mediante API compatible con OpenAI (`/v1/chat/completions` y `/v1/completions`).
- Procesamiento de imágenes en peticiones de chat: acepta PNG y JPEG como data URIs base64, escaladas a un máximo de 2 megapíxeles.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint, con borradores de 2 tokens y 63 % de aceptación en la medición publicada.
- Contexto largo de hasta 262.144 posiciones en el modelo, con arranque documentado a 131.072 tokens.
- Soporte de sesiones con caché en memoria y en disco, descarga por inactividad y servicio launchd.
- Capacidades de razonamiento, código, matemáticas y tool calling: no documentadas explícitamente en la información disponible, aunque el autor menciona mejor fiabilidad en "turnos de agente largos" con la variante XL.
- Multilingüismo: no disponible.

## Casos de uso

- Asistente local en un Mac de sobremesa: el modelo se sirve con la API de OpenAI en `127.0.0.1:8000`, de modo que herramientas que ya hablan ese protocolo (clientes de chat, SDKs, frameworks de agentes) pueden apuntar al servidor sin cambios de código. El contexto de 131.072 tokens permite conversaciones muy largas sin truncar.
- Análisis de documentación técnica y código en local: el autor midió prefill y decodificación sobre prompts extraídos de documentación y código reales, con 2.158 a 2.240 tokens/s de prefill y 79 a 87 tokens/s de decodificación entre 4K y 64K de contexto. Es adecuado para resumir repositorios o responder preguntas sobre ficheros extensos sin enviar datos a la nube.
- Procesamiento de capturas y diagramas: la torre de visión en bf16 acepta imágenes en chat, útil para extraer texto de capturas de pantalla, describir diagramas de arquitectura o revisar interfaces en un flujo de trabajo con privacidad de datos.
- Prototipado de agentes multi-turno: el autor reporta que la variante XL (8 bits en atención, experto compartido, LM head y embeddings) mejora la fiabilidad en turnos de agente largos, lo que sugiere que este checkpoint de 4 bits es la opción rápida para iterar y la XL la de producción cuando la precisión importa.
- Servicio de inferencia personal con presupuesto de memoria fijo: con 73 GB de pesos y scratch en GPU y 32 GB de tablas n-gram leídas por caché de páginas, encaja en un Mac de 128 GB dejando margen para la caché de sesión; útil para un equipo pequeño que quiera un endpoint privado sin GPUs dedicadas.
- Evaluación comparativa de cuantización: al existir una variante XL, permite medir empíricamente la pérdida de calidad de 4 bits frente a 8 bits en atención y embeddings sobre las mismas tareas, con la penalización de velocidad documentada (2-5 % con decodificación especulativa, ~15 % sin ella).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son de velocidad, medidos en un M5 Max con GPU de 40 núcleos y 128 GB, sobre la API HTTP, 256 tokens greedy, mediana de tres repeticiones, el 2026-10-07:

| Contexto | Prefill (tok/s) | Decodificacion (tok/s) | Decodificacion con 2 borradores (tok/s) |
|---:|---:|---:|---:|
| 4K | 2.158 | 87 | 103 |
| 16K | 2.208 | 82 | 100 |
| 32K | 2.240 | 85 | 99 |
| 64K | 2.205 | 79 | 99 |

Comparación en la misma máquina con el fork de llama.cpp de Unsloth (UD-IQ4_XS, con su propio drafter MTP), medido el 2026-09-17: prefill de 887 a 550 tokens/s y decodificación de 52 a 27 tokens/s en el mismo rango de contexto. La tasa de aceptación de borradores fue del 63 % en este texto.

## Requisitos de hardware

- VRAM: no aplica; requiere memoria unificada. Configuración por defecto: 128 GB de memoria unificada, de los cuales el servidor mantiene unos 73 GB de pesos y scratch en memoria de GPU y lee 32 GB de tablas n-gram por caché de páginas.
- GPU: exclusivamente Apple Silicon (M-series). El servidor apunta al modelo de comandos de Metal 4 y no compila en sistemas anteriores a macOS 26.
- Cabe en GPU de consumo: sí, en un Mac con 128 GB de memoria unificada. No es compatible con GPUs NVIDIA ni AMD, ni con CUDA o ROCm.
- Disco: 106 GB libres, más espacio para la caché de sesión si se habilita su nivel de disco.
- Despliegue: solo mediante lily-qwen3.8-flash-next (Rust, compilado con `cargo build --release --locked`). No es legible por Transformers, vLLM, SGLang, MLX ni llama.cpp.
- Límite de concurrencia: hasta cuatro peticiones decodifican a la vez; las peticiones en lote no usan decodificación especulativa, solo las que decodifican en solitario.
- Latencia y throughput: ver tabla de la sección anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-lily-q4 | 180,8 B (MoE, 10 activos) | 262.144 | safetensors `qwen4_exp-affine-v1`, solo lily-qwen3.8-flash-next | qwen-community-1.0 | 4 bits, vision en bf16, decodificacion especulativa |
| Qwen3.8-Flash-Next-lily-q4-xl | 180,8 B (MoE, 10 activos) | 262.144 | mismo formato, mismo motor | qwen-community-1.0 | Atención, experto compartido, LM head y embeddings a 8 bits; 2-5 % mas lento con especulacion, ~15 % sin ella; mas fiable en turnos de agente largos |
| Qwen/Qwen3.8-Flash-Next (base) | 180,8 B (MoE, 10 activos) | 262.144 | safetensors portable | qwen-community-1.0 | Referencia bf16; requiere hardware de datacenter o cuantizacion propia |
| llama.cpp de Unsloth (UD-IQ4_XS + MTP) | 180,8 B (MoE, 10 activos) | no disponible | GGUF, llama.cpp | qwen-community-1.0 | Medido en la misma maquina: prefill 887-550 tok/s, decodificacion 52-27 tok/s |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estas opciones.

## Limitaciones y advertencias

- Portabilidad nula: los pesos solo cargan en lily-qwen3.8-flash-next. El layout de tensores, los metadatos de cuantización y las tablas n-gram empaquetadas son específicos de ese loader. Para un formato portable hay que partir del repositorio base.
- Plataforma única: requiere Apple Silicon y macOS 26 o superior; no hay soporte para CUDA, ROCm ni otros sistemas operativos.
- La salida cuantizada no es bit-idéntica a la referencia bf16; los empates cercanos en el argmax pueden resolverse de forma distinta, lo que en tareas de precisión (código, matemáticas, extracción estructurada) puede introducir errores no presentes en el modelo completo.
- Visión limitada: solo imágenes en base64 (PNG o JPEG), sin vídeo ni obtención de URLs, y escaladas a un máximo de 2 megapíxeles.
- Concurrencia reducida: máximo cuatro peticiones simultáneas en decodificación, y las peticiones en lote pierden la decodificación especulativa, con la consiguiente caída de throughput.
- Riesgo de alucinación: no documentado por el autor; aplican los riesgos habituales de un modelo generativo de esta escala, agravados por la cuantización a 4 bits.
- Sesgos: no documentados en la información disponible.
- Idiomas: no disponibles; no se puede confirmar la cobertura multilingüe del modelo base.
- Licencia qwen-community-1.0: es necesario revisar el texto de la licencia (enlazado como `LICENSE` en el repositorio) antes de cualquier uso comercial, ya que la model card la etiqueta como `other` y no se detallan aquí sus restricciones.
- Madurez: 23 descargas y 2 likes; proyecto de un único autor, sin validación independiente de calidad publicada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/fabiogreter/Qwen3.8-Flash-Next-lily-q4
- Variante XL: https://huggingface.co/fabiogreter/Qwen3.8-Flash-Next-lily-q4-xl
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia: https://github.com/fabiogreter/lily-qwen3.8-flash-next
- Documento de rendimiento: https://github.com/fabiogreter/lily-qwen3.8-flash-next/blob/main/docs/performance.md
- Documento de arquitectura del motor: no disponible como enlace directo; se referencia en la model card dentro del repositorio de GitHub.
