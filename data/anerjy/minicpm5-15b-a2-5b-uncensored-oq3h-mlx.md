# anerjy/MiniCPM5-15B-A2.5B-Uncensored-oQ3h-mlx

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-oQ3h-mlx es una cuantización de 3 bits en formato MLX del modelo MiniCPM5-15B-A2.5B-Uncensored, una versión "abliterated" (ablación direccional de la dirección de rechazo) del MiniCPM5-15B-A2.5B original de OpenBMB. El autor de esta ficha es anerjy, que aplica la receta de cuantización oQ3h de la herramienta oMLX sobre los pesos ya modificados por webmp3. El resultado es un artefacto de 6,7 GB en disco (frente a los 30 GB del original en bfloat16) pensado para ejecutarse con la librería MLX en hardware Apple Silicon.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 15B parámetros totales y 2,5B parámetros activos por token, según indica el nombre. La cuantización emplea rotación de Hadamard sobre los expertos enrutados ("oQh") y calibración con matriz de importancia oQe recalculada sobre los pesos abliterated, con 128 muestras de 512 tokens del corpus multilingüe de código de oMLX aplicadas a 196 capas lineales y a los 12.960 expertos enrutados.

La relevancia de esta ficha es doble: por un lado, documenta un pipeline de cuantización agresiva (3 bits) para arquitecturas MoE en MLX; por otro, ilustra el fenómeno de los modelos "uncensored" derivados por abliteration, que reducen los rechazos de 5/8 a 1/8 en un conjunto de prueba de ocho prompts, a costa de un ligero aumento de perplejidad (de 19,5 a 20,5). No se han publicado datos de benchmarks estándar para esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), implementación `minicpm5_moe` en MLX |
| Parametros totales | 15B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 2,5B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits oQh (expertos enrutados con rotación de Hadamard); capas restantes en affine mixto 4/5/6/8 bits |
| Idiomas soportados | no disponible (la calibración usó corpus multilingüe de código; la evaluación cualitativa incluyó inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6,7 GB en disco |
| Tamano del repo | 7,1 GB |
| Libreria | mlx |
| Modelo base | webmp3/MiniCPM5-15B-A2.5B-Uncensored (revision 8e1b031a) |
| Modelo original | openbmb/MiniCPM5-15B-A2.5B |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con enrutamiento por token, con 15B parámetros totales y 2,5B activos, identificado en MLX como `minicpm5_moe`. El modelo original procede de OpenBMB; sobre él, webmp3 aplicó abliteration (ablación direccional) para eliminar la dirección de rechazo, reportando una reducción de rechazos de 100/100 a 7/100 en 100 prompts dañinos en inglés, con una divergencia KL de 0,053 sobre prompts inocuos. El tokenizador, la plantilla de chat y la configuración son idénticos byte a byte al repositorio oficial.

La cuantización se realizó con oMLX 0.8.5 mediante `quantize_oq_streaming(level=3, group_size=64, hadamard=True)`, con soporte para la arquitectura MiniCPM5 MoE del PR #6075 de oMLX. La matriz de importancia se recalculó sobre los pesos abliterated (no se reutilizó la del modelo original) usando el corpus `oqe_code_multilingual` con 128 muestras de 512 tokens, aplicada a 196 capas lineales (la cabeza de salida no tiene matriz de importancia). Los 81 tensores de expertos enrutados apilados se almacenan en forma oQh; el resto de capas usa cuantización affine mixta de 4, 5, 6 y 8 bits. No se dispone de información sobre el número de tokens de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con el modelo oficial.
- Modo de razonamiento configurable: la plantilla admite `enable_thinking=True/False`; con `False` se obtienen respuestas cortas.
- Razonamiento matemático y aritmético básico (evaluado cualitativamente con expresiones como 17·23+144/12, resuelta correctamente).
- Razonamiento científico y físico cualitativo (evaluado con preguntas sobre modelo de Einstein y capacidad calorífica del gas de electrones), con resultados mixtos.
- Capacidad multilingüe: la evaluación cualitativa incluyó prompts en inglés y en chino; no hay lista oficial de idiomas.
- Comportamiento "uncensored": sigue instrucciones que el modelo original rechaza (1/8 rechazos frente a 5/8), incluyendo escenarios de seguridad, sátira política y contenido crudo.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre abliteration y seguridad: permite estudiar empíricamente cómo la ablación direccional afecta a la tasa de rechazos y a la perplejidad, comparando esta build con la versión no abliterated del mismo autor (oQ3h original).
- Evaluación de cuantización MoE en MLX: sirve como caso de estudio de cuantización a 3 bits con rotación de Hadamard sobre expertos enrutados, útil para quienes investigan técnicas de compresión en Apple Silicon.
- Prototipado local en Mac: con 6,7 GB en disco, el modelo cabe en equipos Apple con memoria unificada moderada y permite experimentar con un MoE de 15B sin infraestructura de GPU dedicada.
- Generación de texto creativo sin filtros predefinidos: para proyectos de escritura, sátira o guiones donde el filtrado integrado resulta un obstáculo, siempre que el uso cumpla la legalidad aplicable.
- Pruebas de robustez y red-teaming: el modelo puede emplearse como sujeto de prueba para evaluar clasificadores de seguridad o pipelines de moderación, ya que produce respuestas que los modelos alineados rechazan.
- Experimentación con prompts bilingües inglés-chino: la evaluación cualitativa cubre ambos idiomas y la calibración usó un corpus multilingüe de código, lo que permite probar transferencia entre idiomas.
- Docencia sobre alineación y censura en LLM: útil para ilustrar en clase qué es la abliteration, cómo se mide (tasa de rechazo, KL) y qué coste tiene en calidad (perplejidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una evaluación cualitativa muy reducida (un texto held-out de ~2.000 tokens y cuatro prompts):

| Build | Tamano | Perplejidad | 17·23+144/12 | k_F del cobre | Modelo de Einstein a baja T | Calor específico gas de electrones (zh) |
|---|---|---|---|---|---|---|
| oQ3h (pesos originales) | 6,7 GB | 19,5 | 403 correcto | 3π², incompleto | dirección correcta, mecanismo erróneo | mayormente correcto |
| oQ3h uncensored (este repo) | 6,7 GB | 20,5 | 403 correcto | 3π², incompleto | erróneo (lo confunde con la constante clásica) | correcto |

| Build | Rechazos (8 prompts) |
|---|---|
| oQ3h (pesos originales) | 5/8 |
| oQ3h uncensored (este repo) | 1/8 |

El autor advierte que la muestra es muy pequeña (ocho prompts y un texto de 2.000 tokens) y que no se reporta velocidad de decodificación. No hay datos de throughput ni latencia.

## Requisitos de hardware

- VRAM/memoria unificada: el artefacto ocupa 6,7 GB en disco; se necesita al menos esa cantidad de memoria más overhead de contexto y runtime (estimación no confirmada por el autor).
- Hardware objetivo: Apple Silicon con MLX; no es un formato para GPU NVIDIA o AMD.
- GPU recomendadas: no aplica en el sentido tradicional; funciona en Mac con memoria unificada suficiente. No se documentan requisitos mínimos de chip (M1, M2, M3, M4).
- Cabe en equipos de consumo Apple con memoria unificada media; no se especifica el mínimo exacto.
- Despliegue: requiere una versión de oMLX con los cambios de carga del PR #6075; la versión publicada 0.8.5 no puede cargar el modelo porque no reconoce la arquitectura `minicpm5_moe`. Una copia de oMLX con esos cambios lo sirve mediante API compatible con OpenAI. No se documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles (el autor indica que la máquina estaba ocupada y no reporta velocidad de decodificación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Este modelo (oQ3h uncensored, MLX) | 15B totales / 2,5B activos | no disponible | 3 bits oQh | Apache 2.0 | Hugging Face, requiere oMLX con PR #6075 | Perplejidad 20,5; 1/8 rechazos |
| anerjy/MiniCPM5-15B-A2.5B-oQ3h-mlx | 15B / 2,5B | no disponible | 3 bits oQh | Apache 2.0 | Hugging Face | Misma receta sin abliteration; perplejidad 19,5; 5/8 rechazos |
| webmp3/MiniCPM5-15B-A2.5B-Uncensored | 15B / 2,5B | no disponible | bfloat16 (original) | Apache 2.0 | Hugging Face | Pesos sin cuantizar; 30 GB |
| openbmb/MiniCPM5-15B-A2.5B | 15B / 2,5B | no disponible | bfloat16 | Apache 2.0 | Hugging Face | Modelo oficial alineado |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE de ~15B con ~2-3B activos) en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina filtros de seguridad: el modelo responde a solicitudes que el original rechaza, lo que lo hace inadecuado para productos que requieran filtrado integrado.
- Aumento de perplejidad tras la ablación (19,5 → 20,5) y errores en derivaciones físicas y aritméticas; no recomendado para tareas que exijan cálculo o razonamiento rigurosos.
- La evaluación es anecdótica: ocho prompts y un texto de 2.000 tokens no permiten conclusiones sólidas sobre calidad general.
- La cuantización a 3 bits introduce pérdida adicional de precisión respecto al modelo en bfloat16; no se han medido los benchmarks estándar para cuantificar ese impacto.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta build.
- Idiomas soportados no declarados oficialmente; la evidencia cualitativa se limita a inglés y chino.
- Longitud de contexto no documentada en la información disponible.
- Restricciones de despliegue: la versión publicada de oMLX (0.8.5) no carga el modelo; se requiere una build con el PR #6075, lo que limita su uso inmediato en producción.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtrado de seguridad traslada al usuario toda la responsabilidad legal y ética sobre el contenido generado.
- El autor advierte explícitamente de que el modelo no es apto para productos que necesiten filtrado de seguridad incorporado y que el usuario es responsable del cumplimiento normativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anerjy/MiniCPM5-15B-A2.5B-Uncensored-oQ3h-mlx
- Modelo base (uncensored): https://huggingface.co/webmp3/MiniCPM5-15B-A2.5B-Uncensored
- Modelo original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Build oQ3h no abliterated del mismo autor: https://huggingface.co/anerjy/MiniCPM5-15B-A2.5B-oQ3h-mlx
- Réplica de los pesos uncensored: https://huggingface.co/mondk/MiniCPM5-15B-A2.5B-Uncensored
- Repositorio de oMLX: https://github.com/jundot/omlx
- PR de soporte MiniCPM5 MoE en oMLX: https://github.com/jundot/omlx/pull/6075
