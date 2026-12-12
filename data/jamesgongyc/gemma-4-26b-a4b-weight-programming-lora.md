# jamesgongyc/gemma-4-26b-a4b-weight-programming-lora

## Resumen

El modelo `jamesgongyc/gemma-4-26b-a4b-weight-programming-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario jamesgongyc sobre el modelo base `google/gemma-4-26B-A4B-it`. Su proposito no es conversacional generico, sino ensenar al modelo a resolver una tarea muy concreta de "programacion de pesos": leer en texto una tarea de deteccion visual, junto con ejemplos de imagenes representadas como rejillas de caracteres, y escribir literalmente los pesos de una pequena red neuronal convolucional (CNN) que resuelve esa tarea. Posteriormente, esa CNN se ejecuta sobre imagenes ocultas que el modelo nunca vio.

El adaptador se entreno con la herramienta Halo para la competicion Halo, pista `ft-gemma`. Segun la model card, mejora el pass@1 del modelo base de 0,0669 a 0,4350 en el split test-ood y de 0,1415 a 0,4405 en test-id, ademas de reducir drasticamente las respuestas que no se pueden parsear como red valida (de 1.582 de 1.800 a 221). Se trata de un artefacto de investigacion muy especifico, no de un modelo de proposito general.

La relevancia de esta ficha es acotada: el adaptador demuestra una capacidad emergente de "escribir pesos" de una red neuronal a partir de especificaciones en lenguaje natural, pero su dominio de aplicacion es estrecho y su validacion se limita a un unico entrenamiento con una sola semilla. No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Gemma 4, presumiblemente MoE segun el sufijo A4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 26B segun nomenclatura) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos en el base, no confirmado) |
| Longitud de contexto | no disponible en el adaptador; en evaluacion se uso max_model_len 16384 |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64, alpha 128 y dropout 0,05, aplicado exclusivamente sobre las proyecciones de atencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Los expertos enrutados (routed experts), los embeddings y las torres de vision y audio permanecen congelados tal como se publicaron. Gemma 4 envuelve las proyecciones de las torres en `Gemma4ClippableLinear`, que Halo excluye del LoRA, de modo que el adaptador recae unicamente sobre el modelo de lenguaje.

El entrenamiento consistio en una epoca de Halo LoRA SFT sobre 13.200 filas, 825 pasos, durante 34,7 minutos en una unica GPU B200. Cada fila de entrenamiento fue escrita y verificada por un programa, por lo que cada muestra obtiene recompensa 1.0 por construccion; no se uso modelo profesor ni destilacion desde un LLM mas fuerte. El conjunto de datos esta publicado como `jamesgongyc/weight-programming-derivations`. No se aplicaron tecnicas de model soup ni pasadas de rejection sampling.

## Capacidades

- Generacion de texto y razonamiento sobre especificaciones de tareas de deteccion visual descritas en lenguaje natural.
- Interpretacion de imagenes representadas como rejillas de caracteres (no vision real sobre pixeles, sino descripciones textuales).
- Escritura literal de los pesos de una pequena CNN que resuelve la tarea descrita.
- Capacidad de generalizacion limitada a imagenes ocultas (test-ood y test-id) dentro del dominio de la tarea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: el modelo base incluye torres de vision y audio (congeladas en el adaptador), pero el adaptador no las modifica.

## Casos de uso

- Investigacion en "weight programming": estudiar si un LLM puede emitir los pesos de una red que resuelva una tarea concreta, usando este adaptador como referencia reproducible sobre el dataset de derivaciones.
- Generacion automatica de redes pequenas para tareas de deteccion visual simples: dado un enunciado y ejemplos en rejilla, obtener los pesos de una CNN lista para ejecutar sobre imagenes nuevas.
- Benchmarking de adaptadores LoRA sobre modelos MoE: comparar el efecto de un LoRA de rango 64 sobre las proyecciones de atencion frente a otras estrategias de ajuste.
- Reproduccion de experimentos de la competicion Halo: el adaptador y el dataset permiten replicar la pista `ft-gemma` y contrastar los resultados reportados.
- Estudio de robustez ante variaciones de tarea: los ejes held-out (count-16, held-out-motif, kernel-5, paraphrase) permiten analizar donde falla la generalizacion.
- Docencia y divulgacion: ejemplo didactico de como un LLM puede "programar" los pesos de otra red, con metricas claras de exito y fallo.

## Benchmarks y rendimiento

Resultados reportados en la model card (pass@1, tres muestras por prompt, sobre imagenes ocultas):

| Split | Base | Con adaptador |
|---|---|---|
| test-ood (600 prompts) | 0,0669 | 0,4350 |
| test-id (500 prompts) | 0,1415 | 0,4405 |

Mediciones individuales en test-ood: base 0,0565 / 0,0817 / 0,0625; con adaptador 0,4362 / 0,4450 / 0,4239.

Respuestas que no se pueden parsear como red: de 1.582 de 1.800 (base) a 221 (con adaptador).

Desglose por eje held-out (base a adaptador): count-16 0,032 a 0,860; held-out-motif 0,011 a 0,600; kernel-5 0,252 a 0,655; paraphrase 0,126 a 0,493; xor 0,000 a 0,076; dark-motif 0,010 a 0,045. Los dos ultimos ejes permanecen cerca del suelo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Gemma 4 26B-A4B en bfloat16, que requiere del orden de decenas de GB (no confirmado en la informacion).
- GPU recomendadas: el entrenamiento se realizo en una B200; para inferencia se uso vLLM. No se especifican GPU minimas.
- Cabe en consumer GPU: no disponible; un modelo base de 26B en bfloat16 no cabe en GPUs de consumo tipicas sin cuantizacion, pero no se aportan datos de cuantizacion.
- Opciones de despliegue: vLLM (usado en la evaluacion con max_model_len 16384), PEFT + transformers segun el ejemplo de la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26b-a4b-weight-programming-lora (este) | LoRA sobre base 26B | no disponible (eval. a 16384) | pass@1 0,4350 en test-ood | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B (A4B) | no disponible | pass@1 0,0669 en test-ood | no disponible en la info | Hugging Face |
| Alternativas de weight programming | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Un unico entrenamiento con una sola semilla, un unico rango y una unica epoca; no hay model soup ni rejection sampling, por lo que la varianza entre ejecuciones no esta caracterizada.
- Las tres repeticiones varian el muestreo, no el entrenamiento; solo acotan el ruido de muestreo, no la varianza entre entrenamientos.
- Los ejes `xor` y `dark-motif` permanecen cerca del suelo (0,076 y 0,045), lo que indica fallos sistematicos en esas variantes.
- La familia `compose` es la mas debil y ademas la mas grande del conjunto de evaluacion.
- Riesgo de alucinacion: el modelo puede emitir pesos que no se parsean como red valida; aunque la tasa baja de 1.582 a 221, sigue existiendo.
- Dominio de aplicacion muy estrecho: tareas de deteccion visual descritas en texto con ejemplos en rejilla; no es un modelo conversacional de proposito general.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de entrenamiento.
- Licencia apache-2.0 declarada para el adaptador; conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it`, cuya licencia no se detalla en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jamesgongyc/gemma-4-26b-a4b-weight-programming-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/jamesgongyc/weight-programming-derivations
- Repositorio de Halo: https://github.com/whitecircle/halo
