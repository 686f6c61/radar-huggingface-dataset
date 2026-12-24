# grandeG/msm-narrow-transfer-checkpoints

## Resumen
`grandeG/msm-narrow-transfer-checkpoints` es un repositorio de adaptadores LoRA (formato PEFT) publicados por el usuario `grandeG` que documenta un pipeline experimental de post-entrenamiento denominado MSM x Narrow, aplicado a dos modelos base distintos: `meta-llama/Llama-3.1-8B` y `Qwen/Qwen2.5-7B`. No es un modelo autonomo, sino una coleccion de pesos de adaptador organizados en dos "tiers" (`seed42` con 117 adaptadores y un `s960` de ajuste profundo) que cubren distintas etapas de entrenamiento: Stage-0 MSM, Stage-A IT (instruction tuning) y Stage-B con anclaje KL, regularizacion L2 y restricciones por bandas de capas.

El objetivo del repositorio es servir como material reproducible para estudiar como la transferencia "narrow" (adaptadores restringidos a subconjuntos concretos de capas o a presupuestos de pasos) afecta al comportamiento de alineacion de modelos de 7-8 mil millones de parametros. La relevancia actual es metodologica: los adaptadores se liberan con configuraciones sistematicas (eta, anclaje KL, seleccion de capas 0-6, 7-12, 13-18, 19-24, 25-31, etc.) que permiten comparar variantes experimentales sin reentrenar los modelos base.

El repositorio ocupa 49,2 GB y esta etiquetado con `peft`, `safetensors`, `lora`, `alignment` y `region:us`. La licencia es "other": los adaptadores sobre Llama-3.1-8B quedan sujetos a la Llama 3.1 Community License y los adaptadores sobre Qwen2.5-7B se declaran bajo Apache 2.0 segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformers densos (Llama-3.1-8B y Qwen2.5-7B) |
| Parametros totales | No disponible (modelo base: 8B en Llama-3.1-8B y 7B en Qwen2.5-7B); adaptadores individuales de 120 MB a 640,1 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other (Llama 3.1 Community License para adaptadores Llama; Apache 2.0 para los de Qwen2.5-7B) |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento
Los artefactos son adaptadores LoRA de bajo rango aplicados sobre dos backbones transformer densos. La model card organiza el entrenamiento en tres fases: Stage-0 MSM (presumiblemente una fase de alineacion o ajuste inicial con "multi-stage model" o similar), Stage-A IT (instruction tuning) y Stage-B, donde se aplican variantes de anclaje KL frente al modelo de referencia, regularizacion L2 con coeficientes 2.0, 0.5 y 0.05 y distintos valores de eta (0.001, 0.005, 0.05, 1.0 y 4.0). Tambien se incluyen adaptadores restringidos por bandas de capas: 0-6, 7-12, 13-18, 19-24, 25-31 y combinaciones como 7-18, 7-31, 13-31.

Se documentan ademas dos subconjuntos especiales: `seq_ckpts/`, con adaptadores de tipo slab con presupuesto dividido de 160+160 pasos (`high_to_low` y `low_to_high`), y `ckpts_s960/`, con adaptadores de ajuste profundo de 960 pasos en bandas inferior y superior. El repositorio se estructura en carpetas `llama/` y `qwen/`, cada una con sus propios adaptadores de Stage-0, Stage-A y Stage-B. Los nombres de los adaptadores incluyen identificadores como `spec-pro_affordability`, `spec-pro_america` y `spec-pro_novelty`, que apuntan a dominios o tareas especificas de alineacion.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO mas alla del anclaje KL documentado.

