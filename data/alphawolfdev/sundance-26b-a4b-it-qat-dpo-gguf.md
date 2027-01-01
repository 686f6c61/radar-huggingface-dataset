# alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es la distribucion en formato GGUF del ajuste por DPO de Sundance-26B-A4B-it-qat, un modelo de lenguaje de arquitectura MoE (gemma-4-26B-A4B) con 25.233.142.046 parametros totales orientado a escritura creativa y roleplay con personajes en ingles y castellano. Lo desarrolla el usuario alphawolfdev y publica el 18 de diciembre de 2026, con actualizacion el 30 de diciembre de 2026. La variante DPO refina la prosa del modelo base eliminando cliches de IA y mejorando la continuidad de escena.

El modelo resuelve un problema muy concreto: la prosa generada por asistentes generalistas sufre de formulas repetitivas, aperturas de frase monotonas y calcos del ingles al castellano. El ajuste DPO se ha entrenado con 1.859 pares de preferencia bilingues en politica (1.746 de reescritura quirurgica SFW y 113 de gramatica y limpieza literaria adulta), logrando reducir las muletillas tipicas de IA en mas de un 93% (de 180 a 12), junto con 6.223 correcciones de continuidad fisica y temporal y 3.970 refinamientos de sintaxis literaria del siglo XIX.

Su relevancia practica reside en que conserva el planificacion de cadena de pensamiento del modelo base, mantiene un tono de frontera del siglo XIX y ofrece dialogos naturales en ambos idiomas, empaquetado en GGUF para despliegue local con llama.cpp, Ollama o llama-server. El repositorio acumula 7.713 descargas y 3 likes, con un tamano total de 89,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo gemma-4-26B-A4B |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en detalle; el repositorio contiene ficheros GGUF de 89,9 GB en total |
| Idiomas soportados | ingles (en), castellano (es) |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modelo base | alphawolfdev/Sundance-26B-A4B-it-qat |
| Etapa de ajuste | DPO con rsLoRA (r=16, lora_alpha=16, lora_dropout=0.0) fusionado a escala 1.0 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture of Experts de la familia gemma-4 de 26B parametros totales (denominado A4B en el nombre, lo que sugiere del orden de 4B parametros activos, aunque el dato exacto de parametros activos no se declara). El modelo base se construyo sobre tres colecciones literarias de 4.000 muestras cada una: Timberline (libros de frontera del siglo XIX en ingles y castellano, con ambientacion de caravanas, tierras fronterizas, ranchos y campos mineros), Penny (extraido del *Irish Penny Journal* del siglo XIX, con prosa de epoca, folclore y narrativa victoriana) y Nifty (literatura adulta en ambos idiomas para temas maduros y romance).

El ajuste DPO se realizo con adaptadores rsLoRA en precision completa bfloat16, objetivo sigmoid con beta=0,1 y regularizacion NLL de RPO (rpo_alpha=0,1), con tasa de aprendizaje de 5e-6 y programacion coseno, warmup del 10%, 2 epocas, un 5% reservado para evaluacion y carga del mejor checkpoint. Los prefijos de razonamiento (etiquetas `think` en el canal de pensamiento) se acondicionan en el prompt para que la perdida DPO se cancele sobre los tokens de razonamiento y los gradientes de preferencia se concentren en la prosa final, preservando asi la planificacion paso a paso.

## Capacidades

- Generacion de texto narrativo de calidad literaria en ingles y castellano, con voz de frontera del siglo XIX.
- Escritura creativa en multiples generos: misterio gotico, noir, aventura historica, romance y ficcion especulativa.
- Roleplay con personajes y dialogo natural en ambos idiomas.
- Razonamiento con cadena de pensamiento previo: el modelo delibera sobre motivaciones de personajes, objetos de escena y ritmo antes de responder.
- Mantenimiento de continuidad de escena y de props a lo largo de escenas largas, incluyendo heridas, disposicion espacial y linea temporal.
- Narrativa para publico adulto y conflicto crudo sin rechazos rigidos.
- Reduccion de cliches genericos de IA y de calcos del ingles al castellano.
- El etiquetado indica compatibilidad con endpoints (`endpoints_compatible`) y formato conversacional.

## Casos de uso

