# gzmo/GZ-Qwen4-35B-GGUF

## Resumen

GZ-Qwen4-35B-GGUF (Spellbreaker Edition) es una cuantización comunitaria en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario gzmo. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales, de los cuales 3.800 millones están activos, más una cabeza MTP (Multi-Token Prediction) integrada de 2.000 millones de parámetros y un componente PLE (per-layer embedding) de 20.500 millones de parámetros que se puede descargar a CPU o NVMe. La versión distribuida por gzmo aplica una cuantización IQ4_XS de 31 GiB y se presenta como una variante "uncensored", acompañada de un proyector multimodal y dos adaptadores LoRA orientados a DPO y a un pipeline interno de generación.

El paquete incluye además un proyector de visión en BF16 (861 MiB) y dos adaptadores LoRA de 3,5 MiB que se pueden intercambiar en caliente desde llama.cpp, lo que permite cambiar el comportamiento del modelo sin recargar los pesos principales. El autor documenta una configuración de servicio de hasta 256.000 tokens de contexto unificado con caché KV en q8_0 y 4 slots concurrentes sobre dos GPUs de 16 GiB, usando decodificación especulativa con la cabeza MTP integrada.

Su relevancia actual reside en que ofrece una alternativa de despliegue local de un modelo MoE de 35B en hardware de consumo dual-GPU, con cuantización mixta que permite mantener el núcleo activo en VRAM y descargar los embeddings por capa a la CPU. El repositorio registra 3.940 descargas y 2 likes en el momento de la consulta, lo que indica una adopción inicial moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP integrada y PLE (per-layer embedding) |
| Parametros totales | 35B (no verificado; recuento sin verificar) |
| Parametros activos | 3,8B (más 2B de la cabeza MTP y 20,5B de PLE descargables a CPU/NVMe) |
| Longitud de contexto | Hasta 256K (262.144 tokens) con KV unificado en q8_0 |
| Tipos de cuantizacion | IQ4_XS (GGUF del modelo principal); BF16 para el proyector multimodal |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B de parámetros totales y 3,8B activos por token. A esta arquitectura se le añaden dos componentes clave: una cabeza MTP (Multi-Token Prediction) de 2B parámetros embebida en el propio fichero GGUF, que permite decodificación especulativa sin modelo borrador externo (mediante `--spec-type draft-mtp`), y una capa de PLE de 20,5B parámetros que puede descargarse a CPU o NVMe con `--ot per_layer_token_embd=CPU`, reduciendo así la VRAM necesaria. La cuantización IQ4_XS aplicada reduce los pesos a 31 GiB y emplea una matriz de importancia (imatrix) para minimizar la pérdida de calidad.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base utilizó RLHF o DPO. La edición Spellbreaker añade dos adaptadores LoRA de 3,5 MiB (uno refinado con DPO, `qwen4-t2a-dpo-best.gguf`, y otro sin DPO, `qwen4-t2a-best.gguf`) que se pueden cargar e intercambiar en caliente mediante `--lora` o `--lora-scaled` en `llama-server`. Se desconoce el dataset concreto utilizado para el ajuste DPO ni los hiperparámetros.

## Capacidades

- Generación de texto con foco en programación y razonamiento, según la descripción del autor ("coder & reasoning release").
- Decodificación especulativa integrada mediante la cabeza MTP (draft-mtp, con hasta 2 tokens especulativos).
- Capacidad multimodal: el paquete incluye `mmproj-BF16.gguf`, lo que permite procesamiento de imágenes cuando se carga con `--mmproj`.
- Adaptación mediante LoRA en caliente: dos adaptadores de 3,5 MiB orientados a DPO y a un pipeline T2A.
- Servicio concurrente con hasta 4 slots (`-np 4`) sobre una única instancia de llama-server con contexto de 256K.
- Modo razonamiento configurable (`--reasoning off` en el ejemplo de arranque), lo que sugiere soporte de etiquetas think en el modelo base.
- Compatibilidad con plantillas Jinja (`--jinja`) para el formato de chat.
- Soporte de function calling/tool calling: no se declara explícitamente en la información proporcionada, por lo que no se puede confirmar.
- Soporte multilingüe: limitado a inglés según el campo `language` de la model card.

## Casos de uso

