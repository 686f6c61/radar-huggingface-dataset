# embedl/Alpamayo2-Edge

## Resumen

Alpamayo2-Edge es un modelo vision-language-action (VLA) orientado a conduccion autonoma, publicado por embedl como una optimizacion del modelo base nvidia/Alpamayo2-Edge. Embedl es una compania especializada en compresion y despliegue eficiente de modelos, y en esta version aplica tecnicas de cuantizacion (NVFP4 y MXFP8) junto con el runtime TensorRT-EdgeLLM para ejecutar el modelo en dispositivos embebidos como la plataforma NVIDIA Jetson Thor. El objetivo es llevar un VLA de conduccion autonoma a hardware de borde con requisitos de potencia y latencia compatibles con un vehiculo.

El modelo hereda la tarea del base: procesar entradas visuales (camaras) y producir acciones de conduccion, combinando percepcion y planificacion en un unico modelo. La contribucion de embedl es el pipeline de optimizacion y el empaquetado para despliegue en Jetson, no un reentrenamiento desde cero; la model card lo etiqueta como finetune del base.

Es relevante porque los VLA de conduccion suelen requerir GPUs de datacenter para inferencia en tiempo real, y esta variante demuestra un camino hacia el despliegue en el vehiculo con formatos de cuantizacion de baja precision (4 y 8 bits) sobre TensorRT-EdgeLLM. El acceso esta restringido (gated) y la licencia es propietaria (embedl-software-2.1), lo que limita su uso a quienes acepten las condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | embedl-software-2.1 (propietaria, acceso gated) |
| Formato de pesos | no disponible (optimizado para TensorRT-EdgeLLM) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base nvidia/Alpamayo2-Edge ni de esta variante. Por los tags (vision-language-action, autonomous-driving) se trata de un modelo que combina un encoder visual con un backbone de lenguaje y una cabeza de acciones, pero no se especifican el tipo de transformer, el numero de parametros ni la composicion del dataset de entrenamiento.

Lo que si documenta la model card es el proceso de optimizacion de embedl: cuantizacion a NVFP4 y MXFP8 y compilacion para TensorRT-EdgeLLM, orientada a la GPU integrada de NVIDIA Jetson Thor. No hay informacion sobre si hubo RLHF, DPO u otras etapas de alineamiento, ni sobre el volumen de tokens de entrenamiento.

## Capacidades

- Percepcion visual y generacion de acciones de conduccion (vision-language-action).
- Procesamiento de escenas de trafico a partir de entradas de camara, segun la tarea declarada del modelo base.
- Inferencia en hardware de borde (Jetson Thor) mediante TensorRT-EdgeLLM.
- Ejecucion con pesos cuantizados en NVFP4 y MXFP8.
- Soporte de tool calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Conduccion autonoma embebida: el modelo se ejecutaria en la unidad de computo del vehiculo (Jetson Thor) para traducir imagenes de camara en acciones de conduccion, aprovechando la cuantizacion para cumplir los limites de potencia y latencia del entorno automotriz.
- Prototipado de ADAS en banco de pruebas: integracion en plataformas de desarrollo con Jetson Thor para validar politicas de conduccion antes de pasar a hardware de produccion.
- Investigacion en VLA para robotica: el pipeline de cuantizacion de embedl sirve como referencia para llevar otros modelos vision-language-action a dispositivos de borde.
- Evaluacion de cuantizacion en tareas de percepcion: comparar el comportamiento del modelo en NVFP4 frente a MXFP8 para medir la perdida de calidad en la prediccion de acciones.
- Despliegue en flotas con computo limitado: escenarios donde no es viable una GPU de datacenter y se necesita inferencia local con consumo reducido.
- Benchmarking de runtimes de borde: usar el modelo como carga de trabajo para medir throughput y latencia de TensorRT-EdgeLLM en Jetson Thor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano del modelo base, que no se especifica.
- GPU objetivo: NVIDIA Jetson Thor (GPU integrada), segun la model card.
- Compatibilidad con GPUs de datacenter (A100, H100) o consumer (RTX 4090): no disponible.
- Runtime de despliegue: TensorRT-EdgeLLM; otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan indicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| embedl/Alpamayo2-Edge | no disponible | no disponible | embedl-software-2.1 | Gated en Hugging Face |
| nvidia/Alpamayo2-Edge (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA de conduccion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones en Hugging Face antes de descargar.
- Licencia propietaria embedl-software-2.1: el uso comercial esta sujeto a los terminos de embedl; no es una licencia open source.
- Sin datos publicados de parametros, contexto ni benchmarks: dificil evaluar su calidad frente al modelo base.
- La cuantizacion a NVFP4/MXFP8 puede introducir degradacion en la precision de las acciones predichas; no se documenta el impacto.
- Modelo especifico de conduccion autonoma: no es un modelo de proposito general y su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Sin informacion sobre idiomas soportados ni sobre el dataset de entrenamiento, lo que impide evaluar cobertura geografica o de condiciones de conduccion.
- Dependencia de TensorRT-EdgeLLM y Jetson Thor: el despliegue en otras plataformas no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/embedl/Alpamayo2-Edge
- Modelo base: https://huggingface.co/nvidia/Alpamayo2-Edge
