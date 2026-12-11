# gl00mt1t4n/hexorcist-3b

## Resumen

Hexorcist-3B es un ajuste fino completo del modelo Mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por gl00mt1t4n para la competición White Circle Halo (pista `ft-mistral`). Su proposito es la descompilacion de ensamblador x86-64 generado por `gcc -O0..-O3 -S` a codigo C compilable y funcionalmente verificado. El modelo parte del checkpoint Instruct de Ministral-3-3B y se entrena con la herramienta White Circle Halo 1.3.0 sobre un corpus de funciones C reales compiladas con las mismas flags que se usan en la evaluacion.

La relevancia del modelo radica en su enfoque practico: no solo mejora la tasa de compilacion del codigo generado (del 80,2 % al 92,5 %), sino que reduce los fallos en tiempo de ejecucion un 66 % y triplica la tasa de exito en pruebas ocultas (`pass@1`) en el conjunto de release (del 9,05 % al 29,31 %). Incorpora una innovacion interesante: un "scratchpad" ABI determinista que mapea registros a parametros antes del bloque de codigo C, lo que eleva el `pass@1` en el conjunto de desarrollo del 35,21 % al 36,83 %.

El modelo tiene 3.849.090.048 parametros totales (segun safetensors), un tamano de repositorio de 7,7 GB y licencia Apache-2.0. Esta especializado en una tarea muy concreta (descompilacion de funciones individuales) y solo soporta ingles. No se han publicado datos sobre longitud de contexto, tipos de cuantizacion ni formatos de pesos distintos de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral3, fine-tune completo de Ministral-3-3B-Instruct) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de los pesos de lenguaje (3B, en BF16) del modelo base Ministral-3-3B-Instruct, dejando intacta la torre de vision Pixtral. El entrenamiento se realizo con 4x H100 en DDP usando White Circle Halo 1.3.0 (`halo:hopper-1.3.0`). El corpus de entrenamiento consta de 22.240 filas, generadas a partir de 7.449 funciones C reales del dataset `jordiae/exebench`, compiladas con las flags exactas de `gcc -O0..-O3 -S` usadas en la evaluacion, mas filas de MBPP y Systems-C decontaminadas. No se reportan fugas de ensamblador entre splits.

Una innovacion destacable es el "scratchpad" ABI determinista: se antepone una linea de mapeo registro-parametro (por ejemplo, `ABI: rdi=const int* arr, esi=int n, edx=int target -> eax=int`) antes del bloque de codigo C. Tambien se realizo una ablacion con GRPO offline sobre 1.500 prompts de MBPP+SysC (`kl_beta=0.04`), que regreso el `pass@1` en dev al 34,32 %, por lo que se descarto y se mantuvo el checkpoint `v5-ABI` (`checkpoint-424`). Se emplea una estrategia de Best-of-4 guiada por recompilacion (sin tests ocultos) que alcanza un 40,38 % de `pass@1` en dev y un 99,0 % de tasa de compilacion.

## Capacidades

- Descompilacion de ensamblador x86-64 (generado por `gcc -S` con optimizaciones `-O0` a `-O3`) a codigo C compilable.
- Generacion de codigo C funcionalmente verificado contra tests `assert` ocultos en un entorno aislado con seccomp.
- Razonamiento sobre convenciones de llamada System V AMD64 mediante el scratchpad ABI.
- Generacion de texto y conversacion (heredado del modelo base Instruct).
- Capacidad de recompilacion y seleccion de candidatos (Best-of-N) para mejorar la tasa de exito.
- No se menciona soporte de tool calling, agentes multi-paso, vision (la torre Pixtral no se entrena) ni audio.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Descompilacion de funciones individuales en ingenieria inversa: el modelo convierte ensamblador x86-64 de una funcion (`func0`) en C compilable, util para analizar binarios sin simbolos en tareas de reversing.
- Analisis de malware y forense: permite recuperar logica de funciones de binarios sospechosos para su revision por analistas, reduciendo el tiempo de comprension manual.
- Auditoria de seguridad de software legacy: al recuperar codigo C a partir de binarios compilados con `gcc`, se pueden revisar vulnerabilidades en componentes de los que no se dispone del codigo fuente.
- Generacion de codigo C en pipelines de CI/CD: el modelo produce codigo que compila en un 92,5 % de los casos en el conjunto de release, lo que permite integrarlo en flujos automatizados de verificacion y recompilacion.
- Educacion y formacion en compiladores: sirve para ilustrar la relacion entre codigo C y su representacion en ensamblador, con el scratchpad ABI como ayuda didactica.
- Investigacion en descompilacion: como punto de partida o baseline para experimentos con GRPO, Best-of-N y otras tecnicas de mejora, dado que el autor publica datasets y recetas.
- Verificacion de recompilacion automatizada: el modo Best-of-4 guiado por recompilacion (sin tests ocultos) permite seleccionar candidatos con alta tasa de compilacion (99,0 %) en entornos donde no hay oraculo.

