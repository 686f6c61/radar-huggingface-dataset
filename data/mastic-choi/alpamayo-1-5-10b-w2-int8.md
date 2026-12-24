# mastic-choi/Alpamayo-1.5-10B-W2-INT8

## Resumen

Alpamayo-1.5-10B-W2-INT8 es una copia cuantizada en solo peso (weight-only) del modelo NVIDIA Alpamayo 1.5 10B, un modelo vision-language-action (VLA) orientado a conduccion autonoma que recibe cuatro camaras y el historial del vehiculo (ego history) y produce un texto de razonamiento Chain-of-Causation junto con una trayectoria de 6,4 segundos. La cuantizacion la firma el usuario mastic-choi y reduce los pesos de 20,6 GiB en BF16 a 7,77 GiB, permitiendo ejecutar el modelo bajo un limite de 16 GiB de memoria de GPU en PyTorch.

Es relevante porque reduce el requisito oficial de 24 GB de VRAM a un montaje que cabe en GPUs consumer y estaciones de trabajo de 16 GiB. La cuantizacion es data-free (round-to-nearest), no hubo entrenamiento ni datos adicionales, y se aplica con formatos mixtos: 2 bits en las proyecciones gate/up del MLP del LM, 4 bits en la proyeccion down y INT8 en el resto. La computacion sigue en BF16, de modo que el ahorro es de memoria, no de velocidad. El autor anuncia un adaptador LoRA pendiente para recuperar la perdida de calidad del 2-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de NVIDIA Alpamayo 1.5, con LM, vision encoder y action expert (arquitectura exacta del base no disponible) |
| Parametros totales | 10B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (group 32) en MLP gate/up, 4-bit (group 128) en MLP down, INT8 (group 128) en atencion, lm_head, embeddings, vision encoder y action expert; RTN asimetrico con escala y zero FP16 por grupo |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (3 shards, 7,62 GiB), requieren el modelo base para las partes sin cuantizar (norms, biases, patch embedding) |

## Arquitectura y entrenamiento

El modelo base NVIDIA Alpamayo 1.5 10B es un VLA para conduccion autonoma: consume cuatro camaras y el historial del ego y genera un razonamiento Chain-of-Causation y una trayectoria de 6,4 s. La ficha disponible no detalla la arquitectura interna del base ni los datos de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO.

La variante cuantizada de mastic-choi aplica cuantizacion solo de peso mediante redondeo al mas cercano (RTN) asimetrico, con escala y zero en FP16 por grupo. El MLP del LM recibe 2 bits en gate/up (group 32) y 4 bits en down (group 128); el resto de modulos con pesos grandes usa INT8 (group 128). Los pesos se descomprimen al usarse y el computo permanece en BF16, por lo que la ganancia es de memoria y no de rendimiento. No hubo entrenamiento ni calibracion con datos. El autor indica que liberara por separado un adaptador LoRA para compensar el dano causado por los 2 bits.

## Capacidades

- Razonamiento de causa-efecto (Chain-of-Causation) a partir de cuatro camaras y del historial del vehiculo.
- Generacion de trayectorias de 6,4 s como salida accionable.
- Procesamiento multimodal de vision (entrada por imagenes de camaras).
- Arquitectura vision-language-action con un action expert dedicado.
- Ejecucion bajo limites estrictos de VRAM (16 GiB y 12 GiB medidos en PyTorch).
- Orientado a investigacion en conduccion autonoma y robotica.
- Tool calling, agentes, modo thinking y soporte multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en conduccion autonoma en hardware limitado: permite ejecutar el VLA completo en una GPU de 16 GiB con pico medido de 9,14 GiB, lo que facilita prototipado academico sin acceso a A100/H100.
- Validacion de politicas de planificacion de trayectorias en laboratorio: el modelo emite trayectorias de 6,4 s y texto de causalidad, utiles para analizar decisiones de conduccion antes de integrar en un stack real.
- Evaluacion comparativa de cuantizacion: sirve como caso de estudio de cuantizacion mixta 2-bit/4-bit/INT8 con mediciones reales de memoria en RTX A5000.
- Experimentos de percepcion con cuatro camaras en entornos simulados: el vision encoder mantiene INT8 y se apoya en el base BF16 para las capas sin cuantizar.
- Desarrollo de adaptadores LoRA sobre el modelo cuantizado: el autor planea un LoRA de recuperacion, y este repo sirve de base para experimentos de ajuste eficiente.
- Prototipado en estacion de trabajo con RTX A5000 o GPU consumer de 16 GiB para evaluar latencia y viabilidad antes de portar a TensorRT en Jetson Orin NX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion provista es de memoria en una RTX A5000:

