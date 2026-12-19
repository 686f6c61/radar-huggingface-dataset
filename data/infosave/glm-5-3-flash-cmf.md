# infosave/GLM-5.3-Flash-cmf

## Resumen

GLM-5.3-Flash-cmf es una conversión cuantizada en formato CMF del modelo GLM-5.3-Flash de Z.ai (zai-org), publicada por el usuario infosave bajo licencia MIT. Se trata de la torre de texto de un MoE multimodal nativo de 320B parámetros totales y 18B activos, reempaquetada desde el checkpoint oficial en FP8 a un único fichero memory-mapped que puede ejecutarse tanto en CPU como en GPU mediante el runtime Cortiq, sin necesidad de Python, PyTorch ni residencia completa en VRAM.

El artefacto conserva 313,33B parámetros de texto, 45 capas de tronco (34 de atención lineal KDA y 11 de atención completa DSA/MLA), un vocabulario de 154.880 tokens y un límite arquitectónico nativo de un millón de tokens de contexto. Se ofrecen dos perfiles de cuantización mixta: Q2TP (108,27 GiB) y Q4TP (155,68 GiB), ambos con hashes verificables por tensor.

Su relevancia radica en que permite ejecutar un modelo de escala frontera en hardware sin GPU de gama alta, usando pooling dinámico de expertos en GPU con fallback exacto a CPU, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 34 capas KDA (atención lineal) + 11 capas DSA/MLA (atención completa), 3 capas densas SwiGLU + 288 capas MoE enrutadas, Manifold-Constrained Hyper-Connections de cuatro flujos |
| Parametros totales | 320B en el modelo base; 313,33B retenidos en esta release de texto |
| Parametros activos | 18B (top-8 sigmoid routing + experto compartido incondicional) |
| Longitud de contexto | 1.000.000 tokens (límite arquitectónico nativo) |
| Tipos de cuantizacion | Q2TP: q2tp + q4tp + q8_2f + f16; Q4TP: q4tp + q8_2f + f16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | CMF (fichero único memory-mapped con tokenizer, plantilla de chat, descriptor de arquitectura y hashes por tensor embebidos) |

## Arquitectura y entrenamiento

La arquitectura combina atención lineal KDA en 34 capas con atención completa DSA/MLA en 11 capas, sobre un tronco de 45 capas. El bloque MoE consta de 288 expertos enrutados con top-8 y routing sigmoide, sesgo de corrección, escalado y un experto compartido que se activa siempre. Incluye Manifold-Constrained Hyper-Connections de cuatro flujos con mezcla final de flujos, embeddings de entrada y `lm_head` no atados, RoPE parcial e indexer pooling de DSA con política de caché de tokens seleccionados y fallback a atención completa exacta en contexto ordinario.

La conversión parte del checkpoint FP8 del modelo original: los pesos E4M3 se decodifican con sus planos `weight_scale_inv` en F32 usando la orientación oficial de tile 128×128 y se cuantizan de forma independiente. En Q2TP, las proyecciones gate y up de expertos enrutados y compartidos usan q2tp mientras sus proyecciones down permanecen en q4tp; en Q4TP todas las proyecciones grandes de expertos usan q4tp. Las proyecciones de atención KDA/DSA y los bordes del vocabulario se preservan en q8_2f para proteger el error recurrente y los valores atípicos de canal de entrada; normas, routers, taps de convolución y controles no lineales sensibles quedan en f16. Esta release omite la torre de visión y el bloque especulativo MTP opcional del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino con contexto de hasta un millón de tokens.
- Razonamiento con modo de pensamiento configurable mediante `reasoning_effort` en la plantilla Jinja; también dispone de ruta de respuesta directa con etiquetas think desactivables mediante `--no-think`.
- Razonamiento multi-paso y uso como agente, con caché de tokens seleccionados en las capas DSA.
- Capacidades matemáticas y de código heredadas del modelo base (no se detallan evaluaciones específicas en la información disponible).
- Ejecución en CPU y en backends GPU portables de Cortiq (validado en CPU y Vulkan; Metal pendiente de validación).
- Pooling dinámico de expertos en GPU con finalización exacta en CPU de los aciertos de caché fallidos.
- No incluye visión ni audio: es una release exclusivamente de generación de texto.

## Casos de uso

