# lightx2v/RealtimeWAM

## Resumen

RealtimeWAM es un modelo de accion-mundo (World Action Model, WAM) para robotica que genera acciones motrices en tiempo real a partir de observaciones visuales e instrucciones de tarea. Lo desarrolla el equipo de LightX2V (ModelTC) y se construye sobre el modelo de video Wan2.2-TI2V-5B, combinando la arquitectura Mixture-of-Transformers (MoT) con una destilacion a un solo paso de difusion. Su propuesta central es reducir la latencia de generacion de acciones de decenas o cientos de milisegundos a 12,2 ms (Fast-WAM) y 16,1 ms (Faster-WAM) en una sola NVIDIA H100, con una perdida de precision media inferior al 1 % frente a sus equivalentes multi-paso.

El modelo resuelve el cuello de botella de los WAM basados en difusion: la necesidad de multiples pasos de denoising incompatibles con el control robotico a alta frecuencia. Para ello aplica destilacion one-step, inferencia asincrona, CUDA Graph y kernels eficientes, logrando una aceleracion extremo a extremo de 24,55x sobre Fast-WAM y 13,56x sobre Faster-WAM. El resultado es un modelo que puede emitir comandos de accion a frecuencia de control real sin sacrificar de forma apreciable la calidad de las trayectorias.

