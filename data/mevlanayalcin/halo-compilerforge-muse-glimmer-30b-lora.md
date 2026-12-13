# mevlanayalcin/halo-compilerforge-muse-glimmer-30b-lora

## Resumen

Halo-CompilerForge-MuseGlimmer-30B es un adaptador LoRA publicado por el usuario mevlanayalcin sobre el modelo base meta-models/Muse-Glimmer-30B, un transformer de 30.000 millones de parametros. El adaptador se ha entrenado especificamente para tareas de compiladores, representaciones intermedias (IR) y maquinas virtuales (VM), y se presenta como la entrada promovida (v10) de la pista ft-meta de la White Circle Halo Competition. El repositorio contiene unicamente los pesos del adaptador en formato safetensors (673.159.000 bytes, 2,3 GB de repo), no el modelo completo.

La propuesta tecnica combina dos etapas: un SFT con LoRA de rango 32 sobre 471 filas de datos verificados de compiladores/IR/VM y replay de recoleccion de basura, seguido de un GRPO offline con DAPO sobre 1.200 rollouts on-policy en sandbox. Las dos LoRAs se componen algebraicamente en un unico adaptador de rango exacto 48 y alpha 96. El autor reporta una mejora de +49,74 puntos porcentuales en la tasa de exito primaria sobre el modelo base en 65 tareas disjuntas de compiladores.

Su relevancia es acotada pero clara: demuestra un pipeline reproducible de post-entrenamiento (SFT + RL con recompensa verificable) sobre un modelo de 30B, con cifras de evaluacion detalladas y scripts de reproduccion. No obstante, se trata de un artefacto de competicion con licencia no declarada, sin model card de uso general y con capacidades generales muy desequilibradas (ARC al 0 %), por lo que no es apto como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Muse-Glimmer-30B) + adaptador LoRA |
| Parametros totales | 30B en el modelo base; adaptador de 673.159.000 bytes |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas sobre el modelo base Muse-Glimmer-30B. La etapa 1 es un SFT con LoRA full-linear de rango 32 y alpha 64 sobre 471 filas estrictamente disjuntas de compiladores, IR, VM y replay verificado de recoleccion de basura, con cero solapamiento de prompts y familias y un Jaccard maximo de 5-gramas de 0,0389. La etapa 2 genera 1.200 rollouts on-policy en sandbox (200 tareas de entrenamiento disjuntas x 6 generaciones), de los que 81 grupos DAPO presentan varianza no nula, y aplica GRPO offline con DAPO (beta 0,02, lr 2e-5, rango 16, alpha 32). El entrenamiento usa Halo 1.3.0 sin modificar (commit 37fee13f), con los scripts sft.py y grpo/offline.py.

La innovacion principal es la composicion algebraica de las dos LoRAs en un unico adaptador de rango exacto 32+16=48 y lora_alpha=96 mediante el script compose_lora_r48.py, lo que evita mantener dos adaptadores separados en inferencia. El autor documenta el SHA-256 del fichero de pesos para verificacion de procedencia. No se detalla la composicion del dataset de preentrenamiento del modelo base, ni si hubo RLHF/DPO adicional, ni innovaciones de atencion o decodificacion.

## Capacidades

- Generacion de codigo orientada a compiladores, IR y maquinas virtuales, con enfasis en tareas de transformacion y verificacion.
- Razonamiento de varios pasos en el dominio de compilacion (el pipeline incluye rollouts multi-paso en sandbox).
- Tool calling: el autor reporta un 100 % en la metrica Tool-Use del macro de 4 pilares.
- Matematicas: 98 % en GSM8K segun la evaluacion del autor.
- Seguimiento de instrucciones: 37,5 % en IFEval, un valor bajo que sugiere capacidad limitada fuera del dominio.
- Multilingue: no disponible; no se documentan idiomas.
- Capacidades especiales: no se documentan modos thinking, vision ni audio.

## Casos de uso

