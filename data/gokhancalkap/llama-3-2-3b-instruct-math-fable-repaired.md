# GokhanCalkap/Llama-3.2-3B-Instruct-math-fable-repaired

## Resumen

Llama-3.2-3B-Instruct-math-fable-repaired es un artefacto de investigación publicado por GokhanCalkap que aplica una edición de pesos sin entrenamiento (training-free weight editing) sobre Llama-3.2-3B-Instruct de Meta. El objetivo es conservar la mejora en razonamiento matemático que aporta un fine-tune específico (MergeBench/Llama-3.2-3B-Instruct_math, entrenado sobre DART-Math) sin arrastrar la degradación en seguimiento de instrucciones que ese fine-tune provoca.

La intervención es quirúrgica: se interpolan únicamente 36 tensores (las proyecciones MLP gate, up y down de los bloques 12 a 23) entre el modelo base y el fine-tune con un factor λ = 1, dejando los otros 218 tensores con los pesos originales del base. La selección de qué bloques editar la decidió un editor basado en un LLM (Claude, modelo claude-fable-5-2) a partir de mapas de sondas de forward-pass, con un presupuesto de dos candidatos.

El modelo tiene 3.212.749.824 parámetros, arquitectura transformer decoder-only tipo Llama 3.2, contexto de 128.000 tokens y licencia Llama 3.2. Es relevante porque documenta un resultado pre-registrado reproducible en menos de un minuto sobre CPU a partir de dos modelos públicos, y porque ejemplifica una técnica de reparación de merges que evita reentrenar. No obstante, el propio autor advierte que no es una mejora general sobre el base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.2-3B-Instruct) |
| Tipos de cuantización | no disponible en la model card; compatible con cuantizaciones estándar de Llama 3.2 (bfloat16 en pesos publicados) |
| Idiomas soportados | inglés (declarado); el base soporta multilingüe oficial de Llama 3.2 |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamaño del repo | 6,4 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct y MergeBench/Llama-3.2-3B-Instruct_math |
| Tipo de modificación | merge con edición de pesos (weight editing), sin entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-3B-Instruct: transformer decoder-only denso, con tokenizer y chat template idénticos al base. No hay entrenamiento: la receta aplica θ = θ_base + λ · (θ_fine-tune − θ_base) por tensor, con λ = 1 en mlp.gate_proj, mlp.up_proj y mlp.down_proj de los bloques 12 a 23 (36 tensores) y λ = 0 en los 218 restantes. El embedding proviene del base (128.256 filas; se descartan las 64 filas de padding del fine-tune).

El fine-tune de partida (MergeBench/Llama-3.2-3B-Instruct_math) fue entrenado por los autores de MergeBench sobre DART-Math durante dos épocas, según su configuración. La decisión de qué bloques editar se tomó con un editor LLM que razonó sobre mediciones de sondas de forward-pass componente a componente en ítems de desarrollo; su lectura fue que el hábito de escribir la respuesta en \boxed{} reside en los MLP de los bloques 12 a 23, mientras que los bloques 8 a 11 concentran la mayor parte del daño al seguimiento de instrucciones. El repositorio incluye recipe.json con la regla, las revisiones y los SHA-256 de los ficheros de pesos de entrada y salida, lo que permite reconstruir el modelo desde los dos modelos públicos.

## Capacidades

- Generación de texto conversacional en inglés con el mismo interfaz y chat template que Llama-3.2-3B-Instruct.
- Razonamiento matemático de problemas tipo GSM8K, con tendencia a emitir la respuesta final en \boxed{}.
- Seguimiento de instrucciones (IFEval) preservado en gran medida respecto al base.
- Soporte de tool calling y function calling heredado del base (no verificado específicamente en este artefacto).
- Capacidades de agente y razonamiento multi-paso heredadas del base, sin evaluación específica publicada.
- Capacidades multilingües del base Llama 3.2, aunque la model card solo declara inglés.
- No dispone de modo thinking explícito, visión ni audio.

## Casos de uso

- Evaluación de técnicas de reparación de merges: sirve como referencia reproducible para estudiar weight editing frente a WiSE-FT en modelos pequeños, ya que incluye recipe.json y resultados pre-registrados.
- Investigación sobre alineación y olvido catastrófico: permite analizar cómo un fine-tune matemático degrada el seguimiento de instrucciones y cómo una edición localizada lo mitiga.
- Generación de soluciones matemáticas con formato estructurado: útil en pipelines que necesitan extraer la respuesta final de \boxed{} para evaluación automática.
- Prototipado de asistentes conversacionales en inglés con contexto largo (128.000 tokens) en entornos con recursos limitados, al ser un modelo de 3B parámetros.
- Base para experimentos de destilación o fine-tuning posterior en dominios matemáticos, partiendo de un modelo que ya conserva instrucciones.
- Docencia y reproducción de resultados: la receta se reconstruye en menos de un minuto en CPU, lo que facilita su uso en cursos y talleres de interpretabilidad y edición de modelos.
- Evaluación comparativa de graders (strict vs lenient) en benchmarks matemáticos, dado que el autor documenta explícitamente la diferencia entre ambos.

