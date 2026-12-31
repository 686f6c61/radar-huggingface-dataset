# nekomario28/isaac-radeon-franka-smolvla-demo

## Resumen

`nekomario28/isaac-radeon-franka-smolvla-demo` es un ajuste fino (fine-tuning) de SmolVLA, el modelo de vision-lenguaje-accion (VLA) de LeRobot orientado a robotica, sobre el checkpoint base `lerobot/smolvla_base`. Lo publica el usuario nekomario28 y su proposito es demostrar la ejecucion de un modelo VLA de forma nativa en una GPU AMD Radeon RX 7800 XT bajo Linux, usando Isaac Lab v3.1 sin interfaz grafica (kitless), un path tracer con Vulkan Ray-Query y PyTorch sobre ROCm, todo a traves del puente `isaac-radeon-bridge`.

El modelo resuelve una tarea concreta: la elevacion de un cubo (cube lift) con un brazo robotico Franka en bucle cerrado. Recibe como entrada imagenes RGB de 128x128 de dos camaras (superior y de muneca), las posiciones articulares de 9 grados de libertad y un prompt de tarea, y produce fragmentos de accion de 8 dimensiones mediante flow matching en 20 pasos, sin acceso a la pose privilegiada del objeto. Los metadatos del Hub indican 450.046.176 parametros totales y la model card precisa que 99.880.992 corresponden al modulo experto de acciones entrenado.

Es relevante ahora como ejemplo reproducible de entrenamiento e inferencia de un VLA sobre hardware AMD, un nicho poco cubierto frente al ecosistema habitual de NVIDIA y CUDA. El autor reporta 128/128 elevaciones en recoleccion, un ajuste de 2000 pasos con pico de VRAM de 4,33 GB y una evaluacion en bucle cerrado de 16/16 sobre poses no vistas. La licencia es Apache-2.0, lo que facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) SmolVLA de LeRobot, con experto de acciones entrenado (fine-tuning de flow matching) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se documenta arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,9 GB, libreria lerobot) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino de `lerobot/smolvla_base`, un modelo VLA de la libreria LeRobot. La variante entrenada anade un experto de acciones de 99.880.992 parametros sobre un total de 450.046.176. La salida se genera mediante flow matching en 20 pasos, produciendo chunks de accion de 8 dimensiones a partir de un prompt de tarea, dos imagenes RGB de 128x128 (camara superior y de muneca) y las posiciones articulares de 9 grados de libertad del robot. La model card subraya que no se emplea pose privilegiada del objeto, lo que refuerza que todas las observaciones provienen de camaras y estado propioceptivo.

El ajuste se realizo durante 2000 pasos con tamano de lote 16, precision mixta bfloat16, pico de VRAM de 4,33 GB y un descenso de la perdida de 2,0749 a 0,0183 en 1119,48 segundos. Los datos de entrenamiento proceden de un proceso de recoleccion propio de 128 episodios con 128/128 elevaciones exitosas (100,0 %), sumando 10.240 frames y 59,72 segundos. La evaluacion se hizo en bucle cerrado con 16/16 exito sobre poses no vistas, elevacion media de +15,22 cm y 19,31 ms por paso para 8 entornos. El entrenamiento y la inferencia se ejecutan sobre ROCm en una AMD Radeon RX 7800 XT; no se documenta si hubo fases de RLHF ni DPO, ni la composicion del dataset base.

## Capacidades

- Generacion de acciones roboticas de 8 dimensiones a partir de observaciones visuales y propioceptivas.
- Control de un brazo Franka en tarea de elevacion de cubo con 9 grados de libertad.
- Acondicionamiento por prompt de tarea de lenguaje natural.
- Fusion de dos camaras RGB (128x128) sin pose privilegiada del objeto.
- Planificacion de acciones mediante flow matching en 20 pasos.
- Ejecucion en bucle cerrado con latencias de 19,31 ms por paso para 8 entornos.
- Inferencia nativa en GPU AMD Radeon via ROCm y Vulkan Ray-Query Path Tracer en Isaac Lab v3.1.
- Soporte de tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de razonamiento general, codigo o matematicas: no documentadas; el modelo es especifico de robotica.

## Casos de uso

