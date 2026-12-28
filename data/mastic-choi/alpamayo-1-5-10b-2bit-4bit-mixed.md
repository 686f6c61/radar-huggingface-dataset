# mastic-choi/Alpamayo-1.5-10B-2bit-4bit-mixed

## Resumen

Alpamayo-1.5-10B-2bit-4bit-mixed es una version cuantizada a baja precision del modelo nvidia/Alpamayo-1.5-10B (revision `b12f967150b28ca76775aadc89a6dcc3140041bc`), orientado a conduccion autonoma y robotica (pipeline `robotics`). Lo publica el usuario mastic-choi en Hugging Face bajo licencia OpenMDW 1.1, derivada de los pesos originales de NVIDIA. El objetivo es reducir la huella de memoria del modelo original de 20,6 GiB a unos 4,35 GiB en almacenamiento (4,36 GiB en la version empaquetada `packed/`, que incluye la LoRA), manteniendo la precision de prediccion de trayectorias.

La cuantizacion combina 2 y 4 bits segun el modulo: el MLP del modelo de lenguaje usa 2 bits en gate/up y 4 bits en down; atencion, embeddings y `lm_head` del modelo de lenguaje van a 2 bits; el action expert a 2 bits; y el vision encoder a 4 bits. Para compensar la perdida de precision se aplica una LoRA de restauracion (`lora_step279.safetensors`) junto con escalas AWQ para las partes de 2 bits. La evaluacion en Argoverse 2 val (100 muestras, 6 candidatos) da un minADE@6,4s de 1,864 m frente a 1,934 m en BF16, aunque los intervalos de confianza del 95 % incluyen cero, por lo que no se demuestra diferencia estadistica frente a BF16.

