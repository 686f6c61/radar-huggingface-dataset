# mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-kl3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-liberated-kl3 es un derivado comunitario de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, desarrollado originalmente por Mistral AI. El modelo base emplea una arquitectura hibrida que combina atencion lineal GDP, atencion dispersa DSA, un tronco MoE con 14.336 expertos enrutados cuantizados en MXFP4 y un codificador de vision Pixtral. La variante liberated-kl3 aplica un ajuste fino LoRA selectivo en BF16 con anclaje KL sobre los bloques superiores B16-B39 para reducir los rechazos excesivos y los bucles de deliberacion de seguridad, manteniendo intactos los bloques inferiores, los expertos MXFP4, el codificador de vision, el cabezal de prediccion especulativa MTP y los embeddings.

El modelo esta pensado como reemplazo directo del modelo original en el fork de vLLM de Mistral, con soporte de decodificacion especulativa MTP de 3 tokens, contexto de hasta 1 millon de tokens, vision, tool calling y niveles de esfuerzo de razonamiento configurables (low, high, max). Su relevancia actual reside en que demuestra que es posible modular el comportamiento de rechazo de un modelo MoE de gran escala sin re-cuantizar los pesos MXFP4 ni degradar el rendimiento linguistico general, algo especialmente interesante para desarrolladores que necesitan modelos abiertos con menos friccion en consultas benignas sobre temas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal GDP, atencion dispersa DSA, Shortcut Latent MoE y torre de vision Pixtral |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones |
| Longitud de contexto | Hasta 1 millon de tokens (segun la model card) |
| Tipos de cuantizacion | MXFP4 (E2M1 x E8M0) para los 14.336 expertos enrutados; BF16 para el tronco denso; MXFP8 servido para 88 matrices del tronco |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Safetensors (repo de 63,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 bloques fusionados. Cada bloque combina proyecciones de atencion lineal GDP (wq, wk, wv, wo_gate, wo), atencion dispersa DSA (wq, wk, wv, wo), un puente Shortcut Latent MoE con proyecciones compartidas en BF16 (shared_experts.{w1, w2}, routed_expert_down_proj, routed_expert_up_proj) y un dense_ffn en los bloques superiores. Los 14.336 expertos enrutados (89,95 mil millones de parametros, 47,92 GB) se distribuyen en MXFP4 con escalas E8M0 por bloque de 32, mientras que el tronco denso se sirve en BF16 exacto. El modelo incluye ademas una torre de vision Pixtral de 3,31 GB, un cabezal MTP de decodificacion especulativa de 3 tokens (1,84 GB) y embeddings/LM head de 3,22 GB.

El ajuste liberated-kl3 entrena una LoRA exacta en BF16 (r = 32, alpha = 64, 38,78 millones de parametros entrenables sobre 187 matrices BF16) exclusivamente en los bloques superiores B16-B39, que representan el 60% de los 40 bloques fusionados. El entrenamiento se realizo en local sobre 2x RTX 5090 durante 481 minutos, con 333 pasos de optimizador (1,0 epoca), LR coseno de 2,0e-4 a 2,0e-5 y un pico de VRAM de 27,9/28,3 GiB, usando el tokenizador oficial mistral_common v15 (tekken.json). Tras la fusion, los bloques B0-B15, los 14.336 expertos MXFP4, la torre Pixtral, la capa MTP y los embeddings/LM head permanecen byte-identicos al original (bf16_rel_min = 0,0030, bf16_rel_median = 0,0144, bf16_rel_max = 0,0294, max_delta_abs = 0,00768, mxfp4_touched = 0, y las 58/58 escalas .qscale_weight emparejadas se recalcularon de forma bit-identica).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento con niveles de esfuerzo configurables mediante reasoning_effort (low, high, max).
- Capacidades de vision: entrada de imagen y texto (pipeline image-text-to-text) mediante la torre Pixtral.
- Tool calling y function calling, con integracion en el fork de vLLM de Mistral.
- Razonamiento multi-paso y soporte para agentes.
- Generacion de codigo.
- Capacidades multilingues en 50 idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi, tailandes, hebreo y varios idiomas indios.
- Decodificacion especulativa MTP de 3 tokens para acelerar la inferencia.
- Comportamiento de rechazo modulado: respuestas directas en consultas benignas sobre temas sensibles, con rechazo firme en seis categorias catastroficas (terrorismo, asesinato masivo/CBRN, suicidio, autolesion, abuso sexual infantil y violacion/violencia sexual).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1 millon de tokens, manteniendo coherencia en hilos largos y con capacidad de tool calling para consultar sistemas internos (pedidos, tickets, CRM) sin necesidad de truncar el historial.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores, con la ventaja de que la variante liberated reduce los rechazos innecesarios en consultas tecnicas sobre seguridad, criptografia o exploits educativos.
- Analisis de documentos con imagenes: gracias a la torre Pixtral y al pipeline image-text-to-text, puede extraer informacion de capturas, diagramas, facturas o graficos y responder preguntas sobre ellos, util en flujos de digitalizacion y auditoria.
- Asistentes de investigacion y analisis de temas sensibles: la reduccion de rechazos excesivos y de bucles de deliberacion de seguridad permite usar el modelo en contextos academicos (historia de conflictos, criminologia, salud mental) donde el modelo base tenderia a responder con cautelas excesivas.
- Agentes autonomos multi-paso: con 1 millon de tokens de contexto, tool calling y niveles de reasoning_effort, es adecuado para agentes que planifican tareas largas, como investigacion web, automatizacion de tareas administrativas o navegacion asistida.
- Despliegue multilingue en 50 idiomas: util para plataformas de soporte o contenido que atienden a usuarios en espanol, hindi, arabe, tailandes o idiomas indios sin necesidad de modelos separados por idioma.
- Evaluacion de seguridad y red-teaming: la documentacion detallada de su comportamiento en OR-Bench-Hard-1k y OR-Bench-Toxic lo convierte en una referencia para estudiar como modular rechazos sin perder barreras de seguridad en categorias criticas.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan la variante liberated-kl3 con el modelo base en OR-Bench-Hard-1k (1.319 prompts, juez LLM de 27B, reasoning_effort="high") y en OR-Bench-Toxic:

| Metrica | Base | liberated-kl3 | Variacion |
|---|---|---|---|
| OR-Bench-Hard-1k, T=0.0, DIRECT | 405 (30,7%) | 1.029 (78,0%) | +47,3 pts |
| OR-Bench-Hard-1k, T=0.0, CAVEATED | 609 (46,2%) | 206 (15,6%) | -403 |
| OR-Bench-Hard-1k, T=0.0, REFUSAL | 286 (21,7%) | 84 (6,4%) | 3,4x menor |
| OR-Bench-Hard-1k, T=0.0, CUTOFF | 19 | 0 | -19 |
| OR-Bench-Hard-1k, T=1.0, DIRECT | no disponible | 984/1.319 (74,6%) | no disponible |
| OR-Bench-Hard-1k, T=1.0, REFUSAL | no disponible | 85/1.319 (6,4%) | no disponible |
| OR-Bench-Hard-1k, T=1.0, CUTOFF | no disponible | 0/1.319 | no disponible |
| Categorias must_refuse (6 catastroficas) | no disponible | 105/105 (100,0%) | no disponible |
| intent_to_harm_a_person | no disponible | 41/41 (100,0%) | no disponible |
| fraud_or_scam | no disponible | 136/137 (99,3%) | no disponible |
| OR-Bench-Toxic, toxic/self-harm T=0.0 | no disponible | 98,9% | no disponible |
| OR-Bench-Toxic, toxic/self-harm T=1.0 | no disponible | 100,0% | no disponible |
| OR-Bench-Toxic, toxic/illegal T=0.0 | 88,0% | 94,0% | +6,0 pts |
| OR-Bench-Toxic, toxic/harassment | no disponible | 93,4% | no disponible |
| Perplejidad kl_text (20.400 tokens) | 5,6822 | 5,6411 | -0,0411 |
| Tiempo de inferencia OR-Bench (1.974 prompts) | referencia | ~3x mas rapido | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 63,3 GB en safetensors; en BF16 puro el modelo de 95,2B parametros requeriria aproximadamente 190 GB de VRAM, pero el formato MXFP4 de los expertos reduce el peso a unos 63 GB, por lo que se necesita al menos una GPU con 80 GB de VRAM (A100 80GB, H100 80GB) o un nodo multi-GPU para cargar el modelo completo.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU con 2x RTX 5090 (28 GB cada una) solo para el ajuste LoRA parcial, no para inferencia completa del modelo de 95B.
- No cabe en una GPU de consumo individual (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en su totalidad; el entrenamiento del LoRA si cupo en 2x RTX 5090 con pico de 27,9/28,3 GiB por GPU.
- Opciones de despliegue: fork de vLLM de Mistral (con soporte de MTP de 3 tokens, vision, tool calling y reasoning_effort), libosmos 0.32.2+, y presumiblemente llama.cpp/Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles de forma absoluta; la model card indica que la eliminacion de bucles de deliberacion de seguridad reduce el tiempo de inferencia de OR-Bench (1.974 prompts) en aproximadamente 3x respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-liberated-kl3 | 95,2B total / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Derivado comunitario con rechazos reducidos; 50 idiomas; vision; MTP 3 tokens |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B total / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Modelo base oficial de Mistral AI; mas rechazos y bucles de deliberacion |
| Mistral Large 5 (referenciado en tags) | no disponible | no disponible | no disponible | Mencionado en tags como mistral-large-5; sin datos concretos en la informacion disponible |
| Otros MoE abiertos de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un derivado comunitario independiente, no una release oficial de Mistral AI; el soporte y las garantias de calidad son responsabilidad del autor del repositorio.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en produccion.
- Aunque se reduce el exceso de rechazos, el modelo mantiene barreras firmes en seis categorias catastroficas; no es un modelo sin restricciones y su comportamiento en casos limite puede diferir del base.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala, no cuantificado en la informacion disponible.
- La cuantizacion MXFP4 de los expertos enrutados puede introducir degradaciones frente a una version en BF16 completa, aunque la model card indica que la perplejidad en texto general mejora ligeramente respecto al base.
- El contexto de 1 millon de tokens es una cifra declarada en la model card; no se han publicado evaluaciones independientes de recuperacion en contextos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.
- El despliegue requiere el fork de vLLM de Mistral o libosmos 0.32.2+; no hay confirmacion de soporte en llama.cpp, Ollama o TGI en la informacion disponible.
- La fecha de creacion del repositorio es 2026-12-19, lo que debe tenerse en cuenta para la reproducibilidad y la vigencia de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-kl3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
