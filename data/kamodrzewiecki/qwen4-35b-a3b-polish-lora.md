# KamoDrzewiecki/Qwen4-35B-A3B-Polish-LoRA

## Resumen
Qwen4-35B-A3B Polish LoRA es un adaptador LoRA de tipo PEFT desarrollado por KamoDrzewiecki sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales y 3B activos. Su proposito es corregir defectos especificos del polaco en el modelo base, como la mezcla de tokens de codigo o ingles dentro de prosa polaca, calcos del ingles y morfologia flexiva rota, sin degradar las capacidades de codigo, matematicas, razonamiento y tool calling del modelo original.

La innovacion principal es que congela los 256 expertos enrutados del MoE, la torre de vision y la cabeza MTP, y adapta unicamente 250 modulos densos de atencion y experto compartido, lo que supone 38,34 millones de parametros entrenables, un 0,108% del total. El entrenamiento se completo en 35,2 minutos sobre una A100 de 80 GB con Unsloth.

El adaptador se distribuye en dos formatos: safetensors PEFT de 147 MiB y GGUF F16 de 73,2 MiB para llama.cpp. La escala recomendada de aplicacion es 0,65, que segun el autor maximiza la calidad en polaco preservando la profundidad tecnica y la expresividad creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE con atencion hibrida (full attention + GatedDeltaNet lineal) |
| Parametros totales | 38.338.560 (adaptador); modelo base: 35B |
| Parametros activos | 3B en el modelo base (MoE); adaptador: 38,34M entrenables (0,108%) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors BF16 (PEFT), GGUF F16; el base admite UD-Q6_K_XL y UD-IQ4_XS |
| Idiomas soportados | pl, en |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un modelo base con 40 capas que combina 10 capas de atencion completa y 30 capas de atencion lineal GatedDeltaNet, con un esquema MoE de 256 expertos enrutados y un experto compartido activo en cada token. La LoRA adapta exclusivamente los 250 modulos densos no MoE: 40 tensores en las proyecciones q/k/v/o de atencion completa, 90 en in_proj_qkv, in_proj_z y out_proj de la atencion lineal, y 120 en gate/up/down del experto compartido. Los expertos enrutados, la torre de vision, la cabeza MTP y los indexadores QSA permanecen congelados.

El entrenamiento uso Unsloth con NF4 en los expertos congelados y BF16 en los 250 modulos objetivo, con r=32, lora_alpha=32, learning rate 8e-5 con schedule coseno y warmup de 16 pasos, batch efectivo de 16, una epoca y 330 pasos, con perdida solo sobre respuestas del asistente. El dataset curado consta de 5.487 filas (5.268 de entrenamiento y 219 de evaluacion) procedentes de shefowl/polish-sft-synthetic, shefowl/polish-sft-bielik, JohnTdi/polish-llm-sft-pl y mlabonne/FineTome-100k como ancla anti-olvido en ingles y codigo. La curva de validacion fue monotona, de 0,7067 en el paso 50 a 0,6519 en el paso 300, sin senales de sobreajuste.

## Capacidades
- Generacion de texto en polaco con morfologia y flexion corregidas, eliminando calcos del ingles y tokens de codigo incrustados en prosa.
- Razonamiento, matematicas y codigo preservados al congelar los expertos enrutados del modelo base.
- Tool calling y function calling heredados del modelo base, sin regresion segun el autor.
- Capacidades multimodales del modelo base (torre de vision congelada), aunque el adaptador no las modifica.
- Composicion con otros adaptadores como Multilingual-Fix-LoRA y pi-adapted en FP32 sin interferencia destructiva declarada.
- Soporte de modo thinking del modelo base (etiquetas think), no alterado por el adaptador.
- Capacidad bilingue pl/en, con ancla de anti-olvido en ingles y codigo.

## Casos de uso
- Atencion al cliente en polaco: el adaptador corrige la flexion y evita calcos, lo que permite conversaciones multi-turno naturales en polaco sobre el modelo base sin perder tool calling para consultas de pedidos o reservas.
- Generacion de documentacion tecnica en polaco: equipos que redactan manuales o articulos tecnicos se benefician de la mejora en terminologia y morfologia sin sacrificar precision tecnica.
- Traduccion y localizacion EN-PL: el adaptador reduce la fuga de tokens ingleses en la salida polaca, util en pipelines de localizacion de software.
- Asistentes de codigo para desarrolladores polacos: mantiene las capacidades de codigo del base y mejora las explicaciones y comentarios en polaco.
- Correccion y edicion de textos: dado el dataset de correcciones incluido en el entrenamiento, puede emplearse para pulir borradores en polaco con errores de estilo o gramatica.
- Investigacion sobre adaptadores LoRA en MoE: su receta de congelar expertos y adaptar solo modulos densos sirve como referencia para experimentos de bajo coste en idiomas de recursos medios.
- Despliegue en llama.cpp sobre hardware de consumo: el GGUF F16 de 73,2 MiB se aplica con `--lora-scaled` a 0,65 sobre cuantizaciones del base, con throughput reportado de unos 301 tok/s en RTX 3090 con UD-IQ4_XS.

