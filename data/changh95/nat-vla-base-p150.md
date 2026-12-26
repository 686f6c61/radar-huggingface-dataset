# changh95/nat-vla-base-p150

## Resumen

NAT-VLA-Base-P150 es un paquete de despliegue de un megakernel persistente y modular para el modelo de vision-lenguaje-accion (VLA) NAT-VLA-450M sobre el acelerador Tenstorrent Blackhole, en sus variantes p150 y QuietBox 2 p300c con una malla escalable de 11 por 10 nodos tensix. Lo publica el usuario changh95 en el Hub de Hugging Face, con codigo fuente asociado en el repositorio tt-lerobot, y no es un modelo entrenado desde cero: los pesos se descargan en tiempo de ejecucion desde ahad-j/nat-vla-450m y nunca se empaquetan en este repositorio.

El sistema implementa tres etapas persistentes sobre el chip: vision con SigLIP2-768 de 12 capas y proyector MLP, prefijo con LFM2-350M hibrido de 16 capas (10 ShortConv y 6 de atencion completa) y decodificacion autorregresiva de 14 tokens sobre un tokenizador de acciones de 25.600 entradas. Con una sola Blackhole la latencia unificada baja de 814,0 ms en CPU a 28,20 ms en dispositivo, lo que supone una aceleracion de 28,9 veces.

Su relevancia radica en que demuestra que un VLA de 450 millones de parametros puede ejecutarse con latencias compatibles con control robotico de bucle cerrado sobre hardware no GPU, manteniendo una paridad de 69 de 70 tokens exactos frente a FP32 y una correlacion minima de accion de 0,999951.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrido en tres etapas: SigLIP2-768 (vision) + proyector MLP + LFM2-350M hibrido (10 ShortConv + 6 FullAttn) + decodificacion autorregresiva; megakernel persistente TT-Metal/TTNN |
| Parametros totales | No disponible (el modelo base se denomina NAT-VLA-450M, sin desglose publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prefijo se ejecuta con cubetas de 64, 128 y 256 tokens; debate de accion de 14 tokens) |
| Tipos de cuantizacion | bf16 y bfp8 en decodificacion (presets medidos) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (campo `license: other` en el Hub) |
| Formato de pesos | Pesos gestionados por LeRobot v0.7.1; el repositorio no contiene pesos, se descargan desde ahad-j/nat-vla-450m |

## Arquitectura y entrenamiento

La arquitectura es un megakernel persistente dividido en tres etapas que residen simultaneamente en el chip. La etapa NAT_VISION ejecuta 12 capas de SigLIP2-768 mas un proyector MLP sobre dos camaras. La etapa NAT_PREFIX ejecuta 16 capas de LFM2-350M en configuracion hibrida, con 10 capas ShortConv y 6 de atencion completa, procesando secuencias en cubetas de hasta 128 tokens. La etapa NAT_DECODE realiza una decodificacion autorregresiva de 14 tokens sobre un vocabulario de acciones de 25.600 entradas, con un rendimiento de 1,545 ms por token a 379,2 GB/s en bf16 y 15,34 ms en total con decodificacion bfp8.

El paquete se distribuye como cinco anillos ELF de RISC, todos por debajo de 128 KiB (NAT_VISION 49,75 KiB, NAT_PREFIX 54,29 KiB y NAT_DECODE 54,02 KiB), con digest de fuente del kernel 915bd15eaaf284e6. La portabilidad con LeRobot se ha realizado sobre la version v0.7.1. En cuanto a entrenamiento, el repositorio es un artefacto de inferencia sobre el modelo base ahad-j/nat-vla-450m: no se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de acciones robotizadas mediante decodificacion autorregresiva de 14 tokens sobre un tokenizador de acciones de 25.600 entradas.
- Procesamiento de vision con dos camaras a traves de SigLIP2-768 de 12 capas y proyector MLP.
- Modelado de prefijo con contexto de hasta 256 tokens en la etapa NAT_PREFIX.
- Inferencia de baja latencia en dispositivo: 28,20 ms por ciclo completo en la configuracion b128.
- Paridad numerica con FP32: 69 de 70 tokens exactos y correlacion minima de accion PCC de 0,999951.
- Ejecucion de megakernel persistente con anillos ELF de menos de 128 KiB por etapa.
- Servicio HTTP mediante el servidor `code/server/app.py` con endpoint `/predict`.
- Soporte de multiples presets de rendimiento (b64, b128, b256).
- No se documenta soporte de tool calling, agentes, capacidades multilingues ni modos de razonamiento explicito.

## Casos de uso

