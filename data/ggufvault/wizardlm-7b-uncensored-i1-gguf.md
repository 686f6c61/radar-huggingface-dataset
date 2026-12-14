# ggufvault/WizardLM-7B-Uncensored-i1-GGUF

## Resumen

WizardLM-7B-Uncensored-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, publicado por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 7B de parámetros (6.738.423.808 pesos según los metadatos del Hub) con arquitectura LlamaForCausalLM, derivado a su vez de la familia WizardLM, y ajustado sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered para eliminar los filtros de contenido del modelo original.

El valor de este repositorio no está en el modelo base, sino en las cuantizaciones: ofrece tres variantes no lineales del método iMatrix (IQ4_NL, IQ4_XS e IQ3_M) construidas con llama.cpp, con protección de tensores de salida y embeddings en Q8_0. Esto permite ejecutar un modelo de 7B en equipos con entre 3,9 y 4,9 GB de memoria disponible, lo que lo hace desplegable en GPU de consumo y en CPU.

Es relevante ahora porque las cuantizaciones IQ con calibración por importancia (imatrix) ofrecen una relación calidad/tamaño superior a los K-quants estáticos tradicionales en rangos de 3 y 4 bits, y porque el ecosistema de ejecución local (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) ya consume estos ficheros directamente. La ventana de contexto es de solo 2.048 tokens, lo que limita su uso a tareas de turno corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en PyTorch/safetensors |
| Tamano del repositorio | 10,9 GB (conjunto de los tres ficheros GGUF) |
| Modelo base | QuixiAI/WizardLM-7B-Uncensored |
| Dataset de ajuste | ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered |
| Libreria | transformers, llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de tipo Llama, con 7B de parámetros y una ventana de contexto máxima de 2.048 tokens. No se trata de un modelo MoE ni de una arquitectura híbrida SSM: es un transformer denso convencional. El modelo base, QuixiAI/WizardLM-7B-Uncensored, es a su vez un ajuste de la familia WizardLM-7B sobre el dataset WizardLM_alpaca_evol_instruct_70k_unfiltered de Eric Hartford, un conjunto de instrucciones evolucionadas de Alpaca sin filtrado de contenido.

El proceso de cuantización es la innovación técnica destacable de este repositorio. ggufvault emplea el método iMatrix (importance matrix) de llama.cpp, que calibra los errores de cuantización ponderando cada peso según su importancia para la salida, en lugar de aplicar una cuantización uniforme. El resultado son variantes IQ4_NL, IQ4_XS e IQ3_M con tasas de bits por peso de aproximadamente 4,50, 4,25 y 3,66 bpw respectivamente, con los tensores de salida y de embeddings protegidos en Q8_0. Según la model card, IQ4_NL supera a Q4_K_S con un tamaño similar e IQ3_M supera a Q3_K_M gracias a la calibración por importancia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva en inglés (idiomas soportados no disponibles en los metadatos).
- Instrucciones de tipo chat y respuesta a prompts de formato Alpaca/WizardLM, heredadas del ajuste del modelo base.
- Razonamiento de un solo turno o de turnos cortos, limitado por la ventana de 2.048 tokens.
- Generación de código y contenido técnico en la medida en que el dataset de instrucciones lo cubre; no hay benchmarks publicados que lo confirmen.
- Funcionamiento sin filtros de contenido (etiqueta `uncensored`), orientado a casos donde el modelo original rechazaría peticiones.
- Compatibilidad con servidor OpenAI a través de `llama-server`, incluyendo `--jinja` para plantillas de chat.
- No dispone de tool calling nativo, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Ejecución local en portátil con GPU de consumo: el fichero IQ4_XS (3,75 GB) cabe en una GPU con 6 GB de VRAM y permite inferencia offline sin conexión a servicios externos, útil para prototipado y pruebas de prompts en entornos aislados.
- Generación de texto sin filtros en investigación: el ajuste `uncensored` permite estudiar el comportamiento del modelo ante solicitudes que un modelo alineado rechazaría, por ejemplo en estudios de seguridad o de jailbreak.
- Despliegue en CPU con llama.cpp: la variante IQ3_M (3,23 GB, ~3,9 GB de RAM) permite ejecutar el modelo en servidores sin GPU o en Raspberry Pi de gama alta, con latencia mayor pero sin coste de acelerador.
- Servidor compatible con OpenAI para aplicaciones internas: `llama-server` expone un endpoint `/v1` que se integra con Open WebUI, LM Studio o cualquier cliente OpenAI, permitiendo sustituir una API de pago en tareas de texto corto.
- Generación de contenido creativo y redacción de ficción: la ausencia de filtros y el ajuste sobre instrucciones evolucionadas lo hacen adecuado para escritura creativa sin restricciones temáticas, siempre que el contexto quepa en 2.048 tokens.
- Experimentación con cuantización: el repositorio sirve como caso de estudio para comparar IQ4_NL, IQ4_XS e IQ3_M frente a K-quants estáticos, con los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio hermano.
- Automatización de tareas de texto corto en pipelines: resúmenes de párrafos, clasificación de textos breves o extracción de campos con prompts de menos de 2.048 tokens, ejecutados en Ollama con un Modelfile de temperatura 0,7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de perplejidad para las cuantizaciones IQ4_NL, IQ4_XS o IQ3_M; únicamente afirma cualitativamente que IQ4_NL supera a Q4_K_S e IQ3_M a Q3_K_M.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~4,9 GB para IQ4_NL (3,95 GB de fichero), ~4,5 GB para IQ4_XS (3,75 GB) y ~3,9 GB para IQ3_M (3,23 GB).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 2060 SUPER) para IQ4_XS o IQ4_NL con descarga completa de capas (`-ngl 99`); A100, H100 y RTX 4090 son sobredimensionadas para un modelo de 7B y solo se justifican por concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más con las variantes de 4 bits; IQ3_M puede caber en 4 GB con margen ajustado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp, llama-swap y Open WebUI mediante endpoint OpenAI compatible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Se recomienda activar Flash Attention y descarga completa de capas en GPU cuando el backend lo soporte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-i1-GGUF (este) | 7B | 2.048 | IQ4_NL, IQ4_XS, IQ3_M (imatrix) | other | Hugging Face, Ollama, LM Studio |
| QuixiAI/WizardLM-7B-Uncensored (base) | 7B | 2.048 | PyTorch/safetensors sin cuantizar | other | Hugging Face |
| ggufvault/WizardLM-7B-Uncensored-GGUF | 7B | 2.048 | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos) | other | Hugging Face |
| WizardLM-7B (original) | 7B | 2.048 | safetensors, GGUF de terceros | otra licencia de la familia WizardLM | Hugging Face |