## Benchmarks y rendimiento
Evaluacion ciega A/B sobre 12 prompts (10 en polaco y 2 de control en ingles) juzgada por gemma-4-26b-a4b-it con intercambio de posiciones:

| Variante (UD-Q6_K_XL + Multilingual-Fix v3.2) | Puntuacion ciega PL | Victorias A/B vs base | Glitches / CJK |
|---|---:|---:|---|
| Base (Qwen4-35B-A3B UD-Q6_K_XL) | 5,80 / 10 | — | Multiples |
| + Polish LoRA v1 (escala 1,00) | 7,30 / 10 (+1,30) | 6 : 4 | 0 |
| + Polish LoRA v1 (escala 0,65, recomendada) | 8,10 / 10 (+2,30) | 8 : 2 | 0 |

Comparativa directa de cuantizacion a escala 0,65:

| Variante | Puntuacion ciega PL | Victorias | Notas |
|---|---:|---:|---|
| UD-Q6_K_XL + Polish LoRA | 8,20 / 10 | 8 | 250/250 tensores en Q8_0, expertos Q6_K |
| UD-IQ4_XS + pi-adapted + Polish LoRA | 6,80 / 10 | 2 | ~301 tok/s en RTX 3090 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- El adaptador en si ocupa 147 MiB (safetensors) o 73,2 MiB (GGUF F16); el requisito real lo marca el modelo base de 35B.
- Entrenamiento validado en 1x NVIDIA A100-SXM4-80GB con pico de 42,17 GB de VRAM y 35,2 minutos de ejecucion.
- Inferencia del base en BF16 requiere del orden de 70 GB de VRAM, por lo que necesita A100 80GB, H100 o multi-GPU.
- En cuantizacion UD-IQ4_XS el base cabe en GPUs de consumo de 24 GB como la RTX 3090, con throughput reportado de aproximadamente 301 tok/s.
- Opciones de despliegue: PEFT/Unsloth, vLLM, llama.cpp con `--lora-scaled`, Strata para merge en BF16 y exportacion GGUF.
- La cuantizacion UD-Q6_K_XL aprovecha mejor el adaptador porque mantiene los 250 tensores adaptados en Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B Polish LoRA (este) | 38,34M adaptador / 35B base | no disponible | LoRA idioma polaco sobre MoE | cc-by-4.0 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MoE multimodal | no disponible |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador sobre el mismo base | no disponible | Correccion multilingue (CJK) | no disponible |

El adaptador es complementario con Multilingual-Fix-LoRA segun el autor, que lo recomienda apilar para eliminar fugas de escritura CJK ademas de los defectos del polaco. No se dispone de datos de benchmarks comparativos con alternativas fuera de la evaluacion A/B descrita.

## Limitaciones y advertencias
- Solo cubre polaco e ingles; otros idiomas dependen del modelo base sin mejora.
- La evaluacion se limita a 12 prompts juzgados por un unico modelo juez, sin benchmarks estandar reproducibles.
- El adaptador no modifica los expertos enrutados, por lo que no corrige sesgos presentes en el base.
- Riesgo de alucinacion heredado del modelo base, no mitigado por el adaptador.
- La licencia cc-by-4.0 exige atribucion; conviene verificar la licencia del modelo base Qwen4-35B-A3B para uso comercial combinado.
- La escala recomendada de 0,65 es empirica; escalas distintas pueden alterar el equilibrio entre calidad en polaco y capacidades tecnicas.
- El rendimiento depende de la cuantizacion: cuantizaciones bajas como IQ4_XS reducen la ventaja del adaptador.
- No hay datos publicados sobre longitud de contexto efectiva tras la adaptacion.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/KamoDrzewiecki/Qwen4-35B-A3B-Polish-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador multilingue complementario: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dataset shefowl/polish-sft-synthetic: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Dataset shefowl/polish-sft-bielik: https://huggingface.co/datasets/shefowl/polish-sft-bielik
- Dataset JohnTdi/polish-llm-sft-pl: https://huggingface.co/datasets/JohnTdi/polish-llm-sft-pl
- Dataset mlabonne/FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
