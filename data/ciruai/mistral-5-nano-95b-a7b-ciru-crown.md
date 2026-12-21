# ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN

## Resumen

Mistral-5-Nano-95B-A7B-Ciru-CROWN es una cuantización multimodal (texto e imagen) de 55,13 GiB del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `ciruai` el 21 de diciembre de 2026. Se trata de una arquitectura MoE (mezcla de expertos) de 95B parámetros totales con 7B activos por token, adaptada específicamente para ejecutarse en hardware AMD Strix Halo (`gfx1151`, 128 GB de memoria unificada) mediante el runtime propietario `hrx-loom`.

La relevancia de esta ficha radica en que es una cuantización de precisión mixta muy cuidada: mantiene los 512 expertos enrutados en MXFP4 nativo sin pérdida, cuantiza las 314 matrices densas del tronco y `lm_head` a 7,25 bpw con GPTQ y rotación Walsh-Hadamard (`H_256`), y conserva la torre de visión Pixtral en BF16 sin pérdida. El autor reporta una divergencia KL (WT2 4K) de 0,00129 frente a BF16, 2,7 veces menor que la cuantización MXFP8 de referencia de Hugging Face (0,00351).

El modelo soporta 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh), tiene contexto declarado de hasta 1M tokens con atención dispersa DSA Top-2048, decodificación especulativa MTP-2 y capacidades de visión hasta 1540×1540 píxeles. La licencia es `mistral-5-ecosystem-open-weight-license`, que debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa DSA (Top-2048) y torre de visión Pixtral ViT de 30 capas |
| Parametros totales | 95B (según nomenclatura del modelo base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1M tokens (con DSA Top-2048); NIAH verificado de 4K a 256K |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados), G7U_Fscale 7,25 bpw (tronco denso y `lm_head`), G4-vperm-Tier (capa draft MTP), BF16 (visión Pixtral y KV cache F16) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Formato propietario `hrx-loom` (Wave32-SoA); no se indica compatibilidad con safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un transformer MoE de 95B parámetros totales con 7B activos, con 24 capas MoE que contienen 512 expertos enrutados en total. Incluye atención dispersa DSA (Dynamic Sparse Attention) con selección Top-2048, que permite extender el contexto hasta 1M tokens con coste reducido. La torre de visión es un Pixtral ViT de 30 capas con dimensión oculta 2048, 16 cabezas, parches de 14 píxeles, RoPE 2D, PatchMerger 2×2 channel-major y adaptador GELU-tanh de 2048→3072→3072.

Esta versión CROWN no reentrena el modelo: es una cuantización posterior. Los 512 expertos enrutados se repackean sin pérdida en MXFP4 nativo (49,63 GB). Las 314 matrices densas del tronco y `lm_head` se calibran con hessianas duales de 80K, se rotan con transformadas Walsh-Hadamard de bloque 256 (`H_256`) y se cuantizan con Col-GPTQ más descenso de coordenadas hessiano y reajuste de escala de fila (`iso_blend`), empaquetándose en layout Wave32-SoA para AMD. La capa draft MTP (`blk.40`) se cuantiza a G4 y se acelera con un argmax fusionado de shortlist de 128K tokens Tekken v15. La torre de visión se mantiene en BF16 sin pérdida (3,11 GiB), verificada con coseno de fila medio de 0,999951 frente al oráculo PyTorch BF16.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento con modo thinking (`[THINK]`), controlable mediante `enable_thinking` y `reasoning_effort`.
- Tool calling y function calling con formato nativo Mistral v15 (`[INST]`, `[TOOL_CALLS]`) y guardrails estrictos de argumentos JSON.
- Razonamiento multi-paso y uso en agentes, con verificación de llamadas a funciones en múltiples turnos.
- Capacidades multilingües en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Visión: soporte de imagen única y múltiple hasta 1540×1540 píxeles (máximo 3.079 tokens de imagen), con intercalado exacto de `[IMG_BREAK]` y `[IMG_END]`.
- Contexto largo: hasta 1M tokens con atención dispersa DSA Top-2048 y NIAH verificado de 4K a 256K.
- Decodificación especulativa MTP-2 con verificación bit-exacta 0-ULP frente a decodificación autorregresiva.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno, aprovechando el contexto de hasta 1M tokens para mantener historiales largos y el soporte nativo de tool calling para consultar sistemas internos.
- Análisis de documentos con imágenes: extracción y razonamiento sobre facturas, informes escaneados o gráficos, con la torre Pixtral en BF16 sin pérdida que preserva la fidelidad visual hasta 1540×1540 píxeles.
- Agentes de automatización con function calling: integración en pipelines donde el modelo decide qué herramienta invocar, con guardrails JSON estrictos y verificación multi-turno de Mistral v15, adecuado para orquestación de tareas.
- Asistente de código y razonamiento técnico: el modo thinking con `reasoning_effort` configurable permite ajustar la profundidad de razonamiento según la tarea, útil en revisión de código o depuración de problemas complejos.
- Procesamiento de contexto largo en investigación: análisis de corpus extensos o libros completos gracias a la ventana de 1M tokens con DSA Top-2048, verificado con NIAH hasta 256K, adecuado para síntesis de documentación técnica.
- Despliegue local en estación de trabajo AMD Strix Halo: el formato `hrx-loom` y el layout Wave32-SoA están optimizados para `gfx1151` con 128 GB de memoria unificada, permitiendo inferencia local de un MoE de 95B sin GPU dedicada de数据中心.
- Servicio multiusuario concurrente: el autor reporta 85,9 t/s agregados con concurrencia C4 y 106,7 t/s con C8, lo que permite atender varias sesiones simultáneas en un solo equipo.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización y velocidad de inferencia reportadas por el autor, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K).

| Metrica | Ciru CROWN | Ciru MASTERCLASS | Stock HF MXFP8 (referencia) |
|---|---|---|---|
| WT2 4K KLD (vs BF16) | 0,00129 | 0,00955 | 0,00351 |
| OOD 8K KLD (vs BF16) | 0,00874 | 0,01487 | 0,01313 |
| Top-1 (WT2 4K) | no disponible | no disponible | 96,56% |
| Top-1 (OOD 8K) | no disponible | 99,95% Top-5 | 97,09% |
| C1 AR (`d=0`) | 41,13 t/s | 53,12 t/s | no disponible |
| C1 MTP-2 (`d=2`) | 54,7–67,3 t/s | 69,8–81,0 t/s | no disponible |
| C4 concurrente | 85,9 t/s | 116,5 t/s | no disponible |
| C8 concurrente | 106,7 t/s | 137,7–143,5 t/s | no disponible |
| Prefill sin caché (DSA) | hasta 1.758 t/s | no disponible | no disponible |
| NIAH (4K–256K) | 5/5 al 100% | no disponible | no disponible |
| Cosino de fila Pixtral (vs oráculo BF16) | 0,999951 (MAE 7,2e-5) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 55,13 GiB totales (52,02 GiB LLM + 3,11 GiB visión Pixtral en BF16). Requiere al menos 64 GB de memoria unificada o VRAM para cargar el modelo completo con margen para KV cache F16.
- Hardware objetivo: AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada, para el que está específicamente optimizado el layout Wave32-SoA.
- GPU dedicadas: no se indica compatibilidad con NVIDIA A100, H100 o RTX 4090; el formato `hrx-loom` y las optimizaciones Wave32-SoA son específicas de AMD.
- GPU de consumo: no cabe en GPU de consumo convencionales (24 GB o menos); requiere un equipo con 64 GB o más de memoria unificada.
- Opciones de despliegue: runtime `hrx-loom` (librería declarada en Hugging Face). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 41,13 t/s en decodificación autorregresiva C1, 54,7–67,3 t/s con MTP-2, 85,9 t/s con concurrencia C4 y 106,7 t/s con C8. Prefill sin caché de hasta 1.758 t/s con DSA Top-2048.
- Ancho de banda: los expertos MXFP4 saturan 227–236 GB/s de ancho de banda DRAM en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru CROWN (este) | 95B totales / 7B activos | Hasta 1M tokens | `hrx-loom` (AMD) | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| Ciru MASTERCLASS | 95B totales / 7B activos | Hasta 1M tokens | `hrx-loom` (AMD) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistral NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| Stock HF MXFP8 (referencia del autor) | 95B totales / 7B activos | No disponible | MXFP8 | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser una cuantización del modelo base, hereda los sesgos de `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Riesgo de alucinación: no se reportan tasas de alucinación; el modelo mantiene modo thinking y tool calling, pero no hay evaluación de fiabilidad factual en la información disponible.
- Limitaciones de contexto e idioma: el contexto de 1M tokens se apoya en atención dispersa DSA Top-2048, que descarta tokens fuera de la ventana Top-2048; el rendimiento en idiomas distintos de los 10 declarados no está verificado.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y requiere revisión del archivo `LICENSE.md` antes de cualquier uso comercial; no se detallan términos en la información disponible.
- Formato propietario: el formato `hrx-loom` y el runtime asociado limitan la portabilidad; no hay confirmación de compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- Hardware específico: las optimizaciones Wave32-SoA y el layout están diseñados para AMD Strix Halo (`gfx1151`); su rendimiento en otras GPU AMD o NVIDIA no está documentado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Capa draft MTP: la aceleración especulativa MTP-2 depende de la capa `blk.40` cuantizada a G4; aunque el autor verifica 0-ULP frente a AR, es una ruta de ejecución adicional que debe validarse en producción.
- Fecha de creación: el modelo está fechado en diciembre de 2026; verificar que la información de la model card corresponda a la versión vigente.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante MASTERCLASS: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS
- Licencia: LICENSE.md (referenciado en el repositorio, no se proporciona URL directa)
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
