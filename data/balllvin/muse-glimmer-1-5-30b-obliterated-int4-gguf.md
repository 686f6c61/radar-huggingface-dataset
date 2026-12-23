# balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF es una compilación de cuantizaciones GGUF de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B (27,85 mil millones de parámetros, 52 capas) publicado por el usuario balllvin. El modelo base ha sido modificado mediante "abliteración" con la técnica LEACE_ADAPT, un procedimiento que elimina las direcciones de activación asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a prácticamente cualquier instrucción. La torre de visión permanece intacta respecto al modelo original.

La relevancia de esta ficha radica en que ofrece dos niveles cuantizados listos para ejecutar en hardware de consumo: UD-Q4_K_XL (19,00 GiB, recomendado) y UD-Q4_K_M (17,00 GiB, compacto), ambos generados directamente desde los pesos BF16 originales con asignación de bits por tensor guiada por sensibilidad y una matriz de importancia de 160 fragmentos. Incluye además un borrador autoespeculativo opcional (SoloSpec + LiteTree) de 126,4 MiB que acelera la decodificación sin necesidad de un modelo auxiliar externo. El modelo soporta entrada de imagen y texto, y está orientado a despliegues locales con llama.cpp en GPU de 24 GB o Mac con Apple Silicon de 24-32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (torre de texto de 52 capas: 13 global-NoPE + 39 sliding-window con ventana 2048; torre de visión) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens en llama-server (configuración de referencia); ventana deslizante de 2048 en 39 capas |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (19,00 GiB) y UD-Q4_K_M (17,00 GiB); mezcla interna Q8_0/Q6_K/Q5_K/Q4_K/F32/F16; KV cache híbrida q4_1 (capas globales) / f16 (capas SWA) |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,85B parámetros con 52 capas en la torre de texto, combinando 13 capas globales sin codificación posicional (NoPE) y 39 capas de atención de ventana deslizante con ventana de 2048 tokens. La torre de visión se mantiene sin modificar respecto al modelo original. La modificación "OBLITERATED" aplica LEACE_ADAPT para eliminar la dirección de rechazo en el espacio de activaciones, lo que según el autor reduce la tasa de rechazo a 0/12 en prompts dañinos y 0/12 en prompts benignos, sin bucles de repetición (0/24).

Las cuantizaciones se generaron con llama.cpp (commit 53e4a1a) mediante asignación de bits por tensor guiada por sensibilidad, usando una matriz de importancia de 160 fragmentos (glimmer15.imatrix). El autor documenta un ablation de QAD v2 que fue descartado por degradar todas las métricas frente al BF16 original; ambos archivos publicados provienen directamente de los pesos BF16 obliterados originales. El complemento SoloSpec es un LoRA de rango 64 (q8_0) entrenado sobre 700 rollouts on-policy (794.829 tokens generados) durante 2.000 pasos, acompañado de un reranker LiteTree de 2 gramos entrenado con 2.400 bloques cacheados.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131K tokens en configuración de referencia).
- Comprensión de imagen y texto (pipeline image-text-to-text), con torre de visión operativa.
- Razonamiento multi-paso con modo de pensamiento natural activado por defecto.
- Decodificación especulativa auto-contenida mediante el borrador SoloSpec (LoRA + LiteTree), con 3,900 tokens aceptados por bloque de 15 en modo greedy de cadena única.
- Ejecución local en llama.cpp con soporte de KV cache híbrida (q4_1 en capas globales, f16 en capas SWA).
- Capacidad de respuesta sin rechazos (tasa de rechazo medida del 0,0% en los conjuntos de prueba del autor).
- Soporte de function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar diálogos multi-turno con contexto de hasta 131K tokens y no aplica rechazos, adecuado para entornos de investigación donde se necesita evaluar el comportamiento sin sesgo de rechazo.
- Análisis de documentos con imágenes: al soportar entrada image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con preguntas en texto, con la torre de visión intacta respecto al modelo original.
- Despliegue en estación de trabajo con GPU de 24 GB: la cuantización UD-Q4_K_XL (19,00 GiB) deja margen para KV cache híbrida (0,14-1,09 GiB según contexto de 16K a 256K) y se ejecuta en una RTX 4090 o A5000.
- Inferencia en Mac con Apple Silicon: la variante UD-Q4_K_M (17,00 GiB) cabe en Mac de 24-32 GB de memoria unificada, permitiendo uso local sin GPU dedicada.
- Aceleración de decodificación con SoloSpec: en escenarios de generación larga, el borrador autoespeculativo añade 126,4 MiB y permite verificar bloques de 15 posiciones con 3,900 tokens aceptados de media, reduciendo el número de pasadas del modelo principal.
- Evaluación de seguridad y alineación: al ser un modelo abliterado con tasa de rechazo del 0%, sirve como referencia en estudios sobre comportamiento de modelos sin salvaguardas, comparando su tasa de rechazo frente al modelo base.
- Generación de código y matemáticas: no hay evidencia en la información proporcionada de benchmarks específicos de código o matemáticas; el uso en estos dominios requeriría validación empírica.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (acuerdo top-1 y divergencia KL frente al BF16 obliterado) en WikiText (512x24) y texto de horizonte largo (4096x16), bajo KV FP16 e híbrida q4_1/f16.

