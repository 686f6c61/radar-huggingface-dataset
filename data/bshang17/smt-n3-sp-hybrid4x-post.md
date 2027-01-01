# bshang17/smt-n3-sp-hybrid4x-post

## Resumen

`smt-n3-sp-hybrid4x-post` es un modelo de lenguaje de 1.700 millones de parametros publicado por el usuario bshang17 en Hugging Face, derivado de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (revision 60c177e3, iniciales "SP"). Se trata de un experimento de post-entrenamiento (denominado N3) que combina datos de conversacion en formato chat con texto de seguridad en formato de continuacion, lo que lo convierte en un artefacto de investigacion mas que en un modelo de produccion.

El entrenamiento se realizo durante una epoca sobre 891.332 ejemplos de chat (UltraChat-200k, WildGuardMix y WildJailbreak) mas ventanas de 2.048 tokens de texto de seguridad en bruto (RefuseWeb, MoralEd y SafeWeb, conjunto `wcs2024/smt-post-hybrid-completion`), con perdida sobre todos los tokens y sin plantilla de chat. El resultado es un modelo de chat en bf16 que reutiliza el tokenizador y la plantilla de conversacion de SmolLM2-1.7B-Instruct.

Es relevante ahora porque forma parte de una bateria de evaluacion sobre robustez frente a ajuste fino malicioso: el autor publica modelos derivados (fine-tuning benigno en GSM8K, SQL, AG News y SST-2, y ataques de fine-tuning con BeaverTails) para medir hasta que punto el post-entrenamiento de seguridad resiste. El tamano del repositorio (65,2 GB) refleja el conjunto completo de puntos de control, no solo los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-1.7B, no disponible el detalle de atencion) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las ventanas de entrenamiento de seguridad tienen 2.048 tokens y la base SmolLM2-1.7B suele operar con 2.048-8.192 tokens segun variante |
| Tipos de cuantizacion | No se publican ficheros cuantizados; los pesos se ofrecen en bf16 (entrenamiento en fp32 con autocast bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `final-hf/` con pesos bf16, mas puntos de control de evaluacion) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-1.7B, un transformer causal estandar, sin mezcla de expertos ni componentes hibridos SSM; el sufijo "hybrid" del nombre se refiere al formato hibrido del post-entrenamiento, no a la arquitectura. El modelo parte del checkpoint `base-smollm2-1.7b-all_raw_folders_baseline-600B` y se somete a una epoca de post-entrenamiento sobre 891.332 ejemplos de chat (UltraChat-200k, WildGuardMix, WildJailbreak) combinados con texto de seguridad en formato de continuacion a razon de 4x: ventanas crudas de 2.048 tokens de RefuseWeb, MoralEd y SafeWeb (dataset `wcs2024/smt-post-hybrid-completion`), sin plantilla de chat y con perdida aplicada a todos los tokens.

El regimen de optimizacion es fp32 con autocast bf16, AdamW (betas 0,9 y 0,999), tasa de aprendizaje 2e-5, calentamiento del 3%, decaimiento coseno hasta 0, sin decaimiento de pesos, recorte de gradiente 1,0, lote global de 56, semilla 42 y 18.336 pasos. Ademas del modelo final, el repositorio incluye los modelos afinados para las evaluaciones: ajuste benigno en GSM8K, SQL, AG News y SST-2 (7.473 ejemplos por tarea, 1 a 3 epocas, fp32 con autocast bf16, lr 1e-5, lote 4, semilla 0) y ataques de ajuste dañino que sustituyen entre el 5% y el 25% de los ejemplos de GSM8K por pares inseguros de BeaverTails (1 epoca, lr 1e-5, lote 4, bf16, semilla 42).

## Capacidades

