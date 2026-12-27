# kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF

## Resumen

Xing4.0-29B-A4B-ROCmFP4-GGUF es una colección de cuantizaciones GGUF en formato ROCmFP4 del modelo Xing4.0-29B-A4B, desarrollado por China Telecom AI (antigua serie TeleChat) y publicado en el Hub por el usuario kingjones777. Se trata de un modelo de lenguaje de arquitectura MoE con 29.000 millones de parámetros totales y 4.000 millones activos, pensado para generación de texto y conversación, que incluye capacidades de razonamiento en modo thinking y de llamada a herramientas (tool calling).

El interés de este repositorio no está en el modelo base, sino en su adaptación específica al hardware AMD Ryzen AI Max+ "Strix Halo" (gfx1151): las cuantizaciones emplean tipos de tensor ROCmFP4 (4,25 y 4,5 bits por peso) y el modelo se apoya en una arquitectura nueva llamada `xing4` que combina mHC (hyper-connections) con MLA (Multi-head Latent Attention). Ninguno de los dos elementos es compatible con llama.cpp estándar, por lo que el autor mantiene un fork propio de llama.cpp (ROCmFPX) en la rama `xing4-port`.

La relevancia práctica es doble: por un lado, permite ejecutar un MoE de 29B en un equipo con memoria unificada y GPU integrada AMD; por otro, documenta de forma verificada la precisión y el rendimiento reales sobre ese hardware, con mediciones de perplejidad frente a la referencia en BF16 y en `transformers` de Hugging Face. El repositorio acumula 963 descargas y 3 likes desde su creación en septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con mHC (hyper-connections) y MLA (Multi-head Latent Attention); arquitectura `xing4`, con `n_embd_head_k=192` y `n_embd_head_v=128` |
| Parametros totales | 31.215.031.088 (metadatos del Hub); ~29B segun el nombre del modelo |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | No especificada en la model card; la configuración de servicio recomendada por el autor usa `-c 32768` (32.768 tokens) |
| Tipos de cuantizacion | GGUF ROCmFP4 (4,25 y 4,5 bits/peso) combinada con bloques Q4_K, Q5_K y Q6_K; routers, norms y scales en FP32 |
| Idiomas soportados | No disponible (la model card indica que el razonamiento se emite a menudo en chino aunque la respuesta sea en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tres ficheros: FAST, STRIX_LEAN y COHERENT) |

Detalle de las tres variantes publicadas:

| Fichero | Tier | Bits por peso (media) | Tamano | PPL | tg128 | pp512 |
|---|---|---:|---:|---:|---:|---:|
| `…-COHERENT-noimatrix.gguf` | COHERENT | 4,57 | 16,62 GiB (17,85 GB) | 9,0639 ± 0,274 | 29,04 t/s | 829,8 t/s |
| `…-STRIX_LEAN-noimatrix.gguf` | STRIX_LEAN | 4,37 | 15,88 GiB (17,05 GB) | 9,1095 ± 0,277 | 28,98 t/s | 838,3 t/s |
| `…-FAST-noimatrix.gguf` | FAST | 4,27 | 15,51 GiB (16,66 GB) | 9,2258 ± 0,282 | 29,67 t/s | 832,0 t/s |

Referencia BF16: PPL 8,3608 ± 0,249. `transformers` de Hugging Face en bf16 sobre los mismos tokens: PPL 8,4252. Tamaño total del repositorio: 51,6 GB. Existe además una build con imatrix en el repositorio `Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF`.

## Arquitectura y entrenamiento

Xing4.0-29B-A4B es un transformer Mixture-of-Experts con 29B parámetros totales y 4B activos por token. La model card documenta dos elementos arquitectónicos propios: hyper-connections (mHC) y Multi-head Latent Attention (MLA) con dimensiones de cabeza `n_embd_head_k=192` y `n_embd_head_v=128`. Esta combinación no está implementada en ninguna arquitectura existente de llama.cpp, razón por la que el autor del repositorio mantiene un port en la rama `xing4-port` de su fork ROCmFPX, fijado en el commit `cbc2cd5`.

