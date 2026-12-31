# ciprianv/nemochonk-flash-422b-a24b-flare-gb10-tp4

## Resumen

NemoChonk-Flash-422B-A24B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral (bajo la denominación Mistral 5 Flash) y distribuido en este repositorio como un core de ejecución para el runtime Flare. Lo publica el usuario `ciprianv` como preparación específica del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revisión `418b84aa`) para clusters de 4 nodos NVIDIA DGX Spark GB10 (SM121), con paralelismo tensorial de 4 y comunicación sobre RoCE.

El paquete resuelve un problema muy concreto de despliegue: servir un modelo de gran tamaño (según la nomenclatura, 422B parámetros totales y 24B activos) repartido entre 4 nodos, con ventana de contexto de 1.048.576 tokens, decodificación especulativa propia y capacidad de entrada de imágenes. El core incluye un drafter de propuesta multi-token, de modo que no hace falta un checkpoint borrador separado, y aplica cuantización MXFP4 en los expertos enrutados y MXFP8 en las proyecciones densas y de atención durante la carga.

Es relevante ahora porque permite ejecutar un modelo de clase 400B en hardware de escritorio profesional (GB10, 128 GiB por nodo) sin GPUs de centro de datos, aunque a costa de un ecosistema de ejecución propietario (Flare), un binario aarch64 concreto y una precisión de servido fija. Conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y que la propia model card declara no publicar cifras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, según nomenclatura del checkpoint (no se detalla en la model card) |
| Parametros totales | 422B (según la denominación del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | 24B (según la denominación del modelo; no verificado) |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (tal como se exportan); proyecciones densas y de atención agrupadas, expertos compartidos, down/up latentes y cabeza del drafter en MXFP8; etiqueta general "8-bit" |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (paquete Flare de aproximadamente 242 GiB) |
| Paralelismo | Tensor parallel 4, un rank por nodo, sin context parallelism |
| Chunk de prefill | 16.384 tokens |
| Concurrencia máxima | 8 peticiones (4 con imágenes) |
| Decodificación especulativa | Drafter integrado, anchuras 1, 2, 3, 4, 5 y 8; `--mtp-draft-tokens` de 0 a 7 (7 es el máximo exportado) |
| Memoria fija por rank | Aproximadamente 67 GiB de memoria de dispositivo |
| Pool de KV por rank | Aproximadamente 5,2 millones de tokens (sobre GB10 de 128 GiB) |
| Grafos compilados | 110 |
| Sampling | Fijo: temperature 1.0, top_p 1.0, min_p 0.005 (los valores de la petición se ignoran) |
| Tamaño del repo | 4.8 GB (solo el core y el binario; el paquete completo de pesos es de unos 242 GiB) |
| Plataforma | 4x NVIDIA DGX Spark GB10 (SM121), aarch64, RoCE dual-rail |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento ni el proceso de alineación. La única información disponible sobre el modelo base es su nombre (`NemoChonk-Flash-422B-A24B-Preview`) y la referencia a Mistral 5 Flash, lo que implica una arquitectura MoE con 422B parámetros totales y 24B activos. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra técnica de alineación.

La innovación que sí se describe en detalle es la del core de ejecución Flare. El paquete lleva un drafter integrado de propuesta multi-token (etiqueta `mtp`), por lo que la decodificación especulativa funciona sin un checkpoint borrador aparte; el servidor acepta de 0 a 7 tokens de borrador, y con 0 cada petición decodifica un token por paso. Las proyecciones de atención agrupadas, las proyecciones densas (feed-forward denso, expertos compartidos, down/up latentes y parte de la atención dispersa) y la cabeza del drafter se cuantizan a MXFP8 en tiempo de carga, mientras que los expertos enrutados se dejan en MXFP4. El core se exportó sobre una fábrica RoCE de doble raíl (`hca_count=2`), requiere dos HCAs por host y compila 110 grafos de ejecución. El razonamiento está activado de forma permanente: el modelo siempre razona antes de responder, el texto de razonamiento se devuelve en `reasoning_content` y se contabiliza en `completion_tokens`. El parámetro `reasoning_effort` se acepta pero no tiene efecto, porque el front end define un único nivel de esfuerzo.

## Capacidades

- Generación de texto con ventana de contexto de 1.048.576 tokens por petición.
- Razonamiento previo obligatorio en todas las respuestas, expuesto mediante `reasoning_content` (no se detalla el formato interno de las etiquetas think).
- Decodificación especulativa nativa con drafter integrado, configurable en anchuras de 1, 2, 3, 4, 5 y 8.
- Entrada de imágenes: el core soporta la entrada de imagen del modelo, con una concurrencia máxima de 4 peticiones con imágenes frente a 8 peticiones de solo texto.
- Servido mediante API compatible con OpenAI en el puerto 8000 del rank 0, con el identificador de modelo `NemoChonk-Flash-422B-A24B-Preview`.
- Planificación por lotes con política orientada a throughput (`--scheduler-policy throughput`).
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible (no se documenta en la información proporcionada).

## Casos de uso

- Análisis de documentos extensos con contexto de un millón de tokens: el modelo puede ingerir repositorios completos, expedientes o libros enteros en una sola petición gracias a la ventana de 1.048.576 tokens y al pool de KV de unos 5,2 millones de tokens por rank, sin necesidad de fragmentar el contenido ni de construir un pipeline de recuperación.
- Asistente de razonamiento en modo batch sobre corpus grandes: al razonar siempre antes de responder, encaja en tareas de extracción estructurada o análisis crítico donde se requiere trazar el razonamiento; el texto de razonamiento queda registrado en `reasoning_content` para auditoría.
- Procesamiento de documentación técnica con imágenes: la entrada de imagen permite extraer información de diagramas, capturas de pantalla o figuras de papers, con hasta 4 peticiones concurrentes de este tipo.
- Servicio interno de chat para un equipo de ingeniería: el core expone una API compatible con OpenAI en el puerto 8000 del nodo cabeza, lo que permite conectar clientes existentes sin adaptadores propietarios, siempre que el despliegue esté sobre un cluster GB10 de 4 nodos.
- Generación aumentada con decodificación especulativa en cargas de salida larga: con `--mtp-draft-tokens 7` y anchuras de borrador de hasta 8, el drafter integrado reduce el número de pasos de decodificación en tareas de redacción o generación de código extenso; puede desactivarse con `--mtp-draft-tokens 0` si interesa un comportamiento determinista de un token por paso.
- Evaluación comparativa de modelos de gran escala en entornos on-premise: el cluster de 4 GB10 permite servir un MoE de 422B totales sin salida a la nube, útil para pruebas de calidad y regresión con datos sensibles que no pueden abandonar la infraestructura.
- Punto de partida para experimentos de cuantización: el core separa MXFP4 en expertos y MXFP8 en densas, lo que lo convierte en una referencia reproducible para medir el impacto de la precisión en el rendimiento de modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no publica cifras de rendimiento ni hace afirmaciones sobre velocidad o calidad, y que los resultados medidos se añadirán en una revisión posterior. Tampoco se ofrecen latencias ni throughput estimados.

## Requisitos de hardware

- Cuatro nodos NVIDIA DGX Spark con GB10 (SM121, aarch64), un rank por nodo; no hay opción de single-node ni de context parallelism.
- Memoria fija por rank: aproximadamente 67 GiB de memoria de dispositivo. En un GB10 de 128 GiB, el espacio restante da un pool de KV de unos 5,2 millones de tokens por rank.
- Paquete de pesos de aproximadamente 242 GiB, descargado con `flare download` y cacheado en `~/.cache/flare`.
- Red: fábrica RoCE de doble raíl (`hca_count=2`), con dos HCAs por host, por ejemplo dos raíles de 100 Gbit (`rocep1s0f1`, `roceP2p1s0f0`) o un único raíl de 200 Gbit direccionado como `rocep1s0f1,roceP2p1s0f1`.
- Flags de lanzamiento: `--memory-limit=-2G`, `--kv-cache-limit auto`, `--max-concurrency 8`, `--scheduler-policy throughput`, `--mtp-draft-tokens 7 --no-history-drafts`.
- Binario obligatorio: `flare-linux-aarch64` de este mismo repositorio, instalado como `/usr/local/bin/flare` en los 4 nodos (sha256 `91249f8755a68754d8084564c018dde6ee6a71b6572fb3dda4fa78262d490963`, md5 `b304047b7f23d10839575e121cc6b548`). Los binarios de Flare upstream fallan la verificación de confianza o la conexión de transporte contra este core.
- Compilación desde fuente: repositorio `github.com/ciprianveg/gb10-hyperflare`, rama `glm54-gb10-tp8`, tag `glm54-tp8-v2`, con `cargo build --locked --release -j1 --manifest-path flare-cli/Cargo.toml --features roce --bin flare`.
- No cabe en GPU de consumo: el diseño exige 4 nodos GB10. Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) no están soportadas por este core.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Despliegue | Rendimiento publicado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B (este core) | 422B / 24B (según nomenclatura) | 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Flare sobre 4x DGX Spark GB10 (TP4, RoCE) | No disponible |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` | 422B / 24B (modelo base) | no disponible | mistral-5-ecosystem-open-weight-license | Runtime estándar del modelo base | No disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el propio checkpoint base, del que este repositorio es un empaquetado de ejecución; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no publica ninguna cifra de rendimiento ni de calidad; no hay evidencia medida de velocidad o precisión para este core.
- El sampling está fijado en el core: temperature 1.0, top_p 1.0, min_p 0.005. Los valores enviados en la petición se ignoran y, en particular, `temperature: 0` no produce salida voraz (greedy).
- El razonamiento es obligatorio y no configurable: `reasoning_effort` se acepta pero no tiene efecto. El texto de razonamiento consume tokens de finalización y se factura en `completion_tokens`.
- El despliegue exige hardware y red muy específicos: 4 nodos GB10 aarch64 y RoCE dual-rail con dos HCAs por host. No es portable a GPUs de centro de datos ni a configuraciones de nodo único con la documentación disponible.
- El binario de Flare debe ser el de este repositorio; los binarios upstream fallan contra este core. Además, el core está firmado con una clave de producción cuyo fingerprint hay que aceptar una vez en cada nodo.
- Licencia `mistral-5-ecosystem-open-weight-license`, etiquetada como "other": hay que revisar el texto completo antes de cualquier uso comercial, ya que no es una licencia open source estándar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe sin evaluarla.
- Sesgos y riesgo de alucinación: no documentados en la información disponible, pero presentes como en cualquier modelo de lenguaje de esta escala; la ausencia de benchmarks impide calibrar el riesgo.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día: es una publicación reciente y sin validación de la comunidad.
- El recuento de parámetros no está verificado; no se deben inferir tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ciprianv/nemochonk-flash-422b-a24b-flare-gb10-tp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/418b84aa0a1f4c912fe220f544f515a44b259389/LICENSE.md
- Repositorio del runtime: https://github.com/ciprianveg/gb10-hyperflare
- Autor en X: https://x.com/ciprianveg
- Ficha de seguimiento y novedades del core: no disponible (la model card remite al perfil en X del autor)