Se publica bajo licencia Apache 2.0 con checkpoints para los benchmarks LIBERO, LIBERO-Plus y RoboTwin 2.0, en variantes basadas en Fast-WAM y Faster-WAM. El repositorio ocupa 72 GB e incluye pesos en formato .pt (PyTorch), codigo de inferencia y evaluacion, pero no codigo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) sobre Wan2.2-TI2V-5B, con destilacion de difusion a un paso |
| Parametros totales | no disponible (backbone de 5B en Wan2.2-TI2V-5B; total del WAM no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 (segun scripts de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch), con adaptadores LoRA del experto de accion ya fusionados |

## Arquitectura y entrenamiento

RealtimeWAM se apoya en un backbone de generacion de video Wan2.2-TI2V-5B y lo adapta a la prediccion de acciones mediante una arquitectura Mixture-of-Transformers, en la que un experto de accion se entrena sobre el modelo base de video. El modelo se presenta como el primer WAM de un solo paso con rendimiento casi sin perdidas, aplicable a cualquier arquitectura WAM basada en MoT. La destilacion one-step sustituye el muestreo multi-paso de difusion por una unica evaluacion del modelo, lo que elimina la mayor parte del coste computacional por inferencia.

La aceleracion se completa con inferencia asincrona (solapando la codificacion VAE con la generacion de acciones), CUDA Graph para reducir el overhead de lanzamiento de kernels y kernels optimizados. La latencia reportada incluye la codificacion VAE y excluye la codificacion de texto, que se realiza una vez por episodio. Se ofrecen checkpoints con los adaptadores LoRA del experto de accion ya fusionados, lo que simplifica el despliegue. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones de tarea (pipeline de robotica).
- Inferencia en un solo paso de difusion, con latencia de 12,2 ms (Fast-WAM) y 16,1 ms (Faster-WAM) en H100.
- Control en tiempo real apto para bucles de control de alta frecuencia.
- Evaluacion integrada en los benchmarks LIBERO, LIBERO-Plus y RoboTwin 2.0.
- Soporte de precision BF16 y FP8 para despliegue en produccion.
- Inferencia asincrona con solapamiento de codificacion VAE.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Manipulacion robotica en tiempo real: el modelo emite acciones en 12-16 ms, lo que permite cerrar bucles de control a decenas de hercios en brazos manipuladores sin acumular latencia perceptible.
- Investigacion en aprendizaje por imitacion: los checkpoints para LIBERO y LIBERO-Plus permiten reproducir y comparar resultados de politicas visuales sobre tareas estandarizadas de manipulacion.
- Evaluacion de politicas en simulacion: la integracion con RoboTwin 2.0 facilita validar agentes en entornos simulados antes de transferirlos a hardware real.
- Despliegue en estaciones con GPU unica: al caber en una H100 y ofrecer variantes FP8, es viable montar un puesto de inferencia robotica sin clúster multi-GPU.
- Prototipado de tareas pick-and-place y ensamblaje: el modelo condiciona acciones a instrucciones de tarea, lo que agiliza iterar sobre nuevas consignas sin reentrenar desde cero.
- Base para destilacion y optimizacion: al ser un WAM one-step sobre arquitectura MoT, sirve como referencia para investigar tecnicas de aceleracion de modelos de accion.

## Benchmarks y rendimiento

| Metrica | RealtimeWAM (Fast-WAM) | RealtimeWAM (Faster-WAM) |
|---|---|---|
| Aceleracion extremo a extremo | 24,55x | 13,56x |
| Latencia por accion (H100) | 12,2 ms | 16,1 ms |
| Caida media de precision vs. multi-paso | < 1 % | < 1 % |
| Benchmarks evaluados | LIBERO, LIBERO-Plus, RoboTwin 2.0 | LIBERO, LIBERO-Plus, RoboTwin 2.0 |

No se han publicado en la informacion disponible las puntuaciones absolutas por benchmark (tasas de exito por tarea), solo la comparacion relativa frente a los modelos multi-paso.

## Requisitos de hardware

- GPU recomendada: NVIDIA H100 para las cifras de latencia publicadas (12,2 ms y 16,1 ms).
- VRAM estimada: no disponible de forma explicita; el backbone parte de un modelo de 5B y el repositorio completo ocupa 72 GB, por lo que se requiere una GPU de datacenter con memoria amplia.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 ni similares.
- Precisones soportadas: BF16 y FP8.
- Despliegue: entorno LightX2V (Docker recomendado), con scripts de inferencia y evaluacion; CUDA 12.8 y PyTorch 2.7.1 para evaluacion.
- Throughput: no disponible mas alla de la latencia por accion reportada.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | Latencia (H100) | Licencia |
|---|---|---|---|---|
| RealtimeWAM (Fast-WAM) | Wan2.2-TI2V-5B + Fast-WAM | WAM one-step destilado | 12,2 ms | Apache 2.0 |
| RealtimeWAM (Faster-WAM) | Wan2.2-TI2V-5B + Faster-WAM | WAM one-step destilado | 16,1 ms | Apache 2.0 |
| Fast-WAM (multi-paso) | Wan2.2-TI2V-5B | WAM de difusion multi-paso | ~299 ms (derivado de 24,55x) | no disponible |
| Faster-WAM (multi-paso) | Wan2.2-TI2V-5B | WAM de difusion multi-paso | ~218 ms (derivado de 13,56x) | no disponible |

Las latencias de los modelos multi-paso se derivan aritmeticamente de los factores de aceleracion publicados y deben tomarse como estimaciones. No se dispone de comparacion con otros WAM de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No se publica codigo de entrenamiento, lo que limita la reproducibilidad completa y el ajuste fino desde cero.
- Solo se ofrecen checkpoints para LIBERO, LIBERO-Plus y RoboTwin 2.0; el rendimiento en otros dominios roboticos no esta validado.
- La latencia publicada excluye la codificacion de texto (una vez por episodio) e incluye la codificacion VAE; las cifras dependen del hardware y del pipeline exacto.
- No se documentan sesgos, riesgos de alucinacion en el sentido linguistico ni cobertura idiomatica, al tratarse de un modelo de accion y no de texto.
- El uso en robots reales exige validacion de seguridad independiente; el modelo no incorpora garantias de seguridad fisica.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (Wan2.2-TI2V-5B, Fast-WAM, Faster-WAM) antes de desplegar en produccion.
- El tamano del repositorio (72 GB) y los requisitos de GPU de datacenter encarecen el despliegue en entornos pequenos.

## Enlaces

- Hugging Face: https://huggingface.co/lightx2v/RealtimeWAM
- Paper (arXiv): https://arxiv.org/abs/2610.06617
- Repositorio LightX2V: https://github.com/ModelTC/LightX2V
- Documentacion LightX2V (ingles): https://lightx2v-en.readthedocs.io/en/latest/
- Documentacion LightX2V (chino): https://lightx2v-zhcn.readthedocs.io/zh-cn/latest/
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base Fast-WAM: https://huggingface.co/yuanty/fastwam
- Modelo base Faster-WAM: https://huggingface.co/hustvl/FasterWAM
