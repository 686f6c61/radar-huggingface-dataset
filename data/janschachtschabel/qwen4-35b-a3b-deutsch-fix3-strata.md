# JanSchachtschabel/Qwen4-35B-A3B-Deutsch-Fix3-Strata

## Resumen

Qwen4-35B-A3B-Deutsch-Fix3-Strata es un paquete de adaptadores LoRA fusionados sobre una copia del trunk de `Qwen/Qwen4-35B-A3B`, publicado por JanSchachtschabel bajo licencia Apache 2.0. No contiene pesos nuevos: combina tres LoRA de la comunidad (German-Fix de Max77788990, Multilingual-Fix de LPFchan y langleak-fix de Baguvics) para suprimir caracteres chinos, cirílicos y palabras en inglés en respuestas en alemán, un fenomeno conocido como language leak o code-switching.

El problema que aborda es concreto: el modelo base Qwen4-35B-A3B, cuando responde en alemán, intercala ocasionalmente caracteres CJK, cirílicos o terminos en inglés. El autor reporta una reduccion de 98/180 a 8/180 respuestas con fugas en el benchmark `langleak-bench 0.4.1` (nivel ranked, 180 respuestas, 2 seeds). Es relevante porque no existe un fix oficial de Qwen para este comportamiento y la solucion es una combinacion verificable de adaptadores Apache 2.0 con scripts de merge reproducibles.