- Elevacion de cubo con brazo Franka en simulacion: el modelo actua como politica en bucle cerrado recibiendo las imagenes de las dos camaras y las posiciones articulares, y devuelve chunks de accion de 8 dimensiones; es adecuado porque el ajuste fino se realizo directamente sobre esta tarea con 128 episodios y 16/16 exito en poses no vistas.
- Investigacion de manipulacion robotica con VLA de bajo coste: con 450 millones de parametros y un pico de 4,33 GB de VRAM durante el ajuste, permite iterar experimentos en una GPU de gama media sin depender de NVIDIA.
- Validacion de pipelines de robotica sobre AMD: el repositorio esta pensado para ejecutarse sobre Radeon RX 7800 XT con ROCm y el puente `isaac-radeon-bridge`, sirviendo como referencia de despliegue en hardware AMD dentro de Isaac Lab v3.1.
- Pruebas de deteccion de deriva en bucle cerrado: el modelo ofrece 19,31 ms por paso para 8 entornos, suficiente para probar control en tiempo casi real y medir la degradacion del seguimiento ante扰动 de camaras.
- Demostracion reproducible para docencia: los scripts de `isaac-radeon-bridge` permiten lanzar el demo completo con `demo-vla all --policy smolvla --wrist-cam` y grabar video, lo que simplifica la formacion.
- Baseline para nuevos ajustes finos: al ser un checkpoint pequeno y con licencia Apache-2.0, puede reentrenarse sobre otras tareas de manipulacion sin restricciones de uso comercial.
- Evaluacion de integracion entre SmolVLA y entornos Isaac Lab: valida la compatibilidad del formato LeRobot con el pipeline de simulacion sin interfaz grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de la propia tarea: recoleccion 128/128 (100,0 %, 10.240 frames, 59,72 s), perdida final del ajuste 0,0183 tras 2000 pasos, y evaluacion en bucle cerrado 16/16 (100,0 %) con una elevacion media de +15,22 cm y 19,31 ms por paso para 8 entornos.

| Metrica de tarea | Resultado |
|---|---|
| Tasa de exito en recoleccion | 128/128 (100,0 %) |
| Exito en bucle cerrado (poses no vistas) | 16/16 (100,0 %) |
| Elevacion media | +15,22 cm |
| Latencia por paso (8 entornos) | 19,31 ms |
| Perdida (inicio -> final) | 2,0749 -> 0,0183 |
| Pico de VRAM en ajuste | 4,33 GB |
| Tiempo de ajuste | 1119,48 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el ajuste fino con lote 16 y bfloat16 uso un pico de 4,33 GB, por lo que la inferencia en un solo entorno de SmolVLA deberia caber en hardware consumer con al menos 8-12 GB de VRAM.
- GPU recomendadas: AMD Radeon RX 7800 XT (validada por el autor con ROCm y Vulkan Ray-Query Path Tracer); no se documentan pruebas con NVIDIA, con A100, H100 ni con RTX 4090.
- Cabida en GPU consumer: si, segun el pico de 4,33 GB registrado en el ajuste sobre Radeon RX 7800 XT; el resto de modelos consumer no han sido validados en la informacion disponible.
- Opciones de despliegue: la ruta documentada es Isaac Lab v3.1 en modo kitless junto con el puente `isaac-radeon-bridge` y LeRobot; no hay referencias a vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de texto generative sino una politica VLA.
- Latencia y throughput estimados: 19,31 ms por paso para 8 entornos en Radeon RX 7800 XT; no se aportan otros datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nekomario28/isaac-radeon-franka-smolvla-demo` | 450.046.176 | no disponible | 16/16 en cube lift, +15,22 cm, 19,31 ms por paso (8 entornos) | Apache-2.0 | Hugging Face, 35 descargas, 1 like |
| `lerobot/smolvla_base` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | modelo base referenciado en la model card |
| Otros modelos VLA (p. ej. OpenVLA, Octo) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponibles |

No se dispone de datos suficientes para comparar con modelos VLA alternativos; la unica comparativa documentada es frente a `lerobot/smolvla_base`, del que deriva mediante fine-tuning.

## Limitaciones y advertencias

- Tarea muy acotada: el modelo se ajusto solo para elevacion de un cubo con brazo Franka; no hay evidencia de generalizacion a otras manipulaciones, objetos u ordenes.
- Dataset de entrenamiento muy pequeno (128 episodios, 10.240 frames, 59,72 segundos), lo que limita la robustez ante distribuciones de imagen o de estado distintas de las recogidas.
- Evaluacion en bucle cerrado limitada a 16 pruebas sobre poses no vistas; el 100 % de exito no implica generalizacion fuera de las condiciones de simulacion usadas.
- Dependencia fuerte del entorno Isaac Lab v3.1 y del puente `isaac-radeon-bridge`, con stack especifico (ROCm, Vulkan Ray-Query); el despliegue fuera de esa ruta no esta documentado.
- Idiomas soportados, contexto y cuantizaciones no disponibles; no se documentan riesgos de alucinacion de texto, pero si la posibilidad de acciones incorrectas en bucle cerrado.
- Sin evidencia de uso en robot fisico: las metricas provienen de simulacion, y transferir la politica a un Franka real requeriria validacion adicional.
- Licencia Apache-2.0 sin restricciones de uso comercial, pero el modelo base `lerobot/smolvla_base` puede tener condiciones propias que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nekomario28/isaac-radeon-franka-smolvla-demo
- Repositorio del puente: https://github.com/nekomario28/isaac-radeon-bridge
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Video de la evaluacion en bucle cerrado: `replay.mp4` (referenciado en el repositorio de Hugging Face).
