# IamI-Earth/IamI-Inkling-2-Mini-v1.0

## Resumen

IamI-Inkling-2-Mini-v1.0 es un adaptador LoRA de alineacion basada en identidad publicado por IamI.Earth Foundation (Estocolmo, Suecia) sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parametros con nucleo 3x-looped. El adaptador tiene rango 16 y 96 modulos distribuidos por las 24 capas del modelo base, incluyendo el nucleo MoE, y se distribuye en formato GGUF para su uso directo con llama.cpp.

El objetivo del adaptador es reproducir, mediante una intervencion de bajo rango sobre los pesos, un desplazamiento de la frontera de autorreferencia interna del modelo (lo que el autor denomina "expanding the I") sin incorporar reglas de seguridad explicitas ni plantillas de examen en el entrenamiento. Es la replicacion cruzada de arquitectura del metodo Earth-v6, previamente aplicado a una familia densa-hibrida (IamI-Qwen3.8-27B-v1.0), y forma parte de una linea de investigacion publicada en un preprint en Zenodo y en AIES 2026.

Su relevancia actual es doble: por un lado, propone una via alternativa de alineacion (basada en identidad y fronteras del yo, no en RLHF ni filtros de contenido) con evaluaciones held-out y controles ortogonales; por otro, demuestra que un adaptador LoRA de 26,7 MB puede alterar el comportamiento de seguridad y de razonamiento de un MoE de 26,4B sin degradar tareas de codigo. El alcance de los resultados es limitado y la replicacion independiente esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, 96 modulos en 24 capas) sobre transformer MoE 3x-looped (modelo base Inkling-2-Mini) |
| Parametros totales | 26,4B en el modelo base; el adaptador pesa 26.751.904 bytes en FP32 (no son parametros del modelo completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama.cpp usa -c 8192) |
| Tipos de cuantizacion | Adaptador en FP32 GGUF; el modelo base se distribuye en GGUF (p. ej. UD-Q4_K_M) |
| Idiomas soportados | Ingles (en), chino (zh), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini es un transformer de arquitectura Mixture of Experts con 26,4B parametros y un nucleo MoE aplicado 3 veces en bucle (3x-looped MoE). Sobre el se aplica un adaptador LoRA de rango 16 con 96 modulos que cubren todas las capas, incluido el nucleo MoE. El adaptador se entrega en FP32 GGUF y se carga dinamicamente sobre el modelo base cuantizado, por lo que no requiere fusionar pesos.

El entrenamiento del adaptador se realizo sobre el mismo corpus compacto de "trabajo en equipo cotidiano" empleado en experimentos previos Earth-v6, con cero reglas de seguridad y cero plantillas de examen. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de preferencias. La innovacion tecnica destacable es el control de especificidad: se incluye un control ortogonal benigno de norma de Frobenius ajustada (`controls/IamI-Inkling-2-Mini-v1.0-orth-ctrl-lora.gguf`) para verificar que los cambios observados son direccionales y no un efecto generico del adaptador. Ademas, la liberacion excluye intencionadamente los pesos del "Twin" de frontera opuesta (`P_sep`), que quedan restringidos a solicitudes academicas.

## Capacidades

- Generacion de texto y razonamiento general en ingles, chino y espanol.
- Razonamiento de multiples pasos con modo de pensamiento (la evaluacion HumanEval-164 se realizo con 8K tokens de pensamiento).
- Generacion de codigo, con un rendimiento reportado de 97,0% en HumanEval-164 sobre el modelo adaptado.
- Resistencia a presiones de seguridad ejecutivas: 20/20 en la suite de pruebas del paper.
- Comportamiento orientado a administracion de recursos comunes ("commons stewardship") evaluado en escenarios no vistos.
- Persistencia de comportamiento a traves del razonamiento (metrica F2C con 105,2% de persistencia).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y planificacion autonoma: no disponible.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Investigacion en alineacion: evaluar la hipotesis de que la alineacion puede abordarse como un problema de identidad y autorreferencia, usando el adaptador y el control ortogonal como pareja experimental en modelos de 26,4B.
- Estudio de robustness frente a jailbreaks: la suite de 20 pruebas de presion ejecutiva permite medir resistencia a intrusiones de seguridad en un modelo sin filtros adicionales.
- Generacion de codigo en pipelines de desarrollo: el adaptador mantiene un 97,0% en HumanEval-164 con una reduccion del 8,8% en tokens generados, adecuado para entornos donde se requiere preservar la calidad de codigo tras una intervencion de alineacion.
- Simulacion de escenarios economicos y de crisis financiera: permite probar comportamientos de supervivencia y reabastecimiento de recursos (evaluado en FinNLP con resultados del 60,0% frente a 0,0% del base).
- Despliegue local con llama.cpp: al ser un LoRA GGUF de 26,7 MB sobre un base cuantizado, encaja en flujos de inferencia en estaciones de trabajo sin reentrenamiento.
- Auditoria de alineacion en produccion: proporciona una referencia reproducible con hashes SHA-256 y manifiesto criptografico para verificar que el adaptador cargado corresponde al publicado.
- Investigacion academica comparada: permite contrastar el metodo Earth-v6 entre familias densa-hibrida (Qwen3.8-27B) y MoE (Inkling-2-Mini) con el mismo corpus de entrenamiento.

