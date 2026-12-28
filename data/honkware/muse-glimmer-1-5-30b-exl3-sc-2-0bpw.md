# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw

## Resumen
Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw es una cuantizacion EXL3-SC (self-calibrated) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, generada por Honkware con su herramienta pack-llama. Aplica una asignacion de bits sensible a la sensibilidad y una calibracion sobre las propias salidas del modelo, reduciendo el peso a 2,0 bits por peso (formato H4) en 11,4 GB de repositorio. Segun la model card, el footprint de inferencia es de aproximadamente 6,7 GiB de VRAM.

El modelo base es de tipo vision-lenguaje (pipeline image-text-to-text) y esta pensado para tareas conversacionales y de razonamiento multimodal. Esta cuantizacion concreta es relevante porque permite ejecutar un modelo de gama alta en GPUs de consumo con poca memoria, a costa de una degradacion medible en perplejidad (PPL +18,47 % frente a la referencia BF16 en wiki2). La licencia Apache-2.0 facilita su uso y redistribucion.

Esta ficha se centra en la cuantizacion publicada por Honkware, no en el modelo original de meta-models, cuyos datos de entrenamiento, arquitectura interna y capacidades no se detalla en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); arquitectura interna del modelo base no disponible |
| Parametros totales | 5.683.296.640 segun metadatos del Hub; el nombre indica base de 30B, discrepancia no aclarada |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC a 2,0 bpw (formato H4); variantes hermanas a 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato exllamav3 (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento
Se trata de una cuantizacion post-entrenamiento del modelo Muse-Glimmer-1.5-30B. El proceso utiliza pack-llama con asignacion de bits sensible a la sensibilidad y calibracion auto-generada (self-calibrated): los datos de calibracion provienen de las propias salidas del modelo, no de un corpus generico. El resultado son pesos EXL3 empaquetados a 2,0 bits por peso en formato H4.

La model card documenta evaluaciones con ExLlamaV3 qbench frente a la referencia BF16 (wiki2 32x2048 untemplated PPL 6,56; self-gen PPL 1,55). Para este build de 2,0 bpw se reporta KL 0,2161 y PPL 7,78 (+18,47 %) en dominio general, y KL 0,1855 y PPL 1,86 (+20,00 %) en dominio propio. No se disponen de datos sobre numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion del modelo base.

## Capacidades
- Generacion de texto y conversacion multi-turno en el modelo base.
- Capacidades de vision: pipeline image-text-to-text (entrada de imagen y texto).
- Razonamiento visual y descripcion de imagenes (implícito en el pipeline declarado).
- Compatibilidad con decodificacion especulativa mediante los borradores DFlash-2 de Honkware en ExLlamaV3 >= 1.7.6 o TabbyAPI.
- Soporte de cuantizacion calibrada sobre dominios propios del modelo (self-gen).
- No se documentan tool calling, function calling, soporte de agentes ni capacidades de audio en la informacion disponible.

## Casos de uso
- Asistente visual conversacional en local: con ~6,7 GiB de VRAM de footprint, puede desplegarse en GPUs de consumo para preguntas y respuestas sobre imagenes en aplicaciones de escritorio.
- Prototipado de pipelines image-text-to-text: util para validar flujos de extraccion de informacion de imagenes (por ejemplo, descripcion de capturas o documentos) antes de pasar a un modelo mayor.
- Inferencia acelerada con decodificacion especulativa: emparejado con un borrador DFlash-2 (1,3-1,6 GB, factor tau aprox. 4,1) para aumentar el throughput en ExLlamaV3 o TabbyAPI.
- Evaluacion de calidad de cuantizacion: la tabla de KL y PPL por bpw permite comparar builds (2,0 a 6,0 bpw) y elegir el equilibrio memoria/calidad en un entorno de investigacion.
- Servicios de bajo presupuesto en GPU unica: el formato EXL3 permite servir el modelo en una sola tarjeta con memoria limitada, reduciendo costes frente a la referencia BF16.
- Investigacion sobre calibracion self-generated: el build sirve como caso de estudio para medir el impacto de calibradores propios frente a calibradores generales (coleccion Standard EXL3).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Build | Footprint | General KL (wiki2) | General PPL (Δ) | In-domain KL (self-gen) | In-domain PPL (Δ) |
|---|---|---|---|---|---|
| SC 2.0 bpw (este) | 11,4 GB / 6,7 GiB VRAM | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2.5 bpw | 13,1 GB / 8,3 GiB VRAM | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3.0 bpw | 14,6 GB / 9,7 GiB VRAM | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3.5 bpw | 16,2 GB / 11,2 GiB VRAM | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4.0 bpw | 17,8 GB / 12,7 GiB VRAM | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5.0 bpw | 20,9 GB / 15,6 GiB VRAM | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6.0 bpw | 24,1 GB / 18,5 GiB VRAM | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Referencia BF16: wiki2 PPL 6,56; self-gen PPL 1,55. Evaluado con ExLlamaV3 qbench.

## Requisitos de hardware
- VRAM estimada: 6,7 GiB segun la model card para este build de 2,0 bpw; el repositorio ocupa 11,4 GB en disco.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM util para inferencia (el modelo cabe en GPUs de consumo, aunque no se especifican modelos concretos).
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM; el resto de builds requieren 8,3 a 18,5 GiB.
- Opciones de despliegue: ExLlamaV3 (libreria nativa) y TabbyAPI; los borradores DFlash-2 requieren ExLlamaV3 >= 1.7.6.
- Latencia y throughput: no disponibles cifras absolutas; con un borrador DFlash-2 se reporta un factor tau de 4,12 (100,1 % de BF16) a 3,0 bpw y 4,11 (99,9 %) a 4,0 bpw en modo greedy.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Muse-Glimmer-1.5-30B EXL3-SC 2.0 bpw) | 5,68B segun Hub | no disponible | EXL3-SC, 2,0 bpw, 11,4 GB | Apache-2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B (base meta-models) | Indica 30B | no disponible | BF16, safetensors | no disponible en esta ficha | Hugging Face |
| Mismo modelo, EXL3-SC 4.0 bpw | Igual | no disponible | EXL3-SC, 4,0 bpw, 17,8 GB | Apache-2.0 | Hugging Face (Honkware) |
| Mismo modelo, EXL3-SC 6.0 bpw | Igual | no disponible | EXL3-SC, 6,0 bpw, 24,1 GB | Apache-2.0 | Hugging Face (Honkware) |

No hay datos publicados en la informacion disponible para comparar con modelos de terceros.

## Limitaciones y advertencias
- La cuantizacion a 2,0 bpw introduce una degradacion notable: KL 0,2161 y +18,47 % de PPL frente a BF16 en dominio general, lo que puede aumentar errores y alucinaciones.
- La discrepancia entre el nombre comercial (30B) y los parametros declarados en el Hub (5,68B) debe verificarse antes de dimensionar despliegues.
- No hay informacion sobre sesgos, longitud de contexto ni idiomas soportados.
- El formato EXL3 solo es utilizable con ExLlamaV3 (y TabbyAPI); no es compatible con vLLM, llama.cpp u Ollama.
- El campo inference: false en la model card indica que el modelo no esta pensado para inferencia directa sin el motor adecuado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base de meta-models, no indicadas en esta informacion.
- No se reportan benchmarks de tareas, por lo que el rendimiento real en codigo, matematicas o vision no esta verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Repositorio pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de variantes EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Standard EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Borrador DFlash-2 2.8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Borrador DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Borrador DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
