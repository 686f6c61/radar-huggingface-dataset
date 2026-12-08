# arnomatic/Qwen4-35B-A3B-Ungarbled-v2-Q8Dense-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-Q8Dense-GGUF es un repack cuantizado en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta variante concreta la publica el usuario arnomatic y parte de la cadena de derivados Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF, que a su vez fusiona un LoRA de corrección del alemán (Max77788990/Qwen4-35B-A3B-German-Fix-LoRA) sobre la cuantización UD-Q4_K_XL de unsloth. El objetivo del repack es corregir fugas multilingües (aparición de texto en chino, japonés o coreano y de palabras en inglés en respuestas en alemán) y, sobre todo, reducir el ancho de banda de memoria en la inferencia.

La innovación principal es puramente de empaquetado: 251 tensores densos que se leen en cada token generado (la cabeza lm_head y 220 proyecciones densas adaptadas) pasan de F32/F16 a Q8_0, mientras que los 30 tensores ssm_beta_alpha pasan a F32 para ser compatibles con el cargador de Gufo v0.40.0. El resultado es una reducción de 2,62 GiB en los pesos activos por token y una recuperación de velocidad de decodificación de aproximadamente 2,2 veces en GPUs con memoria unificada limitadas por ancho de banda, como AMD Strix Halo o Apple Silicon.

El modelo conserva las capacidades del Qwen4 original: arquitectura MoE con atención y componentes de estado (ssm), decodificación especulativa MTP integrada, soporte de visión mediante mmproj y una ventana de contexto de 256K tokens. Es relevante para quienes despliegan Qwen4 en hardware de consumo o en placas con memoria unificada y necesitan mantener la corrección multilingüe sin sacrificar throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes de estado (ssm) y cabeza MTP para decodificacion especulativa; pipeline image-text-to-text |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K) segun la model card |
| Tipos de cuantizacion | Base UD-Q4_K_XL; tensores densos adaptados en Q8_0; lm_head en Q8_0; ssm_beta_alpha en F32; expertos MoE en Q4_K/Q5_K/Q6_K; token_embd en IQ4_NL; mmproj en BF16 |
| Idiomas soportados | aleman, frances, japones, polaco, neerlandes, ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 23,15 GiB y 10,73 GiB, mas mmproj-BF16.gguf de 0,84 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token, e incorpora componentes de estado (tensores ssm_*) junto con atención clásica. Incluye una cabeza MTP (multi-token prediction) que habilita decodificación especulativa integrada, y un proyector multimodal (mmproj) para entrada de imagen y texto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

El repack de arnomatic no reentrena el modelo: aplica una re-cuantización selectiva sobre la versión Ungarbled-v2 de Cold-ServeLabs, que a su vez fusiona un LoRA de corrección del alemán. Los cambios afectan únicamente a 251 tensores: lm_head (248.320 x 2.048, 508M parametros) pasa de F32 (2,03 GiB) a Q8_0 (0,54 GiB); 220 proyecciones densas (attn_q/k/v/output, attn_qkv_gate, ssm_out, ffn_gate/up/down_shexp) pasan de F16 a Q8_0 con similitud coseno de aproximadamente 0,999985; y 30 tensores ssm_beta_alpha pasan de F16 a F32 de forma 100% sin pérdida para corregir la incompatibilidad con el cargador qwen4exp de Gufo v0.40.0. Los 660 tensores restantes del shard 1 (expertos enrutados, cabeza MTP, token_embd, ple_*, indexer.*, hc_*, normas) se copian byte a byte, y el shard 2 y el mmproj son idénticos bit a bit a los del upstream.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable y desactivable, con etiquetas think.
- Generación de código y resolución de problemas matemáticos, heredado del modelo base Qwen4.
- Entrada multimodal de imagen y texto mediante el proyector mmproj en BF16.
- Decodificación especulativa integrada vía MTP, con tasas de aceptación del 44-70% según la model card.
- Capacidades multilingües en alemán, francés, japonés, polaco, neerlandés, inglés y chino, con corrección específica de fugas de idioma en alemán.
- Soporte de contexto largo de hasta 256K tokens.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Generación de texto en alemán en producción: el repack corrige las fugas de inglés y CJK del modelo base, por lo que es adecuado para asistentes y redacción técnica en alemán donde la pureza del idioma es crítica.
- Despliegue en hardware de memoria unificada: en placas AMD Strix Halo o Apple Silicon con ancho de banda limitado (256 GB/s), el repack recupera velocidades de 61-98 tok/s frente a los 25-48 tok/s del upstream, lo que lo hace viable para servidores locales de inferencia.
- Procesamiento de documentos largos: con 256K tokens de contexto puede ingerir contratos, expedientes o manuales completos y responder preguntas sobre ellos en una sola pasada.
- Análisis de imágenes con descripción textual: el mmproj BF16 permite tareas de image-text-to-text como descripción de capturas, extracción de datos de formularios escaneados o accesibilidad.
- Evaluación e investigación de cuantizaciones: sirve como caso de estudio de re-cuantización selectiva de tensores activos por token y de su impacto en throughput y calidad.
- Asistentes multilingües para Europa central: la cobertura de alemán, polaco, neerlandés y francés lo hace útil para atención al cliente o soporte interno en organizaciones con esos idiomas.
- Generación de código asistida en local: al ejecutarse con llama.cpp o Gufo en GPUs de consumo, permite integrar un asistente de código sin depender de APIs externas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de velocidad y calidad realizadas por el autor en AMD Strix Halo (gfx1151) con Gufo v0.40.0, MTP integrado, visión BF16 y contexto de 256K, sobre 24 ejecuciones emparejadas en alemán (8 prompts x 3 modos, seed=42).