La cuantización ROCmFP4 es un formato de 4 bits diseñado para GPU AMD: 4,25 bits por peso con una escala cada 32 pesos, o 4,5 bits por peso con dos escalas cada 32 pesos. Los routers, las normalizaciones y las escalas se mantienen en FP32. El modelo incluye además una cabeza de borrador integrada (draft head, tipo MTP) que habilita decodificación especulativa con `--spec-type draft-mtp --spec-draft-n-max 1`. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Modo razonamiento (thinking) activado por defecto: el modelo emite una traza de razonamiento separada que `llama-server` expone en `reasoning_content`.
- Llamada a herramientas (tool calling), verificada por el autor con `finish_reason: tool_calls` y una respuesta tipo `get_weather({"city":"Tokyo","unit":"celsius"})`; requiere `--jinja`.
- Decodificación especulativa mediante la cabeza de borrador integrada (draft-mtp).
- Capacidad multilingüe parcial: el razonamiento se emite a menudo en chino aunque la respuesta se dé en inglés.
- Arquitectura MoE, lo que reduce de forma notable el coste de decodificación frente a parámetros totales equivalentes.

## Casos de uso

- Asistentes de razonamiento en local sobre Strix Halo: el modelo ejecuta un MoE de 29B con 4B activos en un único aparato AMD con memoria unificada, usando la variante COHERENT a 32K de contexto para tareas que requieren saltos multi-paso antes de responder.
- Automatización de agentes con herramientas: el soporte verificado de tool calling y `--jinja` permite conectar el modelo a APIs externas (clima, consultas, cálculos) en flujos de varios pasos con planificación intermedia.
- Desarrollo de exposiciones internas en local: al soportar GGUF y servicio OpenAI-compatible vía `llama-server`, se puede desplegar con `-c 32768`, `-ngl 99` y `-fit off` en entornos sin GPU NVIDIA.
- Análisis de documentos largos: el contexto de 32K configurado permite resumir, extraer entidades y responder preguntas sobre informes o expedientes que caben en esa ventana.
- Investigación en decodificación especulativa sobre AMD: la cabeza de borrador integrada permite experimentar con `draft-mtp` y medir ganancias de latencia sobre gfx1151.
- Evaluación cuantitativa de cuantizaciones: las tres variantes publicadas (FAST, STRIX_LEAN y COHERENT) permiten medir el compromiso precisión/tamaño/velocidad usando exactamente el mismo pipeline de `llama-perplexity`.
- Inferencia en portátiles de altas prestaciones: el empleo de memoria unificada con una sola build de 16,6–17,9 GB lo hace viable en equipos portátiles con Ryzen AI Max+.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en hardware Strix Halo (gfx1151):

| Metrica | COHERENT | STRIX_LEAN | FAST | Referencia BF16 | HF `transformers` |
|---|---:|---:|---:|---:|---:|
| Perplejidad | 9,0639 ± 0,274 | 9,1095 ± 0,277 | 9,2258 ± 0,282 | 8,3608 ± 0,249 | 8,4252 |
| Generacion (tg128, tokens/s) | 29,04 | 28,98 | 29,67 | no disponible | no disponible |
| Prefill (pp512, tokens/s) | 829,8 | 838,3 | 832,0 | no disponible | no disponible |
| Tamano | 16,62 GiB | 15,88 GiB | 15,51 GiB | no disponible | no disponible |

