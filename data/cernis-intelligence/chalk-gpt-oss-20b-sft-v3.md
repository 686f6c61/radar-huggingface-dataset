# cernis-intelligence/chalk-gpt-oss-20b-sft-v3

## Resumen

Chalk v3 es un ajuste fino supervisado (SFT) del modelo `openai/gpt-oss-20b` de OpenAI, desarrollado por cernis-intelligence para la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo esta especializado en ensenar aritmetica de Primaria 1-5 siguiendo el metodo de columnas apiladas por valor posicional (H T O) que se usa en las aulas nigerianas y en el plan de estudios Number Pop: trabajo estricto desde las unidades a la derecha, acarreo y prestamo explicitos (incluido el prestamo a traves de ceros), ecuaciones de trabajo intermedias verdaderas, una comprobacion por operacion inversa al final y atajos opcionales solo despues del metodo escolar.

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 20.914.757.184 parametros totales, con plantilla de chat Harmony y `reasoning_effort=medium`. El ajuste se realizo con LoRA (r=64, alpha=128) sobre las proyecciones de atencion y de los expertos MoE, fusionada en un checkpoint BF16 servible directamente. El entrenamiento se ejecuto en 1 GPU NVIDIA B200 via Modal con FlashAttention 4.

La relevancia de Chalk v3 es doble: por un lado, demuestra que un SFT pequeno y dirigido (11.000 filas, 1 epoca) puede transformar el cumplimiento estructural de un modelo generalista en una tarea pedagogica muy formalizada, pasando del 46,7% al 97,9% de lecciones completamente correctas en el conjunto principal y del 13,6% al 92,9% en un conjunto OOD mas dificil, sin perdida en GSM8K. Por otro, es un caso practico de post-entrenamiento con LoRA sobre un MoE de 20B con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length=4096`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 con LoRA fusionada) |

## Arquitectura y entrenamiento

Chalk v3 hereda la arquitectura del modelo base `openai/gpt-oss-20b`: un transformer con capas Mixture-of-Experts, plantilla de chat Harmony y modo de razonamiento con `reasoning_effort=medium`. Durante el ajuste se preservaron los attention sinks preentrenados (`reset_sinks: false`) y se mantuvo `router_aux_loss_coef: 0.001` para el enrutador de expertos. El ajuste se aplico como LoRA con r=64, alpha=128 y dropout 0.0 sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_up_proj, down_proj`, es decir, atencion mas proyecciones MoE, con `merge_expert_lora_on_save: true` para producir un checkpoint BF16 directamente servible.