| Modelo (UD-Q4_K_XL) | Shard 1 / VRAM | Tiempo total (24 runs) | Decodificacion thinking ON | Decodificacion thinking OFF | Calidad en aleman |
|---|---:|---:|---|---|---|
| Base unsloth/Qwen4-35B-A3B | 24,0 GiB | 4m 08s | 65-83 tok/s | ~61,5 tok/s | Fugas de ingles y palabras malformadas |
| Upstream Ungarbled-v2 (F32/F16) | 25,8 GiB / 43,0 GiB | 9m 40s | 29-48 tok/s | 25-28 tok/s | 0 fugas CJK, 0 fugas de ingles |
| Este repack (Q8Dense) | 23,15 GiB / 40,2 GiB | 4m 11s | 61,5-98,7 tok/s (media ~75, MTP 44-70%) | 54,9-67,5 tok/s | 0 fugas CJK, 0 fugas reales de ingles |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,15 GiB para el shard 1 (pesos activos por token) y 40,2 GiB en total con shard 2 y mmproj cargados.
- GPU recomendadas: AMD Strix Halo (gfx1151) es el hardware de referencia validado por el autor; también Apple Silicon y GPUs de consumo con suficiente memoria unificada o VRAM.
- En GPUs de consumo: requiere al menos 24 GiB de VRAM para el shard 1, por lo que encaja en RTX 3090/4090 (24 GiB) de forma ajustada y con más holgura en RTX 5090 o configuraciones con memoria unificada de 32 GiB o más.
- Opciones de despliegue: Gufo v0.40.0 o superior (con MTP y visión integrados) y llama.cpp b13017 o superior con soporte de draft-mtp.
- Latencia y throughput: 61,5-98,7 tok/s en modo thinking ON y 54,9-67,5 tok/s en thinking OFF sobre Strix Halo; el tiempo total de las 24 ejecuciones de evaluación fue de 4m 11s frente a 9m 40s del upstream.
- Nota de configuración: es imprescindible mantener presence_penalty = 0.0, ya que el preset por defecto de Qwen4 en modo no-thinking usa 1.5 y provoca fugas de idioma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion (Strix Halo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repack (Q8Dense) | 35B totales / ~3B activos | 256K | 61,5-98,7 tok/s | Apache 2.0 | GGUF en Hugging Face |
| Upstream Ungarbled-v2 (F32/F16) | 35B totales / ~3B activos | 256K | 29-48 tok/s | Apache 2.0 | GGUF en Hugging Face |
| Base unsloth/Qwen4-35B-A3B | 35B totales / ~3B activos | 256K | 65-83 tok/s | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita a las variantes de la misma familia documentadas en la información disponible; no se dispone de datos de benchmarks frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- El modelo base presenta fugas de idioma (inglés y CJK) en alemán; este repack las corrige en las pruebas del autor, pero no hay garantía de que desaparezcan en todos los dominios.
- Riesgo de alucinación inherente al modelo base Qwen4; no se documentan mitigaciones específicas en el repack.
- La configuración de muestreo es crítica: con presence_penalty distinto de 0.0 reaparecen las fugas de idioma, especialmente al desactivar el modo thinking.
- El repack solo se ha validado en AMD Strix Halo con Gufo v0.40.0; el rendimiento en otras GPUs, en llama.cpp u otros backends no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos base y de los derivados intermedios de la cadena.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- El tamaño del shard 1 (23,15 GiB) exige hardware con al menos 24 GiB de memoria disponible, lo que excluye GPUs de consumo de gama media.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arnomatic/Qwen4-35B-A3B-Ungarbled-v2-Q8Dense-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion base de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Derivado Ungarbled-v2 de Cold-ServeLabs: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- LoRA de correccion del aleman: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Repositorio de Gufo: https://github.com/gufo-org/gufo
