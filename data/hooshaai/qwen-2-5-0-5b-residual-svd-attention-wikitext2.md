# Hooshaai/qwen-2.5-0.5b-residual-svd-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-residual-svd-attention-wikitext2` es un checkpoint experimental publicado por Hoosha AI (autor principal Mohammad Taha Majlesi) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de su decodificador por un operador propio denominado `residual_svd_attention` (Res-SVD Attention), una atención de bajo rango basada en SVD espectral residual. El objetivo es validar en un modelo pequeño y reproducible una arquitectura de atención subcuadrática dentro del ecosistema NeuralOps, una librería de operadores de atención modular.

El modelo se ha entrenado mediante destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad causal de 119371,82 tras la cirugía y reduciéndola a 328,55 tras 380 pasos de optimización. Es relevante ahora porque demuestra que es posible reemplazar la atención cuadrática estándar de un transformer preentrenado y recuperar parte del rendimiento con un presupuesto de cómputo muy reducido (180,5 segundos de entrenamiento), lo que abre la puerta a experimentos de cirugía de atención sobre modelos mayores.

Se trata de un artefacto de investigación, no de un modelo listo para producción: el repositorio contiene únicamente los pesos de atención (51,37 MB) y requiere aplicar el parche de cirugía sobre el modelo base antes de cargarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen2.5-0.5B con atención híbrida: 18/24 capas con `residual_svd_attention` y 6/24 capas con atención cuadrática estándar (patrón `hybrid_3_1`) |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B; el repo solo almacena 51,37 MB de pesos de atención) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 51,37 MB) + `config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (`head_dim=64`) y GQA. Sobre esa base se aplica una cirugía de atención con patrón `hybrid_3_1`: 18 de las 24 capas se sustituyen por `residual_svd_attention` mediante el `QwenAttentionAdapter`, que expande automáticamente las 2 cabezas KV a 7 cuando es necesario y respeta el contrato de proyección de salida única (`o_proj`). Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan la atención cuadrática original como anclas. El operador `ResidualSVDAttention` soporta causalidad, bidireccionalidad y atención cruzada, pero no GQA nativo ni RoPE nativo (marcado como N/A en la model card).

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre `wikitext-2-raw-v1`: una primera etapa de alineación con backbone congelado (115 pasos, 54,2 s) con `lm_head` desactivado y pérdida MSE + coseno sobre representaciones ocultas por capa (peso 0,25), y una segunda etapa de destilación multi-capa (265 pasos, 126,1 s, peso 0,50). En total, 380 pasos en 180,5 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 con parámetros maestros en FP32 y un pico de VRAM de 17317 MB. La perplejidad causal pasó de 119371,82 (línea base cero-shot tras la cirugía) a 328,55 tras la destilación, una recuperación de 119043,27 puntos de perplejidad.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno básica (el pipeline declarado es `text-generation` y los tags incluyen `conversational`).
- Atención causal y bidireccional en el operador sustituido, lo que en principio permite experimentos con atención cruzada.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente.
- Capacidad multilingüe limitada al inglés declarado; no se documentan otros idiomas.
- El rendimiento real está degradado respecto al modelo base: la perplejidad de 328,55 en WikiText-2 es muy superior a la de un Qwen2.5-0.5B sin cirugía, por lo que no debe asumirse paridad funcional.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar `residual_svd_attention` frente a atención cuadrática en un modelo pequeño antes de escalar a modelos mayores.
- Validación de la librería NeuralOps: permite probar la API `load_surgeried_model` y el `ATTENTION_REGISTRY` con un artefacto real y ligero (51,37 MB de pesos).
- Experimentos de cirugía de atención sobre modelos preentrenados: el patrón `hybrid_3_1` y el `QwenAttentionAdapter` documentan cómo sustituir capas selectivamente conservando anclas cuadráticas.
- Benchmarking de destilación de conocimiento: las métricas de las dos etapas (perplejidad antes y después, pasos, tiempo, VRAM) permiten calibrar recetas de KD sobre representaciones ocultas.
- Docencia y divulgación técnica: por su tamaño (0,5B) y su bajo coste de entrenamiento (180,5 s), es adecuado para demostrar conceptos de SVD de bajo rango aplicada a atención en un entorno controlado.
- Pruebas de integración en pipelines de evaluación de perplejidad: el modelo puede usarse como caso de prueba para medir la degradación introducida por operadores de atención alternativos sobre `wikitext-2-raw-v1`.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad en WikiText-2 (validación) | 328,55 | Resultado declarado por el autor, no verificado (`verified: false`) |
| Perplejidad causal pre-KD (Stage 0) | 119371,82 | Línea base cero-shot tras la cirugía |
| Delta de perplejidad | -119043,27 | Recuperación tras la destilación |
| Pasos totales de optimización | 380 | 115 (Stage 1) + 265 (Stage 2) |
| Tiempo total de entrenamiento | 180,5 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico en entrenamiento | 17317 MB | FP16 autocast con parámetros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (0,5B) y los pesos de atención (51,37 MB), la inferencia en FP16 debería situarse en torno a 1-2 GB, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible; el entrenamiento requirió 17317 MB de VRAM, lo que apunta a GPUs de gama alta (A100, H100 o similar) para reproducir el proceso.
- ¿Cabe en GPU de consumo? No confirmado, pero el tamaño del modelo base sugiere que sí en GPUs con 4 GB o más; no obstante, la información disponible no lo verifica.
- Opciones de despliegue: la model card documenta dos vías, la API `neuralops.hub.load_surgeried_model` y la carga manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-residual-svd-attention-wikitext2` | 0,5B | No disponible | PPL 328,55 (no verificado) | MIT | Hugging Face, 81 descargas |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en esta ficha | No disponible | Apache 2.0 (según modelo base) | Hugging Face |
| Alternativas de 0,5B con atención alternativa | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base Qwen2.5-0.5B es la más relevante, pero no se dispone de su perplejidad en WikiText-2 en la información proporcionada para cuantificar la brecha exacta. No se han identificado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El resultado de perplejidad (328,55) está declarado por el autor y marcado como no verificado (`verified: false`); debe tratarse con cautela.
- La perplejidad es muy alta en términos absolutos, lo que indica una degradación severa respecto a un modelo Qwen2.5-0.5B sin cirugía; no es apto para uso en producción sin una evaluación adicional.
- El repositorio solo contiene los pesos de atención (51,37 MB); es obligatorio aplicar la cirugía de atención sobre el modelo base antes de cargarlos, por lo que no funciona como un checkpoint autocontenido.
- El operador `residual_svd_attention` no soporta GQA nativo ni RoPE nativo, lo que puede afectar a la compatibilidad con el resto del stack de Qwen2.5.
- El modelo solo declara inglés; no hay garantías de comportamiento multilingüe.
- No hay documentación sobre sesgos, alucinación ni evaluación de seguridad; al ser un artefacto de investigación, estos riesgos no están caracterizados.
- La licencia MIT del repositorio no exime de las obligaciones de la licencia del modelo base Qwen2.5-0.5B, que debe revisarse antes de un uso comercial.
- El entrenamiento se limitó a WikiText-2 con `seq_len=512`; no hay evidencia de generalización a otras distribuciones o a contextos más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-residual-svd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
