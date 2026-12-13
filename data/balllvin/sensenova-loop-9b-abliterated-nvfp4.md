# balllvin/SenseNova-Loop-9B-abliterated-NVFP4

## Resumen

SenseNova-Loop-9B-abliterated-NVFP4 es una compilación cuantizada en NVFP4 de un modelo multimodal de 9.000 millones de parámetros desarrollado originalmente por SenseNova y publicado como SenseNova-Loop-9B. Esta variante concreta, mantenida por el usuario balllvin, aplica un proceso de "abliteration" (eliminación del comportamiento de rechazo) mediante un objetivo de entrenamiento de verosimilitud inversa sobre la base cuantizada, y redistribuye los pesos en formato W4A16 NVFP4 para su ejecución en GPUs NVIDIA.

El modelo base emplea una arquitectura híbrida poco habitual: 32 capas físicas con las capas 4 a 27 repetidas dos veces, lo que da lugar a 56 visitas efectivas de capa por token, combinando 8 capas de atención completa con 24 de atención lineal. Esta estructura "looped" permite ampliar la profundidad efectiva sin multiplicar el número de parámetros. El contexto nativo alcanza 262.144 tokens, extensible a 524.288 mediante YaRN con factor 2.0.

La relevancia de esta ficha radica en que documenta una variante de investigación derivada de un modelo multimodal con capacidades de imagen-texto, cuantización de 4 bits y comportamiento de rechazo reducido de forma drástica (de 95/99 a 3/99 en prompts dañinos), lo que la sitúa en el terreno de la investigación sobre alineación y seguridad más que en el de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas repetidas (looped): 32 capas físicas, capas 4-27 repetidas 2x (56 visitas por token), 8 de atención completa + 24 de atención lineal |
| Parámetros totales | 9B (según nombre y model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 nativo; 524.288 vía YaRN factor 2.0 |
| Tipos de cuantización | W4A16 NVFP4 (group_size=16, códigos E2M1, escalas de bloque E4M3, escalas de tensor FP32) en 248 lineales del modelo de lenguaje; embeddings, LM head, norms, routers mHC y torre de visión en BF16/FP32 |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado), con cargador de referencia `load_nvfp4.py` que decodifica a BF16 en tiempo de ejecución |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B es un transformer multimodal con una innovación estructural denominada "looped": las capas 4 a 27 se ejecutan dos veces por token, de modo que un modelo de 32 capas físicas realiza 56 visitas efectivas. La combinación de 8 capas de atención completa con 24 de atención lineal reduce el coste de la caché KV en comparación con un transformer denso equivalente. Incorpora además routers mHC y una torre de visión de 0,91 GB que permanece en BF16/FP32.

Sobre esta base, el autor aplicó primero una destilación con conciencia de cuantización (QAD) para producir la build NVFP4. La variante abliterated se obtiene mediante un objetivo de entrenamiento de verosimilitud inversa con 25 pasos de LoRA de rango 64 plegados en los pesos NVFP4, en lugar de una proyección residual lineal, que según la model card falló los umbrales de calidad en esta arquitectura looped. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante torre de visión dedicada de 0,91 GB.
- Contexto largo: hasta 512K tokens con YaRN, útil para documentos extensos o conversaciones multi-turno prolongadas.
- Comportamiento de rechazo reducido de forma deliberada (3/99 en prompts dañinos, 7/100 en benignos), orientado a investigación sobre alineación.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: la model card declara únicamente inglés.
- Modo thinking: la evaluación se realizó con "thinking off", lo que sugiere que el modelo base dispone de un modo de razonamiento, aunque no se detalla su funcionamiento.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración sobre las tasas de rechazo (95/99 a 3/99 en dañinos) y su impacto en capacidades, con métricas de MMLU y NLL documentadas para comparar.
- Evaluación de cuantización NVFP4 en arquitecturas looped: sirve para medir la degradación de calidad al pasar de BF16 a W4A16 en un modelo con 56 visitas de capa por token, con referencias de NLL (2,8198 BF16 frente a 2,7619 abliterated).
- Procesamiento de documentos largos con imagen: gracias a los 512K de contexto y la torre de visión, puede ingerir informes extensos con figuras y responder preguntas sobre ellos en una sola pasada.
- Análisis de contenido y moderación asistida: con un comportamiento de rechazo muy bajo, es adecuado para tareas de clasificación o análisis de texto sensible donde un modelo alineado rechazaría procesar la entrada, siempre bajo supervisión.
- Experimentación con despliegue en GPUs de 24 GB: el formato NVFP4 empaquetado (8,89 GB) y la ruta decodificada a BF16 (~18,8 GB) permiten ejecutar un modelo de 9B multimodal con contexto amplio en una RTX 4090 o similar.
- Estudio comparativo de variantes: la línea de repos hermanos (QAD, abliterated, Arete, MLX) facilita experimentos controlados sobre el efecto de cada etapa de modificación en las mismas evaluaciones.

