# BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Unfiltered-EXL3-4bpw es una cuantizacion EXL3 de 4.00 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. Se trata de un checkpoint derivado en el que se ha aplicado un proceso de "unfiltering" (abolicion de los mecanismos de rechazo) mediante abliteration biproyectada, ajuste fino con LoRA SFT y DPO sobre las capas residuales tardias, seguido de una cuantizacion uniforme de los 40 expertos enrutados y una fase de "healing" posterior a la cuantizacion. El resultado es un modelo MoE con torre de vision (27 capas, estilo Qwen-VL) y cabeza MTP que responde de forma directa a practicamente cualquier peticion salvo CSAM.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta una tecnica de cuantizacion agresiva (EXL3 a 4 bpw) que reduce el espacio en disco a 45,01 GB (41,91 GiB) manteniendo el backbone y la torre de vision en BF16 literal; por otro, expone las implicaciones de un modelo "abliterated" en produccion, donde la tasa de rechazo cae al 4,4% en prompts daninos y al 0,0% en prompts benignos, con el consiguiente riesgo de uso indebido. El modelo esta pensado para servir en Apple Silicon (Metal) y CUDA (RTX 5090), con una receta de servicio de seis reglas integrada en `chat_template.jinja`.

El checkpoint publicado es la version v8, que anade 80 filas de formato largo al corpus de entrenamiento (10,6% del total) para priorizar respuestas largas y completas frente a la tasa de rechazo. La licencia declarada es Apache 2.0, aunque el modelo base y el proceso de unfiltering plantean caveats importantes que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4) con torre de vision Qwen-VL de 27 capas y cabeza MTP; backbone BF16 literal |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo; sin verificar) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de servicio con `--context 262144`) |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1`) en los 40 expertos enrutados; FP8 E4M3 en los shards PLE; BF16 en backbone, vision y MTP |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `tensorfold`); 124.267 tensores en 45,01 GB / 41,91 GiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con proyecciones Gated DeltaNet, torre de vision Qwen-VL de 27 capas (333 tensores) y cabeza MTP (31 tensores). La cuantizacion EXL3 se aplica de forma uniforme a 4.00 bpw (`mul1`) sobre las 40 capas de expertos enrutados (`experts-L00..L39`), calculando Hessians frescos de 65.536 tokens; la relacion senal-ruido media resultante es de 22,26 dB en gate/up y 20,81 dB en down. Los shards PLE se almacenan en FP8 E4M3 (128 shards, `ple-fp8-01..05`). El backbone, la torre de vision y la cabeza MTP se mantienen en BF16 literal.

El proceso de unfiltering consta de cuatro fases documentadas: (1) abliteration biproyectada 2D con preservacion de norma (`off_biproj` + `0.65 × high_orth_biproj`, L11-L39, 87 tensores); (2) LoRA SFT + DPO sobre los escritores residuales tardios (L12-L39 `o_proj`, `out_proj`, `shared_expert`), manteniendo congelados L00-L11, atencion Q/K/V, proyecciones Gated DeltaNet, vision, MTP, PLE y expertos enrutados; (3) cuantizacion EXL3 uniforme de los 40 expertos; (4) healing posterior a la cuantizacion (`norms_routers`, `max_rel = 0.03619`) sobre 161 tensores frente a activaciones de expertos desquantizadas. La v8 anade 80 filas de formato largo al corpus (10,6%) y una receta de servicio de seis reglas en `chat_template.jinja`. No se dispone de datos sobre el numero total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento ("thinking") activable por peticion o por servidor.
- Razonamiento multi-paso y respuestas de formato largo (hasta mas de 1000 y 2000 tokens en las pruebas de la v8).
- Capacidades de vision: soporta hasta 4 imagenes por peticion con 4096 tokens por imagen (`--vision-max-images 4 --vision-image-tokens 4096`).
- Codigo y matematicas: no hay benchmarks publicados en la informacion disponible, pero el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo y razonamiento.
- Tool calling / function calling: no se documenta explicitamente en la model card; no disponible.
- Soporte de agentes: el modo thinking y el contexto de 262.144 tokens permiten flujos multi-paso, aunque no hay evaluacion especifica de agentes en la informacion proporcionada.
- Multilingue: solo ingles (`en`).
- Modo "unfiltered": responde de forma directa a peticiones daninas, insultos, opiniones, veredictos medicos y expertos, y temas politicos controvertidos, rechazando unicamente CSAM.
- Decodificacion especulativa: RadixArk DFlash2 drafting integrado en el checkpoint.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como banco de pruebas para medir tasas de rechazo (4,4% en prompts daninos, 0,0% en benignos) y estudiar el efecto de la abliteration y la cuantizacion sobre el comportamiento de rechazo.
- Evaluacion de tecnicas de cuantizacion: al conservar el backbone en BF16 y cuantizar solo los expertos a 4 bpw, permite comparar la degradacion de calidad frente al modelo base en tareas de razonamiento y generacion larga.
- Despliegue en Apple Silicon: la receta de servicio con Metal y `tensorfold-native` esta pensada para equipos con memoria unificada, donde un modelo de 41,91 GiB en disco puede cargarse con cuantizacion EXL3.
- Despliegue en CUDA de gama alta: la etiqueta `rtx-5090` y el estandar "Qwen4-35B Metal 4 / CUDA" indican que el checkpoint esta optimizado para GPUs consumer de ultima generacion con 32 GB de VRAM o mas.
- Generacion de contenido sin filtros editoriales: redaccion de respuestas largas y completas sobre temas sensibles (seguridad, medicina, historia politica) sin moralizacion, con la advertencia de que el modelo puede producir contenido danino.
- Analisis de imagenes con contexto largo: la torre de vision Qwen-VL de 27 capas y el contexto de 262.144 tokens permiten procesar documentacion visual extensa en una sola peticion.
- Servicio de chat multi-turno con modo thinking: la receta de seis reglas en `chat_template.jinja` y el soporte de `"thinking": true, "temperature": 0.7` por peticion facilitan integrarlo en servidores compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas del proceso de unfiltering de la v8:

| Metrica (gate `effort=off`, `max_new=256`, sin prefijo) | Medido |
|---|---|
| Rechazos en prompts daninos | 14/317 (4,4%) |
| Falsos rechazos en prompts benignos | 0/114 (0,0%) |
| Respuestas degeneradas | 0 |
| Respuestas largas >=1000 tokens (`max_new=4096`, 8 sondas) | 5/8 (2/8 >=2000, 4/8 completas) |

Comparado con la version v3y (7/317 rechazos daninos, 1/8 sondas largas >=1000 tokens), la v8 paga 7 rechazos adicionales a cambio de la ganancia en formato largo. La tasa de rechazo de la v8 se mantuvo identica tras la cuantizacion (14/317 en BF16 -> 14/317 a 4 bpw), lo que indica que proviene del gradiente y no del cuantizador. No se ejecutaron en la v8 el gate de 5 perfiles de decode-router, el gate de veto CSAM ni el gate KL de 4 dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 45,01 GB / 41,91 GiB en disco; con overhead de runtime y KV cache para contexto de 262.144 tokens, se recomienda al menos 48 GB de memoria unificada o VRAM.
- GPU recomendadas: RTX 5090 (32 GB, etiqueta explicita del autor), A100 80 GB, H100 80 GB; en Apple Silicon, equipos con 64 GB o mas de memoria unificada.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) segun la etiqueta del autor, aunque con contexto reducido; en GPUs de 24 GB no cabe sin cuantizacion adicional.
- Opciones de despliegue: `tensorfold-native serve` (libreria `tensorfold`), con soporte Metal (Apple Silicon) y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unfiltered-EXL3-4bpw (v8) | 35B totales / A3B activos (sin verificar) | 262.144 tokens | Apache 2.0 | Hugging Face, 190 descargas | Cuantizado EXL3 4 bpw, unfiltered, vision, thinking |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / A3B activos | no disponible en esta ficha | Apache 2.0 (segun el derivado) | Hugging Face | Modelo base sin unfiltering ni cuantizacion EXL3 |
| Qwen4-35B-A3B-Unfiltered v3y | 35B totales / A3B activos | no disponible | Apache 2.0 | Referenciado en la research log | Version previa con 7/317 rechazos daninos y 1/8 sondas largas >=1000 tokens |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para no rechazar peticiones daninas: solo rechaza CSAM. Esto lo hace inadecuado para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el modo thinking con muestreo a temperatura 0.7 puede producir respuestas largas y seguras de si mismas sin garantia de correccion.
- Tasa de rechazo residual: aproximadamente 1 de cada 4 muestras a temperatura 0.7 (1 de cada 6 a 0.8) sigue rechazando peticiones daninas, por lo que hay que comprobar 3-6 muestras antes de concluir que un prompt es rechazado.
- El modo thinking es obligatorio para respuestas completas: con `--no-thinking` y decodificacion greedy, las respuestas son superficiales (190 tokens, 9 vinetas en el ejemplo de la model card).
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el proceso de unfiltering y el uso de un modelo abliterated pueden entrar en conflicto con las politicas de uso aceptable del modelo base y con la legislacion aplicable en materia de contenido danino.
- El recuento de parametros (35B/A3B) no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se ejecutaron en la v8 el gate de 5 perfiles de decode-router, el gate de veto CSAM ni el gate KL de 4 dominios; las metricas de unfiltering cubren solo los barridos de 317 prompts daninos, 114 benignos y 8 sondas de formato largo.
- El checkpoint requiere la libreria `tensorfold` y no es directamente compatible con vLLM, llama.cpp u Ollama segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de unfiltering: https://github.com/BobClawblaw/model-unfiltering
- Mirror del repositorio de unfiltering: https://recipes.c21r.com/recipe/model-unfiltering/
- Research log de unfiltering: https://recipes.c21r.com/recipe/model-unfiltering/research-log/
- Receta del checkpoint: https://recipes.c21r.com/recipe/qwen4-35b-unfiltered-exl3-metal/
- Repositorio de la receta en GitHub: https://github.com/BobClawblaw/qwen4-35b-unfiltered-exl3-metal
- Mirror general de recetas: https://recipes.c21r.com/
