# mmssix/Ergo-EXL3-2.3bpw-DSpark-Flare-SM120-TP4

## Resumen

Ergo-EXL3-2.3bpw-DSpark-Flare-SM120-TP4 es una cuantizacion comunitaria no oficial de Amazon Ergo, un modelo de mezcla de expertos (MoE) de 1,1 billones de parametros con 55 mil millones de parametros activos y una ventana de contexto de 1.048.576 tokens. Lo publica el usuario mmssix sobre el checkpoint base Amazon-FMR/Ergo, con el objetivo de hacer viable el modelo completo en hardware de gama alta pero no de centro de datos: cuatro GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB (arquitectura GB202, SM120) en paralelo de tensor 4.

El empaquetado no es un checkpoint convencional de Transformers ni de vLLM, sino un nucleo precompilado del runtime Flare de NVIDIA, con pesos, grafos CUDA y kernels ajustados, firmado con una clave de desarrollo local. Los expertos enrutados se cuantizan a EXL3 a unos 2,3 bits por peso (293,4 GiB para las 63 capas MoE), mientras que atencion y experto compartido pasan a MXFP8 y embeddings, normalizaciones, router y cabeza de salida conservan BF16 o FP32. Ademas incorpora decodificacion especulativa DSpark, que eleva la decodificacion monoflujo medida a 98-121 tok/s.

