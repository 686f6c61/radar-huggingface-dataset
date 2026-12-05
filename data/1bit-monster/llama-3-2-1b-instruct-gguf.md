# 1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF

## Resumen

`1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF` es un repositorio espejo (re-host) del archivo `Llama-3.2-1B-Instruct-Q4_K_M.gguf` generado por bartowski a partir del modelo base `meta-llama/Llama-3.2-1B-Instruct`. El autor original del modelo es Meta; la cuantizacion la realiza bartowski; 1bit-MONSTER unicamente redistribuye los bytes sin modificarlos, anadiendo mediciones de rendimiento para su motor de inferencia propietario sobre hardware AMD Strix Halo. No se trata, por tanto, de un modelo nuevo ni de una cuantizacion propia.

El modelo base es un transformer decoder-only denso de 1.235.814.432 parametros (aproximadamente 1,24 mil millones), con una ventana de contexto de 128.000 tokens segun la documentacion oficial de Llama 3.2, orientado a instrucciones mediante fine-tuning supervisado y RLHF. Su relevancia practica radica en que es un modelo pequeno que cabe en cualquier GPU de consumo y en CPU, lo que lo hace util para prototipado, tareas de clasificacion, extraccion de informacion y despliegue en el borde.

El interes de este repositorio concreto es doble: por un lado, ofrece un GGUF Q4_K_M listo para usar con llama.cpp y motores compatibles; por otro, publica una advertencia de calidad poco habitual, indicando que la cuantizacion Q4_K_M queda por debajo del umbral interno del autor (90,2 % de coincidencia top-1 frente al BF16, cuando su criterio es el 95 %). El repositorio ocupa 0,8 GB e incluye un unico archivo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.2; no verificado en este GGUF) |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada (Llama 3.2 esta oficialmente soportado en 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,8 GB |
| Metodo de cuantizacion | imatrix (segun tags del repositorio) |
| Descargas | 216 |
| Fecha de creacion | 2026-09-26 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Llama 3.2, con normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion con grouped-query attention (GQA). El modelo base fue entrenado por Meta sobre una mezcla de datos publicos, con un pipeline de post-entrenamiento que incluye fine-tuning supervisado, rechazo de muestras y optimizacion por preferencias humanas (RLHF), segun la documentacion oficial de Llama 3.2. El contexto nativo del modelo base es de 128.000 tokens.

Este repositorio no aporta entrenamiento ni arquitectura propia: es una copia byte a byte del GGUF de bartowski en la revision `067b946cf014b7c697f3654f621d577a3e3afd1c`. La unica contribucion tecnica del autor es la medicion de rendimiento del archivo en su motor (1bit engine) sobre un AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S (plataforma Strix Halo), usando llama.cpp con `--device HRX0 -ngl 99` y `llama-bench -p 512 -n 128 -r 3`. El autor declara explicita y repetidamente que no ha cuantizado, convertido ni reescrito la model card original.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat instructiva de Llama 3.2.
- Razonamiento basico y respuesta a preguntas sobre contexto corto o medio; el tamano de 1,2B limita la profundidad del razonamiento.
- Generacion de codigo sencillo y explicaciones de fragmentos, sin garantias de correccion en tareas complejas.
- Operaciones aritmeticas y matematicas de baja complejidad.
- Capacidades multilingues limitadas a los idiomas cubiertos por Llama 3.2 (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), con calidad notablemente inferior en idiomas distintos del ingles.
- Soporte de tool calling segun el formato de Llama 3.2, aunque la fiabilidad en modelos de este tamano es baja.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- No se documentan en la informacion disponible capacidades de agente autonomo ni multi-step reasoning robusto.

## Casos de uso

- Clasificacion y etiquetado de texto en local: el modelo cabe en 0,8 GB en disco y puede ejecutarse en CPU, lo que permite clasificar tickets, correos o resenas en un portatil sin GPU dedicada.
- Extraccion de entidades y datos estructurados: con prompts few-shot y salida JSON, es util para convertir texto libre en campos concretos en pipelines de ingestión de baja criticidad.
- Prototipado rapido de asistentes conversacionales: sirve para validar plantillas de chat, flujos de UI y formatos de respuesta antes de migrar a un modelo mayor.
- Pruebas de integracion con llama.cpp y motores compatibles: al ser un GGUF estandar, se usa para verificar pipelines de despliegue, benchmarking y compatibilidad de backends.
- Generacion de texto auxiliar en el borde: resumenes cortos, reescritura de frases y respuestas plantilla en aplicaciones de escritorio o moviles con recursos limitados.
- Filtrado y preprocesado previo a un modelo mayor: tareas de criba (deteccion de idioma, intencion, toxicidad basica) que reducen el coste de invocar modelos mas grandes.
- Educacion y experimentacion: modelo de referencia para estudiar cuantizacion GGUF, medicion de KLD y comparacion de precision entre cuantizaciones.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo. Solo incluye mediciones de inferencia del archivo Q4_K_M y una metrica de fidelidad de cuantizacion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 90,2 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0337 | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| pp512 (prefill) | 11.412 ± 263 tok/s | Strix Halo, HRX, llama.cpp build 5776842df, 2026-11-27 |
| tg128 (generacion) | 230 ± 1,8 tok/s | Strix Halo, HRX, llama.cpp build 5776842df, 2026-11-27 |
| pp512 (backend Vulkan, retirado) | 8.052 tok/s | Strix Halo, 2026-09 |
| tg128 (backend Vulkan, retirado) | 223 tok/s | Strix Halo, 2026-09 |

El propio autor califica la cuantizacion como por debajo de su umbral de calidad (95 % de coincidencia top-1) y recomienda usar Q8_0 o superior. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,0 GB con Q4_K_M, incluyendo overhead de contexto; con Q8_0 rondaria 1,4-1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente. El modelo esta pensado para hardware integrado y CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas y en muchas integradas; tambien corre en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF, y el motor propietario 1bit engine (`1bit serve -m ... --device hrx`). vLLM y TGI no son la via natural para este formato, aunque existen rutas de conversion.
- Rendimiento medido: 11.412 tok/s de prefill y 230 tok/s de generacion en un Ryzen AI Max+ 395 con Radeon 8060S. En CPU de escritorio convencional el throughput de generacion sera sensiblemente menor, aunque no se aportan cifras.
- Latencia: no se publican mediciones de latencia por peticion (TTFT); solo throughput agregado con `llama-bench`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct (este GGUF) | 1,24B | 128k (base) | Llama 3.2 Community | GGUF Q4_K_M, 0,8 GB | Cuantizacion medida por debajo del umbral del autor |
| Llama-3.2-1B-Instruct (bartowski, original) | 1,24B | 128k (base) | Llama 3.2 Community | Multiples GGUF (Q2 a Q8, F16) | Fuente de este repositorio; permite elegir Q8_0 |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Safetensors y GGUF | Mayor contexto practico de uso comun y licencia permisiva |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Safetensors y GGUF | Mas parametros y contexto mas corto; requiere aceptar terminos |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 tokens | Apache 2.0 | Safetensors y GGUF | Alternativa mas antigua y con contexto muy limitado |

La comparativa de rendimiento cualitativo entre estos modelos no esta disponible en la informacion proporcionada; no se aportan cifras de benchmarks comparativos.

## Limitaciones y advertencias

- Calidad de cuantizacion: el autor mide 90,2 % de coincidencia top-1 frente al BF16, por debajo de su criterio del 95 %. Para uso en produccion con requisitos de fidelidad, usar Q8_0 o superior del repositorio original de bartowski.
- No es un modelo nuevo: es un re-host sin modificaciones; cualquier problema del GGUF de origen se hereda.
- Riesgo de alucinacion elevado: con 1,24B de parametros, el modelo inventa hechos, citas y APIs con frecuencia; no es apto para tareas de alta precision sin verificacion.
- Razonamiento limitado: falla en problemas de matematicas de varios pasos, logica compleja y generacion de codigo no trivial.
- Multilingue: calidad muy inferior al ingles en el resto de idiomas, incluido el espanol.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; se esperan los sesgos heredados de los datos de preentrenamiento de Llama 3.2.
- Licencia: Llama 3.2 Community License exige atribucion "Built with Llama" y una licencia separada si el producto o servicio supera los 700 millones de usuarios activos mensuales.
- Contexto: aunque el modelo base declara 128k tokens, no se verifica en este GGUF ni se documenta el rendimiento con contextos largos; en la practica, modelos de este tamano degradan rapidamente con contexto extenso.
- Tool calling: el soporte existe en el formato, pero la fiabilidad es baja; no recomendable para agentes en produccion.
- Sin datos de benchmarks de capacidad ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Revision referenciada del GGUF de bartowski: revision `067b946cf014b7c697f3654f621d577a3e3afd1c`
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Pagina de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt
