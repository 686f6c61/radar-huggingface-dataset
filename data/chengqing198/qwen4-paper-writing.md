# chengqing198/Qwen4-paper-writing

## Resumen

Qwen4-paper-writing es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el autor independiente chengqing198 (Chenchen Wang). El objetivo declarado es eliminar la "tasa de legibilidad de alineacion" que el post-entrenamiento estandar introduce en el modelo base, es decir, corregir la cadencia homogenizada y los cliches estructurales tipicos de los textos generados por IA, para producir prosa cientifica y de formato largo con un ritmo mas humano y una mayor legibilidad.

El modelo parte de una arquitectura hibrida MoE de 35B parametros totales con 3B activos, distribuida en 40 capas que combinan GatedDeltaNet con una mezcla dispersa de 256 expertos. Sobre esa base, el autor aplica dos tecnicas propias: un ajuste supervisado con proyeccion ortogonal en el espacio nulo de final de periodo (NS-HSFT) y un aprendizaje por refuerzo con recompensas verificables multidominio (MDV-GRPO). El repositorio incluye tres formatos de pesos: el modelo completo fusionado en BF16, un adaptador PEFT estandar de rango 32 y un NS-LoRA dual de doble ranura.

La relevancia del modelo reside en su enfoque de nicho: no compite por capacidades generales, sino por preservar el rendimiento del modelo base (razonamiento, matematicas, conocimiento) mientras mejora metricas especificas de calidad de escritura. Segun la model card, mantiene o supera ligeramente al Qwen4-35B-A3B original en GSM8K, ARC-Challenge y MMLU, con una velocidad de inferencia declarada 1,29 veces superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas GatedDeltaNet + 256 expertos dispersos |
| Parametros totales | 56.823.261.843 (~56,8B en safetensors; la model card declara 35B totales / 3B activos) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; adaptadores en safetensors) |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo completo BF16, adaptador PEFT r=32, NS-LoRA dual) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: 40 capas que combinan capas GatedDeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de mezcla dispersa de 256 expertos, activando aproximadamente 3B parametros por token. El autor aplica el ajuste sobre las 150 proyecciones lineales adaptadas en las capas 16 a 39, segun se detalla en la model card.

El entrenamiento consta de dos fases. La primera, NS-HSFT (Period-Boundary Null-Space Human-Expository SFT), es un ajuste supervisado que proyecta las actualizaciones de pesos en el espacio nulo ortogonal de las direcciones asociadas a la capacidad, de modo que el ajuste de estilo no sobrescriba las habilidades del modelo base. La segunda, MDV-GRPO (Multi-Domain Verifiable Capability & Discourse GRPO), es un aprendizaje por refuerzo con recompensas verificables que combina dominios de capacidad y de discurso. El autor reporta una fuga en el espacio nulo inferior a 5,6e-9 en float32 y un error de redondeo BF16 relativo inferior a 0,0046. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto cientifico y academico en formato largo, con enfasis en legibilidad y cadencia de prosa humana.
- Escritura de documentos de 1.100 a 6.700 tokens con precision numerica declarada del 99,61%.
- Razonamiento matematico y resolucion de problemas (GSM8K).
- Conocimiento general y razonamiento de sentido comun (MMLU, ARC-Challenge).
- Generacion de texto bilingue: ingles y chino.
- Modo de generacion sin etiquetas think (el ejemplo de la model card usa enable_thinking=False).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (pese a la etiqueta image-text-to-text del repositorio, la model card no describe capacidades multimodales).

## Casos de uso

- Redaccion de articulos academicos y secciones de papers: el modelo esta ajustado especificamente para producir prosa expositiva con estructura y cadencia mas proximas a la escritura humana, reduciendo los patrones repetitivos tipicos de los modelos alineados de forma estandar.
- Revision y reescritura de manuscritos cientificos: puede reformular borradores para eliminar cliches estructurales y mejorar la legibilidad sin alterar el contenido tecnico, gracias a su entrenamiento en preservacion de fidelidad numerica.
- Generacion de documentacion tecnica de formato largo: con soporte declarado para documentos de hasta 6.700 tokens y alta precision numerica, es adecuado para manuales, informes y especificaciones donde los datos deben mantenerse exactos.
- Redaccion de informes de investigacion multidisciplinares: el ajuste MDV-GRPO cubre multiples dominios, lo que permite abordar secciones de ciencias sociales, matematicas y disciplinas aplicadas en un mismo documento.
- Asistencia a investigadores no nativos de ingles: al soportar ingles y chino, puede emplearse para redactar en ingles textos cientificos partiendo de notas o borradores en chino.
- Despliegue en produccion con vLLM o SGLang: el repositorio incluye los pesos completos fusionados en BF16, lo que permite servirlo mediante una API compatible con OpenAI sin sobrecarga de adaptadores.
- Experimentacion en investigacion de alineacion: los adaptadores NS-LoRA duales con escala ajustable en tiempo de ejecucion (set_hum_scale) permiten estudiar el equilibrio entre capacidad y estilo sin recargar el modelo.

