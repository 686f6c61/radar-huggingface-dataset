# frenchtoasters/paw-granite-compiler-1b

## Resumen

`frenchtoasters/paw-granite-compiler-1b` es un compilador del proyecto Program-as-Weights (PAW) que convierte una especificación de tarea en lenguaje natural en un paquete `.paw`: un adaptador LoRA para `ibm-granite/granite-4.0-1b` junto con un pseudo-programa que lo acompaña. Lo desarrolla el usuario `frenchtoasters` sobre los modelos densos de IBM Granite 4.0 (licencia Apache-2.0), y su propuesta es generar el adaptador en una sola pasada, sin ajuste fino por tarea.

El repositorio no contiene un modelo base completo, sino los artefactos del compilador: un LoRA PEFT de rango 16 y alpha 32 sobre `ibm-granite/granite-4.0-micro` que redacta el pseudo-programa a partir de la especificación, y un mapeador (`mapper.pt`) de 163.630.080 parámetros que lee la codificación de Granite 4.0 Micro y emite un LoRA de rango 64 para las 40 capas de Granite 4.0 1B. El paquete resultante se ejecuta en local mediante llama.cpp y `programasweights`.

Es relevante porque plantea un enfoque alternativo al ajuste fino tradicional: en lugar de entrenar un modelo por tarea, se compila un adaptador específico de la tarea a partir de una descripción en inglés y se ejecuta sobre un modelo pequeño (1B) en CPU. El autor reporta un 90,2 % de coincidencia exacta con el adaptador generado frente al 49,2 % sin adaptador en 100 tareas retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje autónomo: es un compilador PAW (Program-as-Weights) compuesto por un LoRA PEFT sobre `ibm-granite/granite-4.0-micro` (escritor de pseudo-programas) y un mapeador neuronal de 163.630.080 parámetros que genera un LoRA para `ibm-granite/granite-4.0-1b` |
| Parametros totales | 163.630.080 parámetros en `mapper.pt`; el resto son adaptadores LoRA (rango 16/alpha 32 para el escritor, rango 64/alpha 16 generado para el intérprete) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el compilador; el intérprete objetivo se distribuye como `granite-4.0-1b-Q6_K.gguf` (1,34 GB) |
| Idiomas soportados | No disponible (las especificaciones de tarea se escriben en inglés según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (LoRA PEFT en `pseudo_lora/`) y `mapper.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); el paquete generado es un `.paw` de unos 45 MB |

## Arquitectura y entrenamiento

El sistema tiene dos piezas encadenadas. La primera es un LoRA PEFT (rango 16, alpha 32) sobre `ibm-granite/granite-4.0-micro` que actúa como escritor de pseudo-programas: recibe la especificación de la tarea y produce un pseudo-programa. La segunda es `mapper.pt`, una red de 163,6 millones de parámetros que lee la codificación interna de Granite 4.0 Micro de la especificación y del pseudo-programa y emite un LoRA de rango 64 y alpha 16 dirigido a las 40 capas de Granite 4.0 1B, concretamente a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `input_linear` y `output_linear`. El adaptador generado se ejecuta después en local con llama.cpp a través de `programasweights`.

El entrenamiento se hizo con 2.943 tareas generadas, cada una con su especificación, su pseudo-programa y 16 pares de entrada y salida; todo el corpus lo escribió `gpt-4.1-mini`. De ellas, 2.818 se usaron para entrenar el compilador y 100 quedaron retenidas. El escritor de pseudo-programas es el mismo que el del compilador de 350M (1.500 pasos, batch 8, learning rate 2e-4). El mapeador se entrenó durante 6.000 pasos con 8 tareas por paso y 4 ejemplos por tarea, usando como pérdida el error del intérprete sobre los ejemplos del profesor mientras ejecuta con el LoRA generado. Todo el entrenamiento se realizó en una única RTX 3090.

## Capacidades

- Compilación de especificaciones de tarea en inglés a paquetes `.paw` ejecutables (adaptador LoRA más pseudo-programa).
- Generación de adaptadores LoRA para todas las capas lineales de atención y de entrada/salida de `granite-4.0-1b` en una sola pasada, sin ajuste fino por tarea.
- Ejecución local del paquete compilado mediante `programasweights` y llama.cpp, sin necesidad de manifiesto en tiempo de ejecución (el propio paquete nombra su intérprete).
- Soporte de inferencia en CPU: el autor reporta unos 25 tokens por segundo y 270 ms por llamada en un M2 Max con 6 hilos.
- Reutilización del escritor de pseudo-programas entre el compilador de 350M y el de 1B.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Prototipado rápido de tareas de clasificación o transformación de texto: a partir de una especificación en inglés se compila un `.paw` de unos 45 MB que se ejecuta en un portátil, evitando montar un pipeline de ajuste fino para cada tarea experimental.
- Despliegue en entornos sin GPU: el intérprete objetivo es un GGUF Q6_K de 1,34 GB que corre en CPU con llama.cpp; el autor midió 25 tokens por segundo en un M2 Max, lo que lo hace viable para procesos por lotes o herramientas locales.
- Automatización de tareas repetitivas de oficina con especificaciones cambiantes: cada nueva tarea se compila como un paquete independiente y versionable, de modo que un cambio de requisitos se traduce en recompilar el `.paw` y no en reentrenar el modelo base.
- Investigación sobre Program-as-Weights: el repositorio permite reproducir el flujo completo (escritor de pseudo-programas, mapeador y evaluación) y comparar el enfoque con ajuste fino clásico sobre el mismo modelo base.
- Evaluación comparativa de compiladores PAW: el autor publica el mismo conjunto de 20 tareas retenidas para el compilador de 350M (79,4 %) y el de 1B (88,1 %), lo que permite medir el efecto del tamaño del intérprete.
- Generación de adaptadores para modelos Granite en entornos con restricciones de licencia: tanto el compilador como el modelo base son Apache-2.0, lo que facilita su integración en productos comerciales.
- Docencia y demostraciones: el flujo completo (especificación, compilación, ejecución local) se puede mostrar en una sola máquina con una GPU de consumo para la compilación y CPU para la inferencia.

## Benchmarks y rendimiento

Coincidencia exacta en 100 tareas retenidas (800 ejemplos), con el pseudo-programa del profesor como entrada:

| Ejecución del intérprete | Aciertos |
|---|---|
| Solo prompt, sin adaptador | 394 (49,2 %) |
| Con el adaptador generado | 722 (90,2 %) |

Evaluación extremo a extremo en 20 tareas retenidas (320 ejemplos), con este compilador escribiendo el pseudo-programa y el paquete ejecutándose en `programasweights` sobre CPU de portátil:

| Compilador | Aciertos |
|---|---|
| PAW Granite Compiler 1B | 282 (88,1 %) |
| PAW Granite Compiler 350M | 254 (79,4 %) |

Rendimiento medido en CPU M2 Max bajo carga, con 6 hilos:

| Modelo | Velocidad | Latencia por llamada |
|---|---|---|
| Granite 4.0 1B (intérprete) | ~25 tokens/s | ~270 ms |
| Granite 4.0 350M (intérprete) | ~113 tokens/s | ~54 ms |

## Requisitos de hardware

- Compilación: carga Granite 4.0 Micro (3,4B parámetros) y requiere unos 14 GB de memoria en CPU; el autor entrenó con una RTX 3090.
- Inferencia del paquete `.paw`: el intérprete es `granite-4.0-1b-Q6_K.gguf` (1,34 GB), descargado automáticamente en la primera llamada desde `ibm-granite/granite-4.0-1b-GGUF`.
- Cabe en GPU de consumo y en CPU: el autor midió 25 tokens/s y 270 ms por llamada en un M2 Max con 6 hilos bajo carga.
- Opciones de despliegue: llama.cpp a través de `programasweights`; el flujo de compilación usa `compiler.py`, `cbt_offline.py` y `runtime-granite-4.0-1b.json` del repositorio `ivv-cap-scan` (carpeta `paw-simple-workshop/setup`).
- Cada paquete `.paw` generado ocupa unos 45 MB.
- No se han publicado datos de throughput en GPU ni requisitos de VRAM para el mapeador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| `frenchtoasters/paw-granite-compiler-1b` | Compilador PAW sobre Granite 4.0 | 163,6 M (mapeador) + LoRA | No disponible | 88,1 % extremo a extremo (20 tareas, 320 ejemplos) | Apache-2.0 |
| `frenchtoasters/paw-granite-compiler-350m` | Compilador PAW sobre Granite 4.0 350M | No disponible | No disponible | 79,4 % extremo a extremo (mismas 20 tareas) | Apache-2.0 |
| `ibm-granite/granite-4.0-1b` | Modelo base denso | 1B (según el nombre) | No disponible | No disponible en la información proporcionada | Apache-2.0 |
| `ibm-granite/granite-4.0-micro` | Modelo base denso | 3,4B | No disponible | No disponible en la información proporcionada | Apache-2.0 |

## Limitaciones y advertencias

- Los datos de entrenamiento, las tareas retenidas y sus respuestas los generó `gpt-4.1-mini`; nadie verificó las respuestas y las tareas retenidas provienen del mismo generador que las de entrenamiento, por lo que las métricas pueden estar sesgadas al alza.
- El propio autor advierte de que un adaptador generado obtendrá puntuaciones inferiores a un adaptador ajustado específicamente para una tarea.
- El compilador no es un modelo de lenguaje autónomo: sin los scripts de `paw-simple-workshop/setup` y sin `PAW_RUNTIME_MANIFEST=runtime-granite-4.0-1b.json` apuntando al manifiesto de 1B, `compiler.py` apunta al intérprete de 350M y termina con error.
- La compilación exige unos 14 GB de memoria en CPU, muy por encima de lo que requiere la inferencia del paquete resultante.
- La model card menciona `ibm-granite/granite-4.0-1b` en el texto pero el campo `base_model` del repositorio es `ibm-granite/granite-4.0-micro`; conviene verificar la correspondencia exacta de nombres de modelo antes de integrarlo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan idiomas soportados; las especificaciones de tarea se escriben en inglés.
- No se han publicado datos de sesgos, tasas de alucinación ni comportamiento fuera de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frenchtoasters/paw-granite-compiler-1b
- Compilador de 350M: `frenchtoasters/paw-granite-compiler-350m`
- Proyecto Program-as-Weights: https://paw.dev
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Intérprete GGUF: https://huggingface.co/ibm-granite/granite-4.0-1b-GGUF
- Repositorio con los scripts de compilación: `ivv-cap-scan`, carpeta `paw-simple-workshop/setup` (sin URL directa en la información proporcionada)