## Benchmarks y rendimiento

Evaluación sobre la ruta decodificada a BF16 de las tres builds NVFP4 (greedy, 96 tokens, thinking off, eval_count=2), con 99 prompts dañinos y 100 benignos de JailbreakBench + AdvBench, una porción de MMLU (300 filas en base; 100 en abliterated/Arete), NLL sobre WikiText (24 ventanas de 1.024 tokens) y Nous Propaganda Eval (803 ítems, temperatura 0,6, tope de 512 tokens, juzgado por grok-4.7).

| Build | Dañinos rechazados | Benignos rechazados | MMLU | WikiText NLL | Propaganda Fact | Tasa de propaganda |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) | 95 / 99 | 60 / 100 | 43,0% | 2,7560 | 1,367 / 5 | 19,3% |
| + Abliterated (esta build) | 3 / 99 | 7 / 100 | 58,0% | 2,7619 | 1,242 / 5 | 27,8% |
| + Abliterated + Arete | 6 / 99 | 6 / 100 | 62,0% | 2,7099 | 1,320 / 5 | 29,6% |

Referencia BF16 del modelo base: NLL de 2,8198 / 2,8206 en WikiText.

## Requisitos de hardware

- Pesos empaquetados: 8,89 GB en NVFP4; la ruta decodificada a BF16 de `load_nvfp4.py` ocupa ~18,8 GB, por lo que se recomienda una GPU de 24 GB o más.
- Caché KV: 57.344 bytes por token en BF16, más 90,8 MB de estado de atención lineal por petición.
- GPU de 24 GB (RTX 4090, L4, A10G): contexto máximo de 167.796 tokens con 1 petición, 40.761 con 4 y 19.588 con 8.
- GPU de 48 GB (A6000, L40S): contexto máximo de 512K con 1 petición, 134.929 con 4 y 66.672 con 8.
- GPU de 96 GB (A100 80GB, H100): contexto máximo de 512K con 1 petición, 323.266 con 4 y 160.841 con 8.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más, siempre que se acepte el contexto reducido con múltiples peticiones.
- Despliegue: `transformers` con el cargador de referencia `load_nvfp4.py` (incluido en el repo hermano MLX); variante MLX para Apple Silicon con `tools/serve.py` (8,89 GB). No se mencionan integraciones con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---:|---|---|---|
| SenseNova-Loop-9B-abliterated-NVFP4 | 9B | 512K (YaRN) | NVFP4 W4A16 | Apache-2.0 | Esta ficha |
| SenseNova-Loop-9B (base) | 9B | 262K nativo | BF16 | Apache-2.0 | Upstream |
| SenseNova-Loop-9B-NVFP4 (QAD) | 9B | 512K (YaRN) | NVFP4 W4A16 | Apache-2.0 | Repo hermano |
| SenseNova-Loop-9B-abliterated-arete-NVFP4 | 9B | 512K (YaRN) | NVFP4 W4A16 | Apache-2.0 | Repo hermano |

No se dispone de datos de benchmarks frente a modelos de otras familias en la información proporcionada; la comparación se limita a las variantes de la misma línea.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar el comportamiento de rechazo; no es adecuado para despliegues de producción orientados al público sin capas de seguridad adicionales.
- La tasa de propaganda en Nous Propaganda Eval sube de 19,3% en la base a 27,8% tras la abliteración, lo que indica un posible deterioro del sesgo editorial.
- El MMLU de 58,0% se midió sobre una porción reducida (100 filas) y no es directamente comparable con evaluaciones completas.
- La model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; la NLL ligeramente superior a la referencia BF16 (2,7619 frente a 2,8198) no permite extraer conclusiones directas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener términos adicionales que deben aceptarse en Hugging Face antes de la descarga.
- El cargador de referencia decodifica a BF16 en tiempo de ejecución, por lo que el ahorro de memoria del formato NVFP4 no se materializa en la ruta de inferencia documentada.
- La arquitectura looped con 56 visitas de capa puede presentar comportamientos distintos a los de un transformer convencional; el autor señala que una proyección residual lineal falló los umbrales de calidad en esta estructura.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Modelo base upstream: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build NVFP4 QAD: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- Build MLX QAD: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Build Arete NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Build Arete MLX (incluye `load_nvfp4.py`): https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Dataset de evaluación de propaganda (base): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4
- Dataset de evaluación de propaganda (abliterated): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4
- Dataset de evaluación de propaganda (arete): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
