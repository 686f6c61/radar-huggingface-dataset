# manateelazycat/GLM-5.4-Thor-TP4

## Resumen

GLM-5.4-Thor-TP4 es un port nativo en Rust y CUDA (SM 110a) del modelo GLM-5.4-BF16 de zai-org, publicado por el usuario manateelazycat y concebido para ejecutarse en un clúster de 4 unidades NVIDIA Jetson AGX Thor T5000 con memoria unificada (UMA) de 128 GiB cada una. El modelo base, `GlmLoopForConditionalGeneration`, tiene 753,9 B de parámetros en BF16 y una arquitectura LoopLM de 78 capas físicas y 106 capas efectivas, con torre de visión nativa de 24 capas.

El port aplica un proceso de abliteración proyectada con normalización conservada (KL restringido, `mean_kl < 0,05`) directamente en los pesos `.dsw`, con el objetivo de eliminar rechazos en modo bilingüe inglés-chino. Incluye cuantización híbrida VQ3B y MXFP4 sensible por capa, caché KV MLA en 4 bits NVFP4 con paginación de 4K y una ventana anunciada de hasta 1.048.576 tokens, así como decodificación especulativa paralela con GLM-5.4-DFlash2 en bloques de 8.

Su relevancia es acotada pero técnica: demuestra que un modelo de 753,9 B puede cuantizarse o desplegarse en un clúster de dispositivos ARM con memoria unificada, con paralelismo tensorial TP=4 sobre 4 enlaces 25GbE y un contenedor ADN mínimo `FROM scratch`. El repositorio tiene 0 descargas y 0 likes, 0,1 GB de tamaño y es de licencia MIT; se trata de un artefacto experimental, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrida LoopLM (`GlmLoopForConditionalGeneration`), 78 capas físicas / 106 capas efectivas, con MLA, expertos compartidos y torre de visión ViT de 24 capas |
| Parametros totales | 753,9 B (BF16 en el modelo base); peso de MoE: 75 capas (19 sensibles en 4,25 bpw MXFP4, 56 interiores en 2,875 bpw VQ3B), media de 3,223 bpw en MoE y 3,21 bpw global |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (1M) con caché KV MLA 4-bit NVFP4 paginado a 4K |
| Tipos de cuantizacion | MXFP4 (`Layout::L3`, 4,25 bpw), VQ3B (`Layout::L4`, 2,875 bpw), FP8 E4M3 (`Layout::L1`) en MLA, expertos compartidos y MLP denso L0..2, BF16 en router, LM Head, `w_uk`, `w_uv`, indexer, embeddings, norms y `loop_region_gate_1_{0,1}`; caché KV NVFP4 4-bit (`e2m1` + `e4m3` por 16) y K del indexer FP8 |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | `.dsw` (formato propio del port) sobre pesos BF16 derivados de `zai-org/GLM-5.4-BF16`; repositorio de 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una MoE de tipo LoopLM: 78 capas físicas que, mediante reutilización de bloques, equivalen a 106 capas efectivas. El modelo base BF16 tiene 753,9 B de parámetros e incorpora atención multi-cabeza latente (MLA), expertos compartidos y varias regiones de bucle con puertas `loop_region_gate_1_{0,1}`. La cuantización se aplica por capas: las 19 capas MoE sensibles (L3..9, fronteras de bucle L26..28 y L51..53, y coda L72..77) quedan en 4,25 bpw MXFP4 con TMA 2D y UMMA `tcgen05` de Blackwell, mientras que las 56 capas MoE interiores usan VQ3B a 2,875 bpw. El resultado global es de 3,223 bpw sobre las 75 capas MoE.

El modelo incorpora además decodificación especulativa paralela con GLM-5.4-DFlash2: un borrador de 5 capas que opera en bloques de 8, sustituyendo al MTP de L78 y tomando las ranuras de coda {82, 88, 94, 100, 106}. La torre multimodal es una `GlmLoopVisionModel` de 24 capas con `GlmLoopVisionPatchMerger`, MRoPE 3D, 1,22 GiB de memoria UMA residente y difusión de `ImageSpan` por Host TMR de 100GbE. El cálculo TP=4 se reparte entre los cuatro Thor mediante 4 enlaces de 25GbE y `/dev/mgbe_zc`. La model card no detalla el número de tokens de entrenamiento ni el proceso de RLHF/DPO; solo menciona la abliteración proyectada KL-restringida aplicada a los pesos (`mean_kl < 0,05`, 0 % de rechazos con `thinking=true` y `thinking=false`).

## Capacidades

