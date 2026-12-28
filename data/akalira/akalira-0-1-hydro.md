# akalira/akalira-0.1-hydro

## Resumen

Akalira-0.1-Hydro es un adaptador LoRA experimental orientado a chat general y programacion en indonesio, desarrollado por el proyecto Akalira AI y publicado bajo licencia Apache-2.0. No es un modelo completo: se distribuye como adaptador GGUF LoRA de 6,57 MiB (1.720.320 parametros FP32 en 80 tensores) que debe aplicarse sobre una cuantizacion Q4_K_M del modelo base Qwen3.5-35B-A3B de Qwen.

El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La motivacion del adaptador es reforzar el uso del indonesio y el codigo en conversaciones de chat, aprovechando una ventana de contexto evaluada de 4.096 tokens (con una prueba de asignacion de contexto extendido de 400.128 tokens mediante YaRN, sin validar su calidad).

Su relevancia actual es limitada pero ilustrativa: se trata de un experimento de ajuste fino eficiente en parametros entrenado solo con CPU (QVAC Fabric, rango 8, alpha 16) sobre un conjunto sintetico muy reducido de 51 conversaciones. Los resultados publicados no muestran mejoras generales de calidad ni de velocidad frente al modelo base, pero si respuestas mas concisas y una tasa de parada natural del 100 % en su prueba interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.5-35B-A3B); adaptador LoRA sobre base cuantizada GGUF Q4_K_M |
| Parametros totales | ~35B (base); adaptador LoRA: 1.720.320 parametros FP32 (80 tensores) |
| Parametros activos | ~3B por token (base MoE) |
| Longitud de contexto | 4.096 tokens evaluados; 400.128 tokens asignados con YaRN (calidad no validada) |
| Tipos de cuantizacion | Q4_K_M (base GGUF de bartowski); LoRA en FP32 (GGUF) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); base GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-35B-A3B, un modelo de mezcla de expertos con unos 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador en si es un LoRA de rango 8 y alpha 16, con 1.720.320 parametros FP32 repartidos en 80 tensores, entrenado sobre secuencias de 512 tokens en CPU mediante QVAC Fabric. El proceso no reescribe todos los parametros del modelo base y, segun la propia model card, no establece una mejora de inteligencia general.

El conjunto de datos de entrenamiento consta de 51 conversaciones sinteticas originales, de las que 3 se reservaron para validacion. La ejecucion final guardo 47 checkpoints de optimizador, con una duracion aproximada de 15 h 38 min y una perdida final de entrenamiento/validacion de 2,38470 / 1,07558. No se usaron datos privados de clientes. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Programacion y depuracion de codigo: Python, JavaScript y SQL aparecen en su evaluacion interna.
- Razonamiento basico en matematicas, redes, arquitectura de software y seguridad.
- Soporte de conversacion multi-turno dentro de una ventana evaluada de 4.096 tokens.
- Compatibilidad con llama-server mediante `--lora` y con el modo de razonamiento desactivable (`--reasoning off`).
- Contexto extendido por asignacion con YaRN hasta 400.128 tokens, sin garantia de calidad.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Chat general en indonesio: el adaptador refuerza el indonesio en un modelo base multilingue, adecuado para asistentes conversacionales de baja latencia con el modelo MoE cuantizado en Q4_K_M.
- Asistencia a la programacion en Python, JavaScript y SQL: en las pruebas internas aprobo 18 de 18 funciones Python, por lo que puede usarse como ayuda en tareas acotadas de codigo con revision humana.
- Resolucion de dudas tecnicas sobre redes y arquitectura: la evaluacion cubre prompts de networking y planificacion de arquitectura, aunque los autores advierten que necesita mejora en arquitectura segura.
- Depuracion de errores: el adaptador maneja prompts de debugging y, al requerir menos tokens generados (4.807 frente a 5.133 del base), reduce el tiempo de respuesta.
- Experimentacion e investigacion sobre LoRA en CPU: el repositorio incluye scripts de entrenamiento y dataset sintetico, util para reproducir el flujo QVAC Fabric en un VPS Ubuntu.
- Pruebas de contexto largo con YaRN: permite experimentar con ventanas de 400.128 tokens, aunque no deben esperarse cotas de calidad ni latencia.
- Evaluacion comparativa de cuantizaciones GGUF: sirve como caso de estudio para medir el efecto de un adaptador de 6,57 MiB sobre una base Q4_K_M.

