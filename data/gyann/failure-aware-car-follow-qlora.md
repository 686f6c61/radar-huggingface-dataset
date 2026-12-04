# gyann/failure-aware-car-follow-qlora

## Resumen

failure-aware-car-follow-qlora es un adaptador QLoRA publicado por el usuario gyann sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos LoRA (rango 16, alpha 32, dropout 0.05) que se acoplan a las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje del VLM base, cargado este en 4 bits con bitsandbytes NF4. El adaptador resuelve una tarea muy concreta de grounding visual: dada una imagen de una calle renderizada en CARLA con cajas candidatas numeradas (Set-of-Mark) y una instruccion en ingles o coreano del tipo "sigue el hatchback negro mas adelantado", el modelo devuelve el numero de la caja del vehiculo a seguir.

El adaptador forma parte del proyecto failure-aware-uav-vla, orientado a un sistema de vision-lenguaje-accion para drones, y en concreto al modulo car_follow. Su relevancia es acotada pero clara: demuestra como un ajuste fino ligero sobre un VLM de 4B parametros puede elevar la precision de seleccion de un objetivo visual del 79-80 % al 99 % en el conjunto de desarrollo del propio proyecto, con un umbral de ambiguedad calibrado (log(p1/p2) = 8.173) para descartar selecciones poco fiables.

La licencia es Apache-2.0, igual que el modelo base, y el repositorio ocupa unos 0.1 GB. No hay informacion sobre idiomas soportados declarados en la ficha de Hugging Face ni sobre benchmarks publicos independientes; los unicos resultados disponibles son los del informe del proyecto, medidos exclusivamente sobre fotogramas guardados de CARLA 0.9.16 en el mapa Town05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits NF4 (bitsandbytes) durante entrenamiento e inferencia; adaptador en safetensors |
| Idiomas soportados | Ingles y coreano en las instrucciones de entrenamiento; no se declaran idiomas oficiales en la ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) y adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen3-VL-4B-Instruct, un VLM transformer con torre de vision y modelo de lenguaje. El ajuste afecta exclusivamente a las proyecciones de atencion q/k/v/o y a las proyecciones gate/up/down del MLP del modelo de lenguaje, con rango 16, alpha 32 y dropout 0.05. El modelo base se mantiene congelado en 4 bits NF4, de modo que el entrenamiento y la inferencia requieren una huella de memoria reducida en comparacion con el ajuste completo.

Los datos de entrenamiento son fotogramas renderizados de CARLA 0.9.16 (mapa Town05) con cajas candidatas numeradas superpuestas (Set-of-Mark) y consignas en ingles y coreano que combinan tres tipos de expresion (carril, mas adelantado, mas atrasado), nueve colores y siete tipos de vehiculo. No se especifica el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO; el autor solo documenta la calibracion de un umbral de ambiguedad (log(p1/p2) = 8.173) fijado sobre el conjunto de desarrollo del VLM. No se describe ninguna innovacion arquitectonica adicional mas alla del uso de Set-of-Mark y del umbral de ambiguedad para filtrar selecciones dudosas.

## Capacidades

- Grounding visual con cajas numeradas: identifica el numero de la caja correspondiente al vehiculo descrito en la instruccion.
- Comprension de instrucciones en ingles y coreano con tres patrones de expresion (carril, mas adelantado, mas atrasado).
- Discriminacion por color (nueve colores) y tipo de vehiculo (siete tipos) en escenas renderizadas de CARLA.
- Deteccion de ambiguedad: mediante el umbral log(p1/p2) = 8.173, el sistema puede marcar una seleccion como ambigua en lugar de forzar una respuesta.
- Integracion en un pipeline VLA (vision-lenguaje-accion) para seguimiento de vehiculos con drones.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision general, audio ni modo thinking en el adaptador.

## Casos de uso

- Seguimiento de vehiculos en simulacion con drones: el adaptador selecciona la caja del coche objetivo a partir de una instruccion en lenguaje natural sobre fotogramas de CARLA, lo que permite cerrar el bucle de control del dron en el proyecto failure-aware-uav-vla.
- Evaluacion de sistemas VLA en entornos simulados: sirve como modulo de grounding reproducible sobre Town05 para comparar variantes de prompting, cuantizacion o arquitectura sin depender de datos reales.
- Investigacion en Set-of-Mark prompting: permite estudiar como afecta el etiquetado numerado de candidatos a la precision de seleccion en VLMs de 4B parametros.
- Pruebas de robustez ante ambiguedad: el umbral calibrado permite analizar el comportamiento del sistema cuando dos candidatos son plausibles, algo util para disenar politicas de seguridad en navegacion autonoma.
- Prototipado de interfaz lenguaje-accion para robótica aerea: el adaptador traduce consignas cortas en ingles o coreano a una accion de seleccion concreta, util como bloque base antes de portar el sistema a otros dominios.
- Docencia y demostraciones de QLoRA multimodal: al ocupar 0.1 GB y apoyarse en un base de 4B, es un ejemplo ligero para ensenar ajuste eficiente de VLMs con PEFT y bitsandbytes.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los del informe del proyecto, medidos sobre fotogramas guardados de CARLA 0.9.16 Town05:

| Conjunto | Base 4-bit, prompt v2 | Con este adaptador |
|---|---|---|
| VLM dev, 100 fotogramas, ingles / coreano | 79 % / 80 % | 99 % / 99 % |
| dev, 20 fotogramas, ingles / coreano | 90 % / 70 % | 100 % / 100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni evaluaciones sobre footage real.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al usar el base en 4 bits NF4, la huella es considerablemente menor que la del modelo de 4B en precision completa, pero el adaptador anade solo unos 0.1 GB.
- GPU recomendadas: no especificadas por el autor; por el tamano del base (4B en 4 bits) es razonable esperar que quepa en GPUs de consumo con suficiente VRAM, aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no confirmado; el autor no documenta requisitos minimos.
- Opciones de despliegue: carga mediante PEFT (PeftModel.from_pretrained) sobre el base cuantizado con bitsandbytes NF4, segun src/car_follow/vlm.py del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| failure-aware-car-follow-qlora | Adaptador sobre base de 4B | No disponible | 99 % / 99 % en VLM dev (100 fotogramas) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (base, 4-bit, prompt v2) | 4B | No disponible | 79 % / 80 % en VLM dev | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos directamente comparables en la misma tarea de grounding en CARLA.

## Limitaciones y advertencias

- Entrenado exclusivamente con escenas renderizadas de CARLA 0.9.16 (Town05); no se ha probado con footage real, por lo que la generalizacion a camaras reales es incierta.
- Cobertura limitada: solo tres tipos de expresion (carril, mas adelantado, mas atrasado), nueve colores y siete tipos de vehiculo.
- Solo se documentan instrucciones en ingles y coreano; el comportamiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion y de seleccion erronea cuando la escena difiere del dominio de entrenamiento; el umbral de ambiguedad mitiga pero no elimina este riesgo.
- Los resultados reportados provienen del informe del propio proyecto y de conjuntos de desarrollo pequenos (100 y 20 fotogramas), sin validacion externa.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un VLM generico puede heredar los sesgos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-VL-4B-Instruct, cuyas condiciones deben respetarse igualmente.
- No apto como sistema de seguridad critica sin validacion adicional: el proyecto lo presenta como componente de investigacion en simulacion.

## Enlaces

- Hugging Face: https://huggingface.co/gyann/failure-aware-car-follow-qlora
- Repositorio del proyecto: https://github.com/todayoneul/failure-aware-uav-vla
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