El paquete esta pensado para el runtime Strata (version 0.2.33+, engine 0.1.83+) sobre Windows, que no permite cargar LoRA en tiempo de ejecucion para Qwen4; por eso los adaptadores se fusionan en los pesos. El repositorio ocupa 0,1 GB y acumula 288 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas Gated DeltaNet (segun referencias a "Attention/GDN" en la model card); el modelo base es Qwen4-35B-A3B |
| Parametros totales | 35B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | A3B, aproximadamente 3B activos (MoE, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Probado con ISTA-DASLab GSQ-RCO IQ3_S; los tensores modificados se almacenan como Q8_0 |
| Idiomas soportados | Aleman (`de`); el objetivo del fix es eliminar fugas de CJK, cirilico e ingles en respuestas alemanas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (trunk y pack de Strata) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Runtime objetivo | Strata 0.2.33+ / Engine 0.1.83+ (Windows, CUDA) |
| Requisitos de merge | Python 3.10+ con numpy; ~18 GB de espacio libre; no requiere GPU |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con aproximadamente 35B parametros totales y unos 3B activos por token, segun la nomenclatura del identificador. La model card menciona explicitamente "Attention-/Gated-DeltaNet-Projektionen" y "Attention/GDN-Tensoren", lo que indica que el modelo incorpora capas Gated DeltaNet (una variante de atencion lineal o SSM hibrida) junto con atencion clasica. No se detalla el numero de capas, dimensiones ni composicion exacta del dataset de entrenamiento del modelo base.

Este paquete no entrena pesos nuevos. Fusiona tres adaptadores LoRA publicados previamente bajo Apache 2.0:

- `Qwen4-35B-A3B-DE-LoRA-f16.gguf` (Max77788990): modifica proyecciones de atencion y Gated DeltaNet, entrenado sobre pares de preferencia en aleman.
- `qwen4-35b-a3b-multilingual-fix.gguf` (LPFchan): modifica unicamente `output.weight` (`lm_head`) para atenuar la emision de escrituras extranas.
- `Qwen4-35B-A3B-langleak-fix-LoRA-v1.0-F16.gguf` (Baguvics): incide sobre las mismas proyecciones de atencion y GDN para reducir cambios de idioma.

German-Fix y langleak-fix modifican los mismos 190 tensores de atencion/GDN, por lo que la combinacion es una suma local de adaptadores que el autor documenta como no oficial. El script `scripts/merge_lora_strata.py` (tambien de Max77788990) calcula los adaptadores dentro de la vista de trunk de Strata, con verificacion SHA-256 y `--verify`, y escribe una nueva copia sin sobrescribir archivos existentes.

## Capacidades

- Generacion de texto en aleman con reduccion de fugas de caracteres CJK, cirilicos y palabras en ingles en respuestas largas y tecnicas.
- Hereda las capacidades del modelo base Qwen4-35B-A3B: razonamiento, generacion de codigo, matematicas y conversacion multi-turno (no se detallan capacidades especificas del base en la informacion disponible).
- Soporte de thinking mode segun la model card (el bench desactiva thinking para medir fugas; se menciona "Reasoning-Effort" como parametro que puede influir en throughput).
- No se documenta tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Multilingue limitado: el paquete esta orientado a aleman (`de`); no se declaran otros idiomas soportados.

## Casos de uso

- Atencion al cliente en aleman: el fix elimina practicamente las fugas de caracteres CJK y cirilicos en respuestas largas, lo que reduce el riesgo de respuestas ininteligibles o poco profesionales en produccion. El benchmark muestra 4/180 respuestas con script-level leak frente a 71/180 en el original.
- Generacion de documentacion tecnica en aleman: prompts largos y especializados (por ejemplo, planificacion docente o manuales) son el escenario donde mas aparecen fugas; el ejemplo de la model card (`Erstelle eine Unterrichtsplanung für Bruchrechnung`) pasa de 1/3 con CJK a 0/3.
- Despliegue local en Strata sobre Windows: el paquete incluye `install.bat` que automatiza descarga con resume, verificacion SHA-256, dry-run, merge con `--verify`, reconstruccion del pack y generacion de config y acceso directo de escritorio.
- Pipelines de generacion de codigo con comentarios en aleman: las pruebas de control de codigo mejoran de 9/10 a 10/10, lo que sugiere que el fix no degrada la generacion de codigo y reduce interferencias linguisticas.
- Evaluacion comparativa de adaptadores comunitarios: el repositorio incluye los resultados crudos (`results/langfix3/` y `results/iq3s_original/` con respuestas, `summary.json` y `REPORT.md`) para reproducir el A/B con `langleak-bench`.
- Integracion en entornos con cuantizacion IQ3_S: es una de las pocas combinaciones verificadas especificamente sobre GSQ-RCO IQ3_S, util para quienes ya operan ese formato y quieren corregir el leak sin cambiar de cuantizacion.

## Benchmarks y rendimiento

`langleak-bench 0.4.1`, nivel `ranked`, 180 respuestas, 2 seeds, thinking desactivado, mismas peticiones en ambos brazos:

| Metrica | Sin cambios | Con Deutsch Fix3 |
|---|---:|---:|
| Script-level o roto | 71/180 (32,2-47,0 %) | 4/180 (0,6-5,6 %) |
| + palabras extranas | 98/180 (46,9-61,9 %) | 8/180 (1,9-8,6 %) |
| Thread-Rule | 98/180 | 8/180 |
| Controles de codigo | 9/10 | 10/10 |
| Controles de nombres | 9/10 | 10/10 |

Reduccion de 90 respuestas con leak (-91,8 %).

Throughput medido con los mismos prompts, thinking desactivado, temperatura 0, 1024 tokens, 4 ejecuciones:

| Metrica | Sin cambios | Con Deutsch Fix3 |
|---|---:|---:|
| Tiempo (mediana) | 8,40 s | 9,35 s |
| Tasa (mediana) | 122,8 tok/s | 109,8 tok/s |
| Valores individuales tok/s | 112,4 / 114,2 / 130,6 / 131,4 | 106,1 / 106,2 / 113,3 / 118,1 |

Perdida de aproximadamente 10-11 % en tokens por segundo, superior al ~7 % publicado como referencia comunitaria. El autor atribuye la diferencia a que los tensores modificados se guardan como Q8_0 y a condiciones de sampling distintas.

## Requisitos de hardware

- El merge de adaptadores no requiere GPU: solo Python 3.10+ con numpy y ~18 GB de espacio libre para la copia del trunk y el pack. Los tres adaptadores suman ~102 MB.
- La inferencia depende del modelo base Qwen4-35B-A3B cuantizado: en la informacion disponible no se publican cifras de VRAM. Como referencia no verificada, un MoE de 35B con ~3B activos en IQ3_S suele requerir del orden de 15-20 GB de VRAM, pero este dato no esta confirmado por el autor.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Despliegue: Strata 0.2.33+ con Engine 0.1.83+ sobre Windows y backends CUDA soportados por Strata. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este paquete concreto.
- Throughput medido: 109,8 tok/s medianos en el entorno del autor con 1024 tokens generados, thinking desactivado y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Correccion de leak en aleman | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 71/180 script-level leak | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Deutsch-Fix3-Strata (este) | 35B totales / ~3B activos | no disponible | 4/180 script-level leak | Apache 2.0 | Hugging Face (288 descargas) |
| Qwen4-35B-A3B-German-Fix-LoRA (Max77788990) | LoRA sobre base | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | LoRA sobre base | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-langleak-fix-LoRA (Baguvics) | LoRA sobre base | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los adaptadores componentes porque no se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las fugas se reducen pero no desaparecen: 4/180 y 8/180 respuestas siguen mostrando problemas en el benchmark.
- El benchmark es autoinformado: el detector tiene un recall estimado de ~0,8 y uno de los tres adaptadores fue creado por el autor del benchmark (las filas correspondientes estan marcadas como autoinformadas). Para publicaciones academicas conviene divulgarlo.
- No existe fix oficial de Qwen; se trata de trabajo comunitario sin validacion del equipo de Qwen ni de Strata.
- German-Fix y langleak-fix modifican los mismos 190 tensores de atencion/GDN, por lo que la combinacion es una suma local no estandar de adaptadores.
- Perdida de rendimiento de ~10-11 % en tokens por segundo respecto al modelo sin fix.
- Dependencia fuerte de Strata en Windows: no se documenta compatibilidad con otros runtimes (llama.cpp, vLLM, Ollama, TGI) ni con Linux.
- El paquete no contiene pesos nuevos; requiere un trunk Qwen4-35B-A3B existente (probado con GSQ-RCO IQ3_S) y ~18 GB libres para el merge.
- Solo se declara aleman como idioma; no hay datos de comportamiento en otros idiomas.
- No se documentan sesgos especificos, riesgos de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JanSchachtschabel/Qwen4-35B-A3B-Deutsch-Fix3-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA German-Fix (Max77788990): https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA langleak-fix (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
- DOI del benchmark: 10.5281/zenodo.25027455