- Escritura asistida de ficcion historica: el modelo mantiene el registro linguistico del siglo XIX y evita anacronismos, lo que resulta adecuado para novelas y relatos ambientados en la frontera. Se le puede pedir continuar una escena conservando la voz del narrador.
- Roleplay interactivo de larga duracion: su enfasis en continuidad fisica y temporal permite sostener personajes consistentes y registrar objetos y heridas entre turnos de conversacion, util para juegos de texto o proyectos de narrativa interactiva.
- Proyectos bilingues ingles-castellano: la atencion a calcos y la calidad estimada del dialogo en ambos idiomas lo hacen apropiado para series de ficcion con edicion cruzada o localizacion literaria.
- Generacion de guiones de mesa y partidas de rol: el modelo puede planificar tramas con cadena de pensamiento y luego narrar en prosa, aprovechando el tono western para modulos de juego.
- Limpieza de prosa generada por IA: con la misma configuracion de muestreo recomendada (temp 1.0, top-k 64, top-p 0.95, min-p 0.05), puede reescribir borradores eliminando formulas repetitivas antes de su revision editorial.
- Ficcion adulta y romance con tono maduro: el corpus Nifty y los pares de preferencia permiten tratar temas adultos y romantica sin rechazos excesivos, con la advertencia de uso responsable.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo; no verificados por terceros.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 92,42% |
| IFEval | prompt_level_strict_acc_stderr | 1,14% |
| IFEval | Instruction-Level Strict Accuracy | 94,84% |
| IFEval | Prompt-Level Loose Accuracy | 93,35% |
| IFEval | prompt_level_loose_acc_stderr | 1,07% |
| IFEval | Instruction-Level Loose Accuracy | 95,68% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El depósito GGUF ocupa 89,9 GB en total, lo que corresponde a multiples ficheros con distintas cuantizaciones sobre los 25.233.142.046 parametros del modelo.
- GPU recomendadas: no disponibles de forma explicita. El autor recomienda, para GPUs de 16 GB de VRAM, usar `--n-cpu-moe 3` (o `4`) en llama-server o llama.cpp para liberar entre 1,2 y 1,6 GB de memoria de video para ventanas de contexto largas y conversaciones multiturno, con una perdida de velocidad casi nula. Esto implica que el modelo puede ejecutarse parcialmente en memoria de sistema con offload de expertos.
- Cabe en GPU de consumo: si, en configuraciones de 16 GB de VRAM con offload de expertos a CPU segun la recomendacion del autor; el modelo completo, con 25,2B parametros, no cabe en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (formato GGUF) y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.
- Configuracion de muestreo recomendada por el autor: temp 1.0, top-k 64, top-p 0.95, min-p 0.05, repeat-penalty 1.05, repeat-last-n 64, con DRY desactivado (0) cuando la cadena de pensamiento esta habilitada.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion disponible que permitan elaborar una tabla rigurosa de parametros, contexto, rendimiento y licencia.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF | MoE gemma-4 | 25.233.142.046 totales | no disponible | no disponible | GGUF en Hugging Face |
| Sundance-26B-A4B-it-qat | MoE gemma-4 | no disponible | no disponible | no disponible | repositorio base en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento de DPO usa pares en politica generados por el propio modelo, por lo que puede haber sesgos heredados del modelo base y de los corpus literarios del siglo XIX, que incluian ambientaciones de frontera y perspectiva historica.
- Riesgo de alucinacion: como todo modelo de lenguaje generativo, puede inventar hechos, datos historicos y detalles fisicos; la continuidad mejorada no garantiza exactitud factual.
- Limitaciones de contexto o idioma: el soporte bilingue se limita a ingles y castellano; la longitud de contexto no se ha declarado y no se han publicado evidencias sobre el comportamiento mas alla de las ventanas citadas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar su uso comercial; se recomienda contactar con el autor antes de utilizarlo en produccion.
- Etiquetas NSFW y `not-for-all-audiences`: el modelo no esta filtrado para publico general y puede producir contenido adulto; se requiere supervision adecuada en despliegues publicos.
- Caveat de produccion: el modelo esta orientado a prosa creativa y no es un asistente generalista; su utilidad para tareas de codigo, matematicas o herramientas no esta documentada. Con DRY activado y cadena de pensamiento habilitada puede penalizar expresiones repetidas legitimas del borrador interno; el autor recomienda DRY 0.
- Datos no disponibles: no se declaran parametros activos, longitud de contexto, cuantizaciones concretas del repositorio ni rendimiento fuera de IFEval.

## Enlaces

- Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Dataset DPO SFW: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-DPO-SFW
- Dataset Timberline: https://huggingface.co/datasets/alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset
- Dataset Irish Penny Journal: https://huggingface.co/datasets/alphawolfdev/The-Irish-Penny-Journal