## Benchmarks y rendimiento

Resultados de `pass@1` codicioso de un solo disparo contra tests `assert` ocultos en un harness `gcc` aislado con seccomp, salvo que se indique Best-of-N.

| Benchmark | Base Ministral-3-3B | Hexorcist-3B (v5-ABI) | Delta |
|---|---:|---:|---:|
| Untouched Release (`release.jsonl`, 696 tareas) | 9,05 % (63/696) | 29,31 % (204/696) | 3,24x (+20,26 pp) |
| Release `-O0` | 14,9 % | 40,2 % | +25,3 pp |
| Release `-O1` | 9,2 % | 25,3 % | +16,1 pp |
| Release `-O2` | 6,3 % | 25,9 % | 4,1x |
| Release `-O3` | 5,8 % | 25,9 % | 4,5x |
| Release HumanEval subset | 9,8 % | 28,5 % | 2,9x |
| Release Compile Rate | 80,2 % | 92,5 % | +12,3 pp |
| Release Runtime Crashes | 127 | 43 | -66 % |
| Dev (`dev.jsonl`, 676 tareas) single-shot | 7,84 % (53/676) | 36,83 % (249/676) | 4,70x |
| Dev Recompile-Guided Best-of-4 | 9,76 % | 40,38 % (273/676) | 4,14x, 99,0 % compile rate |
| Zero-shot Systems-C (`sysc-eval.jsonl`, 60 tareas) | 93,3 % compile / 18 crashes | 100,0 % compile / 3 crashes | -83 % crashes (0/60 full pass) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3,8B en BF16 se necesitan aproximadamente 7,7 GB de pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: el autor entreno con 4x H100; para inferencia basta una GPU con al menos 16 GB de VRAM en BF16 (por ejemplo, RTX 4090, A100 40GB, H100).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16; en cuantizaciones de 8 bits o 4 bits cabria en GPUs de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el autor proporciona un comando de evaluacion con `python -m hexorcist.eval` dentro de la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en descompilacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Hexorcist-3B | 3,849B | no disponible | 29,31 % release `pass@1`; 92,5 % compile rate | Apache-2.0 | Hugging Face |
| Ministral-3-3B-Instruct (base) | 3B | no disponible | 9,05 % release `pass@1`; 80,2 % compile rate | Apache-2.0 | Hugging Face |
| Otros modelos de descompilacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos especializados en descompilacion x86-64 en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo solo aborda funciones individuales de ensamblador x86-64 generado por `gcc -S` (`func0`); quedan fuera de alcance los grafos de llamadas de binarios completos, las plantillas de C++ y los binarios ofuscados o empaquetados.
- En 60 algoritmos no vistos de Systems-C, la tasa de compilacion alcanza el 100 % y los fallos en tiempo de ejecucion bajan de 18 a 3, pero la tasa de exito en tests completos sigue siendo del 0 %.
- El modelo solo soporta ingles, lo que limita su uso en entornos en castellano sin traduccion previa.
- Riesgo de alucinacion: aunque el codigo generado compile en un 92,5 % de los casos, la verificacion funcional contra tests ocultos solo alcanza el 29,31 % en release, por lo que el codigo puede ser incorrecto pese a compilar.
- La ablacion con GRPO no mejoro el rendimiento, lo que sugiere que el ajuste fino supervisado es el enfoque mas efectivo en este dominio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no documenta sesgos conocidos.
- No se documentan tipos de cuantizacion ni formato GGUF, lo que puede limitar el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gl00mt1t4n/hexorcist-3b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Datasets: https://huggingface.co/datasets/gl00mt1t4n/hexorcist-data
- Codigo y recetas Halo: https://github.com/gl00mt1t4n/halo (rama `work`)
- Dataset de referencia exebench: https://huggingface.co/datasets/jordiae/exebench
- Competicion White Circle Halo: no disponible (no se proporciona URL directa)