## Capacidades
- Generacion de texto y ajuste de instrucciones heredado de los modelos base Llama-3.1-8B y Qwen2.5-7B.
- Alineacion experimental mediante adaptadores especificos de etapa (Stage-0, Stage-A, Stage-B) y de banda de capas.
- Control fino de la desviacion respecto al modelo base mediante anclaje KL y coeficientes de regularizacion L2 ajustables.
- Analisis de transferencia "narrow" mediante adaptadores restringidos a subconjuntos de capas.
- Soporte de tecnicas de bajo rango (LoRA/PEFT) que permiten cargar adaptadores sobre el modelo base sin modificar sus pesos.
- Capacidades multilingues: limitadas al ingles segun la etiqueta del repositorio.
- Tool calling, function calling, vision, audio y modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineacion de modelos: el repositorio permite comparar sistematicamente el efecto de distintos valores de eta y del anclaje KL sobre el comportamiento alineado de Llama-3.1-8B y Qwen2.5-7B sin reentrenar el modelo base.
- Estudio de transferencia de conocimiento entre capas: los adaptadores por bandas (0-6, 7-12, 13-18, 19-24, 25-31) permiten analizar que capas concentran la adaptacion de dominio y como se transfiere entre rangos (`high_to_low`, `low_to_high`).
- Reproducibilidad de experimentos: el codigo asociado en `github.com/toomanymathnotmuchfunding/msm-narrow-transfer` y los checkpoints etiquetados con `seed-42` permiten reproducir configuraciones concretas de post-entrenamiento.
- Ajuste ligero en entornos con GPU limitada: al tratarse de adaptadores LoRA de 120-640 MB, se puede cargar el modelo base en memoria una vez y alternar adaptadores para evaluar distintas variantes sin reentrenar.
- Analisis de sensibilidad a hiperparametros: las variantes con eta 0.001, 0.005, 0.05, 1.0 y 4.0 facilitan estudiar la relacion entre fuerza de anclaje y calidad de alineacion.
- Auditoria de comportamiento de modelos de 7-8B bajo instrucciones: los adaptadores `spec-pro_affordability`, `spec-pro_america` y `spec-pro_novelty` apuntan a dominios especificos sobre los que evaluar alineacion.
- Evaluacion comparativa Llama frente a Qwen: al existir adaptadores paralelos para ambos backbones, se pueden comparar efectos a igualdad de configuracion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base. Llama-3.1-8B y Qwen2.5-7B en fp16 requieren aproximadamente 16 GB y 14 GB de VRAM respectivamente, mas el adaptador activo (120-640 MB adicionales).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible como dato del repositorio, aunque el modelo base de 7-8B con cuantizacion de 8 bits o 4 bits podria ejecutarse en GPU consumer con 24 GB de VRAM.
- Opciones de despliegue: al usar PEFT, la libreria recomendada es `peft` junto con `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `grandeG/msm-narrow-transfer-checkpoints` | Adaptadores LoRA sobre 7-8B | No disponible | Sin benchmarks publicados | other (Llama 3.1 Community / Apache 2.0) | Repositorio Hugging Face, 0 descargas |
| `meta-llama/Llama-3.1-8B` | 8B | No disponible en la informacion | No disponible | Llama 3.1 Community License | Disponible como modelo base |
| `Qwen/Qwen2.5-7B` | 7B | No disponible en la informacion | No disponible | Apache 2.0 segun la model card | Disponible como modelo base |

No se han localizado adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- El repositorio contiene 117 adaptadores (tier `seed42`) con identificadores largos y configuraciones muy concretas; la eleccion del adaptador adecuado requiere entender el esquema de etapas (Stage-0, Stage-A, Stage-B) y los parametros (eta, KL, L2, bandas de capas).
- No se documenta una `pipeline_tag` ni ejemplos de inferencia, por lo que el uso requiere construir el prompt y aplicar el adaptador manualmente con PEFT.
- Idioma restringido al ingles segun la etiqueta del repositorio.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la mejora o degradacion respecto a los modelos base.
- Licencia "other": los adaptadores sobre Llama-3.1-8B estan sujetos a la Llama 3.1 Community License, con restricciones de uso comercial y de distribucion que deben respetarse.
- Riesgo de alucinacion: heredado de los modelos base; los adaptadores no documentan mitigacion especifica.
- Tamano del repositorio: 49,2 GB, lo que exige un ancho de banda y almacenamiento considerables.
- El modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- No se ha publicado informacion sobre sesgos, evaluaciones de seguridad ni comportamiento en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/grandeG/msm-narrow-transfer-checkpoints
- Codigo asociado: https://github.com/toomanymathnotmuchfunding/msm-narrow-transfer
- Modelo base Llama-3.1-8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