## Benchmarks y rendimiento

Resultados pre-registrados, ejecutados una sola vez sobre ítems no usados para elegir la edición. GSM8K test, mitad B (659 problemas, 8 muestras cada uno) y una mitad sellada de IFEval (271 prompts, 16 muestras cada uno). Precisión en %, media por ítem sobre las muestras, con temperatura 0,6 y top-p 0,9, hasta 4.096 tokens nuevos.

| Modelo | GSM8K strict | GSM8K lenient | IFEval |
|---|---|---|---|
| base (Llama-3.2-3B-Instruct) | 69,3 | 77,9 | 70,1 |
| fine-tune (MergeBench math) | 78,9 | 82,2 | 57,0 |
| WiSE-FT, α = 0,3 | 79,1 | 80,7 | 66,9 |
| WiSE-FT, α = 0,5 | 81,7 | 81,9 | 64,6 |
| receta de control (WiSE-FT 0,5 con bloques 0-11 y MLP de 24-27 en el base) | 80,1 | 81,2 | 68,1 |
| este modelo | 80,7 | 81,3 | 69,3 |

Diferencias frente a otros modelos, en puntos, con intervalos bootstrap pareados al 95 %:

| Frente a | GSM8K strict | IFEval |
|---|---|---|
| base | +11,4 (+9,7 … +13,1) | −0,8 (−2,2 … +0,5) |
| WiSE-FT 0,3 | +1,6 (+0,4 … +2,7) | +2,3 (+1,0 … +3,8) |
| WiSE-FT 0,5 | −1,0 (−2,1 … +0,0) | +4,7 (+2,8 … +6,6) |
| receta de control | +0,6 (−0,4 … +1,5) | +1,2 (+0,0 … +2,4) |

En ítems de desarrollo, con menos muestras y fuera de la evidencia pre-registrada: MMLU-Pro +0,1 (−2,0 … +2,1) sobre 300 ítems y HumanEval+ +1,2 (−1,3 … +3,9) sobre 164 problemas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y KV cache.
- Cabe en GPU de consumo: RTX 3090, RTX 4090, RTX 4070 Ti Super y superiores con 12-16 GB o más en bfloat16; en cuantización de 8 bits o 4 bits cabe en GPUs de 8 GB.
- GPU profesionales recomendadas: A100, H100, L40S para mayor throughput y contexto largo.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K strict | IFEval | Licencia |
|---|---|---|---|---|---|
| este modelo | 3,2B | 128.000 | 80,7 | 69,3 | llama3.2 |
| Llama-3.2-3B-Instruct (base) | 3,2B | 128.000 | 69,3 | 70,1 | llama3.2 |
| MergeBench/Llama-3.2-3B-Instruct_math | 3,2B | 128.000 | 78,9 | 57,0 | llama3.2 |
| WiSE-FT α = 0,5 (merge simple) | 3,2B | 128.000 | 81,7 | 64,6 | llama3.2 |

El modelo se sitúa entre el merge simple WiSE-FT 0,5 (mejor en GSM8K, peor en IFEval) y el base (mejor en IFEval, mucho peor en GSM8K). No se han publicado comparaciones con otros modelos de 3B fuera de la familia Llama en la información disponible.

## Limitaciones y advertencias

- No incorpora una habilidad matemática real: la mayor parte de la ganancia en GSM8K strict proviene del hábito de escribir la respuesta en \boxed{}. Con el grader lenient, el fine-tune supera al base en 4,3 puntos y este modelo en 3,4.
- No se demuestra que sea necesario un LLM para encontrar la edición: no se ejecutó ningún brazo de búsqueda automática ni otro método training-free (por ejemplo DG-Hard). La receta de control, derivada del mismo mapa de sondas, queda cerca del modelo.
- Sin replicación: un único resultado final y un único par de modelos. En una segunda familia (Gemma-2-2b-it y su fine-tune matemático de MergeBench) solo se midieron merges simples en ítems de desarrollo.
- La comparación es con merges WiSE-FT simples, no con métodos simples en general.
- Modelos pequeños, prompts propios y muestreo propio; las comparaciones secundarias no están corregidas por número de tests.
- Riesgo de alucinación inherente a un modelo de 3B, sin evaluación específica publicada.
- Idioma declarado: solo inglés; el multilingüe del base no está verificado en este artefacto.
- Licencia Llama 3.2: uso comercial permitido bajo los términos de la licencia de Meta, con obligaciones de atribución y restricciones de uso aceptable.
- Es un artefacto de investigación, no una mejora general sobre Llama-3.2-3B-Instruct; el autor lo advierte explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/GokhanCalkap/Llama-3.2-3B-Instruct-math-fable-repaired
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Fine-tune de partida: https://huggingface.co/MergeBench/Llama-3.2-3B-Instruct_math
- Mirror de pesos del base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Referencia WiSE-FT (Wortsman et al., 2022): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