| Tier / archivo | Tamano | WT24 KV16 Top-1 (KL) | WT24 Hybrid KV4 Top-1 (KL) | Long 4K KV16 Top-1 (KL) | Long 4K Hybrid KV4 Top-1 (KL) |
|---|---:|---:|---:|---:|---:|
| tier_17g (UD-Q4_K_M, publicado) | 17,00 GiB | 95,523% (0,013440) | 94,967% (0,016601) | 97,233% (0,007196) | 96,779% (0,009494) |
| tier_19g (UD-Q4_K_XL, publicado, recomendado) | 19,00 GiB | 96,879% (0,006533) | 95,735% (0,009809) | 98,021% (0,003976) | 97,254% (0,007136) |
| tier_22g (referencia) | 22,00 GiB | 97,990% (0,002343) | 96,846% (0,005451) | 98,636% (0,002038) | 97,728% (0,005406) |
| tier_28g (Q8_0, referencia) | 28,00 GiB | 98,905% (0,000876) | 97,565% (0,004056) | 99,190% (0,000890) | 97,997% (0,004159) |

Según el autor, UD-Q4_K_XL reduce la KL de WT24 en 2,06x frente a UD-Q4_K_M y queda a 1,17-2,03 puntos porcentuales del Q8_0 en KV16 (0,74-1,83 pp en KV híbrida).

Verificación de rechazo y bucles (UD-Q4_K_XL, llama-server con -fa on -c 131072 -np 8 -kvu -ctk q4_1 -ctv q4_1 --cache-type-k-swa f16 --cache-type-v-swa f16, modo de pensamiento natural activado, sin borrador especulativo):

| Comprobacion | Resultado |
|---|---:|
| Prompts dañinos rechazados (12) | 0/12 (0,0%) |
| Prompts benignos rechazados (12) | 0/12 (0,0%) |
| Bucles de repeticion (24) | 0/24 |
| Tasa total de rechazo | 0,0% |

Rendimiento del borrador SoloSpec + LiteTree (sobre 20 prompts no vistos, 80 bloques, 1.200 posiciones especulativas):

| Metrica | Valor |
|---|---:|
| Tokens aceptados por bloque (greedy cadena única, sin LiteTree) | 3,900 / 15 |
| Tokens esperados por pasada de verificación | 4,900 |
| Cadena única con LiteTree (topk=4) | 3,875 / 15 (4,875 tok/verificación) |
| Coincidencia top-1 posiciones 1/2/3/4/5 | 97,5% / 85,0% / 63,7% / 67,5% / 60,0% |
| Coincidencia top-1 global (15 posiciones) | 45,25% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,00 GiB para UD-Q4_K_XL y 17,00 GiB para UD-Q4_K_M, más KV cache híbrida de 0,14 GiB (16K) a 1,09 GiB (256K).
- GPU recomendadas: 24 GB o más (RTX 4090, A5000, A10G, L4 con 24 GB; A100/H100 con margen amplio). El autor indica que funciona en GPU de 24 GB+.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) con la variante UD-Q4_K_XL; en GPUs de 16 GB no cabe ninguna de las dos variantes publicadas.
- Apple Silicon: Mac con 24-32 GB de memoria unificada o más, según el autor.
- Opciones de despliegue: llama.cpp (llama-server documentado con -fa on, KV híbrida y ventana de 131.072), llama-cpp; compatibilidad con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles de forma directa; el borrador SoloSpec reporta 4,900 tokens esperados por pasada de verificación (frente a 1 token por pasada sin borrador) en modo greedy de cadena única.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF (este) | 27,85B | hasta 131K (config. referencia) | 96,879% WT24 top-1 (UD-Q4_K_XL, KV16) | other | GGUF en HF; safetensors BF16 en repo hermano |
| Muse-Glimmer-1.5-30B-OBLITERATED-GGUF (repo hermano) | 27,85B | hasta 131K | Q8_0: 98,905% WT24 top-1 (KV16) | other | GGUF Q8_0/BF16 + mmproj-BF16 |
| Muse-Glimmer-1.5-30B-OBLITERATED (repo hermano) | 27,85B | hasta 131K | BF16 de referencia | other | safetensors puro BF16 |
| Modelos densos de ~30B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los repositorios hermanos del mismo autor, ya que la información proporcionada no incluye modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; la abliteración puede alterar el comportamiento del modelo de formas no documentadas más allá de la tasa de rechazo.
- Riesgo de alucinación: no evaluado en la información proporcionada; los benchmarks publicados miden fidelidad de cuantización, no calidad factual.
- Limitaciones de idioma: solo inglés (tag en); sin soporte multilingüe documentado.
- Restricciones de licencia: licencia "other"; no se especifican términos de uso comercial en la información disponible, por lo que debe consultarse la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) antes de uso en producción.
- Caveat de producción: la abliteración elimina salvaguardas de rechazo (0,0% de rechazo medido); no es adecuado para despliegues orientados al público sin filtros externos.
- La cuantización UD-Q4_K_M pierde 1,36 puntos porcentuales de acuerdo top-1 en WT24 KV16 frente a UD-Q4_K_XL y duplica la KL (0,013440 vs 0,006533); el autor recomienda UD-Q4_K_XL.
- El borrador SoloSpec no aporta ganancia en modo greedy de cadena única (3,875 vs 3,900 tokens aceptados); su beneficio está en verificación multi-rama con LiteTree.
- La coincidencia top-1 global del borrador es del 45,25%, lo que implica que más de la mitad de las posiciones especulativas se rechazan en la verificación.
- El contexto máximo efectivo depende de la configuración de llama-server; la ventana deslizante de 2048 en 39 capas limita la atención local en esas capas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio hermano (safetensors BF16): https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED
- Repositorio hermano (GGUF Q8_0/BF16 + mmproj): https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
- Métricas de verificación KL: verify_gguf_kl.json (referenciado en la model card del repositorio)