- Asistente de programación local en estación de trabajo: el modelo puede ejecutarse en dos GPUs de 16 GiB con contexto de 128K-256K para mantener repositorios enteros en ventana y usarse con plantillas Jinja en editores o plugins de chat.
- Servicio multi-cliente en un equipo dual-GPU: los 4 slots concurrentes permiten atender a varios usuarios simultáneamente con KV cache separado, útil para un equipo pequeño que no quiere depender de la nube.
- Procesamiento de documentos largos con visión: al cargar `mmproj-BF16.gguf` puede digerir capturas de documentos, diagramas o recibos y combinarlos con texto de hasta 256K tokens en una sola conversación.
- Punto de partida para ajuste fino ligero: los LoRA de 3,5 MiB muestran que se pueden entrenar adaptadores pequeños y acoplarlos al modelo cuantizado; útil para equipos que quieren personalización de dominio con presupuesto de ajuste bajo.
- Generación de respuestas en modo sin filtros: la variante "uncensored" está pensada por el autor para escenarios de investigación de seguridad, red teaming o evaluación de modelos sin restricciones de rechazo.
- Prototipado de pipelines con decodificación especulativa: el MTP integrado permite medir aceleraciones de la decodificación en llama.cpp sin tener que entrenar o descargar un draft model separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal pesa 31 GiB en IQ4_XS, pero con `per_layer_token_embd=CPU` la parte residente en VRAM baja sustancialmente; el autor documenta servir con KV cache q8_0 y 256K de contexto en dos GPUs de 16 GiB (32 GiB totales).
- GPU recomendadas: según la configuración del autor, 2× RTX 5070 Ti (16 GiB cada una) con `-ts 54,46` y `-ot per_layer_token_embd=CPU`. No hay datos para A100, H100 ni otras GPUs.
- Consumer GPU: sí, cabe en dos RTX 5070 Ti de 16 GiB según la configuración documentada. No hay información proporcionada sobre si cabe en una sola GPU de 24 GiB o en GPUs de 8/12 GiB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de KV cache q8_0 (`-ctk q8_0 -ctv q8_0`), un solo KV unificado (`-kvu`), flash attention activado y batching (`-b 2048 -ub 512`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no se han publicado en la información disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de benchmarks ni de datos detallados de modelos alternativos que permitan una comparación cuantitativa fiable. A continuación se muestra una comparativa cualitativa limitada a los datos disponibles del propio modelo y a alternativas genéricas de su categoría (MoE de ~35B cuantizado en GGUF):

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GZ-Qwen4-35B-GGUF (Spellbreaker) | 35B (no verificado) | 3,8B | 256K | Apache 2.0 | HF (GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B (no verificado) | 3,8B | No disponible | Apache 2.0 | HF |
| Alternativas MoE ~35B GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: el campo `language` declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- "Uncensored": la variante Spellbreaker elimina o relaja filtros de seguridad, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o peligroso. No es apta para producción orientada al usuario final sin moderación adicional.
- Alucinaciones: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación. No se recomienda su uso en escenarios de alto riesgo sin verificación humana.
- Recuento de parámetros sin verificar: el propio repositorio advierte que el recuento de parámetros no está verificado, por lo que los tamaños de peso y VRAM citados son orientativos.
- Cuantización IQ4_XS: la cuantización a 4 bits reduce la calidad respecto al modelo base; no hay datos comparativos de degradación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen/Qwen4-35B-A3B) y de los LoRA aportados por gzmo antes de distribuir derivados.
- Despliegue: las instrucciones documentadas dependen de opciones recientes de llama.cpp (`--spec-type draft-mtp`, `--lora-scaled`, `-kvu`, `--reasoning`) que pueden no estar disponibles en versiones antiguas.
- Proyecto comunitario: el autor no es el desarrollador del modelo base; no hay auditoría independiente de la cuantización ni de la edición "uncensored".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gzmo/GZ-Qwen4-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del laboratorio autor: https://www.gzmo.at
- Espacio de showcase Pareto: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Página de soporte (Ko-fi): https://ko-fi.com/gzmo_ai
- Imagen de portada: https://huggingface.co/gzmo/GZ-Qwen4-35B-GGUF/resolve/main/og-qwen4.png
