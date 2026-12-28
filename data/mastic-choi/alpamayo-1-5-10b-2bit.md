# mastic-choi/Alpamayo-1.5-10B-2bit

## Resumen

Alpamayo-1.5-10B-2bit es una version cuantizada a muy bajo numero de bits del modelo nvidia/Alpamayo-1.5-10B (revision `b12f967150b28ca76775aadc89a6dcc3140041bc`), orientado a conduccion autonoma y robotica. La publica el usuario de Hugging Face mastic-choi y reduce el checkpoint original de 20,6 GiB a aproximadamente 4,27 GiB, incluyendo una LoRA de recuperacion de precision y las escalas AWQ necesarias.

El paquete cuantizado almacena la practicamente totalidad de los pesos en 2 bits, con la excepcion de las proyecciones down del MLP del modelo de lenguaje, que se mantienen en 4 bits. La idea es hacer viable la inferencia de un modelo de 10.000 millones de parametros en GPU de gama workstation o consumer con un pico de memoria cercano a los 5,3 GiB de PyTorch, a cambio de un aumento de latencia moderado frente al BF16 original.

Es relevante ahora porque combina tecnicas de cuantizacion extrema (AWQ + 2 bits) con una LoRA entrenada para restaurar la precision, y porque incluye un formato empaquetado (`packed/`) que se ejecuta sin necesidad de cargar el checkpoint base. El aviso del propio autor es explicito: no se ha medido en Jetson Orin y no debe usarse para conducir un vehiculo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base NVIDIA Alpamayo-1.5-10B con cuantizacion 2/4 bits; incluye modelo de lenguaje, vision encoder y action expert |
| Parametros totales | 10B (modelo base); numero exacto de parametros del checkpoint cuantizado no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits en casi todos los modulos; 4 bits en las proyecciones down del MLP del LM; escalas AWQ para las partes de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1; la LoRA y las escalas se ajustaron sobre Argoverse 2 (CC BY-NC-SA 4.0) |
| Formato de pesos | safetensors (`lora_step279.safetensors`, `awq_scales.safetensors`) y directorio `packed/` con almacenamiento real de 2/4 bits (4,27 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo nvidia/Alpamayo-1.5-10B, un modelo multimodal con un modelo de lenguaje de 10.000 millones de parametros, un vision encoder y un modulo denominado action expert, asociado a la generacion de trayectorias para conduccion autonoma. El autor no describe en la model card la arquitectura interna detallada del modelo base; los datos disponibles se refieren unicamente al proceso de cuantizacion.

Sobre el checkpoint base, mastic-choi aplica cuantizacion de 2 bits a la atencion, el embedding y la lm_head del modelo de lenguaje, al action expert y al vision encoder, mientras que las proyecciones down del MLP se mantienen en 4 bits. Se calculan escalas AWQ para las partes de 2 bits y se entrena una LoRA (`lora_step279.safetensors`, 279 pasos) sobre el split de entrenamiento de Argoverse 2 Sensor para compensar la perdida de precision. El autor tambien publica una variante con el vision encoder en 4 bits (`Alpamayo-1.5-10B-2bit-4bit-mixed`), sin diferencias de precision demostradas entre ambas.

El despliegue usa un kernel CUDA propio (`kernel/gemv_lowbit.cu`) para el formato empaquetado. Con la opcion `--int8 llm`, el modelo de lenguaje multiplica pesos de 2/4 bits por entradas INT8 con una escala por token; la LoRA, el vision encoder y el action expert permanecen en BF16. Sin esa opcion, todo se calcula en BF16. No se indica si el modelo base recibio RLHF, DPO u otro tipo de alineamiento.

## Capacidades

- Prediccion de trayectorias para conduccion autonoma: genera trayectorias futuras sobre escenas de camara, evaluadas en Argoverse 2 con metrica minADE@6.4s.
- Procesamiento multimodal: integra un vision encoder que consume imagenes de camara.
- Modulo action expert especifico para el dominio de conduccion.
- Inferencia acelerada por kernel CUDA propio para pesos de 2/4 bits, con modo de computo INT8 para el modelo de lenguaje.
- Generacion por pasos de difusion: la model card menciona 10 pasos de difusion por defecto y pruebas con 5 pasos (precision no medida).
- Soporte de LoRA de correccion de precision tras la cuantizacion.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de planificacion de trayectorias en investigacion academica: el modelo puede ejecutarse sobre datasets como Argoverse 2 en una sola GPU con 6,5 GiB de memoria capada, lo que permite repetir experimentos de generacion de trayectorias en entornos sin acceso a hardware de centro de datos.
- Evaluacion de tecnicas de cuantizacion extrema: al incluirse las escalas AWQ, la LoRA y el codigo de evaluacion, sirve como banco de pruebas reproducible para comparar BF16 frente a 2/4 bits con computo BF16 o INT8 en la misma metrica (minADE@6.4s).
- Inferencia en estaciones de trabajo con RTX A5000 o GPU de VRAM similar: el consumo medido de 5,24-5,34 GiB de PyTorch frente a los 21,5 GiB del BF16 permite ejecutar el modelo en paralelo con otros procesos en una GPU de 24 GB.
- Despliegue embarcado en robotica cuando la memoria es la restriccion dominante: el modelo ahorra memoria (de 21,5 GiB a unos 5,3 GiB de pico), aunque el autor advierte de que no se ha medido en Jetson Orin y de que la latencia aumenta (2,31-2,88 s por peticion frente a 1,98 s del BF16).
- Reduccion de coste de almacenamiento y distribucion de checkpoints: el directorio `packed/` ocupa 4,27 GiB y no necesita el checkpoint base de 20,6 GiB, lo que simplifica la distribucion de artefactos en entornos de CI o en nodos de computo con cuota de disco.
- Integracion en pipelines de investigacion con requisitos de memoria estrictos: el limite configurable (`--cap-gib 6.5`) y la eleccion de computo INT8 permiten ajustar el consumo a presupuestos de memoria concretos, a costa de validar caso a caso la precision.

## Benchmarks y rendimiento

Precision en Argoverse 2 val (100 muestras, 6 candidatos), metrica minADE@6.4s:

| Modelo | minADE@6.4s | Diferencia vs BF16 [IC 95 %] |
|---|---:|---:|
| BF16 (base) | 1,934 m | referencia |
| Este modelo, sin LoRA | 1,966 m | +0,032 [-0,321; 0,408] |
| `packed/`, computo BF16 | 1,860 m | -0,074 [-0,292; 0,136] |
| `packed/`, computo entero | 1,913 m | -0,021 [-0,248; 0,196] |

Los intervalos de confianza incluyen el cero, por lo que no se demuestra diferencia frente al BF16. El autor advierte de que la disposicion y resolucion de camaras difieren de los datos de entrenamiento del modelo base, asi que estos numeros no deben compararse con los publicados por NVIDIA.

Memoria y velocidad en una RTX A5000 (una trayectoria, PyTorch capado a 6,5 GiB):

| Metrica | Computo BF16 | Computo entero (`--int8 llm`) |
|---|---:|---:|
| Memoria pico (PyTorch) | 5,34 GiB | 5,24 GiB |
| Memoria pico del proceso completo | 5,77 GiB | 5,70 GiB |
| Tiempo por peticion | 2,88 s | 2,31 s |
| Tiempo por peticion, 5 pasos de difusion en lugar de 10 (precision no medida) | 2,53 s | 1,98 s |

La memoria se midio sobre 10 muestras. El modelo BF16 original tarda 1,98 s en la misma GPU con un pico de 21,5 GiB: segun el autor, este modelo ahorra memoria, no tiempo. La fila sin LoRA se midio sobre la forma desempaquetada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,27 GiB de pesos empaquetados; pico medido de 5,24-5,34 GiB de PyTorch y 5,70-5,77 GiB del proceso completo, con limite de 6,5 GiB.
- GPU recomendadas: RTX A5000 (medida por el autor); el ajuste en tarjetas consumer de 8 GB o mas depende de soporte del kernel CUDA propio y de la memoria del proceso, no verificado en la model card.
- Cabe en GPU consumer: si, con un perfil de memoria cercano a 5,7 GiB, siempre que se compile `kernel/gemv_lowbit.cu`; no se indica una lista concreta de tarjetas validadas.
- Opciones de despliegue: script de linea de comandos `a2b.compact demo` sobre el directorio `packed/`, PyTorch con CUDA y el kernel propio de GEMV de bajo bit. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,88 s por peticion con computo BF16 y 2,31 s con `--int8 llm` en RTX A5000 para una trayectoria; 2,53 s y 1,98 s con 5 pasos de difusion. No se reporta throughput agregado por lote.
- Entrenamiento o ajuste: se distribuye una LoRA, pero no se detallan requisitos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Argoverse 2, minADE@6.4s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mastic-choi/Alpamayo-1.5-10B-2bit | 10B (base) | no disponible | 1,913 m con computo entero; 1,860 m con BF16 empaquetado | OpenMDW-1.1; LoRA y escalas sobre Argoverse 2 (CC BY-NC-SA 4.0) | Hugging Face, repo de 0,2 GB de metadatos mas `packed/` |
| nvidia/Alpamayo-1.5-10B (BF16) | 10B | no disponible | 1,934 m (medido por el autor en su configuracion) | OpenMDW-1.1 | Hugging Face, 20,6 GiB |
| mastic-choi/Alpamayo-1.5-10B-2bit-4bit-mixed | 10B (base) | no disponible | sin diferencia demostrada frente a la variante 2-bit | OpenMDW-1.1; LoRA y escalas sobre Argoverse 2 | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables de conduccion autonoma del mismo tamano.

## Limitaciones y advertencias

- No se ha medido en Jetson Orin; el rendimiento en hardware embarcado es desconocido.
- El autor indica explicitamente que el modelo no debe usarse para conducir un vehiculo real.
- Los resultados de precision se obtuvieron con una disposicion y resolucion de camara distintas de las de entrenamiento del modelo base; no son comparables con los numeros de NVIDIA.
- Las diferencias frente al BF16 tienen intervalos de confianza que incluyen el cero: no se demuestra equivalencia ni superioridad estadistica con 100 muestras.
- La evaluacion se limita a 100 muestras de Argoverse 2 val con 6 candidatos, una muestra reducida para extraer conclusiones de produccion.
- La LoRA y las escalas AWQ se ajustaron sobre Argoverse 2 Sensor train, con licencia CC BY-NC-SA 4.0; hay que revisar esos terminos no comerciales antes de usar o redistribuir esos ficheros.
- La licencia OpenMDW-1.1 se hereda de los pesos de NVIDIA; no se detallan restricciones adicionales en la model card.
- El uso de `--int8 llm` reduce el tiempo por peticion, pero exige compilar el kernel CUDA propio `kernel/gemv_lowbit.cu`.
- El modelo no ahorra tiempo frente al BF16 original (2,31-2,88 s frente a 1,98 s en RTX A5000): el beneficio es de memoria.
- El modo de 5 pasos de difusion reduce la latencia, pero la precision no esta medida.
- No hay informacion sobre idiomas, longitud de contexto, sesgos, tasas de alucinacion ni sobre capacidades de tool calling o agentes.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El modelo es una cuantizacion derivada, no un checkpoint oficial de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/mastic-choi/Alpamayo-1.5-10B-2bit
- Variante con vision encoder en 4 bits: https://huggingface.co/mastic-choi/Alpamayo-1.5-10B-2bit-4bit-mixed
- Modelo base: https://huggingface.co/nvidia/Alpamayo-1.5-10B
- Codigo (MIT), rama `low-bits`: https://github.com/mastic-choi/alpamayo-2bit
- Terminos de Argoverse 2: https://www.argoverse.org/about.html