Su relevancia radica en que permite ejecutar un modelo de conduccion de 10B parametros en GPUs de gama profesional con poca memoria (pico de 5,42 GiB en PyTorch, proceso completo 5,84 GiB con la GPU limitada a 6,5 GiB), acercando este tipo de modelos a plataformas embebidas. El autor advierte explicitamente que **no se ha medido todavia en Jetson Orin** y que **no debe usarse para conducir un vehiculo real**.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con modelo de lenguaje, vision encoder y action expert (cabeza de difusion para trayectorias); detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 10B (segun el nombre del modelo base `nvidia/Alpamayo-1.5-10B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit y 4-bit por modulo; AWQ para las partes de 2 bits; computo opcional con pesos 2/4-bit x entradas INT8 (`--int8 llm`) |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 (pesos base NVIDIA); LoRA y escalas ajustados sobre Argoverse 2 (CC BY-NC-SA 4.0, no comercial) |
| Formato de pesos | safetensors (`packed/`, `lora_step279.safetensors`, `awq_scales.safetensors`) |

Detalle de bits por modulo segun `spec.txt`:

| Modulo | Bits |
|---|---|
| MLP del modelo de lenguaje (gate/up) | 2-bit |
| MLP del modelo de lenguaje (down) | 4-bit |
| Atencion del modelo de lenguaje, embedding, lm_head | 2-bit |
| Action expert | 2-bit |
| Vision encoder | 4-bit |

## Arquitectura y entrenamiento

El modelo es una version cuantizada de `nvidia/Alpamayo-1.5-10B`, un modelo de conduccion autonoma con tres componentes diferenciados: un modelo de lenguaje, un vision encoder y un action expert que produce trayectorias mediante un proceso de difusion (la model card menciona "10 diffusion steps" y una variante con 5 pasos). Los pesos se almacenan en 2 y 4 bits con escalas AWQ calculadas para las partes de 2 bits. La LoRA `lora_step279.safetensors` actua como correccion posterior a la cuantizacion y solo es compatible con el modelo que lleve las escalas indicadas.

El proceso de ajuste de la LoRA y las escalas AWQ se realizo sobre el split de entrenamiento de Argoverse 2 Sensor, distribuido bajo CC BY-NC-SA 4.0. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo RLHF o DPO. La model card transfiere al usuario la verificacion de los terminos no comerciales de Argoverse 2 antes de usar o redistribuir estos artefactos. La evaluacion se hizo sobre Argoverse 2 val (100 muestras, 6 candidatos) y el autor advierte que la configuracion de camaras y resolucion difiere de los datos de entrenamiento del modelo base, por lo que no deben compararse sus cifras con las de NVIDIA.

## Capacidades

- Prediccion de trayectorias para conduccion autonoma: genera 6 candidatos de trayectoria y se evalua con minADE@6,4s.
- Procesamiento multimodal: incluye un vision encoder de 4 bits para entrada de imagen (camaras) y un action expert que produce la salida de trayectoria.
- Integracion en pipelines de robotica: la etiqueta `pipeline_tag: robotics` y las etiquetas `autonomous-driving` y `robotics` indican su uso previsto.
- Inferencia en precision mixta: soporta computo en BF16 y computo entero opcional (`--int8 llm`) donde el modelo de lenguaje multiplica pesos de 2/4 bits por entradas INT8 con una escala por token; LoRA, vision encoder y action expert permanecen en BF16.
- Ajuste fino posterior: la LoRA de restauracion indica que la arquitectura es compatible con adaptadores LoRA, aunque no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues, de codigo, matematicas o thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de conduccion autonoma en banca de pruebas: ejecutar el modelo en un entorno de simulacion o en un bucle cerrado de investigacion con GPU de gama profesional, gracias al pico de 5,42 GiB en PyTorch frente a los 21,5 GiB del BF16.
- Prototipado en estaciones de trabajo con RTX A5000 o similar: el modelo cabe en una GPU de 8-12 GiB con cuantizacion mixta y permite iterar sobre el pipeline de percepcion y planificacion de trayectorias con latencias de 2,31-2,87 s por peticion.
- Investigacion academica con restriccion de memoria: republicar resultados comparando BF16 frente a 2/4-bit con el codigo MIT del repositorio, usando el test de precision reproducible sobre Argoverse 2 val.
- Reduccion de costes de almacenamiento en servidores de inferencia: el artefacto `packed/` ocupa 4,36 GiB y no requiere checkpoint base, por lo que simplifica el despliegue en infraestructura con cuotas de disco o memoria limitadas.
- Experimentacion con tecnicas de cuantizacion de modelos multimodales: el repositorio expone `spec.txt`, escalas AWQ y LoRA de restauracion, lo que sirve como referencia para aplicar 2/4-bit a combinaciones de LLM, vision encoder y action expert.
- Validacion de trade-offs precision-latencia: la model card documenta 5 frente a 10 pasos de difusion (2,53 s frente a 2,87 s en BF16, con +0,122 m de minADE), lo que permite elegir la configuracion segun presupuesto de latencia en simulacion.
- Exploracion de despliegue en plataformas embebidas: el autor senala que el modelo aun no se ha medido en Jetson Orin, por lo que este caso es una linea de trabajo futura y no un uso validado.

## Benchmarks y rendimiento

Resultados de precision en Argoverse 2 val (100 muestras, 6 candidatos), segun la model card:

| Modelo | minADE@6,4s | Diferencia vs BF16 [IC 95 %] |
|---|---:|---:|
| BF16 | 1,934 m | - |
| Este modelo, sin LoRA | 1,925 m | -0,008 [-0,264; 0,231] |
| Este modelo | 1,864 m | -0,070 [-0,278; 0,142] |
| `packed/`, computo entero | 1,917 m | -0,017 [-0,239; 0,215] |

Los intervalos incluyen cero en todos los casos, por lo que no se demuestra diferencia frente a BF16. La model card advierte que la configuracion de camaras y resolucion difiere de los datos de entrenamiento del modelo base, asi que estas cifras no son comparables con las publicadas por NVIDIA.

Rendimiento en RTX A5000 (una trayectoria, PyTorch limitado a 6,5 GiB):

| Metrica | BF16 compute | Computo entero (`--int8 llm`) |
|---|---:|---:|
| Memoria pico (PyTorch) | 5,42 GiB | 5,34 GiB |
| Proceso completo | 5,84 GiB | 5,80 GiB |
| Tiempo por peticion | 2,87 s | 2,31 s |
| Tiempo por peticion, 5 pasos de difusion (1,986 m, +0,122 m [-0,012; 0,258] vs 10 pasos) | 2,53 s | 1,96 s |

La memoria se midio sobre 10 muestras. El modelo BF16 original tarda 1,98 s en la misma GPU con un pico de 21,5 GiB: esta version reduce memoria, no tiempo. Las dos primeras filas de precision se midieron en la forma desempaquetada.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 5,42 GiB en PyTorch (BF16 compute) y 5,34 GiB con `--int8 llm`; proceso completo en torno a 5,8 GiB, medido limitando PyTorch a 6,5 GiB.
- Almacenamiento: 3,6 GB de repositorio; el modelo completo empaquetado (`packed/`) ocupa 4,36 GiB y no necesita el checkpoint base.
- GPU recomendadas: RTX A5000 (medida oficial de la model card). El modelo original BF16 requeria un pico de 21,5 GiB, lo que sugiere GPUs de 24 GiB o superiores (A100, H100, RTX 4090) para la version sin cuantizar.
- Cabe en GPU de consumo: si cabe en GPUs de 8-12 GiB con la cuantizacion mixta, aunque la model card solo aporta mediciones en RTX A5000 y no valida otros modelos.
- Opciones de despliegue: el repositorio proporciona un runtime propio (`python -m a2b.compact`) con kernel CUDA `kernel/gemv_lowbit.cu`; no se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,87 s por peticion en BF16 compute y 2,31 s con computo entero en RTX A5000; con 5 pasos de difusion, 2,53 s y 1,96 s respectivamente. No se reporta throughput en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `mastic-choi/Alpamayo-1.5-10B-2bit-4bit-mixed` | 10B | no disponible | minADE@6,4s 1,864 m en Argoverse 2 val | openmdw-1.1 (LoRA/escalas con terminos no comerciales) | Hugging Face |
| `nvidia/Alpamayo-1.5-10B` (BF16) | 10B | no disponible | minADE@6,4s 1,934 m en la misma evaluacion | openmdw-1.1 | Hugging Face |
| Otros modelos de conduccion autonoma de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no menciona modelos comparables de otros fabricantes ni cifras de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Uso prohibido en vehiculos reales: la model card indica explicitamente "Not for driving a real vehicle".
- Sin validacion en Jetson Orin: el autor senala que aun no se ha medido en esa plataforma, por lo que cualquier uso embebido es una incertidumbre.
- Memorizacion frente a precision: el modelo reduce memoria de 21,5 GiB a 5,4 GiB, pero es mas lento que el BF16 original (2,87 s frente a 1,98 s por peticion en BF16 compute).
- Los intervalos de confianza del 95 % de la evaluacion de precision incluyen cero, por lo que no hay evidencia estadistica de equivalencia con BF16.
- Los numeros de precision no son comparables con los de NVIDIA por diferencias en configuracion de camaras y resolucion.
- Restriccion comercial: la LoRA y las escalas se ajustaron sobre Argoverse 2 Sensor train (CC BY-NC-SA 4.0); hay que revisar esos terminos antes de usar o redistribuir el modelo con fines comerciales.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre sesgos, tasas de alucinacion o fallos del planificador en escenarios no cubiertos.
- Idiomas soportados no documentados.
- Dependencia de un kernel CUDA personalizado (`kernel/gemv_lowbit.cu`) y de un codigo de inferencia propio (MIT) para el modelo empaquetado.
- El modelo base es de revision fija (`b12f967150b28ca76775aadc89a6dcc3140041bc`); futuros cambios en `nvidia/Alpamayo-1.5-10B` pueden romper la reconstruccion desde el checkpoint base.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mastic-choi/Alpamayo-1.5-10B-2bit-4bit-mixed
- Modelo base: https://huggingface.co/nvidia/Alpamayo-1.5-10B
- Codigo de inferencia y evaluacion (MIT): https://github.com/mastic-choi/alpamayo-2bit (rama `low-bits`)
- Terminos de Argoverse 2: https://www.argoverse.org/about.html