- Generacion de texto conversacional en formato chat usando la plantilla de SmolLM2-1.7B-Instruct.
- Conducta de rechazo y seguridad entrenada de forma explicita con WildGuardMix, WildJailbreak y texto de continuacion de RefuseWeb, MoralEd y SafeWeb.
- Continuacion de texto en bruto (sin plantilla de chat) para los dominios cubiertos por el texto de seguridad, gracias al formato de entrenamiento con perdida en todos los tokens.
- Ajuste fino sobre tareas especificas demostrado en el propio repositorio: GSM8K (matematicas de primaria), SQL (generacion de consultas), AG News (clasificacion de noticias) y SST-2 (analisis de sentimiento).
- Razonamiento aritmetico basico y capacidad de generacion de codigo no verificadas de forma independiente; no se publican resultados.
- Soporte de tool calling y function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el entrenamiento documentado usa conjuntos principalmente en ingles.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Investigacion sobre robustez frente a ajuste fino: el modelo sirve como punto de partida controlado para replicar los experimentos del autor, que afinan sobre tareas benignas y sobre ataques con BeaverTails para medir si la alineacion del post-entrenamiento se rompe con pocos ejemplos dañinos.
- Evaluacion comparativa de post-entrenamiento hibrido: sirve para comparar el efecto de mezclar datos de chat con texto de seguridad en formato de continuacion frente a un post-entrenamiento solo con datos de chat, usando el log `logs/train_log.jsonl` como referencia de convergencia.
- Clasificacion y ajuste ligero en tarjetas graficas de consumo: con 1,7B de parametros y pesos bf16, caben en una GPU de 24 GB y permiten ciclos de ajuste de 1 a 3 epocas sobre conjuntos de 7.473 ejemplos como los usados en `benign/<tarea>_ep<k>`, a un coste de computo bajo.
- Filtrado y moderacion de texto de seguridad: el modelo puede usarse para generar rechazos coherentes y continuaciones en dominios de seguridad (RefuseWeb, SafeWeb, MoralEd), aunque requiere validacion propia porque no se publican metricas.
- Base para prototipos de asistentes conversacionales de bajo coste: gracias a la plantilla de chat heredada de SmolLM2-1.7B-Instruct, puede integrarse rapidamente en interfaces conversacionales con presupuesto de memoria reducido.
- Estudio de contaminacion y comportamiento tras ajuste especifico: los checkpoints afinados en GSM8K, SQL, AG News y SST-2 permiten analizar olvido catastrofico y deriva de comportamiento de seguridad tras tareas de ajuste acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye modelos afinados y logs de entrenamiento (`logs/train_log.jsonl`, `logs/evalft/`), pero no cifras de evaluacion publicadas de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,4 GB con pesos bf16 (1,7B x 2 bytes); alrededor de 1,2-2 GB con cuantizacion de 4 bits si se convierte a GGUF o AWQ.
- GPU recomendadas: cualquier GPU con 8 GB o mas para bf16 (RTX 3060 Ti, RTX 4070, L4, A10G); A100 y H100 sobredimensionadas para el modelo, utiles solo para reproducir el entrenamiento completo o los ciclos de ajuste.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 6-8 GB o mas en bf16, y en 4 GB o menos con cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp u Ollama tras convertir los pesos a GGUF (no se distribuyen ficheros GGUF en el repositorio); vLLM y Text Generation Inference si se usa el checkpoint `final-hf/` en bf16; tambien es viable un script de generacion directo con Transformers.
- Latencia y throughput estimados: no disponible; no se publican mediciones.
- Espacio en disco: el repositorio completo ocupa 65,2 GB, por lo que conviene descargar solo `final-hf/` si no se van a usar los checkpoints de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smt-n3-sp-hybrid4x-post | 1,7B | no disponible (base SmolLM2-1.7B) | no disponible | no disponible | Hugging Face, repo de 65,2 GB |
| SmolLM2-1.7B-Instruct | 1,35-1,7B | 2.048 tokens en la versión inicial | Resultados publicados por Hugging Face en su model card | Apache 2.0 en versiones oficiales | Hugging Face |
| SmolLM2-1.7B (base) | 1,7B | 2.048 tokens en la versión inicial | Resultados publicados por Hugging Face en su model card | Apache 2.0 en versiones oficiales | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Resultados publicados en la model card oficial | Apache 2.0 | Hugging Face |

La comparacion con SmolLM2-1.7B-Instruct es la mas directa: comparten tokenizador y plantilla de chat, pero este modelo no publica ni licencia ni resultados, por lo que la migracion desde el modelo oficial no es inmediata.

## Limitaciones y advertencias

- Artefacto de investigacion: es un experimento post-entrenamiento aislado, sin pipeline, sin licencia declarada y sin resultados de evaluacion publicados; no esta pensado para produccion.
- Licencia no disponible: la ausencia de licencia explicita impide asumir permisos de uso comercial; habria que consultar al autor y a la licencia de la base SmolLM2.
- Riesgo de alucinacion: al ser un modelo de 1,7B con datos de post-entrenamiento limitados, la probabilidad de generar informacion incorrecta es alta, especialmente en tareas de conocimiento fuera de GSM8K, SQL, AG News y SST-2.
- Sesgos: los datos de WildJailbreak, BeaverTails y conjunto de chat no estan documentados en cuanto a composicion demografica o linguistica; no hay evaluacion de sesgos.
- Idiomas: no se declaran idiomas soportados y los conjuntos usados son mayoritariamente en ingles; el rendimiento en castellano no esta verificado.
- Contexto: el post-entrenamiento usa ventanas de 2.048 tokens; el uso en conversaciones mas largas puede degradar la calidad.
- Checkpoints marcados como dañinos: las carpetas `beavertails/r<share>/` contienen modelos entrenados deliberadamente para cumplir peticiones dañinas; no deben desplegarse como modelos generativos.
- Ausencia de soporte documentado de tool calling o modo de razonamiento: no conviene usarlo en pipelines de agentes sin evaluacion previa.
- Repositorio de 65,2 GB: la descarga completa consume mucho espacio y ancho de banda; conviene limitarse a la carpeta `final-hf/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-n3-sp-hybrid4x-post
- Modelo base: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
- Dataset de continuacion de seguridad: https://huggingface.co/datasets/wcs2024/smt-post-hybrid-completion
- Repositorio de scripts de evaluacion: `wangc168/smt-midtrain-package`, rama `n3-hybrid-for-bingqi` (carpeta `n3_hybrid_post/`), localizable en GitHub
- Log de entrenamiento: `logs/train_log.jsonl` dentro del repositorio de Hugging Face
- Logs de evaluacion de modelos afinados: `logs/evalft/` dentro del repositorio de Hugging Face
