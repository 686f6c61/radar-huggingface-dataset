# keptn/ripple-65b-preview-exl3

## Resumen

Ripple-65B-Preview KTQ-v1 es una cuantización de tipo knapsack trellis (KTQ) del modelo base `ricursiveAI/Ripple-65B-Preview`, publicada por el usuario `keptn`. El modelo original es un transformer denso de 65.000 millones de parámetros con 80 capas y una atención híbrida 4:1 entre ventana deslizante y atención global sin codificación posicional (NoPE), con una ventana de contexto nativa de 2 millones de tokens y arquitectura `RicursiveForCausalLM`.

La relevancia de esta ficha radica en que se trata de una cuantización orientada específicamente a GPU AMD RDNA 4 (Radeon RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB) mediante el runtime Radiance y el plugin `radiance-ktq`, un nicho poco cubierto por las cuantizaciones habituales centradas en CUDA. Cada contenedor `.rad` incluye además el drafter especulativo oficial DFlash2 (profundidad 15), que según el autor ofrece una aceleración de decodificación de entre 2,8x y 3,7x.

El repositorio ocupa 228,3 GB y contiene múltiples niveles de cuantización (desde 2,875 hasta 6,000 bits por peso), lo que permite desplegar el modelo desde una sola GPU de 32 GiB hasta configuraciones tensor-parallel de 2 o 4 GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 80 capas, atencion hibrida 4:1 sliding/global NoPE (`RicursiveForCausalLM`) |
| Parametros totales | 65.000 millones (65B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.000.000 tokens nativos (ventana efectiva limitada por la memoria KV disponible) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con niveles de 2,875 / 3,125 / 4,125 / 4,500 / 5,000 / 6,000 bits por peso; KV en `i8` o `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor Radiance) con drafter DFlash2 incluido |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa de 80 capas con un esquema de atención híbrido en proporción 4:1 entre atención de ventana deslizante y atención global, ambas sin codificación posicional (NoPE). Esta combinación permite alcanzar una ventana de contexto nativa de 2 millones de tokens sin los costes cuadráticos típicos de la atención global completa en todas las capas.

La cuantización KTQ-v1 aplica una asignación de bits por "stem" basada en la información de Fisher bilateral (`H_out`), con bases K2.5 a K6.0 y las transformaciones `post.swj` y `post.c9`. El autor reporta métricas de fidelidad frente a la referencia BF16 (PPL 1,8793) medidas sobre MT-Bench con 160 documentos y 40.638 posiciones: el nivel m600 alcanza un KL medio de 0,000317 y un Top-1 del 99,35 %, mientras que el nivel m312 (el más agresivo) mantiene un Top-1 del 97,14 % con un KL medio de 0,006562. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto nativa de hasta 2 millones de tokens.
- Razonamiento de largo alcance y conversaciones multi-turno extensas gracias al contexto de 2M.
- Decodificación especulativa integrada mediante el drafter DFlash2 (profundidad 15), con aceleración reportada de 2,8x a 3,7x en decodificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el contexto de 2M lo hace viable.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar libros completos, expedientes legales o bases de código de gran tamaño en una sola pasada gracias a su contexto nativo de 2M tokens, sin necesidad de chunking ni recuperación externa.
- Asistentes de código en producción: con 65B parámetros densos y contexto de 2M, es adecuado para tareas de refactorización de repositorios completos y generación de parches coherentes entre múltiples ficheros.
- Despliegue en infraestructura AMD: es una de las pocas opciones de un modelo de 65B cuantizado y optimizado para RDNA 4 (RX 9070 y R9700), lo que permite servir el modelo en clústeres sin GPU NVIDIA.
- Servicio de inferencia de alta concurrencia: el nivel m450 con KV `i8` soporta 524.288 tokens de pool KV a concurrencia 8 en 2x R9700, adecuado para servir múltiples usuarios simultáneos con contextos largos.
- Investigación en cuantización: los seis niveles publicados con métricas KL completas frente a BF16 permiten estudiar el compromiso precisión/memoria en un modelo de 65B, con datos reproducibles en `measurements/kl.csv`.
- Generación aumentada por recuperación (RAG) de gran escala: la combinación de contexto de 2M y decodificación especulativa reduce la latencia en consultas que requieren inyectar decenas de miles de tokens de contexto recuperado.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir el impacto de KTQ frente a otras técnicas (GGUF, EXL3) en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a BF16 sobre MT-Bench:

| Modelo | Tamano `.rad` | KV | TP | KL medio | Top-1 | PPL |
|---|---:|---|---:|---:|---:|---:|
| BF16 (referencia) | 121,00 GiB | bf16 | 1 | 0,000000 | 100,00 % | 1,8793 |
| ktq-v1-m600-dflash2 | 48,28 GiB | i8 | 2 | 0,000330 | 99,34 % | 1,8780 |
| ktq-v1-m500-dflash2 | 40,86 GiB | bf16 | 2 | 0,000645 | no disponible | no disponible |
| ktq-v1-m450-dflash2 | 37,14 GiB | i8 | 2 | 0,001110 | 98,93 % | no disponible |
| ktq-v1-m312-dflash2 | 26,94 GiB | i8 | 1 | 0,006562 | 97,14 % | no disponible |

Rendimiento de decodificación reportado por el autor (BetterBench, DFlash2 activado): 50,1 t/s en m312 a 300 W, 78,1 t/s en m450 a 300 W, 83,2 t/s en m500 a 230 W y 78,3 t/s en m600 a 230 W.

## Requisitos de hardware

- VRAM estática en servicio (Radiance 2.7.0, DFlash2 activado, KV `i8`, embeddings en RAM de host): 23,87 GiB por tarjeta en m600 con TP2; 20,16 GiB en m500; 18,30 GiB en m450; 16,91 GiB en m412; 25,97 GiB en m312 con TP1; 24,12 GiB en m287 con TP1.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GiB) en configuración TP1 para m312 y m287, o TP2 para m412 a m600; Radeon RX 9070 (16 GiB) en configuraciones TP2 (m287) o TP4 (m412 a m600). No hay soporte documentado para GPU NVIDIA en esta cuantización.
- Cabe en GPU de consumo: sí, en RX 9070 de 16 GiB con tensor-parallel de 2 o 4 tarjetas según el nivel.
- Pool KV disponible: 105.984 tokens en m312 con 1x 32 GiB (131k con DFlash2 desactivado); 165.840 tokens en m287; 524.288 tokens en m450 a concurrencia 8; más de 600.000 en m500; más de 380.000 en m600 con 2x 32 GiB y 1,9M con 4x 32 GiB.
- Opciones de despliegue: runtime Radiance 2.7.0 o superior con el plugin `radiance-ktq` (versión `ktq-2.9.0-r0.6.10` o posterior); el autor proporciona un fichero YAML de servicio en `examples/ripple-65b-tp2.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,1 t/s (m312, 300 W), 78,1 t/s (m450, 300 W), 83,2 t/s (m500, 230 W), 78,3 t/s (m600, 230 W), todos con DFlash2 activado.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos de la misma categoría en la información proporcionada. La comparativa interna entre niveles de cuantización del mismo modelo es la siguiente:

| Nivel | Tamano | Top-1 vs BF16 | KL medio | Throughput | Hardware minimo |
|---|---:|---:|---:|---:|---|
| m287 | 25,08 GiB | no disponible | no disponible | no disponible | 1x 32 GiB o 2x 16 GiB |
| m312 | 26,94 GiB | 97,14 % | 0,006562 | 50,1 t/s | 1x 32 GiB |
| m412 | 34,36 GiB | no disponible | no disponible | no disponible | 2x 32 GiB o 4x 16 GiB |
| m450 | 37,14 GiB | 98,93 % | 0,001110 | 78,1 t/s | 2x 32 GiB o 4x 16 GiB |
| m500 | 40,86 GiB | 99,07 % | 0,000660 | 83,2 t/s | 2x 32 GiB o 4x 16 GiB |
| m600 | 48,28 GiB | 99,34 % | 0,000330 | 78,3 t/s | 2x 32 GiB o 4x 16 GiB |

## Limitaciones y advertencias

- El modelo base es una versión "Preview"; no se documenta su dataset de entrenamiento, idiomas soportados ni evaluación en benchmarks estándar, lo que dificulta validar su calidad fuera de las métricas de fidelidad de cuantización.
- La cuantización está diseñada y medida exclusivamente para GPU AMD RDNA 4 con el runtime Radiance; no hay soporte documentado para CUDA, vLLM, llama.cpp ni otros ecosistemas, lo que limita su portabilidad.
- El contexto nativo de 2M tokens no es alcanzable en la práctica con los niveles de cuantización más bajos: el pool KV disponible en m312 con una R9700 es de 105.984 tokens con DFlash2 activado.
- El rendimiento de decodificación reportado (50-83 t/s) depende de DFlash2 y de la configuración tensor-parallel; desactivar el drafter reduce el pool KV y presumiblemente el throughput.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de robustez del modelo base; como cualquier LLM de 65B, puede generar contenido plausible pero incorrecto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base `ricursiveAI/Ripple-65B-Preview` y del drafter DFlash2, ya que la ficha no detalla sus licencias individuales.
- El repositorio ocupa 228,3 GB por contener todos los niveles; descargar únicamente el fichero `.rad` deseado mediante `hf download`.
- La cuantización KTQ-v1 requiere el plugin `radiance-ktq` en versión `ktq-2.9.0-r0.6.10` o superior; versiones anteriores pueden no cargar los contenedores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ripple-65b-preview-exl3
- Repositorio de ficheros KTQ: https://huggingface.co/keptn/ripple-65b-preview-ktq
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Drafter DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración de servicio TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ripple-65b-tp2.yaml
- Métricas KL completas: `measurements/kl.csv` (incluido en el repositorio)
