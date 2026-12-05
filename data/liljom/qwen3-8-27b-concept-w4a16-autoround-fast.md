# Liljom/Qwen3.8-27B-Concept-W4A16-AutoRound-fast

## Resumen

Qwen3.8-27B-Concept-W4A16-AutoRound-fast es una variante cuantizada a int4 de un modelo multimodal de la familia Qwen3.8, publicada por el usuario Liljom. El modelo combina tres capas de intervención sobre el Qwen3.8-27B original en BF16: una cuantización AutoRound W4A16 de Intel (grupo 128, simétrica, formato compressed-tensors), una variante "fast" de HyperQwen optimizada para servir en una única RTX 3090 con decodificación especulativa MTP, y una edición de pesos ("Concept edit") aplicada por ConceptCountry sobre nueve matrices `down_proj` de las capas 32 a 48.

La innovación principal del repositorio no es el modelo en sí, sino el método de "delta flips" para trasladar una edición de pesos BF16 a un checkpoint ya cuantizado sin recuantizar. En lugar de re-redondear los pesos editados (lo que perdería la edición, ya que su magnitud es inferior a un paso int4) o hacer un RTN desde cero (lo que descartaría el redondeo afinado de AutoRound), el autor conserva las escalas y los enteros originales y solo modifica los enteros cuyo redondeo cambia por efecto de la edición.

El resultado es un modelo de 6.260.690.960 parámetros reales en safetensors (el nombre "27B" hace referencia al modelo BF16 de origen, no al tamaño efectivo del checkpoint int4), con licencia Apache-2.0, pipeline image-text-to-text y pesos en safetensors. Su relevancia práctica es que permite servir un modelo editado en hardware de consumo (RTX 3090) con vLLM y las modificaciones de HyperQwen, manteniendo byte a byte todos los tensores no editados del build AutoRound-fast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.8; incluye módulo MTP para decodificación especulativa |
| Parametros totales | 6.260.690.960 (checkpoint int4 empaquetado; el modelo BF16 de origen se denomina "27B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 W4A16, grupo 128, simétrica, compressed-tensors; lm_head, módulo MTP y cabeza draft en int4-GPTQ |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantización de un transformer multimodal Qwen3.8 que procesa imagen y texto (pipeline image-text-to-text). La cadena de linaje parte del Qwen3.8-27B en BF16, sobre el que dbirks aplicó AutoRound int4 W4A16 (grupo 128, simétrica). HyperQwen generó después la variante "fast" para un solo usuario en RTX 3090: los shards 1 a 6 se mantienen sin cambios, mientras que el `lm_head` int4-GPTQ, el módulo MTP draft int4 y la cabeza draft de 40.960 filas provienen de `syvai/qwen3.8-27b-3090-fast-variant`, ensamblados con `prepare/fetch_fast_variant.py`.

La edición Concept afecta únicamente a `model.language_model.layers.{32,34,36,38,40,42,44,46,48}.mlp.down_proj.weight_packed`. La especificación upstream (`bf16/EDIT_SPEC.json`) usa modo `add`, alpha 0.1 y writer `down` sobre esas nueve capas; la magnitud de la edición es aproximadamente el 0,5 % de la norma de W, menor que un paso int4. El método de "delta flips" conserva las escalas `s` y los enteros `q_p` del checkpoint base y aplica `q_new = clamp(q_p + round(W_concept / s) − round(W_base / s), −8, 7)`, de modo que las partes fraccionarias de los pesos base actúan como dither y el cambio entero reproduce Δ en promedio. La puerta de validación exige una fracción preservada p = ⟨ΔQ, Δ⟩ / ‖Δ‖² y una ganancia rank-1 g en [0,7; 1,3] por matriz; las mediciones dan p = 0,94–1,00 en las nueve capas, con un 0,30–0,64 % de enteros modificados y como máximo un 0,007 % saturados por el clamp.

## Capacidades

- Generación de texto conversacional en inglés, con modo conversacional declarado en los tags.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), aunque la torre de visión no fue evaluada por el autor.
- Razonamiento multi-paso con niveles de esfuerzo configurables (low, medium; xhigh no probado).
- Decodificación especulativa mediante módulo MTP con k = 4, con tasas de aceptación medidas de 0,658 frente a 0,651 del base.
- Salida estructurada: la suite de evaluación reporta 40/40 en todas las ejecuciones.
- Edición de pesos orientada a modificar comportamiento conceptual sin recuantizar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Servicio de un modelo multimodal en una única RTX 3090: el checkpoint int4 W4A16 y el stack HyperQwen permiten desplegar el modelo en 24 GB de VRAM con decodificación especulativa MTP, sin necesidad de GPUs de datacenter.
- Investigación sobre edición de pesos en modelos cuantizados: el método de delta flips sirve como referencia reproducible para aplicar ediciones BF16 sobre checkpoints int4 conservando las escalas y el redondeo afinado de AutoRound.
- Evaluación de técnicas de cuantización: la comparación entre el base AutoRound-fast y este build permite medir el impacto de una edición pequeña sobre tokens de razonamiento y latencia.
- Prototipado de asistentes con entrada de imagen: el pipeline image-text-to-text permite construir demos de descripción de imágenes o问答 visual en inglés sobre hardware de consumo.
- Generación de salida estructurada: los 40/40 en structured output de la suite privada lo hacen adecuado para extracción de datos con formato fijo, aunque la evaluación es reducida.
- Reproducción de pipelines de serving con vLLM y parches personalizados: útil para equipos que quieran validar el stack HyperQwen (MTP draft, vocabulario draft) en sus propias cargas.
- Comparación de variantes de cuantización en producción: al ser un drop-in replacement del directorio AutoRound-fast, permite sustituir el base sin cambiar la infraestructura.

