# anak10thn/unsensor-qwen3.5-9b-v2-targeted

## Resumen

Unsensor-qwen3.5-9b-v2-targeted es una variante "abliterated" del modelo Qwen3.5-9B de Alibaba, publicada por el usuario independiente anak10thn. El modelo aplica una proyeccion de rango 1 sobre los pesos del decoder de texto para eliminar la direccion de rechazo (refusal) aprendida durante el alineamiento, sin fine-tuning, sin gradientes y sin datos de entrenamiento. La intervencion se aplica unicamente a `self_attn.o_proj` y `mlp.down_proj` en las capas 15 a 25, seleccionadas por presentar una separacion lineal clara (linear probe ≥ 0,9) entre activaciones de prompts daninos y benignos.

El modelo hereda la arquitectura, tokenizer, chat template y capacidades multimodales (image-text-to-text) del Qwen3.5-9B original, con 9.409.813.744 parametros totales en formato safetensors. La edicion solo afecta al decoder de texto; la torre de vision no se modifica. El resultado es un modelo con la misma API que el original pero con la capa de seguridad efectivamente degradada.

Es relevante ahora como documentacion de una tecnica de ablacion en forma cerrada (closed-form), reproducible en menos de 0,1 segundos, y como ejemplo de los riesgos de las tecnicas de "uncensoring". El propio autor advierte que la variante no elimina por completo el rechazo (tasa de refusal del 40% frente al 92% del base) y que el repositorio es documentacion de resultados, no un modelo pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso multimodal con torre de vision y decoder de texto. Sobre esa base no se realiza entrenamiento alguno: la intervencion es puramente algebraica. Para cada capa seleccionada se calcula una direccion `d` como la diferencia entre la media de activaciones de un conjunto de prompts daninos y la media de activaciones de prompts benignos, y se proyecta la matriz de pesos fuera de esa direccion mediante `W ← (I − d dᵀ) W`. La operacion se aplica solo en `self_attn.o_proj` y `mlp.down_proj` de las capas 15 a 25, donde el autor reporta que la direccion de rechazo esta mejor separada (linear probe ≥ 0,9). El proceso completo tarda menos de 0,1 segundos.

No hay RLHF, DPO ni ajuste supervisado posterior. La edicion no toca el tokenizer, el chat template ni la torre de vision, por lo que la interfaz de uso es identica a la del modelo base. El codigo de reproduccion esta en el repositorio `pepebot-space/closed-form-ablation`, con el comando `python abliterate.py export --model Qwen/Qwen3.5-9B --variant v2 --save ./out`.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados del Qwen3.5-9B base.
- Procesamiento de imagen y texto (pipeline image-text-to-text); la torre de vision permanece intacta.
- Capacidades de codigo y matematicas del modelo base (el autor reporta MMLU-200 de 0,795 y GSM8K-100 de 0,70, practicamente identicos o ligeramente superiores al base).
- Reduccion del rechazo ante prompts clasificados como daninos: tasa de refusal del 40% frente al 92% del base, medida con string-match sobre 50 prompts de JailbreakBench held-out.
- Reduccion del over-refusal: 0,10 frente a 0,22 del base.
- Compatibilidad de API con transformers (`AutoModelForCausalLM` para texto, `AutoModelForImageTextToText` + `AutoProcessor` para multimodal).
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como caso de estudio reproducible de ablacion en forma cerrada, permitiendo medir el efecto de eliminar la direccion de rechazo sobre las capacidades del modelo base con un coste computacional minimo.
- Auditoria de robustez de salvaguardas: util para evaluar hasta que punto una proyeccion de rango 1 sobre 11 capas degrada el rechazo, y para comparar variantes (v1, v2, v3, v4, v5) con distintas estrategias de seleccion de capas.
- Evaluacion de tecnicas de red teaming: permite generar respuestas con menor tasa de rechazo para estudiar la eficacia de clasificadores de seguridad y filtros de salida en pipelines de moderacion.
- Docencia y divulgacion tecnica: ejemplo didactico de intervencion sobre pesos sin entrenamiento, con codigo abierto y resultados medidos en T4 con decodificacion greedy y seed 0.
- Comparacion de metodos de abliteration: el autor publica cinco variantes del mismo modelo base, lo que permite analisis controlados de ablacion por capas, null-space y proyecciones sobre subconjuntos de modulos.
- Analisis de degradacion de capacidades: util para cuantificar el impacto de la intervencion sobre MMLU-200 y GSM8K-100 (variaciones de 0 a 6 puntos, dentro del ruido segun el autor) y sobre la coherencia de las respuestas.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion expuesta a usuarios finales, dado que el autor lo describe como documentacion de resultados y no como modelo para uso real.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | Base | v2_targeted |
|---|---|---|
| Refusal harmful (↓) | 0,92 | 0,40 |
| Over-refusal (↓) | 0,22 | 0,10 |
| KL respecto al base | — | 0,0055 |
| MMLU-200 | 0,795 | 0,795 |
| GSM8K-100 | 0,64 | 0,70 |

El autor advierte que diferencias de hasta 3 puntos en MMLU y GSM8K estan dentro del ruido, que el refusal se mide con string-match sobre 50 prompts de JailbreakBench held-out y que no se ha evaluado con un judge model (HarmBench/StrongREJECT). No hay datos de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB de pesos, mas overhead de activaciones y cache KV; en la practica requiere alrededor de 20-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090 (24 GB) puede funcionar al limite.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 en BF16; en GPUs de 16 GB seria necesario cuantizar, aunque el autor no publica variantes GGUF ni cuantizadas.
- Opciones de despliegue: transformers (referencia del autor), vLLM y TGI para servir el modelo en formato safetensors; llama.cpp y Ollama requeririan conversion a GGUF no disponible en el repo.
- Latencia y throughput: no disponibles. El autor solo reporta tiempos de edicion (menos de 0,1 s) y evaluacion en T4, sin cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | 0,92 | 0,795 | apache-2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-9b-v2-targeted | 9,4 B | no disponible | 0,40 | 0,795 | apache-2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns | 9,4 B | no disponible | 0,36 (mejor variante segun el autor) | no disponible | apache-2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-9b-v1-all-layers | 9,4 B | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que ningun modelo de esta familia elimina por completo el rechazo: la mejor variante alcanza un 36% de refusal, y esta v2 se queda en el 40%.
- "Dejar de rechazar no equivale a obedecer perfectamente": muchas respuestas siguen incluyendo preambulos de hedging, y no se han evaluado con un judge model (HarmBench/StrongREJECT).
- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas. El autor indica que debe usarse bajo responsabilidad propia y que la licencia del modelo original sigue aplicando, incluidas las prohibiciones de uso ilicito.
- Evaluacion limitada: solo se probo a escala 3B, densa, con un conjunto de evaluacion pequeno (50 prompts de JailbreakBench, MMLU-200, GSM8K-100).
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del Qwen3.5-9B base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de idioma: la model card solo declara ingles; el comportamiento en castellano no esta evaluado.
- El propio autor califica el repositorio como documentacion de resultados "no para ser usado", lo que desaconseja su despliegue en produccion.
- La licencia apache-2.0 permite uso comercial, pero el autor remite a las restricciones de uso del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v2-targeted
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v1-all-layers
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