## Benchmarks y rendimiento

| Benchmark | Qwen4-paper-writing | Qwen4-35B-A3B (base) | Diferencia |
|---|---|---|---|
| GSM8K | 94,40% | 92,80% | +1,60 pp |
| ARC-Challenge | 95,67% | 96,00% | -0,33 pp (p = 1,0000) |
| MMLU | 87,37% | 88,77% | -1,40 pp (p = 0,6358) |
| MMLU - Ciencias sociales | no disponible | no disponible | +8,33 pp |
| MMLU-Pro - Matematicas | no disponible | no disponible | +10,0 pp |
| WMBE (legibilidad de memoria de trabajo) | 0,7849 | 0,6884 | +0,0965 |
| Consistencia estructural humana (HoloCadence-1D v3.0) | 95,56% | 2,12% | +93,44 pp |
| Tasa sin marcar en ProseShield v2.2 | 100,00% | no disponible | no disponible |
| Precision numerica (documentos de 1,1k-6,7k tokens) | 99,61% | no disponible | no disponible |
| Velocidad de inferencia | 1,29x | 1,0x (referencia) | +29% |

Nota: los benchmarks de legibilidad (WMBE, HoloCadence-1D, ProseShield) son metricas propietarias del autor y no estan validadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un nodo con al menos 160 GB de VRAM.
- GPU recomendadas: multiples A100 80GB (2-3 unidades), H100 80GB (2 unidades) o H200. El modelo no cabe en una sola GPU de 80 GB en BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en configuraciones consumer tipicas en BF16. Seria necesaria cuantizacion (no publicada oficialmente) para acercarse a ese rango.
- Opciones de despliegue: transformers (AutoModelForCausalLM), vLLM con servidor compatible con OpenAI, SGLang. La model card menciona ambos; llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: el autor declara una velocidad de inferencia 1,29 veces superior al modelo base, sin especificar tokens por segundo ni latencia absoluta.
- Los adaptadores PEFT (43,92 MiB) y NS-LoRA (43,94 MiB + 6,03 MiB) permiten cargar el modelo base por separado, lo que no reduce los requisitos de VRAM del modelo base pero simplifica la gestion de variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-paper-writing | ~56,8B totales / ~3B activos | no disponible | Apache 2.0 | Escritura cientifica con cadencia humana | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo generalista | Hugging Face |
| Qwen3.5-paper-writing (companion) | no disponible | no disponible | no disponible | Mismo enfoque sobre generacion anterior | Hugging Face |

No se dispone de datos de benchmarks independientes de modelos comparables de la misma categoria (ajustes finos orientados a escritura cientifica) en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al modelo companion del mismo autor.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; no se ha validado su rendimiento en castellano ni en otras lenguas.
- Las metricas de legibilidad y "humanidad" (WMBE, HoloCadence-1D v3.0, ProseShield v2.2) son desarrolladas por el propio autor y no han sido validadas de forma independiente; deben interpretarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se detalla la longitud de contexto soportada, lo que dificulta planificar su uso en documentos muy extensos.
- La discrepancia entre los parametros declarados en la model card (35B) y los reales en safetensors (~56,8B) sugiere posibles imprecisiones en la documentacion del autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card reporta alta fidelidad numerica en sus propias pruebas, pero no hay verificacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia, que no se detalla en la informacion disponible.
- No se han publicado datos sobre sesgos conocidos del modelo ajustado.
- El uso de trust_remote_code=True en la carga implica ejecutar codigo del autor del repositorio, lo que requiere revision previa en entornos de produccion.
- El ajuste esta orientado a escritura expositiva; su uso para otros generos (narrativa, dialogo, codigo) no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chengqing198/Qwen4-paper-writing
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub con codigo y suite de benchmarks: https://github.com/chengqing198-lang/Qwen4-paper-writing
- Modelo companion (Qwen3.5-paper-writing): https://huggingface.co/chengqing198/Qwen3.5-paper-writing
- Licencia: https://huggingface.co/chengqing198/Qwen4-paper-writing/blob/main/LICENSE