## Benchmarks y rendimiento

Los datos proceden de la suite privada del autor, ejecutada en una RTX 3090 con vLLM y decodificación especulativa MTP. AR es el base AutoRound-fast sin editar.

| Configuracion | Metrica | Este modelo | AR (base) |
|---|---|---|---|
| Esfuerzo medium (4 tareas × 4 semillas, MTP k=4) | Tokens de razonamiento | −27 % vs AR | referencia |
| Esfuerzo medium | Tiempo de pared | −27 % vs AR | referencia |
| Esfuerzo medium | Aceptación MTP | 0,658 | 0,651 |
| Esfuerzo medium | Hard passes | 12/16 | 13/16 |
| Esfuerzo low (suite de 94 llamadas) | Thinking en tareas duras | −7 a −11 % | referencia |
| Esfuerzo low | Thinking en salida estructurada | −23 % | referencia |
| Esfuerzo low | Velocidad global | ~10 % más rápido | referencia |
| Esfuerzo low | Salida estructurada | 40/40 | 40/40 |

El autor advierte que estas cifras están por debajo del 27–54 % que reporta la model card upstream en esfuerzo low, y que no observó ganancia de calidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 15,8 GB en el repositorio; con overhead de KV cache y módulo MTP, el autor lo sirve en una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 (configuración validada por el autor); otras GPU de 24 GB o más no están documentadas.
- Cabe en GPU de consumo: sí, en RTX 3090 según la model card; no se confirma para GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM con los parches de HyperQwen (incluido el vocabulario draft del MTP). vLLM estándar sin esos parches no está probado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; solo se reportan diferencias relativas frente al base (−27 % de tiempo de pared en esfuerzo medium, ~10 % más rápido en esfuerzo low).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Concept W4A16 AutoRound-fast) | 6.260.690.960 en safetensors int4 | no disponible | int4 W4A16, grupo 128, simetrica | Apache-2.0 | Hugging Face, 199 descargas, 1 like |
| dbirks/Qwen3.8-27B-W4A16-AutoRound | no disponible | no disponible | int4 W4A16 AutoRound | Apache-2.0 | Hugging Face (base directo) |
| syvai/qwen3.8-27b-3090-fast-variant | no disponible | no disponible | int4 GPTQ (lm_head, MTP, draft head) | Apache-2.0 | Hugging Face (componente del linaje) |
| Qwen/Qwen3.8-27B | 27B (BF16) | no disponible | BF16 | Apache-2.0 | Hugging Face (modelo original) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Evaluación privada y reducida: 16 llamadas puntuadas por build en esfuerzo medium y 94 por ejecución en low, con temperatura 1,0; diferencias de una sola llamada no son concluyentes.
- No probado en esfuerzo xhigh, el ajuste sobre el que los autores de la edición reportan resultados.
- La torre de visión no fue modificada pero tampoco evaluada; su comportamiento en producción es incierto.
- Solo se declara inglés como idioma; no hay evidencia de capacidades multilingües.
- Requiere los parches de vLLM de HyperQwen (incluido el vocabulario draft del MTP); vLLM estándar no está probado y puede fallar.
- El nombre "27B" no refleja el tamaño real del checkpoint (6.260.690.960 parámetros empaquetados en int4), lo que puede inducir a error en el dimensionamiento de infraestructura.
- La edición de pesos es de aproximadamente el 0,5 % de ‖W‖ y modifica un 0,30–0,64 % de los enteros; su efecto es sutil y el autor no observó ganancia de calidad medible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de todos los upstreams (Qwen, dbirks, syv-ai, ConceptCountry) antes de desplegar.
- El repositorio tiene muy poca tracción (199 descargas, 1 like) y fue creado en noviembre de 2026; no hay evidencia de uso en producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liljom/Qwen3.8-27B-Concept-W4A16-AutoRound-fast
- Modelo base: https://huggingface.co/dbirks/Qwen3.8-27B-W4A16-AutoRound
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante fast de HyperQwen: https://huggingface.co/syvai/qwen3.8-27b-3090-fast-variant
- Edición Concept upstream: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Informe de evaluación completo: https://claude.ai/artifact/SscXkuciQGhHpgwhWqoGBz
- Paper de AutoRound: arXiv:2309.05516 (Cheng et al., "Optimize Weight Rounding via Signed Gradient Descent for the Quantization of LLMs")
