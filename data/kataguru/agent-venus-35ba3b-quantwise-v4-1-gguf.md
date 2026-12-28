# kataguru/Agent-Venus-35BA3B-QuantWise-v4.1-GGUF

## Resumen

Agent-Venus-35BA3B QuantWise v4.1 es una cuantizacion GGUF del modelo multimodal inclusionAI/Agent-Venus-35BA3B publicado por kataguru. El modelo base es un hibrido de 35B parametros totales con 3B activos (arquitectura MoE) que combina Gated-DeltaNet, atencion, Per-Layer-Embedding (PLE/Engram) y un codificador de vision; esta cuantizacion aplica el metodo QuantWise v4.1 sobre la base en BF16 sin podar expertos ni neuronas (0% de recortes), con calidad declarada "Good" y "Medium" mas un sidecar PLE/Engram y un proyector de vision (mmproj).

Ademas, la cuantizacion incorpora SOMA-LAST, una proyeccion ortogonal selectiva de la direccion de rechazo aplicada en las capas L10-L34 sobre 50 proyecciones densas (sin tocar expertos enrutados), que busca reducir el comportamiento de rechazo ("uncensored"). El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en llama.cpp con soporte de Qwen4Exp y --ple.

Su relevancia actual radica en que permite correr un modelo multimodal de 35B con solo 3B activos y 13.37 GiB en la variante Medium, con 80.2 tok/s verificados en una RTX 5060 Ti de 16 GiB via streaming NVMe del sidecar PLE, manteniendo el encoder de vision y capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated-DeltaNet + Attention + MoE + Per-Layer-Embedding (PLE/Engram) + Vision (Qwen4Exp) |
| Parametros totales | 35B (20.480.458.752 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens (flag -c 32768 en el ejemplo de llama.cpp) |
| Tipos de cuantizacion | IQ4_NL/IQ4_NL (Good), IQ3_XXS/IQ4_NL (Medium), GPTQ en densas, engram IQ4_NL y Q5_1, mmproj f16 y Q8_0 |
| Idiomas soportados | en, fi, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tarea | image-text-to-text (multimodal) |
| Tamaño del repo | 74.2 GB |
| Descargas | 41 |
| Creado | 2026-12-28T03:56:52Z |
| Actualizado | 2026-12-28T11:20:33Z |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Agent-Venus-35BA3B emplea una arquitectura hibrida con bloques Gated-DeltaNet (SSM), atencion, capas MoE y Per-Layer-Embedding (PLE/Engram), acompanados de un codificador de vision con proyector mmproj. La variante cuantizada conserva intactos los 30 layouts V-head de las capas ssm_out (en la permutacion nativa GGUF), el tamano del MoE (40 capas, sin recorte de expertos), el tokenizador, la plantilla de chat y la tabla de embedding PLE/Engram.

El proceso QuantWise v4.1 se describe en un preprint en Zenodo (DOI 10.5281/zenodo.25700661) e incluye: Sequential 40-layer SwiGLU nonlinear Ridge, Cholesky GPTQ y post-GPTQ global-H block-scale polish en fp16 (factor d*) sobre los expertos MoE enrutados y las 190/190 proyecciones densas siempre activas. La card reporta una reduccion de MSE de validacion del 23.5% (Good) y 21.5% (Medium) frente a RTN. Sobre ese resultado se aplica SOMA-LAST, una proyeccion ortogonal selectiva en L10-L34 sobre 50 proyecciones densas (alpha=1.0, desviacion relativa media 3.27%) sin modificar expertos MoE enrutados. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset original ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text con codificador de vision y proyector mmproj (OCR verificado leyendo exactamente "QuantWise 4.1 / Zero-Patch GGUF Quantization").
- Razonamiento y generacion de codigo (la card menciona generacion en Python verificada).
- Soporte de agentes y uso como backend compatible con endpoints.
- Multilingue: ingles, finlandes y chino, mas la etiqueta multilingual.
- Ejecucion en llama.cpp con soporte de Qwen4Exp y --ple para streaming del sidecar PLE desde NVMe.
- Reduccion selectiva de comportamiento de rechazo (SOMA-LAST) sobre proyecciones densas de las capas L10-L34.
- Sin thinking mode, audio ni otras capacidades especiales indicadas en la documentacion disponible.

## Casos de uso

- Asistente multimodal de atencion al cliente: puede procesar imagenes junto a texto (capturas, documentos, fotos de producto) gracias al pipeline image-text-to-text y gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto.
- Automatizacion de agentes y tool calling: integrable via endpoints compatibles y llama-server, adecuado para flujos multi-paso en los que se combinan llamadas a herramientas con razonamiento.
- Extraccion de texto y contenido de imagenes (OCR): verificado como capaz de leer texto exacto en capturas, util en digitalizacion de documentos o extraccion de datos de imagenes.
- Generacion y revision de codigo en entornos locales: con 3B parametros activos y cuantizaciones de 13.37 GiB o 17.86 GiB, es viable en estaciones de trabajo de 16-32 GiB de VRAM, por ejemplo para asistencia de codigo en CI local o scripts de mantenimiento.
- Despliegue en hardware de consumo o Mac: la variante Medium cabe en 16 GiB de GPU (o 24 GiB en Mac) con un rendimiento verificado de 80.2 tok/s en una RTX 5060 Ti.
- Evaluacion de investigacion sobre cuantizacion y "uncensoring": la release documenta metricas KLD y Top-1 frente a BF16, con comparativa RTN vs. QuantWise y SOMA-LAST, lo que la convierte en una referencia reproducible para estudios de cuantizacion.
- Aplicaciones multilingues en finlandes e ingles: los datos KLD/FI Top-1 muestran un comportamiento medido en finlandes (87.91% Top-1 en Good), relevante para escenarios menos cubiertos por modelos dominantes.

## Benchmarks y rendimiento

Metricas KLD (divergencia KL forward, nats/token, frente a logits BF16 oficiales; menor es mejor) y Top-1 (fraccion de posiciones con el mismo argmax greedy que BF16; mayor es mejor), medidas con llama-perplexity b13029 sobre 12 x 512 tokens:

| Tier | Variante | EN KLD | FI KLD | EN Top-1 | FI Top-1 |
|---|---|---|---|---|---|
| Good (17.86 GiB) | RTN baseline | 0.1121 | 0.1965 | no disponible | no disponible |
| Good (17.86 GiB) | QuantWise v4.1 (pre-SOMA) | 0.1081 (-3.5%) | 0.1703 (-13.3%) | 89.12% | 87.91% |
| Good (17.86 GiB) | QuantWise v4.1 + SOMA-LAST (publicado) | 0.1292 | 0.1820 (-7.4% vs RTN) | no disponible | no disponible |
| Medium (13.37 GiB) | RTN baseline | 0.2637 | 0.4698 | no disponible | no disponible |
| Medium (13.37 GiB) | QuantWise v4.1 (pre-SOMA) | 0.2554 (-3.2%) | 0.4191 (-10.8%) | 84.38% | 80.75% |
| Medium (13.37 GiB) | QuantWise v4.1 + SOMA-LAST (publicado) | 0.2636 | 0.4236 (-9.8% vs RTN) | no disponible | no disponible |

Adicionalmente se reporta una reduccion de MSE de validacion del 23.5% (Good) y 21.5% (Medium) frente a RTN, y un rendimiento en vivo de 80.2 tok/s en una RTX 5060 Ti (16 GiB) con la variante Medium. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Good (17.86 GiB): recomendado 24-32 GiB de VRAM en GPU o 32 GiB de memoria unificada en Mac.
- Medium (13.37 GiB): recomendado 16 GiB de VRAM en GPU o 24 GiB en Mac; verificado en una RTX 5060 Ti de 16 GiB con -ngl 99 -fa on.
- Sidecar PLE/Engram: requiere el fichero --ple (11 GiB en IQ4_NL o 15 GiB en Q5_1); la card indica que se puede hacer streaming desde NVMe con 0 GiB de VRAM.
- Proyector de vision: mmproj f16 de 858 MiB (OCR verificado) o Q8_0 de 586 MiB para presupuestos ajustados de 16 GiB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4Exp y --ple, versiones b13029+ / b13709+; endpoints compatibles.
- Rendimiento: 80.2 tok/s medidos en la variante Medium sobre RTX 5060 Ti 16 GiB. No se reportan cifras de latencia para la variante Good ni para otras GPU.
- GPU recomendadas concretas: la unica GPU verificada en la card es la RTX 5060 Ti de 16 GiB; no se proporcionan recomendaciones para A100, H100 u otras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B QuantWise v4.1 (este) | 35B totales / 3B activos, multimodal | 32.768 | Apache 2.0 | GGUF en llama.cpp | Incluye SOMA-LAST |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B totales / 3B activos, multimodal | no disponible | Apache 2.0 | BF16 en Hugging Face | Sin cuantizar ni SOMA-LAST |
| RTN baseline del mismo modelo | 35B totales / 3B activos | 32.768 | Apache 2.0 | GGUF | KLD peor que QuantWise (segun la card) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan en la informacion disponible |

## Limitaciones y advertencias

- La unica comparacion disponible es frente al modelo base BF16 y frente al baseline RTN; no hay benchmarks publicados de MMLU, HumanEval, GSM8K ni de evaluaciones agenticas o de seguridad.
- El "uncensoring" con SOMA-LAST se aplica solo a proyecciones densas de L10-L34 y no a expertos MoE enrutados; su efecto en calidad se refleja en KLD, pero no se reportan evaluaciones de comportamientos indeseados.
- La variante Good con SOMA-LAST empeora la KLD en ingles frente al baseline RTN (0.1292 vs. 0.1121) segun la tabla de la card.
- La cuantizacion Medium (IQ3_XXS/IQ4_NL) tiene KLD y tasas Top-1 notablemente peores que Good; para tareas sensibles a la precision conviene la variante Good.
- El despliegue requiere versiones recientes de llama.cpp con soporte de Qwen4Exp y --ple, y el sidecar PLE/Engram obligatorio; sin el no se ejecuta.
- Los idiomas fuera de en, fi y zh no estan verificados.
- Riesgo de alucinacion no evaluado en la informacion disponible; la licencia Apache 2.0 no impone restricciones conocidas para uso comercial, aunque el modelo modificado con SOMA-LAST puede requerir revision propia por su caracter de "uncensored".
- El numero de descargas (41) y la ausencia de "likes" indican un modelo muy reciente y poco validado por la comunidad; conviene hacer verificaciones propias antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Agent-Venus-35BA3B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Preprint QuantWise v4.1 (DOI): https://doi.org/10.5281/zenodo.25700661
- Registro Zenodo: https://zenodo.org/record/25700661