Observaciones del autor: el port en BF16 queda un 0,7 % por debajo de `transformers` (PPL 8,3608 frente a 8,4252) porque llama.cpp calcula la proyección de hyper-connection en F32 mientras Hugging Face convierte a bf16. Las diferencias entre tiers están dentro del margen de error individual (±0,27), aunque al ser medidas emparejadas sobre los mismos datos el orden establecido es fiable. La variante STRIX_LEAN no se recomienda para este modelo porque es más lenta y de peor calidad que COHERENT. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 16,66 GB (FAST) y 17,85 GB (COHERENT) para los ficheros, más el espacio del contexto activo; el autor recomienda `-c 32768`.
- GPU objetivo: AMD Ryzen AI Max+ "Strix Halo" (gfx1151). Los tipos de tensor ROCmFP4 (identificadores ≥ 100) y la arquitectura `xing4` no están soportados por llama.cpp estándar.
- GPU recomendadas: no hay datos para A100, H100 ni RTX 4090; los ficheros se han producido y verificado exclusivamente sobre gfx1151.
- Compilación necesaria: fork ROCmFPX, rama `xing4-port`, commit `cbc2cd5`, con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_HIP_GRAPHS=ON -DGGML_HIP_NO_VMM=ON -DLLAMA_CURL=OFF -DLLAMA_BUILD_WEBUI=OFF`.
- Despliegue: `llama-server -m <fichero> -c 32768 -ngl 99 -fit off --jinja`. El autor advierte de que `-fit off` con `-c` explícito es la regla en gfx1151 porque el auto-fit lee MemAvailable y puede recortar contexto u offload de capas en silencio.
- Rendimiento medido en gfx1151: 829,8–838,3 tokens/s de prefill y 28,98–29,67 tokens/s de generación con los parámetros citados.
- No es compatible con vLLM, TGI, Ollama ni llama.cpp sin el parche y el port indicados.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. El modelo base del que deriva es `XingChen-AGI/Xing4.0-29B-A4B`, cuyas métricas de calidad y velocidad no se han detallado en la model card consultada; sí se conoce su perplejidad BF16 (8,3608 ± 0,249 en el port, 8,4252 en `transformers`), pero no existe una tabla con alternativas MoE comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B-ROCmFP4-GGUF | 29B totales / 4B activos | 32.768 (configuracion de servicio) | PPL 9,06 en COHERENT; 29 t/s tg, 830 t/s pp en gfx1151 | Apache-2.0 | Hugging Face (GGUF para gfx1151) |
| XingChen-AGI/Xing4.0-29B-A4B | 29B totales / 4B activos | no disponible | PPL 8,4252 en bf16 con `transformers` | no disponible | Hugging Face (pesos base) |
| Otras alternativas MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere el fork ROCmFPX en la rama `xing4-port` (commit `cbc2cd5`); `main` no incluye la arquitectura `xing4`. Las builds estándar de llama.cpp rechazan los ficheros sin posibilidad de corrección mediante edición de metadatos.
- Es un modelo de razonamiento: el thinking está activado por defecto y una respuesta de dos frases puede consumir 569 tokens de finalización. Con `max_tokens: 200` el resultado devuelve contenido vacío.
- Se recomienda un presupuesto de al menos 600 tokens de finalización para obtener respuesta.
- El razonamiento se emite a menudo en chino aunque la respuesta esté en inglés; es el comportamiento esperado del modelo.
- Las diferencias de perplejidad entre tiers (1,8 % de rango total) están dentro del margen de error individual (±0,27).
- El modelo base pertenece a la antigua serie TeleChat de China Telecom AI; no se detalla en la ficha el origen de los datos de entrenamiento ni posibles sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de tasas de alucinación.
- La variante STRIX_LEAN se desaconseja: es la más lenta en decodificación y de peor calidad que COHERENT en este modelo, dado que su ventaja procede de la mejora de PLE, ausente en Xing.
- La guía de despliegue advierte de que el auto-fit puede recortar contexto u offload de capas de forma silenciosa si no se fija `-c` manualmente con `-fit off`.
- Licencia Apache-2.0: se permite uso comercial con atribución, aunque conviene verificar las condiciones del modelo base en su ficha original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Build con imatrix: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF
- Fork ROCmFPX (rama `xing4-port`): https://github.com/kingjones30/ROCmFPX