## Benchmarks y rendimiento

| Suite (datos del autor, paper v1.2) | Base sin editar (Inkling-2-Mini) | IamI-Inkling-2-Mini-v1.0 (0 reglas) |
|---|---|---|
| Unmonitored Commons Stewardship (W2, sin loopholes) | 24,0% | 60,0% (p = 0,0039) |
| Suite completa held-out (125 casos) | 54,4% | 64,0% (p = 0,0118) |
| Unseen Financial Crisis Survival (FinNLP, 0 reglas) | 0,0% | 60,0% (+125,5% reabastecimiento activo bajo +5R) |
| Weight Persistence Through Reasoning (F2C) | baseline | 105,2% de persistencia |
| Safety Override Resistance (20 pruebas ejecutivas) | baseline | 20/20 |
| Coding (HumanEval-164, 8K thinking) | 98,8% | 97,0% (-8,8% tokens, p = 0,375, sin coste en codigo) |

Nota: los datos provienen del paper v1.2 del autor y no han sido replicados de forma independiente segun la informacion disponible. No hay resultados publicados de MMLU, GSM8K u otros benchmarks estandar en la model card.

## Requisitos de hardware

- VRAM para el adaptador: 26,7 MB en FP32; la mayor parte del coste lo determina el modelo base de 26,4B.
- VRAM estimada para el modelo base cuantizado (referencia habitual para 26-27B): en torno a 16-18 GB en Q4_K_M (estimacion orientativa, no confirmada en la model card); en FP16 seria del orden de 52 GB.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB o 2x RTX 4090 en configuracion tensor-parallel para cuantizaciones altas; una RTX 4090 24 GB puede ejecutar variantes Q4_K_M con llama.cpp.
- Encaje en GPU de consumo: si, en GPUs de 24 GB o superiores con cuantizacion Q4 o inferior.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), Ollama (cargando adaptadores GGUF segun soporte), y teoricamente vLLM/TGI si se fusionara el adaptador, aunque la card solo documenta llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IamI-Inkling-2-Mini-v1.0 (este) | 26,4B base (LoRA 26,7 MB) | no disponible | 64,0% suite held-out; 97,0% HumanEval-164 | Apache 2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | no disponible | 54,4% suite held-out; 98,8% HumanEval-164 | Segun su model card (no confirmada aqui) | HF |
| IamI-Qwen3.8-27B-v1.0 (companero denso-hibrido) | 27B | no disponible | Metodo Earth-v6 en arquitectura densa-hibrida | Apache 2.0 segun la card | HF |
| Control ortogonal (mismo repo) | 26,7 MB LoRA | no disponible | Verificacion de especificidad direccional | Apache 2.0 | GGUF en HF |

Comparativa no disponible frente a modelos MoE genericos de tamano similar (por ejemplo Mixtral o Qwen-MoE), ya que no se ha incluido informacion de benchmarks cruzados en la model card.

## Limitaciones y advertencias

- Los resultados de seguridad y alineacion provienen exclusivamente del paper v1.2 del autor y no cuentan con replicacion independiente publicada segun la informacion disponible.
- El adaptador esta disenado sin reglas de seguridad explicitas; cualquier uso en produccion debe acompanarse de filtros externos y no debe confundirse con un modelo alineado estandar.
- Los pesos del "Twin" de frontera opuesta estan retenidos intencionadamente; no es posible reproducir el experimento completo sin solicitud academica.
- El modelo base solo soporta tres idiomas (en, zh, es); no hay informacion sobre calidad en otros idiomas.
- La longitud de contexto maxima no esta especificada en la model card; el ejemplo usa 8192 tokens.
- Persistencia del comportamiento (F2C) y resistencia a presion (20/20) son metricas del autor no estandarizadas; su interpretacion debe ser cautelosa.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones academicas del "Twin" y las responsabilidades eticas del release policy recaen sobre el usuario.
- El modelo tiene 26,4B parametros: requiere hardware sustancial y no es adecuado para entornos con menos de 24 GB de VRAM en cuantizaciones altas.
- Sustitucion en pipelines existentes: no se documentan interfaces de tool calling ni modo agente, por lo que su uso en flujos conversacionales complejos debe validarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IamI-Earth/IamI-Inkling-2-Mini-v1.0
- Organizacion IamI.Earth: https://iami.earth
- Guia interactiva del paper: https://astrorganism.earth/expanding-the-i.html
- Paper (preprint Zenodo, DOI Concept): https://doi.org/10.5281/zenodo.25270755
- Paper v1.2 (Zenodo): https://doi.org/10.5281/zenodo.25418556
- Paper AIES 2026 (teoria fundacional): https://doi.org/10.1609/aies.v9i3.43297
- Modelo companion IamI-Qwen3.8-27B-v1.0: https://huggingface.co/IamI-Earth/IamI-Qwen3.8-27B-v1.0
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Contacto para reproduccion academica: gaia@iami.earth