- Generación de texto bilingüe chino-inglés con razonamiento en modo `thinking=true` y `thinking=false`.
- Comprensión de imagen y texto (`image-text-to-text`) mediante la torre ViT de 24 capas y entrada de vídeo con MRoPE 3D.
- Decodificación especulativa con GLM-5.4-DFlash2 en bloques de 8.
- Contexto largo de hasta 1.048.576 tokens con caché KV comprimida en 4 bits NVFP4.
- Pesos abliterados para reducir rechazos (dato declarado por el autor: 0 % de rechazos).
- Ejecución distribuida TP=4 sobre Jetson AGX Thor mediante Rust y CUDA SM 110a.
- Salud y orquestación mínima mediante binarios `glm54_init`, `glm54_healthcheck`, `glm54_rank`, `glm54_vision` y `glm54-frontend`.
- Soporte de tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en clúster ARM edge: el port está diseñado explícitamente para 4 Jetson AGX Thor T5000 con 128 GiB UMA cada uno, de modo que el clúster completo ofrecería 512 GiB de memoria unificada; se usaría como nodo de inferencia local para modelos de escala frontera sin depender de GPUs x86.
- Procesamiento de contexto masivo: con 1.048.576 tokens de ventana y caché KV de 324 B por token y capa, el modelo es adecuado para analizar documentación técnica extensa, libros completos o repositorios enteros en una sola pasada.
- Análisis de vídeo multimodal: la torre ViT de 24 capas y la difusión de `ImageSpan` por 100GbE permiten ingerir vídeo en streaming desde un host externo y consultar el contenido en lenguaje natural.
- Prototipos de investigación sobre abliteración: los pesos `.dsw` con abliteración KNPP de `mean_kl < 0,05` sirven como base reproducible para medir el impacto de la eliminación de rechazos en tareas de seguridad y evaluación de sesgo.
- Evaluación de técnicas de cuantización agresiva: el esquema híbrido MXFP4/VQ3B a 3,21 bpw sirve de referencia para comparar calidad frente a FP8 o BF16 en un MoE de 753,9 B.
- Supervisión y automatización industrial local: el contenedor mínimo `FROM scratch` y los binarios de healthcheck facilitan desplegar el modelo en plantas o vehículos con conectividad intermitente, manteniendo una ventana de memoria unificada predecible.
- Generación de código: no disponible en la información proporcionada; la model card no documenta capacidades de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del proceso de abliteración (`mean_kl < 0,05`, 0 % de rechazos) y datos de cuantización (3,223 bpw en MoE, 3,21 bpw globales, 324 B/token/capa de caché KV), así como la previsión de conservar al menos 3,0 GiB de margen de seguridad en UMA por nodo.

## Requisitos de hardware

- VRAM: 4 × NVIDIA Jetson AGX Thor T5000 con 128 GiB de memoria unificada cada una (512 GiB totales). Con cuantización de 3,21 bpw, los pesos de 753,9 B ocuparían aproximadamente 302 GB, repartidos unos 75,5 GB por nodo en TP=4, más el margen de 3,0 GiB de UMA por nodo y la caché KV.
- GPU recomendadas: exclusivamente Jetson AGX Thor (arquitectura SM 110a, Blackwell). No hay soporte documentado para A100, H100 ni RTX 4090; el código CUDA usa instrucciones específicas `tcgen05` UMMA y TMA 2D de Blackwell.
- GPU de consumo: no cabe ni está soportado en tarjetas de consumo; el port depende de SM 110a y de memoria unificada de 128 GiB por nodo.
- Opciones de despliegue: contenedor ARM64 mínimo `FROM scratch` con binarios `glm54_init`, `glm54_healthcheck`, `glm54_rank`, `glm54_vision` y `glm54-frontend`. No hay información de integración con vLLM, llama.cpp, Ollama ni TGI.
- Red: 4 enlaces de 25GbE con Host TMR y `/dev/mgbe_zc` para TP=4; 100GbE adicional para la difusión de `ImageSpan` de la torre de visión.
- Latencia y throughput: no disponible. La decodificación especulativa en bloques de 8 con un borrador de 5 capas sugiere ganancias de latencia, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Motivo de comparación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zai-org/GLM-5.4-BF16` | 753,9 B en BF16, arquitectura LoopLM de 78/106 capas | no disponible en la información proporcionada | Es el modelo base del que deriva este port | no disponible en la información proporcionada | Repositorio público en Hugging Face (enlace en la model card) |
| `Inferact/GLM-5.4-DFlash2` | Borrador de 5 capas (no es un modelo completo) | no disponible | Usado como decodificador especulativo paralelo en bloque de 8 | no disponible | Repositorio público en Hugging Face (enlace en la model card) |
| `manateelazycat/GLM-5.4-Thor-TP4` | 753,9 B, 3,21 bpw híbrido | 1.048.576 tokens | Este modelo | MIT | Repositorio público en Hugging Face |

No se dispone de información suficiente sobre modelos de la competencia (Llama, Qwen, DeepSeek u otros MoE frontier) para construir una comparativa con datos verificados; el análisis se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: la model card declara una abliteración KL-restringida (`mean_kl < 0,05`) con 0 % de rechazos; este proceso deja sin filtrar contenido sensible y puede degradar la calibración en tareas de seguridad.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad; en un modelo de 753,9 B cuantizado a 3,21 bpw, las proyecciones de expertos MoE en VQ3B (2,875 bpw) introducen ruido de cuantización no medido.
- Limitaciones de contexto e idioma: la ventana de 1M tokens depende de una caché KV en NVFP4 de 324 B/token/capa, con riesgo de pérdida de precisión en posiciones lejanas; solo se soportan chino e inglés.
- Restricciones de licencia: MIT en el wrapper del port, pero la licencia y condiciones de uso del modelo base `zai-org/GLM-5.4-BF16` y del borrador `Inferact/GLM-5.4-DFlash2` no constan en la información proporcionada; conviene verificar ambos repositorios antes de cualquier uso comercial.
- Despliegue: dependencia estricta de SM 110a y de 4 nodos Jetson Thor con 128 GiB UMA; no es portable a GPUs x86 ni a configuraciones con menos memoria. La cuantización está integrada en pesos `.dsw` propios, no en formatos estándar como GGUF o safetensors.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el 25 de diciembre de 2026; no hay evidencia de validación por la comunidad.
- Tool calling, agentes y uso en CI/CD no están documentados en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/manateelazycat/GLM-5.4-Thor-TP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Borrador especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
