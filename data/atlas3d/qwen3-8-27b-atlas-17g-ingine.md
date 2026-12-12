# Atlas3D/Qwen3.8-27B-atlas-17g-ingine

## Resumen

Atlas3D/Qwen3.8-27B-atlas-17g-ingine es un checkpoint cuantizado de forma mixta y elástica del modelo Qwen/Qwen3.8-27B, publicado por Atlas3D para su motor de inferencia propio, atlas-ingine. El modelo base es de tipo texto (deriva de la variante NVFP4 de NVIDIA) y este empaquetado elimina los tensores de visión y de predicción multi-token para reducir el consumo de VRAM. Ocupa 16,45 GB en disco (15,33 GiB medidos en pesos cargados) y declara 22.516.882.944 parámetros reales en safetensors.

La propuesta central es una asignación no uniforme de precisión por capas: atención en FP8 en las 64 capas, MLPs de frontera en NVFP4, MLPs del núcleo en ATLAS3 (aproximadamente 3,5 bits por peso) y embeddings junto con la cabeza de salida en NVFP4. Con ello el autor persigue que el modelo quepa y funcione en GPUs de 24 GB, ahorrando 3,45 GiB de VRAM pico a 4K de contexto respecto a la línea base NVFP4 de 19,42 GiB.

Es relevante ahora porque ejemplifica una tendencia práctica: checkpoints cuantizados específicos para un runtime concreto, con manifiestos verificables y comprobaciones de integridad por SHA-256, en lugar de pesos genéricos cargables por cualquier stack. La contrapartida es que la model card es explícita sobre lo que no se ha medido: no hay paridad BF16, ni benchmarks de razonamiento, código o contexto largo, ni pruebas en GPUs de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8), empaquetado de cuantización mixta elástica |
| Parametros totales | 22.516.882.944 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 posiciones (`max_position_embeddings: 262144`); mediciones realizadas solo a 4K |
| Tipos de cuantizacion | Mixta por capas: FP8 (atención, 64 capas), NVFP4 (MLPs de frontera, embeddings, lm_head; group_size 16), ATLAS3 ~3,5 b/w (MLPs del núcleo; group_size 16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16.451.453.828 bytes en total) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.8, no un MoE ni un modelo híbrido SSM. No se ha reentrenado: es una cuantización del checkpoint Qwen/Qwen3.8-27B, a su vez derivado de nvidia/Qwen3.8-27B-NVFP4. La innovación está en el reparto de precisión, definido en `hf_quant_config.json` con 402 módulos cuantizados: 26 módulos NVFP4 (capas 0 a 3 y 60 a 63 de los MLPs, más `embed_tokens` y `lm_head`), 168 módulos ATLAS3 (MLPs de las capas 4 a 59) y 208 módulos FP8 (atención de las 64 capas). El índice de pesos contiene 1.848 tensores y ningún tensor de visión ni de predicción multi-token.

No hay información sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque el autor no las aporta y el modelo hereda las del base. Tampoco se documentan técnicas de decodificación especulativa. El mecanismo diferencial es la verificación de integridad: el manifiesto `atlas_elastic_manifest.json`, el fichero `SHA256SUMS` (19 ficheros listados) y la especificación de pin en `qwen38_manifest.cpp` del repositorio atlas-ingine permiten comprobar byte a byte los cuatro shards y los ficheros de configuración y tokenizador.

## Capacidades

- Generación de texto conversacional y continuaciones de formato largo, con plantilla de chat propia (`chat_template.jinja`).
- Razonamiento y matemáticas: heredadas del modelo base, aunque no medidas en este repositorio.
- Generación de código: capacidad esperada por herencia del base, sin evaluación publicada en este checkpoint.
- Contexto largo: la configuración admite hasta 262.144 posiciones, pero solo se ha probado a 4K.
- Multilingüismo: no se detalla la lista de idiomas soportados.
- Sin capacidades de visión: los tensores visuales se han excluido del empaquetado y `language_model_only` queda en `false` en la configuración, lo que puede confundir a cargadores genéricos.
- Sin predicción multi-token: `mtp_num_hidden_layers` se mantiene en 1 en la configuración pero los tensores MTP no están incluidos.
- Soporte de tool calling y de agentes: no documentado en la información disponible.
- Integración opcional con el pack externo Atlas3D/Qwen3.8-27B-Omni-Platos-Keys para retención de claves modulares, no verificada sobre este checkpoint.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 24 GB: el objetivo declarado del empaquetado es servir el modelo en tarjetas de 24 GB con contexto de 8K mediante atlas-ingine, aprovechando el ahorro de 3,45 GiB frente a la línea base NVFP4. Requiere validar previamente el build para `sm_86` o `sm_89`.
- Inferencia en V100 de 32 GB: es el único escenario medido, con 15,97 GiB de VRAM pico a 4K, 5,48 s de carga y 10,71 tok/s en prefill y 8,42 tok/s en decode. Adecuado para entornos con hardware legacy donde no se necesita baja latencia.
- Asistente conversacional de contexto medio: la plantilla de chat y la ventana de 262.144 posiciones permiten conversaciones multi-turno largas, siempre que se acepte que la calidad más allá de 4K no está medida.
- Procesamiento por lotes de documentos extensos: la ventana nominal permite resumir o extraer información de textos largos, con la cautela de validar la degradación por posición antes de producción.
- Prototipado de investigación sobre cuantización elástica: el manifiesto y las sumas SHA-256 hacen de este checkpoint un banco de pruebas reproducible para estudiar el efecto del reparto de precisión por capas.
- Auditoría de integridad de pesos: útil en pipelines que exigen verificación criptográfica de artefactos antes de cargarlos, gracias a `SHA256SUMS` y al pin del motor.
- Base para experimentos con claves modulares: combinable con el pack Platos-Keys para control de estilo o voz, aunque la retención del 98,90% no se ha medido sobre este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son de paridad y rendimiento del runtime:

| Metrica | Valor | Condiciones |
|---|---|---|
| VRAM pico | 15,97 GiB | V100-PCIE-32GB, sm_70, contexto 4K |
| Pesos cargados | 15,33 GiB | Medido en carga |
| Tiempo de carga | 5,48 s | V100, atlas-ingine |
| Throughput prefill | 10,71 tok/s | V100, 4K |
| Throughput decode | 8,42 tok/s | V100, 4K |
| Paridad top-1 | 24/32 posiciones | Teacher-forced frente a nvidia/Qwen3.8-27B-NVFP4, 139 tokens de prompt |
| KLD media | 0,1640 | Misma prueba de paridad |
| KLD p99 | 1,1045 | Misma prueba de paridad |
| KLD max | 1,1378 | Misma prueba de paridad |
| Similitud coseno | 0,9731 | Misma prueba de paridad |

No hay comparación contra el modelo BF16 original, ni evaluación de generación libre, ni pruebas en GPUs de 24 GB o en arquitecturas `sm_86`, `sm_89` o `sm_120a`.

## Requisitos de hardware

- VRAM estimada: 15,97 GiB pico a 4K de contexto en la única medición disponible (V100 de 32 GB). El objetivo de diseño es encajar en 24 GB, pero no está verificado.
- GPUs recomendadas: V100-PCIE-32GB es la única plataforma medida. El autor declara builds para `sm_86`, `sm_89` y `sm_120a`, sin pruebas publicadas.
- GPU de consumo: no confirmado. Una RTX 4090 (24 GB, `sm_89`) es el candidato natural por capacidad, pero el soporte no está validado; una RTX 3090 (24 GB, `sm_86`) queda en la misma situación.
- Despliegue: exclusivamente mediante atlas-ingine (rama `main`, que evoluciona). Los cargadores genéricos transformers, vLLM y llama.cpp no están verificados y la configuración de cuantización de modelopt no incluye ATLAS3, lo que probablemente provoque fallos de carga.
- Latencia y throughput: 10,71 tok/s en prefill y 8,42 tok/s en decode sobre V100 a 4K. No hay datos para otras GPUs ni para contextos mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Cargadores |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-atlas-17g-ingine | 22,5 B | 262.144 (probado 4K) | Mixta FP8/NVFP4/ATLAS3 | Apache-2.0 | Solo atlas-ingine |
| nvidia/Qwen3.8-27B-NVFP4 | No disponible | No disponible | NVFP4 | Apache-2.0 | No disponible |
| Qwen/Qwen3.8-27B (BF16) | No disponible | 262.144 (según configuración heredada) | BF16 | Apache-2.0 | transformers, vLLM y otros |
| Atlas3D/Qwen3.8-27B-atlas-11g | No disponible | No disponible | Elástica (variante de menor huella) | Apache-2.0 | atlas-ingine |
| Atlas3D/Qwen3.8-27B-atlas-14g | No disponible | No disponible | Elástica (medida en RTX PRO 6000) | Apache-2.0 | atlas-ingine |

La línea base NVFP4 consume 19,42 GiB pico a 4K en V100, frente a los 15,97 GiB de este pack. Las variantes atlas-11g y atlas-14g no son directamente comparables entre sí porque se midieron en plataformas distintas (V100 y RTX PRO 6000, respectivamente).

## Limitaciones y advertencias

- No hay certificación de ausencia de deriva por cuantización: el autor declara explícitamente `certifies_zero_unknowns: false`.
- La única prueba de paridad es de 32 posiciones con 139 tokens de prompt y muestra 8 divergencias top-1; no hay log bruto ni SHA del commit del motor.
- No se ha medido el comportamiento en generación libre, razonamiento, código, contexto largo ni seguridad.
- El objetivo de 24 GB y contexto de 8K no está verificado; solo hay mediciones en V100 de 32 GB a 4K.
- Los cargadores genéricos (transformers, vLLM, llama.cpp) no están soportados de forma verificada y la configuración puede inducir fallos silenciosos.
- La configuración conserva `vision_config`, `language_model_only: false` y `mtp_num_hidden_layers: 1` pese a no incluir esos tensores, lo que puede romper herramientas que confíen en esos metadatos.
- La rama `main` de atlas-ingine es móvil; la reproducibilidad exige fijar un commit concreto.
- La retención del pack Platos-Keys (98,90% en otros modelos) no se ha medido sobre este checkpoint.
- Riesgo de alucinación y sesgos: no evaluados en este repositorio; se heredan los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero los componentes externos opcionales, como m-a-p/YuE2-3B (CC-BY-NC-4.0), tienen licencias distintas y no son aptos para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante NVFP4 de referencia: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Pack de claves modulares: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