| Metrica | BF16 base | Este modelo |
|---|---:|---:|
| Peso de los pesos | 20,6 GiB | 7,77 GiB |
| Bajo limite de 16 GiB | out of memory | ejecuta |
| Pico asignado (limites de 16 y 12 GiB) | - | 9,14 GiB |
| Memoria del proceso en `nvidia-smi` (con contexto CUDA) | - | 9.782 MiB |

El pico se midio con un adaptador LoRA de 0,14 GiB adjunto, por lo que es una cota superior. No se ha medido en Jetson.

## Requisitos de hardware

- VRAM para inferencia: 7,77 GiB de pesos y pico medido de 9,14 GiB asignados; 9.782 MiB de proceso en `nvidia-smi`.
- GPU recomendadas: RTX A5000 (medida por el autor), GPUs de 16 GiB o mas en PyTorch; el base BF16 requiere 24 GB.
- Cabe en GPU consumer con 16 GiB de VRAM; con 12 GiB de VRAM ejecuta segun la cota medida, aunque el pico reportado bajo ese limite es 9,14 GiB.
- Opciones de despliegue: entorno oficial NVlabs/alpamayo1.5 (Python 3.12, torch 2.8.0, transformers 4.57.1, atencion `sdpa`) con loader en mastic-choi/alpamayo-2bit; requiere descargar tambien el modelo base para las partes sin cuantizar. En Jetson Orin NX la ruta es TensorRT Edge-LLM, que no soporta 2 bits y exige recuantizar desde el modelo base.
- Latencia y throughput: no disponibles; el autor indica que al mantener el computo en BF16 el modelo no es mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Memoria de pesos | Disponibilidad |
|---|---|---|---|---|---|
| Alpamayo-1.5-10B-W2-INT8 | 10B | no disponible | OpenMDW-1.1 | 7,77 GiB | Hugging Face (mastic-choi) |
| nvidia/Alpamayo-1.5-10B (BF16) | 10B | no disponible | OpenMDW-1.1 | 20,6 GiB | Hugging Face (nvidia) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; el modelo base es un VLA para conduccion y la cuantizacion 2-bit degrada la calidad, sin LoRA de recuperacion disponible todavia.
- Limitaciones de contexto o idioma: informacion no disponible.
- Licencia: OpenMDW-1.1 heredada del modelo base; NVIDIA no avala este derivado. Uso permitido para investigacion, no para conducir un vehiculo real.
- El modelo requiere el modelo base descargado para ejecutar (norms, biases y patch embedding no cuantizados).
- Los pesos no son un motor TensorRT; en Jetson Orin NX hay que recuantizar desde el base a FP16, INT8 o INT4.
- Al mantener computo en BF16 no hay ganancia de velocidad, solo de memoria.
- Repo con 0 descargas y 0 likes en el momento de la consulta; estado experimental.

## Enlaces

- Hugging Face: https://huggingface.co/mastic-choi/Alpamayo-1.5-10B-W2-INT8
- Modelo base: https://huggingface.co/nvidia/Alpamayo-1.5-10B
- Codigo del loader: https://github.com/mastic-choi/alpamayo-2bit
- Entorno oficial: https://github.com/NVlabs/alpamayo1.5
- Feasibility en Orin: https://github.com/mastic-choi/alpamayo-2bit/blob/main/docs/ORIN_FEASIBILITY.md
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
