# amkkk/Qwen3.5-4B-Plato-v4

## Resumen

Qwen3.5-4B-Plato-v4 es un checkpoint derivado de Qwen/Qwen3.5-4B, publicado por el usuario amkkk el 25 de diciembre de 2026. Se enmarca en la colección "UnSlopping AI: WSP & Pure Plato's Key Collection" y aplica la receta denominada Pure Plato's Key (Plato v4) sobre los pesos del modelo base mediante programación en el espacio de pesos (weight-space programming), un procedimiento sin gradientes ni optimizadores.

El modelo conserva la arquitectura del base, una familia híbrida 3:1 GatedDeltaNet, con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB en safetensors. Su objetivo declarado es mejorar la calidad de la escritura y reducir el estilo "slop" (texto genérico y repetitivo), manteniendo intactas las capacidades de razonamiento y matemáticas del modelo original: según la model card, MMLU pasa de 73,7 % a 73,8 % y ARC de 91,7 % a 91,8 %, mientras métricas de estilo como H2 JSD bajan de 0,118 a 0,078 y el indicador Bold/Doc cae de 11,9 a 0,15.

Su relevancia es acotada pero técnica: demuestra una edición quirúrgica de 21 tensores (426,53 millones de coordenadas, prefijo SHA-256 del parche 43f6a24296f1b26a) sin reentrenamiento del modelo objetivo. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, no declara licencia y no incluye información sobre idiomas soportados, por lo que su uso en producción requiere verificación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers híbrida 3:1 GatedDeltaNet (gdn_hybrid), familia Qwen3.5 |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card usa bfloat16 en el ejemplo de carga) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repositorio: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-4B, descrita en la model card como "3:1 GatedDeltaNet Hybrid" (etiqueta interna gdn_hybrid), es decir, una combinación de capas de atención lineal con estado (DeltaNet con compuertas) y capas de atención estándar en proporción 3:1. No se publican detalles sobre el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto.

El entrenamiento de este checkpoint no es un fine-tuning convencional: según el autor, se aplicó la receta Pure Plato v4b con fuerza s0.92, omitiendo los tensores de `linear_attn`, con `emb=0.0` y actuando sobre el 50 % superior de las capas, lo que afecta a 21 tensores y 426,53 millones de coordenadas. El "profesor" utilizado fue amkkk/AMKemma-3.3-Write, a su vez derivado de google/gemma-4-E2B-it mediante WSP. Todo el cálculo de ediciones se realizó en modo `torch.inference_mode()`, sin llamadas a `.backward()`, sin optimizadores, sin datos de estilo del lado objetivo y con selección de candidatos "detector-blind". No se especifican volúmenes de datos, composición del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de escritura creativa, con foco declarado en eliminar estilo genérico o repetitivo ("unslopping").
- Razonamiento y matemáticas: la model card reporta MMLU 73,8 %, ARC 91,8 % y GSM8K 86,6 % en modo Thinking-OFF.
- Llamada a funciones (tool calling): BFCL Macro 83,1 % en modo Thinking-OFF; en modo Thinking-ON se reporta ARC 100,0 %, GSM8K 96,6 % y un patrón de "closed-thought".
- Modo dual de razonamiento (Thinking-ON / Thinking-OFF) heredado de la familia Qwen3.5; la model card menciona etiquetas think en el modo Thinking-ON.
- Entrada de imagen y texto: el tag del Hub es image-text-to-text, aunque la model card no detalla tareas de visión.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades de audio ni de vídeo.

## Casos de uso

- Generación de contenido editorial con estilo controlado: el checkpoint está optimizado para reducir marcas de texto genérico (Bold/Doc de 11,9 a 0,15, H2 JSD de 0,118 a 0,078), por lo que encaja en pipelines de redacción que penalizan el estilo "IA" y comparan contra ponys humanos de referencia.
- Asistente conversacional con tool calling: BFCL Macro de 83,1 % permite integrarlo como capa de decisión en agentes que invocan APIs, con la ventaja de un tamaño de 4,66 B parámetros que cabe en GPU de consumo.
- Generación de código y resolución de problemas matemáticos en modo Thinking-ON: GSM8K 96,6 % con razonamiento cerrado y ARC 100,0 % según la model card, útil para asistentes técnicos paso a paso.
- Evaluación de pipelines de edición de pesos: el parche de 21 tensores con SHA-256 documentado permite reproducir y auditar experimentos de weight-space programming en investigación.
- Prototipado de agentes multi-paso en entornos con VRAM limitada: al ser un modelo de ~4,66 B, se puede desplegar en una única GPU de 16-24 GB en bfloat16 y escalar a cuantización en 8 bits.
- Clasificación y reescritura de texto en flujos de moderación de calidad: las métricas GingerNut P(H) (7,5 % → 51,2 %) y EditLens-3B no visto (80,6 % → 5,6 %) sugieren uso como filtro de estilo en datasets sintéticos.
- Generación multimodal básica: al estar etiquetado como image-text-to-text, puede emplearse en tareas de descripción de imágenes siempre que se valide el soporte real de visión, no documentado en la model card.