- Control de manipulacion robotica en bucle cerrado: con 28,20 ms por ciclo completo en la configuracion b128, el modelo cumple con presupuestos de control de decenas de hercios sobre una unica Blackhole, algo fuera del alcance de la inferencia en CPU a 814 ms.
- Despliegue en estaciones perifericas con Tenstorrent QuietBox 2 p300c: el paquete soporta tanto p150 como p300c, por lo que puede desplegarse junto al entorno robotico sin depender de GPU.
- Politicas de vision-lenguaje-accion sobre dos camaras: la etapa NAT_VISION procesa dos flujos de camara en 3,05 ms, lo adecuado para configuraciones estereo o camara de muneca mas camara externa.
- Integracion con ecosistema LeRobot: la implementacion es una portacion completa de LeRobot v0.7.1, lo que permite reutilizar los pipelines, el formato de datos y el servidor de inferencia del ecosistema.
- Evaluacion de paridad numerica en produccion: la verificacion de 69 de 70 tokens exactos frente a FP32 y la correlacion PCC sirven como criterio de aceptacion al migrar politicas entrenadas en GPU a aceleradores Blackhole.
- Servicio de inferencia robotica via HTTP: el servidor `app.py` expone `/predict` en el puerto 20000, facilitando la integracion con orquestadores externos o entornos de simulacion.
- Investigacion en kernels persistentes: los cinco anillos ELF con limites de tamano y el digest del kernel permiten reproducir y auditar el empaquetado de un VLA completo en megakernel.

## Benchmarks y rendimiento

| Etapa o preset | Latencia mediana | p10 | p90 | Notas |
|---|---:|---:|---:|---|
| NAT_VISION (12L SigLIP2, 2 camaras) | 3,05 ms | 3,03 ms | 3,08 ms | Aislada |
| NAT_PREFIX (16L LFM2 hibrido, b128) | 3,55 ms | 3,52 ms | 3,57 ms | 10 ShortConv + 6 FullAttn |
| NAT_DECODE (14 tokens, 25,6k vocab) | 21,63 ms | 21,61 ms | 21,65 ms | 1,545 ms/token a 379,2 GB/s |
| Unificado b64 | 27,52 ms | no disponible | no disponible | Frente a 814,0 ms en CPU |
| Unificado b128 | 28,20 ms | no disponible | no disponible | 28,9 veces mas rapido que CPU |
| Unificado b256 | 30,81 ms | no disponible | no disponible | no disponible |

Metricas adicionales: paridad de 69 de 70 tokens exactos (98,6 %) frente a FP32, correlacion minima de accion PCC de 0,999951 y 15,34 ms de decodificacion con bfp8. Todas las mediciones corresponden a un unico chip Blackhole con malla escalable de 11 por 10. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole en formato p150 o QuietBox 2 p300c con malla tensix escalable de 11 por 10; no se documenta ejecucion en GPU.
- Presupuesto de memoria: el repositorio no indica huella de VRAM ni de memoria del chip; la decodificacion reporta 379,2 GB/s de ancho de banda efectivo.
- Cuantizacion disponible en dispositivo: bf16 y bfp8 (esta ultima reduce NAT_DECODE de 21,63 ms a 15,34 ms).
- No cabe en GPU de consumo por limitacion de backend: el paquete depende de TT-Metal y TTNN, no de CUDA ni de ROCm.
- Opciones de despliegue: servidor HTTP propio (`code/server/app.py`, puerto 20000) sobre LeRobot v0.7.1 y entorno `scripts/tt_env.sh 1chip 0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 28,20 ms por ciclo completo en b128, 27,52 ms en b64 y 30,81 ms en b256, con una mejora de 28,9 veces frente a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nat-vla-base-p150 (este) | Base NAT-VLA-450M | Hasta 256 tokens en prefijo | 28,20 ms/ciclo en una Blackhole; 69/70 tokens exactos frente a FP32 | lfm1.0 | En el Hub; peso descargado de ahad-j/nat-vla-450m |
| ahad-j/nat-vla-450m | 450 millones (aproximado por el nombre) | No disponible | No disponible | No disponible | En el Hub |
| Otros VLA de backend GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que el repositorio no referencia alternativas de la misma categoria sobre Tenstorrent ni sobre GPU.

## Limitaciones y advertencias

- El repositorio no contiene pesos; requiere descargar ahad-j/nat-vla-450m desde el Hub en tiempo de ejecucion, lo que introduce dependencia de red y de disponibilidad del modelo base.
- El descriptor de licencia es lfm1.0, marcado como `license: other` en el Hub; no se detallan las restricciones de uso comercial en la informacion disponible.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; el modelo es un VLA de acciones y no se ha evaluado como generador de texto general.
- La verificacion de paridad reporta 69 de 70 tokens exactos, por lo que existe una discrepancia residual frente a FP32 que debe considerarse en tareas de precision estricta.
- El despliegue esta vinculado a hardware Tenstorrent Blackhole y al stack TT-Metal/TTNN; no hay ruta documentada a GPU, CPU u otros aceleradores.
- Solo se han medido presets de 64, 128 y 256 tokens; no se especifican comportamientos fuera de esos rangos.
- El proyecto tiene 0 descargas y 0 likes en el Hub y fue creado el 26 de diciembre de 2026, por lo que no existe evidencia publica de uso en produccion.
- No se documentan procedimientos de cuantizacion adicionales, fine-tuning ni evaluacion en tareas robaticas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/nat-vla-base-p150
- Modelo base: https://huggingface.co/ahad-j/nat-vla-450m
- Repositorio del port a Blackhole: https://github.com/changh95/tt-lerobot
- Documentacion de servicio (`SERVING.md`): https://github.com/changh95/tt-lerobot/blob/main/SERVING.md
- Presets de rendimiento (`PERF_PRESETS.md`): https://github.com/changh95/tt-lerobot/blob/main/PERF_PRESETS.md
