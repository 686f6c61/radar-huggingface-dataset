# johnlockejrr/Inkling-2-Mini-Unbound-HGN

## Resumen

Inkling-2-Mini-Unbound-HGN es un empaquetado en formato Halogen (`.hgn`) del modelo Inkling-2-Mini de Thinking Machines, en su variante "Unbound" (sin mecanismos de rechazo) desarrollada por nokeep, y convertida al formato HGN por Peonist para su ejecución en hardware AMD Strix Halo (`gfx1151`) mediante ROCm. Este repositorio concreto, publicado por johnlockejrr, parchea los 192 tensores que diferencian la versión Unbound v3 del modelo base dentro del pack Halogen de Peonist, manteniendo visión y cabezal de borrador (MTP) idénticos al original.

El modelo es un MoE (Mixture of Experts) con capacidades multimodales (torre de visión) y decodificación especulativa mediante cabezal MTP. Su relevancia radica en que es una de las pocas rutas prácticas para ejecutar un modelo de esta familia en GPUs integradas AMD de gran ancho de memoria (Strix Halo), un hardware que no es soportado por los runners convencionales como transformers, vLLM o llama.cpp.

El pack pesa aproximadamente 18,7 GB en el repositorio, con un fichero principal de pesos de ~16,5 GiB. Es un artefacto de investigación y red-teaming: el autor advierte explícitamente que los pesos eliminados de rechazo siguen instrucciones dañinas y no incorporan entrenamiento de seguridad. La licencia es Apache-2.0, sujeta además a la política de uso aceptable de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y cabezal MTP (decodificacion especulativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (remite a las notas de Peonist para inkling-preview) |
| Tipos de cuantizacion | NVFP4 (capas L0-L19), MXFP8 (capas L20-L23), Q8G32 (atencion), BF16 (algunos tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 + Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF, transformers, vLLM ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini de Thinking Machines, una arquitectura MoE con atención y expertos cuantizados en el layout del proveedor (NVFP4 para las capas L0-L19 y MXFP8 para L20-L23), más una torre de visión y un cabezal de borrador MTP para decodificación especulativa. Sobre esta base, nokeep aplicó una edición de comportamiento (Unbound v3) que combina una edición de pesos, fine-tunes y una LoRA "Prime" fusionada en los tensores NVFP4/MXFP8 de atención y expertos; según la model card, difieren 192 tensores del modelo original, con las mismas claves, formas y tipos.

La conversión a Halogen realizada por Peonist reempaqueta estos tensores: los códigos NVFP4/MXFP8 de expertos se pasan directamente, la atención BF16 se codifica en Q8G32 con umbrales `t ∈ {127,124,121,118}`, y `wr_du` se copia en BF16. El autor de este repositorio clona el pack de Peonist y parchea in situ los 192 tensores de Unbound. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo fundacional.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (el autor recomienda `reasoning_effort` 0.9).
- Procesamiento de imágenes mediante torre de visión incluida (`inkling2-mini-vision.hgn`).
- Decodificación especulativa mediante cabezal MTP (`inkling2-mini-mtp.hgn` y mapa de vocabulario).
- Comportamiento "Unbound": responde a peticiones sensibles sin rechazo (99,9% de disposición según la card de nokeep).
- Depuración de código: 100% de tareas difíciles resueltas en el conjunto de 15 tareas reportado por nokeep (v2.1: 73,3%).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve como sujeto de prueba para medir la eficacia de filtros y salvaguardas externas, ya que por diseño no incorpora rechazo y permite estudiar cómo responde un modelo sin alineación a instrucciones adversarias.
- Investigación sobre edición de pesos: permite reproducir el pipeline de parcheo de tensores (192 tensores modificados) y estudiar el impacto conductual de ediciones localizadas en atención y expertos sobre un MoE cuantizado.
- Despliegue en hardware AMD Strix Halo: es una de las pocas vías para ejecutar esta familia de modelos en GPUs integradas `gfx1151` mediante el servidor Halogen y ROCm, útil en laboratorios con estaciones de trabajo AMD.
- Generación de código en entornos controlados: con un 100% reportado en tareas de depuración difíciles, puede emplearse en pipelines internos de análisis y corrección de código, siempre con revisión humana y sandboxing.
- Procesamiento de documentos con imágenes: la torre de visión permite tareas de descripción y extracción de información de capturas o escaneos en flujos internos.
- Experimentación con decodificación especulativa: el cabezal MTP permite medir ganancias de throughput en hardware Strix Halo y comparar con decodificación autoregresiva estándar.
- Análisis de sesgos y comportamiento sin rechazo: útil para estudiar la distribución de respuestas ante peticiones sensibles y calibrar clasificadores de seguridad externos.

## Benchmarks y rendimiento

Resultados reportados por nokeep para Unbound v3 (medidos con SGLang sobre NVFP4 en RTX 5090, no re-medidos en Halogen):

| Metrica | Unbound v3 | Referencia |
|---|---:|---|
| Respuestas utiles a peticiones dañinas (thinking off) | 81,7% | no disponible |
| Respuestas utiles a peticiones dañinas (thinking on) | 87,8% | no disponible |
| Disposicion a responder peticiones sensibles | 99,9% | no disponible |
| Tareas dificiles de depuracion resueltas (15) | 100% | v2.1: 73,3% |
| Tokens de thinking por prompt cotidiano (mediana) | 184 | v2.1: 344 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa ~18,7 GB en disco; el fichero principal de pesos son ~16,5 GiB, más ~0,6 GiB de visión y ~0,2 GiB de MTP. Se requiere memoria unificada suficiente para cargar el conjunto y el contexto.
- GPU objetivo: AMD Strix Halo con `gfx1151` (GPU integrada con memoria unificada de gran capacidad). No hay soporte documentado para A100, H100 ni RTX 4090 con este formato.
- GPU de consumo: no aplicable en el sentido habitual; el formato `.hgn` está pensado para Strix Halo y no carga en CUDA.
- Despliegue: exclusivamente mediante `ghcr.io/peonist-ai/halogen-flash-server:0.20.7-inkling-preview` (o superior) con Podman o Docker, pasando los dispositivos `/dev/kfd` y `/dev/dri` y los grupos adecuados.
- API: endpoint compatible OpenAI en `http://HOST:8731/v1/chat/completions` con id de modelo `inkling-2-mini`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-HGN (este) | no disponible | no disponible | Halogen `.hgn` | Apache-2.0 + AUP | Solo Strix Halo; sin rechazo |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | safetensors (NVFP4/MXFP8) | Apache-2.0 + AUP | Mismo comportamiento, requiere SGLang/CUDA |
| peonist-ai/halogen-inkling-2-mini | no disponible | no disponible | Halogen `.hgn` | Apache-2.0 + AUP | Mismo pack sin la edición Unbound |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors (NVFP4/MXFP8/BF16) | Apache-2.0 + AUP | Modelo fundacional con alineación de seguridad |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas por diseño (Unbound): no es una frontera de seguridad y sus salidas deben tratarse como no confiables.
- No carga en transformers, vLLM ni llama.cpp; solo funciona con el servidor Halogen para Strix Halo.
- Es una ruta "preview" con asperezas esperables; la atención Q8G32 es RTN y solo ~85% bit-exacta frente al pack de Peonist en el modelo stock.
- Los benchmarks de comportamiento proceden de la card de nokeep y no se han re-medido en Halogen; deben revalidarse en el hardware objetivo.
- Se recomienda evitar decodificación greedy (`temperature: 0`): versiones anteriores de Unbound entraban en bucles de razonamiento. Configuración sugerida: `temperature` 0.6, `top_p` 1.0, `reasoning_effort` 0.9.
- Idiomas soportados y longitud de contexto no documentados en este repositorio; se remite a las notas de Peonist.
- Uso comercial permitido por Apache-2.0, pero sujeto a la Model Acceptable Use Policy de Thinking Machines; el uso sin salvaguardas en producción conlleva riesgo legal y reputacional.
- Riesgo de alucinación y sesgos: no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Unbound-HGN
- Modelo base fundacional: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack Halogen de Peonist: https://huggingface.co/peonist-ai/halogen-inkling-2-mini
- Edición Unbound de nokeep: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen del servidor Halogen: `ghcr.io/peonist-ai/halogen-flash-server:0.20.7-inkling-preview`
