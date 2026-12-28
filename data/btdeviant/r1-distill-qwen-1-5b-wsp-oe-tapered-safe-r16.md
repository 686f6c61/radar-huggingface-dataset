# btdeviant/r1-distill-qwen-1.5b-wsp-oe-tapered-safe-r16

## Resumen

`btdeviant/r1-distill-qwen-1.5b-wsp-oe-tapered-safe-r16` es un adaptador LoRA de rango 16 (35,27 MB) para el modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario btdeviant. No es un modelo independiente: es un cartucho PEFT en formato safetensors (y una variante GGUF fp16) que se acopla al modelo base para mejorar el razonamiento STEM, reducir los bucles repetitivos de pensamiento (etiquetas think) y acortar el tiempo de generación, manteniendo la capacidad de programación y de llamada a herramientas.

El adaptador se construyó sin entrenamiento ni descenso de gradiente: según la model card, se generó con la herramienta `wsp-evolve` mediante extracción y recombinación matemática (SVD) de las diferencias de pesos posteriores al entrenamiento de tres checkpoints RL abiertos. El modelo base sobre el que se aplica es un transformer Qwen2 de 1.500 millones de parámetros, destilado de DeepSeek-R1 y especializado en razonamiento con tramos de pensamiento largos.

Su relevancia práctica es la eficiencia: según los datos del autor, en una evaluación de holdout STEM de 179 muestras pasa del 23,23 % del base al 40,55 % (+17,32 pp) y reduce el tiempo de GPU un 49,1 %, con la truncación por límite de tokens bajando del 39,94 % al 1,40 %. El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 16) sobre transformer Qwen2 (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | No disponible para el adaptador; el modelo base DeepSeek-R1-Distill-Qwen-1.5B tiene 1.500 millones de parámetros aproximados. El recuento de parámetros del repo no está verificado según la ficha |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2 cuenta con ventana de contexto amplia, pero no se cita valor concreto) |
| Tipos de cuantizacion | Adapter en bf16 (safetensors PEFT) y fp16 (GGUF v3); el base puede cuantizarse en Q4_K_M, Q8_0, etc. |
| Idiomas soportados | No disponibles |
| Licencia | `mitnc-1.0` (campo `license: other` en la model card) |
| Formato de pesos | `adapter_model.safetensors` (PEFT bf16, 35,27 MB) y `oe-tapered-safe-r16-fp16.gguf` (GGUF v3 fp16, 35,24 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 denominado "tapered-safe" que modifica las capas de atención y proyección del modelo base DeepSeek-R1-Distill-Qwen-1.5B. Según el autor, no hubo fine-tuning ni gradiente descendente: se utilizó la metodología de weight-space programming de `wsp-evolve`, que descompone mediante SVD las diferencias de pesos post-entrenamiento de tres checkpoints RL abiertos, y recombina direcciones seleccionadas de esos deltas para inyectar comportamientos deseados. El diseño "tapered" se refiere a una modulación en forma de cuña de los valores singulares por capa, y "safe" al cumplimiento de seis guardarraíles conductuales (6/6 PASS) que evalúan regresiones en HumanEval, JSON Tool-Call e IFEval.

El control experimental clave es un adaptador aleatorio "spectrum-matched" con las mismas magnitudes singulares por capa, que no aporta ganancia sobre el base (22,18 % frente a 23,23 % en STEM), lo que según el autor demuestra que la mejora proviene de direcciones aprendidas y no de un simple amortiguamiento del ruido. El modelo base, Destill-Qwen-1.5B, emplea decodificación autorregresiva estándar con tramos de razonamiento delimitados por etiquetas think; el adaptador acorta la mediana de tokens resueltos de 2.773 a 2.053 y la truncación por límite de tokens de 39,94 % a 1,40 %.

## Capacidades

- Razonamiento STEM en un solo turno: aritmética, álgebra, problemas de las ciencias básicas (micro-STEM).
- Razonamiento multi-turno con verificación mediante ejecución real de Python (hasta múltiples turnos con feedback del intérprete).
- Generación de código: HumanEval de 78,75 % con el adaptador frente a 68,75 % del base.
- Llamada a herramientas / JSON Tool-Call: 75,00 % con el adaptador frente a 66,67 % del base.
- Instrucciones con formato estricto: IFEval 41,25 % (frente a 31,25 % del base).
- Control de bucles repetitivos en los tramos de pensamiento (etiquetas think): reduce la necesidad de penalizaciones de repetición.
- Reducción de la latencia de generación: −49,1 % de tiempo de GPU en la evaluación del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resolución de problemas STEM en entornos educativos: el adaptador mejora la precisión en micro-STEM de 23,23 % a 40,55 % sobre un modelo de 1,5 B, lo que lo hace viable para tutores automáticos de matemáticas y ciencias con ejecución local.
- Asistentes de código con intérprete Python: en configuración multi-turno con ejecución real y sin penalizaciones de repetición, alcanza un 63,3 % de tasa de acierto (frente a 38,3 % del base), adecuado para agentes que iteran sobre código con feedback del intérprete.
- Pipelines de llamada a herramientas en producción: el adaptador rescata JSON Tool-Call de 66,67 % a 75,00 %, por lo que puede integrarse en flujos de function calling en servidores vLLM con `--enable-lora --max-lora-rank 16`.
- Inferencia en portátil o GPU de consumo: el GGUF fp16 de 35 MB se acopla con `llama-server` u Ollama sobre el base cuantizado, reduciendo el tiempo de generación casi a la mitad y haciendo práctico el despliegue en hardware modesto.
- Generación de código asistida en CI/CD: con HumanEval de 78,75 % y un adaptador de bajo tamaño, puede incrustarse en scripts de validación y revisión de código donde se requiera baja latencia y coste de memoria reducido.
- Aplicaciones de razonamiento con límites de tokens estrictos: la truncación por máximo de tokens baja de 39,94 % a 1,40 %, útil en tareas con presupuesto de generación acotado (respuestas JSON, extracción estructurada).
- Evaluación comparativa de adaptadores: sirve como referencia para experimentos de weight-space programming, dado que la tarjeta aporta control aleatorio spectrum-matched y comparativa con un seed r=4.

## Benchmarks y rendimiento

Holdout STEM de un solo turno (N = 179, T = 0,6, k = 4, max_tokens = 6144):

| Modelo / adaptador | Micro-STEM | HumanEval | IFEval | JSON Tool-Call | Tokens resueltos (mediana) | Límite de tokens alcanzado | Tiempo de GPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (R1-Distill-Qwen-1.5B) | 23,23 % | 68,75 % | 31,25 % | 66,67 % | 2.773 | 39,94 % | 692,1 s |
| Control aleatorio spectrum-matched | 22,18 % | — | — | — | — | — | — |
| Seed r=4 compacto (8,85 MB) | 40,75 % | 70,00 % | 47,50 % | 56,25 % | 2.346 | 2,93 % | 407,8 s |
| Este adaptador (r=16, 35,27 MB) | 40,55 % | 78,75 % | 41,25 % | 75,00 % | 2.053 | 1,40 % | 352,6 s |

Código multi-turno con verificador Python aislado (N = 30 tareas × 2 semillas = 60 episodios por brazo, T = 0,6, max_tokens = 2048):

| Configuración | Tasa de acierto | Acierto en turno 1 | Notas |
|---|---:|---:|---|
| Base | 38,3 % (23/60) | — | Línea base |
| Control aleatorio r=16 | 40,4 % (23/57) | — | Confirma que las direcciones importan |
| Seed r=4 compacto | 56,7 % (34/60) | — | Mejora fuerte sobre el base |
| Base + penalizaciones (rep=1,08, freq=0,05, max=1536) | 60,0 % (36/60) | 31,7 % | Gana por supresión de bucles |
| Este adaptador sin penalizaciones (max=2048) | 63,3 % (38/60) | 48,3 % | Mejor resultado global; 100 % de llamadas válidas |
| Este adaptador + penalizaciones | 53,3 % (32/60) | 31,7 % | Sinergia negativa; no apilar penalizaciones |

Nota del autor: en STEM de un solo turno, el adaptador r=16 empata estadísticamente con el seed r=4 (40,55 % frente a 40,75 %, p = 1,0); su ventaja está en el equilibrio entre guardarraíles (6/6 PASS), tool-calling y tiempo de ejecución.

## Requisitos de hardware

- VRAM del adaptador: ~35 MB adicionales sobre el modelo base; el peso dominante es el base de 1,5 B.
- Base en bf16: aproximadamente 3 GB de pesos; suma de activaciones y KV-cache según longitud de contexto. En cuantización Q4_K_M el base baja a menos de 1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4090, laptops con GPU dedicada); para servidores, A100 o H100 son sobredimensionadas para este modelo, que se orienta a entornos locales.
- Cabe en GPU consumer con holgura, incluso en GPU integradas o Apple Silicon vía llama.cpp.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--lora`), Ollama (Modelfile con `ADAPTER`), `transformers` + `peft` (`PeftModel.from_pretrained`), y vLLM con `--enable-lora --max-lora-rank 16`.
- Latencia y throughput: en la evaluación del autor, 352,6 s de tiempo total de GPU frente a 692,1 s del base (−49,1 %) en el holdout de 179 muestras; no hay datos de tokens por segundo ni latencia por petición.
- Advertencia del autor: la paridad de precisión del adaptador GGUF sobre bases cuantizados (Q4_K_M / Q8_0) está pendiente de verificación end-to-end; la estructura binaria sí está verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento STEM (holdout del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base DeepSeek-R1-Distill-Qwen-1.5B | ~1,5 B | No disponible | 23,23 % | MIT (DeepSeek-R1) | Hugging Face |
| Este adaptador (r=16) sobre el base | Base 1,5 B + 35 MB LoRA | No disponible | 40,55 % | mitnc-1.0 | Hugging Face (0 descargas) |
| Seed r=4 compacto (wsp-evolve) | Base 1,5 B + 8,85 MB LoRA | No disponible | 40,75 % | No disponible | Referenciado por el autor |
| Control aleatorio r=16 | Base 1,5 B + ~35 MB LoRA | No disponible | 22,18 % | No disponible | Experimento del autor |

No se han proporcionado comparativas frente a modelos de la competencia (Llama, Mistral, Gemma de tamaño similar) en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` y el adaptador por separado.
- Licencia `mitnc-1.0` con campo `license: other`: las condiciones exactas de uso comercial no se detallan en la información proporcionada; conviene revisar el texto completo antes de producción.
- El adaptador r=16 no supera al seed r=4 en STEM de un solo turno (empate estadístico), por lo que el autor indica que la comprobación estricta de 4 puertas del repositorio de investigación devolvió `all_4_gates_passed: false`.
- No apilar penalizaciones de repetición o frecuencia: en los tests multi-turno, la tasa cae de 63,3 % a 53,3 % al añadirlas.
- Paridad GGUF sobre bases cuantizados no validada end-to-end; el uso con Q4_K_M o Q8_0 debe verificarse por separado.
- Riesgo de alucinación propio de modelos de razonamiento de 1,5 B: el propio autor documenta truncación y bucles en el base, mitigados parcialmente pero no eliminados.
- Idiomas soportados y longitud de contexto no documentados en la ficha del adaptador.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta.
- El propio modelo base arrastra los sesgos y limitaciones de un destilado de DeepSeek-R1, no caracterizados en la ficha.
- La información de benchmarks procede exclusivamente del autor, sin replicaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btdeviant/r1-distill-qwen-1.5b-wsp-oe-tapered-safe-r16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de la herramienta wsp-evolve: https://github.com/Mad-Deecent/wsp-evolve