## Benchmarks y rendimiento

La model card incluye resultados comparativos entre el modelo base y este checkpoint (modo Thinking-OFF, 8/8 pruebas):

| Benchmark | Base (Qwen3.5-4B) | Pure Plato v4 | Referencia humana |
|---|---:|---:|---:|
| MMLU (↑) | 73,7 % | 73,8 % | no disponible |
| ARC (↑) | 91,7 % | 91,8 % | no disponible |
| GSM8K (↑) | 86,6 % | 86,6 % | no disponible |
| BFCL Macro (↑) | 82,5 % | 83,1 % | no disponible |
| H2 JSD (↓) | 0,118 | 0,078 | 0,0477 |
| Bold / Doc (↓) | 11,9 | 0,15 | no disponible |
| GingerNut P(H) (↑) | 7,5 % | 51,2 % | 87,24 % |
| EditLens-3B no visto (↓) | 80,6 % | 5,6 % | 5,00 % |

Resultados adicionales en modo Thinking-ON (configuración `qwen35_official`, n=724): ARC con razonamiento cerrado 100,0 % (de 99,2 %), GSM8K cerrado 96,6 %, Bold de 18,7 a 0,95, GingerNut de 1,9 % a 36,9 % (factor 19,0) y EditLens de 97,5 % a 55,0 %. El autor advierte que con generación greedy y `presence_penalty=0.0` aparecen bucles en un 2 % de FineWeb y un 8 % de SlopBench, que desaparecen con `presence_penalty=1.5` (`long_max_rep4 = 0.000`). No hay resultados publicados frente a modelos externos.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 9,3 GB en bfloat16 (coincide con el tamaño del repositorio) más overhead de caché KV. En cuantización 8 bits serían unos 4,7 GB y en 4 bits unos 2,5 GB, aunque los artefactos GGUF no están publicados en el repositorio.
- GPU recomendadas: una A100 40 GB o H100 para despliegue con contexto largo y lotes grandes; para un único usuario, RTX 4090 (24 GB) o RTX 4080 (16 GB) son suficientes en bfloat16.
- GPU de consumo: cabe en tarjetas de 12 GB en bfloat16 ajustado y en 8 GB o menos si se cuantiza, siempre que se convierta a GGUF con herramientas externas.
- Opciones de despliegue: la model card muestra carga directa con `transformers` (`AutoModelForCausalLM`, `torch_dtype=torch.bfloat16`, `device_map="auto"`). Otros motores (vLLM, llama.cpp, Ollama, TGI) no están documentados; el tag del Hub `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Plato-v4 | 4,66 B | No disponible | MMLU 73,8 %, ARC 91,8 %, GSM8K 86,6 %, BFCL Macro 83,1 % | No disponible | Hub, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4,66 B | No disponible | MMLU 73,7 %, ARC 91,7 %, GSM8K 86,6 %, BFCL Macro 82,5 % | No disponible en la información | Hub, modelo base |
| amkkk/AMKemma-3.3-Write | No disponible | No disponible | No disponible | No disponible | Hub, modelo profesor |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | No disponible | Hub, base del profesor |

La única comparación con cifras verificables es frente al propio modelo base: las ganancias se concentran en métricas de estilo, sin incrementos significativos en MMLU, ARC o GSM8K. No se dispone de datos frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar con el autor y con la licencia del base Qwen/Qwen3.5-4B.
- Idiomas no documentados: no se puede garantizar soporte de castellano ni de otros idiomas más allá de lo que herede del base.
- Longitud de contexto desconocida: limita el diseño de aplicaciones con conversaciones largas o documentos extensos.
- Alucinación: no se reportan tasas de alucinación; los benchmarks publicados son de razonamiento y estilo, no de fidelidad factual.
- Bucles de repetición: con `presence_penalty=0.0` y generación greedy se observan bucles en 2 % de FineWeb y 8 % de SlopBench; es obligatorio usar `presence_penalty=1.5` o sampling con top-p.
- Selección "detector-blind": el autor declara que los candidatos se eligieron sin observar los detectores, pero las métricas reportadas (EditLens-3B no visto, GingerNut) provienen del mismo autor y no han sido replicadas externamente.
- Ausencia de tracción: 0 descargas y 0 likes, fecha de creación y actualización el mismo día (25 de diciembre de 2026), sin comunidad que haya validado el checkpoint.
- Capacidades de visión sin documentar: pese al tag image-text-to-text, la model card no especifica tareas, resolución ni datos de imagen.
- Riesgo de sesgos: no hay estudio de sesgos publicado; los sesgos del base Qwen3.5-4B se mantienen en gran medida, ya que solo se editaron 21 tensores.

## Enlaces

- Hugging Face: https://huggingface.co/amkkk/Qwen3.5-4B-Plato-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesor: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Base del profesor: https://huggingface.co/google/gemma-4-E2B-it
- Colección: https://huggingface.co/collections/amkkk/unslopping-ai-wsp-and-pure-platos-key-6b2eab46e7f229f19a120e5c