- Generacion de passes de compilador: el adaptador puede proponerse para tareas de transformacion sobre IR, donde la evaluacion del autor reporta un 57,43 % de exito primario frente al 7,69 % del base.
- Verificacion de codigo generado en pipelines de CI: el alto resultado en Tool-Use (100 %) sugiere que puede integrarse como paso de validacion con llamadas a herramientas externas.
- Reproduccion de investigacion en RL con recompensa verificable: los scripts de SFT, generacion de rollouts, GRPO offline y composicion de LoRA permiten replicar el pipeline sobre otros dominios.
- Experimentos de composicion de adaptadores: el metodo de fusion algebraica de dos LoRAs en rango 48 es reutilizable para estudiar tecnicas de merging.
- Tareas de razonamiento matematico acotado: el 98 % en GSM8K lo hace util para problemas aritmeticos de varios pasos en entornos controlados.
- Evaluacion comparativa de post-entrenamiento: sirve como referencia para medir el efecto de SFT + DAPO sobre un modelo de 30B en tareas de codigo.

## Benchmarks y rendimiento

| Metrica | Base Muse-Glimmer-30B | Stage-1 v8-clean (r=32) | Stage-2 v10 (r=48) | Delta v10 vs base |
|---|---:|---:|---:|---:|
| Pass rate primaria @1024 (65 x 3) | 7,69 % ± 0,00 % (15/195) | 56,41 % ± 1,92 % (110/195) | 57,43 % ± 0,73 % (112/195) | +49,74 pp (7,47x) |
| Pass rate secundaria @1400 (65 x 3) | no disponible | no disponible | 58,46 % ± 0,00 % (114/195, 100 % sintaxis) | no disponible |
| Macro de 4 pilares | 25,12 % | 57,31 % | 58,88 % | +33,75 pp |
| GSM8K | no disponible | no disponible | 98 % | no disponible |
| IFEval | no disponible | no disponible | 37,5 % | no disponible |
| Tool-Use | no disponible | no disponible | 100 % | no disponible |
| ARC | no disponible | no disponible | 0 % | no disponible |

El autor afirma que el resultado secundario @1400 empata con GLM-5.4 (58,46 %). No se aportan resultados de MMLU ni HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 30B en precision completa requiere del orden de 60 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 15-18 GB, pero estos calculos no los aporta el autor.
- GPU recomendadas: el autor menciona entrenamiento en H200 SXM; no se documentan GPU de inferencia.
- Cabe en GPU de consumo: no confirmado; dependeria de la cuantizacion del modelo base, que no se detalla.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con transformers + peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate compiladores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-CompilerForge-MuseGlimmer-30B v10 | 30B (base) + LoRA r=48 | no disponible | 57,43 % @1024 / 58,46 % @1400 | no disponible | Hugging Face (adaptador) |
| Muse-Glimmer-30B (base) | 30B | no disponible | 7,69 % @1024 | no disponible | Hugging Face |
| GLM-5.4 | no disponible | no disponible | 58,46 % @1400 | no disponible | no disponible |

La comparativa se limita a los datos que aporta el autor; no hay informacion suficiente para comparar con otros adaptadores de la misma competicion ni con modelos generales de 30B.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Capacidad general desequilibrada: ARC al 0 % e IFEval al 37,5 % indican un ajuste muy agresivo al dominio de compiladores en detrimento de habilidades generales.
- Riesgo de alucinacion en codigo fuera del dominio entrenado: el adaptador no ha sido evaluado en tareas generales de programacion.
- Idiomas no documentados: no hay garantia de comportamiento en castellano ni en otros idiomas.
- Contexto no documentado: se desconoce la ventana maxima soportada, lo que impide planificar su uso en tareas de contexto largo.
- Artefacto de competicion: 27 descargas y 0 likes; sin validacion independiente de las cifras reportadas.
- Dependencia del modelo base: requiere descargar Muse-Glimmer-30B, cuyos terminos y disponibilidad no se detallan en esta ficha.
- Reproducibilidad parcial: los scripts referencian rutas internas del autor (competition/ft_meta/) y checkpoints no publicados en el repo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mevlanayalcin/halo-compilerforge-muse-glimmer-30b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/mevlanayalcin/halo-compilerforge-muse-glimmer-30b-dataset
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio Halo (referenciado en la model card, commit 37fee13fca39a47b7ee4d3b357ec468f66b514ff): no disponible como URL directa en la informacion proporcionada