La diferencia principal frente al repositorio hermano de K-quants es el método de cuantización: iMatrix calibra por importancia y ofrece mejor calidad por bit en rangos de 3 y 4 bits, a cambio de requerir llama.cpp reciente. Frente al modelo base sin cuantizar, la ventaja es el tamaño (3,2-4 GB frente a ~13 GB en fp16) y la ejecución en hardware de consumo. No se dispone de comparativas de rendimiento numéricas con otros modelos de 7B.

## Limitaciones y advertencias

- Ventana de contexto de solo 2.048 tokens: inadecuado para documentos largos, conversaciones multi-turno extensas o tareas de RAG con muchos fragmentos.
- Modelo `uncensored`: puede generar contenido ofensivo, ilegal o dañino sin rechazo; requiere moderación externa si se expone a usuarios finales.
- Sesgos conocidos: no disponibles en la documentación; el dataset de ajuste (instrucciones evolucionadas de Alpaca sin filtrado) probablemente hereda sesgos de género, raza y cultura del corpus original, pero no hay evaluación publicada.
- Riesgo de alucinación: alto en un modelo de 7B de 2023 sin ajuste por RLHF documentado; no debe usarse como fuente de hechos sin verificación.
- Licencia `other`: no se especifican los términos exactos en la información disponible; antes de uso comercial hay que consultar la licencia del modelo base QuixiAI/WizardLM-7B-Uncensored y la de la familia WizardLM original.
- Idiomas: no disponibles; el ajuste se hizo sobre instrucciones en inglés, por lo que el rendimiento en castellano es incierto.
- Sin soporte de tool calling, agentes ni visión; el `--jinja` de llama-server solo habilita plantillas de chat, no capacidades de herramientas.
- Las cuantizaciones de 3 bits (IQ3_M) degradan la calidad de forma apreciable frente a 4 bits; la propia model card recomienda IQ4_XS como equilibrio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de calidad independientes.
- Fecha de creación y actualización en los metadatos (2026-12-14) no permite verificar la vigencia del modelo frente a alternativas más recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Repositorio hermano con K-quants estáticos: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de ajuste: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS (descarga directa): https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ4_XS.gguf
- Fichero IQ4_NL (descarga directa): https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ4_NL.gguf
- Fichero IQ3_M (descarga directa): https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ3_M.gguf