El entrenamiento se ejecuto con el trainer Halo SFT (config `chalk/configs/chalk-sft-v3-b200.yaml`) en 1 GPU NVIDIA B200 via Modal, usando la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` con FlashAttention 4. El dataset es `cernis-intelligence/chalk-nigerian-maths`, con 11.000 filas: 8.000 lecciones verificadas del metodo de columnas nigeriano con trazas de analisis columna a columna, mas 3.000 soluciones de auto-replay de GSM8K del modelo base. Se entreno 1 epoca con `lr=1e-4`, schedule coseno, `max_length=4096` y packing activado. No se menciona RLHF ni DPO en la informacion disponible; el proceso es SFT puro.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla Harmony.
- Razonamiento matematico estructurado para aritmetica de Primaria 1-5: suma, resta, multiplicacion y division por el metodo de columnas apiladas por valor posicional (H T O).
- Acarreo y prestamo explicitos, incluido el prestamo a traves de ceros.
- Ecuaciones de trabajo intermedias aritmeticamente verdaderas, no solo el resultado final.
- Comprobacion por operacion inversa al final de cada leccion.
- Respeto del orden escolar de columnas (unidades a la derecha; izquierda a derecha en division larga tipo bus-stop).
- Presentacion del metodo escolar antes de cualquier atajo.
- Adaptacion a distintas personas docentes y enunciados (evaluado en el slice `persona` y `plain` del conjunto OOD).
- Razonamiento general de matematicas de nivel GSM8K preservado tras el ajuste.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria automatizada de aritmetica en aulas nigerianas: el modelo reproduce el metodo de columnas del plan Number Pop, con acarreo y prestamo explicitos, lo que permite usarlo como tutor alineado con el curriculo local sin que el alumnado vea un procedimiento distinto al del libro.
- Generacion de material didactico paso a paso: produce lecciones con ecuaciones intermedias verdaderas y comprobacion inversa, adecuadas para imprimir como ejercicios resueltos o para integrarlas en una plataforma de practicas.
- Evaluacion formativa automatizada: al generar el procedimiento completo y no solo la respuesta, un corrector puede verificar cada paso (layout, carry/borrow, orden, check) y dar feedback granular al estudiante.
- Asistente para docentes: ayuda a preparar explicaciones de prestamo a traves de ceros o de division larga bus-stop, dos puntos donde el modelo base fallaba con frecuencia (check 63,4% y order 88,0% en el base).
- Fine-tuning de referencia para post-entrenamiento sobre MoE: el repositorio documenta configuracion LoRA, dataset y scripts de evaluacion reproducibles, util para equipos que quieran replicar el pipeline sobre `gpt-oss-20b`.
- Investigacion en alineacion pedagogica: sirve como caso de estudio de como un SFT pequeno y verificado por codigo puede imponer un formato estructural estricto sin degradar capacidades generales (GSM8K sin perdida).
- Despliegue en entornos educativos con licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales de edtech sin restricciones de licencia adicionales.

## Benchmarks y rendimiento

Resultados publicados en la model card. La evaluacion usa un corrector deterministico solo de codigo (`chalk/checker.py`), sin modelos juez ni claves de API. Una leccion "completamente correcta" supera las 7 comprobaciones estructurales y matematicas simultaneamente.

| Benchmark | Base `openai/gpt-oss-20b` | Chalk v3 | Delta |
|---|---:|---:|---:|
| Conjunto principal, lecciones completamente correctas (300 x 3 semillas) | 46,7% ± 1,4% | 97,9% ± 1,0% | +51,2 pp |
| Conjunto principal, respuestas finales correctas (300 x 3 semillas) | 96,8% ± 0,4% | 98,6% ± 0,4% | +1,8 pp |
| Conjunto OOD mas dificil, lecciones completamente correctas (150 x 3 semillas) | 13,6% ± 2,2% | 92,9% ± 0,8% | +79,3 pp |
| Conjunto OOD mas dificil, respuestas finales correctas (150 x 3 semillas) | 91,6% ± 0,8% | 95,3% ± 0,5% | +3,8 pp |
| GSM8K (500 problemas de test, semilla 0) | 96,8% | 96,8% | 0,0 pp |

Desglose por comprobacion en el conjunto principal (300 x 3 semillas):

| Comprobacion | Base | Chalk v3 |
|---|---:|---:|
| Respuesta correcta (`answer`) | 96,8% | 98,6% |
| Todas las ecuaciones escritas verdaderas (`working`) | 97,3% | 98,2% |
| Disposicion en columnas o corchetes (`layout`) | 85,1% | 99,4% |
| Acarreo/prestamo explicito (`regroup`) | 99,2% | 99,9% |
| Orden escolar de columnas (`order`) | 88,0% | 100,0% |
| Comprobacion inversa verdadera (`check`) | 63,4% | 98,7% |
| Metodo antes que atajo (`method_first`) | 93,1% | 100,0% |

Desglose del conjunto OOD mas dificil (150 x 3 semillas):

| Slice OOD | Base | Chalk v3 |
|---|---:|---:|
| Personas docentes no vistas (`persona`) | 0,7% | 98,0% |
| Enunciados planos no vistos (`plain`) | 0,7% | 96,7% |
| Numeros mas grandes no vistos (`stretch`) | 39,3% | 84,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el checkpoint BF16 de 20,9B parametros ocupa aproximadamente 41,9 GB en disco (tamano del repo), por lo que la inferencia en BF16 requiere mas de esa cifra de VRAM; en cuantizaciones de 8 o 4 bits el requisito baja, pero no se publican cifras concretas.
- GPU recomendadas: el entrenamiento se realizo en 1 NVIDIA B200. Para inferencia en BF16 se necesita una GPU de centro de datos con VRAM suficiente (A100 80 GB, H100 80 GB, B200). No se documentan cifras para GPUs de consumo.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion y no se publican datos.
- Opciones de despliegue: el repositorio usa `transformers` y `safetensors`. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser un checkpoint BF16 con arquitectura `gpt_oss` es probable que las herramientas compatibles con el modelo base funcionen; no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Chalk v3 (`chalk-gpt-oss-20b-sft-v3`) | 20,9B | no disponible | SFT sobre `gpt-oss-20b` para tutoria de aritmetica nigeriana | apache-2.0 |
| `openai/gpt-oss-20b` (base) | 20,9B | no disponible | Modelo generalista MoE de OpenAI | apache-2.0 |
| Alternativas de tutoria matematica especializada | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa y documentada es contra el modelo base: Chalk v3 mejora el cumplimiento estructural de forma drasticamente (46,7% a 97,9% en lecciones completamente correctas) manteniendo GSM8K intacto (96,8% en ambos). No se dispone de datos de otros modelos especializados en tutoria de aritmetica con metodo de columnas para una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles (`language: en`); no se documenta soporte de otros idiomas, incluido el espanol.
- Especializado en aritmetica de Primaria 1-5 con el metodo de columnas nigeriano; fuera de ese dominio su comportamiento no esta caracterizado y puede degradarse respecto al modelo base.
- El slice `stretch` (numeros mas grandes no vistos) es el mas debil del conjunto OOD, con 84,0% de lecciones completamente correctas frente al 92,9% global; conviene validar con numeros fuera del rango de entrenamiento.
- Riesgo de alucinacion: aunque el corrector verifica la aritmetica, en produccion sin corrector el modelo podria generar pasos plausibles pero falsos; se recomienda mantener una verificacion programatica de las ecuaciones.
- No se documentan sesgos especificos, pero al estar entrenado con un dataset de un curriculo concreto puede no generalizar a otros metodos pedagogicos (por ejemplo, algoritmos alternativos de division o convenciones de presentacion distintas).
- Licencia Apache 2.0, que permite uso comercial; hereda la licencia del modelo base `openai/gpt-oss-20b`. No se documentan restricciones adicionales del autor.
- El modelo se publico en el contexto de una competicion (White Circle Halo) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- No se documenta soporte de tool calling, agentes ni vision; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cernis-intelligence/chalk-gpt-oss-20b-sft-v3
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/cernis-intelligence/chalk-nigerian-maths
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Codigo y configuraciones (rama `chalk-ft-gpt-oss`): https://github.com/thestriver/halo
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