- Procesamiento de documentos largos: con un límite arquitectónico de un millón de tokens, el modelo puede analizar contratos, informes o bases de código completas en una sola pasada sin técnicas de troceado, usando las capas DSA para seleccionar los tokens relevantes.
- Despliegue en servidores sin GPU: el fichero CMF se ejecuta en CPU con pesos memory-mapped, lo que permite servir inferencia en máquinas con RAM abundante y sin CUDA, útil para entornos air-gapped o de investigación con presupuesto limitado.
- Inferencia híbrida CPU/GPU: con `CMF_GLM_DYNAMIC_MOE=1` y un presupuesto de VRAM acotado (por ejemplo `CMF_GPU_VRAM_MB=16000`), los expertos residentes se ejecutan en GPU y los fallos de caché se completan en CPU, permitiendo usar una RTX 4090 o similar con un modelo de 108 GiB.
- Asistentes conversacionales multilingües en inglés y chino: la plantilla de chat Jinja incluida y el control de `reasoning_effort` permiten ajustar el nivel de razonamiento por petición en aplicaciones de atención al cliente o soporte técnico bilingüe.
- Evaluación y reproducción de investigación: los hashes SHA-256 y la verificación por tensor (`cortiq verify`) facilitan la reproducibilidad de experimentos con modelos cuantizados de gran escala.
- Integración en pipelines sin dependencias de Python: al no requerir PyTorch ni toolkit CUDA, el binario Cortiq puede incrustarse en servicios escritos en Rust u otros lenguajes para generación de texto por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de calidad proporcionados son de fidelidad de la cuantización: para la primera capa enrutada, el perfil Q4TP presenta una correlación con el tensor FP8 original de 0,997998 y un error RMS relativo del 6,36%. La puerta determinista en CPU genera el prompt oficial de respuesta directa de 24 tokens y emite el token 19 (`4`) seguido del marcador de parada.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere residencia completa; los ficheros ocupan 108,27 GiB (Q2TP) y 155,68 GiB (Q4TP) en memoria de host o disco mapeado.
- Memoria de host: se necesita RAM suficiente para el fichero memory-mapped y las estructuras de runtime; no se especifica un mínimo en la información disponible.
- GPU recomendadas: cualquier adaptador compatible con los backends portables de Cortiq (validado en Vulkan); se menciona un presupuesto de ejemplo de 16.000 MB de VRAM para el pooling dinámico de expertos.
- Cabe en GPU consumer: sí, mediante pooling dinámico de expertos con presupuesto acotado de VRAM, aunque los expertos no residentes se ejecutan en CPU.
- Opciones de despliegue: runtime Cortiq (build compatible con GLM-5.3 que incluya el runtime `glm5_next`; los binarios antiguos rechazan esta arquitectura). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se indica que en el host medido el pooling Vulkan acotado fue más lento que la ruta CPU exacta para ambos perfiles, por lo que el modo automático mantiene la ruta CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-cmf (Q2TP/Q4TP) | 313,33B retenidos (18B activos) | 1.000.000 | MIT | Hugging Face, formato CMF | Solo texto; ejecutable en CPU/GPU con Cortiq |
| zai-org/GLM-5.3-Flash (base) | 320B (18B activos) | 1.000.000 | no disponible | Hugging Face, checkpoint FP8 | Multimodal nativo con torre de visión y MTP |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la información |

## Limitaciones y advertencias

- Solo texto: se omite intencionalmente la torre de visión y el bloque especulativo MTP del modelo base, por lo que no hay capacidades multimodales.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Requiere un build específico de Cortiq con el runtime `glm5_next`; los binarios anteriores rechazan la arquitectura.
- La validación en GPU solo cubre Vulkan; Metal está pendiente, por lo que el soporte en Apple Silicon no está confirmado.
- El pooling dinámico de expertos en GPU resultó más lento que la ruta CPU en el host medido; el modo automático usa CPU, lo que puede implicar latencias altas en producción.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información disponible.
- La cuantización Q2TP introduce error adicional en las proyecciones gate y up de los expertos (correlación 0,997998 y error RMS del 6,36% en Q4TP para la primera capa); no se publican métricas equivalentes para Q2TP.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base zai-org/GLM-5.3-Flash, cuya licencia no se detalla en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/GLM-5.3-Flash-cmf
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Repositorio CMF (badges): https://raw.githubusercontent.com/infosave2007/cmf/badges/model-downloads.json
