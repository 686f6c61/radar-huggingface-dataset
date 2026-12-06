# Aiglatson/Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA

## Resumen

Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario Aiglatson sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Su objetivo no es mejorar capacidades generales del modelo, sino modificar el estilo de escritura en chino para reducir el tono plantillado y "muerto" que el autor denomina *Sirenwenfeng*, orientandolo hacia narrativa creativa y roleplay (RP) de tono adulto. Se distribuye tanto en formato PEFT Safetensors como en GGUF LoRA para su uso directo en llama.cpp y KoboldCpp.

El adaptador es extremadamente ligero: entrena unicamente 9.830.400 parametros sobre un total de 55.529.862.273 del modelo base, es decir, un 0,0177%. Solo se ajustan las proyecciones `gate_proj`, `up_proj` y `down_proj` del `shared_expert` del MLP en 40 capas (120 modulos en total), quedando congelados los 30 niveles de atencion lineal GDN, los 10 niveles de atencion QSA y los 256 expertos enrutados.

El interes practico reside en que demuestra una estrategia de personalizacion de estilo sobre un modelo MoE grande con un coste de entrenamiento minimo y una penalizacion de velocidad en inferencia de apenas un 5,5% (72,8 t/s frente a 77,1 t/s en llama.cpp). No obstante, es un adaptador de nicho, con licencia Apache 2.0 pero contenido marcado como NSFW y sin benchmarks publicados de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen4-35B-A3B con arquitectura MoE y atencion hibrida GDN/QSA |
| Parametros totales | 9.830.400 parametros entrenables en el adaptador; 55.529.862.273 en el modelo base |
| Parametros activos | No disponible (el adaptador no especifica el reparto de expertos activos del base; el nombre A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | El adaptador se ofrece en F32 (GGUF) y Safetensors; compatible con bases GGUF cuantizadas del modelo base (Q4_K_M citado como ejemplo) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE con dos tipos de atencion: 30 capas de atencion lineal GDN y 10 capas de atencion QSA, con 256 expertos enrutados mas un `shared_expert` por bloque MLP. El LoRA congela integramente la atencion y los expertos enrutados, y solo modifica las tres proyecciones del experto compartido en 40 capas. Los hiperparametros son `r = 32`, `alpha = 64`, `dropout = 0.05`, con 120 modulos adaptados.

El entrenamiento se realizo en dos etapas sobre el modelo base cargado en FP8 nativo (no QLoRA de 4 bits). La primera, un SFT suave con `completion_only_loss=True`, `lr = 4e-5`, que convergio a `loss ≈ 2,23` con `grad_norm` entre 0,52 y 0,61. La segunda, un RPO (variante de optimizacion por preferencias) on-policy anclado, con `lr = 1,5e-5`, `beta = 0,15` y pesos `sigmoid + sft` de 1,0 : 0,20. El corpus fue privado, compuesto por varios cientos de dialogos multi-turno en chino de narrativa y roleplay, con pares de preferencia construidos a partir de muestras negativas generadas por el propio modelo base sobre los mismos temas y una relacion de longitud positivo/negativo de 1,07 : 1 para controlar el sesgo de longitud. Las metricas de RPO reportadas alcanzan `rewards/accuracies = 1.000`, margenes que suben de +5,35 (step 10) a +15,52 (step 35), `mean_token_acc` maximo del 55,61% y entropia estable entre 1,55 y 1,66.

## Capacidades

- Generacion de texto narrativo en chino con estilo menos plantillado y mas natural para ficcion y roleplay.
- Roleplay multi-turno con personajes, tarjetas de personaje y libros de ambientacion (lorebooks).
- Escritura creativa de tono adulto (contenido NSFW declarado por el autor).
- Modo de razonamiento del modelo base, activable o desactivable; el autor recomienda `--no-reasoning-preserve` o `--reasoning-effort low` cuando se activa.
- Compatibilidad con llama.cpp, KoboldCpp y el ecosistema SillyTavern mediante GGUF LoRA.
- Carga y fusion via PEFT/transformers con el modelo base en BF16 o FP8.
- No esta orientado ni probado para codigo, matematicas o tool calling estructurado; el autor recomienda desmontar el LoRA o bajar el `scale` para esas tareas.

## Casos de uso

- Roleplay conversacional con personajes: el adaptador reduce el tono de asistente y acerca el registro al de narrativa humana, lo que mejora la inmersion en sesiones multi-turno con tarjetas de personaje y lorebooks.
- Escritura de ficcion por capitulos: con `scale` en 0,75 y temperatura 0,9, el modelo mantiene coherencia en textos largos y evita la repeticion gracias a la configuracion DRY recomendada.
- Prototipado de narrativa interactiva: integrable en llama.cpp o KoboldCpp para motores de historias ramificadas donde el estilo es mas importante que la precision factual.
- Personalizacion de estilo sobre un MoE grande con coste minimo: sirve como referencia tecnica para quien quiera adaptar el tono de Qwen4-35B-A3B sin reentrenar el modelo completo, ajustando solo el 0,0177% de los parametros.
- Investigacion sobre RPO on-policy: el repositorio documenta la trayectoria de convergencia (margenes, entropia, precision de tokens) y puede usarse como caso de estudio de optimizacion por preferencias con anclaje SFT.
- Despliegue local en equipos de gama alta: al ser un LoRA de 37,5 MiB sobre una base GGUF cuantizada, permite probar variantes de estilo sin duplicar el peso del modelo en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son de ingenieria interna: velocidad de decodificacion en llama.cpp de 72,8 t/s con el LoRA montado frente a 77,1 t/s sin el (−5,5%), y 0 repeticiones en 20 muestreos largos con `scale` entre 0,50 y 1,00 y DRY = 0,8.

## Requisitos de hardware

- El adaptador en si ocupa 37,5 MiB, por lo que el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del base (el autor cita Q4_K_M como ejemplo de uso).
- GPU recomendadas: no disponibles en la informacion proporcionada; un MoE de 35B totales con ~3B activos suele requerir GPUs de 24 GB o mas en cuantizaciones bajas, pero no hay dato confirmado.
- Cabe en GPU de consumo: no confirmado; depende de la cuantizacion del base y del offload.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`), KoboldCpp, y PEFT + transformers en Python.
- Latencia y throughput: 72,8 t/s en llama.cpp con el LoRA montado (medicion local del autor, hardware no especificado).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de estilo para roleplay en chino sobre Qwen4) ni datos de benchmarks que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El autor advierte que el efecto es subjetivo y depende del prompt de sistema, la tarjeta de personaje, el lorebook, los parametros de muestreo y la cuantizacion del base.
- Solo se ajusta el `shared_expert` (0,0177% de parametros); los 8 expertos enrutados activos no se entrenaron, por lo que en algunos contextos se filtra el estilo original del base.
- No esta probado para codigo, matematicas ni tool calling estructurado; para esas tareas conviene desmontar el LoRA o bajar el `scale`.
- Contenido marcado como NSFW y not-for-all-audiences: requiere cumplir la legislacion y las normas de la plataforma donde se use.
- Solo se distribuyen pesos; no hay datos de entrenamiento ni registros de conversaciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; el corpus es privado y de preferencia personal del autor.
- Limitaciones de idioma: declarado unicamente para chino (zh); no se garantiza comportamiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a restricciones legales segun jurisdiccion.
- En Windows, `llama-server` puede fallar al parsear `--lora-scaled` por el caracter `:` de la letra de unidad; el autor documenta dos soluciones (usar `--lora` con escala 1.0 o cambiar de directorio y usar rutas relativas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aiglatson/Qwen4-35B-A3B-Anti-Sirenwenfeng-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- llama.cpp: https://github.com/ggml-org/llama.cpp
- KoboldCpp: https://github.com/LostRuins/koboldcpp
- PEFT: https://github.com/huggingface/peft