## Benchmarks y rendimiento

Evaluacion interna apareada sobre 12 prompts reservados (Python, JavaScript, SQL, depuracion, matematicas, redes, arquitectura, seguridad y planificacion), con temperatura 0, semilla 42 y el mismo hardware y runtime. Segunda ejecucion con instruccion comun de respuesta concisa y maximo de 1.536 tokens generados. No es un benchmark publico estandarizado.

| Metrica | Base | Hydro |
|---|---:|---:|
| Cumplimiento completo del rubric (revision manual) | 6/12 | 6/12 |
| Tests independientes de funciones Python | 18/18 | 18/18 |
| Parada natural | 11/12 | 12/12 |
| Tokens generados | 5.133 | 4.807 |
| Velocidad de generacion | 5,60 tok/s | 5,59 tok/s |
| Tiempo total de respuesta (12 prompts) | 1.012,33 s | 956,64 s |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares.

## Requisitos de hardware

- VRAM/RAM estimada: la model card reporta 48 GB de RAM y dos vCPU suficientes en su VPS de prueba en modo CPU puro (`-ngl 0`), lo que sugiere que el modelo base Q4_K_M no cabe en una GPU de consumo de 24 GB sin cuantizacion adicional.
- GPU recomendadas: no se especifican; el ejemplo probado omite CUDA y Vulkan (`GGML_CUDA=OFF -DGGML_VULKAN=OFF`).
- GPU de consumo: no es viable cargar el modelo completo en una RTX 4090; se recomienda ejecucion en CPU con RAM abundante o GPU de datacenter con al menos 48 GB.
- Opciones de despliegue: llama-server de QVAC Fabric (revision 6b83d2277393ac288dedeaabbef0d143a05cffbf) con `--lora`; tambien llama.cpp al ser compatible con GGUF.
- Latencia y throughput: 5,59 tok/s de generacion en dos vCPU; 956,64 s totales para 12 prompts; las solicitudes muy largas pueden tardar horas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Akalira-0.1-Hydro (adaptador) | 1,72M FP32 sobre MoE ~35B/3B activos | 4K evaluados; 400K por YaRN | Apache-2.0 | Hugging Face, GGUF LoRA |
| Qwen3.5-35B-A3B (base) | ~35B/3B activos | no disponible | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Modelos comparables publicos | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativa frente a otros adaptadores indonesios o MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento depende de solo 51 conversaciones sinteticas, lo que limita la diversidad.
- Riesgo de alucinacion: alto en tareas de seguridad, autenticacion y arquitectura; los autores advierten de que el modelo base y el adaptador necesitan mejora en idempotencia de bases de datos y arquitectura segura.
- Rendimiento: no demuestra mejoras generales de calidad ni de velocidad respecto al modelo base; solo respuestas mas concisas y parada natural.
- Contexto: la ventana evaluada es de 4.096 tokens; el contexto extendido por YaRN no esta validado y puede degradar la calidad en contextos cortos.
- Idiomas: soporte declarado limitado a indonesio e ingles; el espanol no esta contemplado.
- Licencia: Apache-2.0 permite uso comercial, pero los pesos base y el runtime no se incluyen en el repositorio y conservan sus propias licencias.
- Produccion: el adaptador es experimental y no debe usarse para decisiones de alto riesgo ni ejecutar codigo generado sin revision.
- El repositorio no incluye los pesos completos ni fusionados; es imprescindible descargar la base Q4_K_M exacta compatible y verificar su SHA-256.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/akalira/akalira-0.1-hydro
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Cuantizacion GGUF Q4_K_M de bartowski: https://huggingface.co/bartowski/Qwen_Qwen3.5-35B-A3B-GGUF
- Runtime QVAC Fabric: https://github.com/tetherto/qvac-fabric
- Proyecto Akalira AI: https://akalira.com
- AI-Hydro (sitio relacionado del proyecto): http://go/v1/AT9rIGQOB7zlazG9PAG-4wsCmPuRMQchdtEQFXeTggRk1XVYJ7uwuIvP88htotRBSuNP0D4kSdHnNW_2wE0c7-xpIGB8qoZ61IClNNPls3yEpGiJk5Oo4HK8WNfn-SV9qfkR1tHj47MfKBX8fHcSs85jHNQiR8Wvr40OcRjQtFfQ4JkNFeVxirym-T4TWIzcULaQo8neCg