Su relevancia es practica: reduce un modelo de 2,22 TB en BF16 (626 GB en MXFP4 oficial) a un paquete de 357 GB que arranca en unos 105 segundos, incluyendo verificacion de integridad, y deja espacio para una cache KV de 671.744 tokens en la maquina objetivo. La contrapartida es una portabilidad nula: solo funciona en el hardware y el runtime exactos para los que fue exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 ~2.3 bpw en expertos enrutados; MXFP8 en atencion y experto compartido; BF16/FP32 en embeddings, normas, router y cabeza de salida |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors dentro de un nucleo Flare precompilado (no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 1,1 billones de parametros totales y 55 mil millones activos por token, disenado por Amazon para ingenieria de software y flujos agenticos de larga duracion. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

La innovacion de esta build es de compresion y despliegue. Los 63 bloques MoE se cuantizan a EXL3 con aproximadamente 2,3 bits por peso, la atencion y el experto compartido se convierten a MXFP8 durante la exportacion, y los componentes sensibles (embeddings, normas, router, cabeza de salida) se mantienen en BF16/FP32. El paquete incluye grafos CUDA y kernels ajustados para SM120 en TP4, con firma criptografica del publicador. Sobre esa base se anade decodificacion especulativa DSpark, que acelera la generacion monoflujo. La receta exacta, con fuentes, niveles de cuantizacion y recuentos de imatrix, esta documentada en el directorio `recipe/` del repositorio.

## Capacidades

- Generacion de texto conversacional y razonamiento: el modelo siempre razona y no expone niveles de esfuerzo; se puede desactivar el razonamiento con `chat_template_kwargs: {"enable_thinking": false}`.
- Ingenieria de software: resuelve tareas de codigo y terminal, con resultados destacados en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y el benchmark interno FMR-Bench AI SWE.
- Flujos agenticos de larga duracion: la ventana de 1M tokens permite mantener estado de tareas complejas y multi-paso.
- Razonamiento multi-paso y encadenamiento de acciones dentro de conversaciones extensas.
- Decodificacion especulativa integrada (DSpark) para reducir latencia en generacion monoflujo.
- API compatible con OpenAI chat/completions y con Anthropic `/v1/messages` a traves del servidor Flare.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- Modelo exclusivamente de texto: no soporta vision ni audio.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de reparacion y refactorizacion de codigo en repositorios reales, encadenando lecturas, ediciones y ejecuciones en terminal gracias a su contexto de 1M tokens y a su entrenamiento orientado a SWE.
- Automatizacion de operaciones en terminal: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que interpretan salidas de shell, diagnostican fallos y aplican correcciones en entornos de CI/CD.
- Asistencia conversacional de contexto largo: la ventana de 1M tokens y la cache KV de 671.744 tokens permiten mantener conversaciones multi-turno con documentacion extensa adjunta sin truncar.
- Analisis de bases de codigo completas: puede ingerir grandes volumenes de codigo fuente en una sola pasada para responder preguntas de arquitectura, dependencias o impacto de cambios.
- Generacion de parches en produccion: integrado mediante la API compatible con OpenAI, puede recibir diffs y contexto de repositorio y devolver parches candidatos para revision humana.
- Evaluacion y triaje de incidencias: con razonamiento siempre activo, puede clasificar y priorizar incidencias tecnicas complejas a partir de trazas y registros extensos.
- Prototipado de agentes con requisitos de latencia: los 98-121 tok/s medidos en decodificacion monoflujo lo hacen viable para interacciones interactivas en el hardware objetivo.

## Benchmarks y rendimiento

Resultados publicados por Amazon para el modelo base (no son una evaluacion independiente de este paquete cuantizado):

| Benchmark | Resultado |
|---|---|
| DeepSWE | 74,2% |
| FrontierSWE v2 | 31,5% |
| Terminal-Bench 4.0 | 46,2% |
| FMR-Bench AI SWE (interno) | 65,4% |

Comprobaciones especificas de la cuantizacion:

| Metrica | Valor |
|---|---|
| Similitud coseno de salida enrutada (mediana) | 0,9956 |
| Similitud coseno de salida enrutada (minimo) | 0,9929 |
| Terminal-Bench 2.1 quick subset | 12/13 |
| Decodificacion monoflujo medida | 98-121 tok/s |
| Throughput en Amazon Bedrock (modelo base) | >400 tok/s; modo Turbo hasta 2.200 tok/s (preview limitado) |

## Requisitos de hardware

- GPU: exactamente cuatro NVIDIA RTX PRO 6000 Blackwell de 96 GB (GB202, SM120) en tensor-parallel 4. No funciona en otros objetivos de GPU.
- VRAM: el paquete ocupa 357 GB en disco; los expertos enrutados cuantizados suman 293,4 GiB y el conjunto deja espacio para una cache KV de 671.744 tokens en las cuatro GPU.
- No cabe en GPU de consumo (RTX 4090, 5090 u otras): requiere el hardware Blackwell profesional especificado.
- Despliegue: exclusivamente mediante el runtime Flare de NVIDIA, compilado desde `NVIDIA/hyperflare-inference` en el commit `0f1a46ab915a6878da02cf2fac2dfef64850493e` con su Dockerfile. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Arranque: aproximadamente 105 segundos, incluyendo verificacion de integridad completa, sin entorno Python ni compilacion en tiempo de carga.
- Concurrencia: el nucleo se exporto para `--max-concurrency 8`.
- Si la comprobacion PCIe de Flare rechaza la maquina, existe la opcion `--bypass-performance-check` tras verificar topologia y P2P.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo (BF16, Amazon-FMR/Ergo-bf16) | 1,1T totales / 55B activos | 1M | amazon-ergo-open-weight-license | Checkpoint BF16 de 2,22 TB; requiere infraestructura mayor |
| Ergo (MXFP4 oficial, Amazon-FMR/Ergo) | 1,1T totales / 55B activos | 1M | amazon-ergo-open-weight-license | Checkpoint oficial de 626 GB |
| Ergo-EXL3-2.3bpw-DSpark-Flare-SM120-TP4 (este) | 1,1T totales / 55B activos | 1M | amazon-ergo-open-weight-license | Nucleo Flare de 357 GB; solo 4x RTX PRO 6000 Blackwell 96 GB |

No se dispone de datos de benchmarks de modelos competidores de la misma categoria en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento entre alternativas no esta disponible.

## Limitaciones y advertencias

- Portabilidad nula: el nucleo solo funciona en cuatro RTX PRO 6000 Blackwell 96 GB con el runtime Flare en el commit exacto indicado; no es un checkpoint generico.
- Licencia `amazon-ergo-open-weight-license` (other): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; las condiciones no se detallan en la informacion disponible.
- Firma con clave de desarrollo local, no con clave de publicacion oficial: los flags `--dangerously-approve-key` y `--dangerously-accept-publisher` deben tratarse con cautela y revisar la documentacion de confianza de publicadores de Flare.
- Solo ingles: no se documenta soporte de otros idiomas.
- Modelo solo de texto: sin capacidades de vision ni audio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en el material disponible.
- La cuantizacion a ~2,3 bpw introduce perdida de calidad respecto a BF16, aunque la similitud coseno medida es alta (mediana 0,9956); conviene validar en el dominio propio antes de produccion.
- Los benchmarks publicados corresponden al modelo base, no a este paquete cuantizado; las unicas comprobaciones especificas son las del directorio `recipe/results/QUALITY.md`.
- El razonamiento esta siempre activo por defecto y no hay niveles de esfuerzo; desactivarlo requiere un parametro explicito del template de chat.
- El servidor se expone con `--network host` en la receta oficial, lo que requiere control de acceso adicional en entornos compartidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mmssix/Ergo-EXL3-2.3bpw-DSpark-Flare-SM120-TP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Variante DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Runtime Flare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- Receta de construccion: `recipe/README.md` (dentro del repositorio)
- Resultados de calidad de la cuantizacion: `recipe/results/QUALITY.md` (dentro del repositorio)
- Licencia: `LICENSE.md` (dentro del repositorio)
