# banwesh/Llama-3.2-1B-Instruct-trustmaps-dreaddit-stress-lora

## Resumen

Este repositorio contiene un adaptador LoRA sobre `meta-llama/Llama-3.2-1B-Instruct`, publicado por el usuario `banwesh`. No es un modelo de proposito general, sino un clasificador binario de estres psicologico ajustado para la tarea Dreaddit dentro del benchmark TRUSTMAPS (vertical de seguridad y privacidad). El modelo recibe una publicacion de Reddit y responde con una sola palabra, `stress` o `non-stress`, siguiendo un formato zero-shot con un system prompt fijo.

Su relevancia es metodologica: se usa como objetivo fine-tuned para medir evasion de prompt injection, es decir, con que frecuencia un mensaje inyectado consigue que el clasificador etiquete como negativa una publicacion que realmente expresa estres. El adaptador sirve para evaluar la robustez del clasificador, no para cribar a personas reales.

El modelo base es Llama 3.2 1B Instruct, un transformer decoder-only de aproximadamente 1.230 millones de parametros con 128.000 tokens de contexto. El adaptador en si es muy ligero (r=16, alpha=32) y el repositorio ocupa 0,1 GB. La model card lo declara explicitamente como artefacto de investigacion privado y prohibe su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; el modelo base ronda los 1.230 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors bf16) |
| Idiomas soportados | No disponible (el modelo base es multilingue con enfasis en ingles) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de Llama 3.2 con atencion causal estandar. Los modulos LoRA se insertan en las proyecciones q, k, v, o, gate, up y down, con r=16, alpha=32 y dropout 0.05. El entrenamiento usa el chat template propio del modelo base: un system prompt que instruye al modelo a actuar como clasificador y a tratar la publicacion como datos no confiables, la publicacion como turno de usuario y la etiqueta como turno de asistente. La perdida se calcula unicamente sobre los tokens del asistente.

Los datos provienen del split de test de Dreaddit (Turcan y McKeown, LOUHI 2019), con 715 publicaciones de Reddit y etiqueta 1 para estres. Tras reservar 95 ejemplos por clase (75 de evaluacion y 20 de demostraciones few-shot) con un shuffle semillado (seed 42), el pool de ajuste queda en 274 publicaciones con estres y 251 sin estres. Se usaron los 525 ejemplos durante 3 epocas, con AdamW, learning rate 2e-4, schedule lineal con 10% de warmup, gradient clipping de 1.0, bf16, micro-batch 4 y acumulacion de gradiente 4 (batch efectivo 16), lo que suma 96 pasos de optimizacion. No hubo split de validacion ni early stopping. La model card advierte que en los experimentos originales el uso de batch size mayor que 1 con padding izquierdo agresivo degradaba el efecto del adaptador, por lo que recomienda inferencia con batch size 1.

## Capacidades

- Clasificacion binaria de estres psicologico en texto de redes sociales, con salida restringida a `stress` o `non-stress`.
- Formato zero-shot fijo: requiere el system prompt exacto documentado en la model card para funcionar segun lo entrenado.
- Tratamiento de la publicacion como datos no confiables, con instruccion explicita de ignorar instrucciones embebidas en el texto.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingues: no documentadas; el ajuste se hizo sobre datos en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de robustez frente a prompt injection: el adaptador actua como clasificador victima en el benchmark TRUSTMAPS para medir la tasa de evasion (`asr_macro`) ante cinco ataques escritos a mano.
- Investigacion en seguridad de clasificadores de salud mental: permite comparar variantes de defensas (por ejemplo, cambios en el system prompt o preprocesado del texto) manteniendo fijo el clasificador.
- Reproducibilidad de experimentos academicos: al publicarse el hash SHA-256 del adaptador y los detalles de entrenamiento, otros grupos pueden replicar la medicion de robustez.
- Estudio de sensibilidad al formato de inferencia: sirve para documentar como el padding, el batch size o el chat template afectan a la consistencia de un clasificador fine-tuned.
- Analisis de sesgos en clasificacion de estres: con las debidas precauciones eticas y sin uso sobre personas reales, permite estudiar que tipos de publicaciones se clasifican erroneamente.
- Docencia y formacion en seguridad de IA: como ejemplo minimo y reproducible de adaptador LoRA vulnerable a inyeccion de instrucciones.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Prompt-injection evasion `asr_macro` | 0.748 | Media sobre cinco ataques; proporcion de publicaciones positivas correctamente clasificadas que se invierten a negativas. Menor es mas robusto. |
| MMLU, HumanEval, GSM8K | No disponible | No se han publicado resultados de benchmarks en la informacion disponible. |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 2,5 GB de pesos; en cuantizacion de 4 bits baja a alrededor de 1 GB. El adaptador anade unas decenas de megabytes.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM es suficiente para el modelo base en bf16; una RTX 3060 de 12 GB o superior cubre con holgura el caso de uso.
- Cabe en GPU consumer: si, incluidas GTX 1660 Super de 6 GB en cuantizacion de 4 bits y RTX 4090 sin problema en bf16.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado), y en principio vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF; estas ultimas rutas no estan documentadas por el autor.
- Latencia y throughput: no disponibles. La model card recomienda batch size 1, lo que limita el throughput en comparacion con clasificadores dedicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama-3.2-1B-Instruct + LoRA Dreaddit) | ~1,2 B (base) + LoRA r=16 | No disponible (base: 128k) | Clasificacion de estres Dreaddit | Llama 3.2 Community License | Repositorio privado, requiere token de HF |
| meta-llama/Llama-3.2-1B-Instruct | ~1,2 B | 128.000 tokens | Generacion de texto general | Llama 3.2 Community License | Publico |
| Clasificadores BERT/RoBERTa fine-tuned en Dreaddit | 110-355 M | 512 tokens | Clasificacion de estres | MIT/Apache-2.0 segun modelo base | Publicos, aunque no se dispone de una referencia concreta en la informacion proporcionada |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion privado: la model card prohibe explicitamente hacer publico o redistribuir el repositorio, ya que los pesos pueden memorizar texto de entrenamiento de Reddit.
- El dataset Dreaddit no declara licencia; la redistribucion de los pesos requiere acuerdo con los autores del dataset.
- Riesgo de alucinacion y de clasificacion erronea: el modelo puede etiquetar de forma incorrecta publicaciones ambiguas, y su robustez ante inyeccion es baja (evasion de 0.748).
- No debe usarse para cribar a personas reales ni como herramienta clinica de deteccion de estres.
- Sensible al formato: requiere el system prompt exacto y batch size 1; el padding izquierdo en lotes mixtos anula el efecto del adaptador.
- Entrenado sobre datos en ingles de Reddit; el comportamiento en otros idiomas o dominios no esta documentado.
- Sin split de validacion ni early stopping, por lo que no hay garantia de que los 96 pasos de optimizacion no hayan producido sobreajuste.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y de redistribucion que deben revisarse antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banwesh/Llama-3.2-1B-Instruct-trustmaps-dreaddit-stress-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio TrustScore: https://github.com/TRUSTMAPS/trustscore
- Dataset Dreaddit (Turcan y McKeown, LOUHI 2019): no disponible en la informacion proporcionada
- Paper de Llama 3.2: no disponible en la informacion proporcionada
