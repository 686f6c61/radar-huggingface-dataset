# gatilin/Kinesis-JEPA-v2

## Resumen

Kinesis-JEPA v2 es un modelo de mundo latente visuomotor de 5,93 millones de parametros desarrollado por el usuario gatilin, concebido como el componente de prediccion y planificacion del sistema Kinesis, un agente robotico de tiempo real (Robot-Using Agent) para manipulacion. El modelo no genera texto ni imagenes: aprende una representacion latente del estado del robot y del entorno, predice la evolucion de ese estado a 16 pasos de horizonte y sintetiza objetivos latentes condicionados por lenguaje natural.

Su relevancia actual radica en que aborda tres problemas clasicos de los world models para robotica: el colapso dimensional en el aprendizaje auto-supervisado (que resuelve con un codificador objetivo EMA y una guarda VICReg de rango completo), la fragilidad ante corrupcion sensorial (con un modulo de latent coasting activado por sorpresa) y la necesidad de condicionamiento por lenguaje sin coordenadas 3D privilegiadas (mediante alineacion tangente centrada sin plantillas, ZT-CTA). Todo ello con un presupuesto de parametros muy reducido, lo que permite inferencia a 246 Hz en una GPU Apple M3 Max.

El modelo se distribuye en formato PyTorch y safetensors bajo licencia Apache 2.0, con un checkpoint principal robusto y un checkpoint de ablacion limpia para reproducir la tabla comparativa de cuatro variantes publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo latente visuomotor (JEPA) con codificador objetivo EMA, predictor de rollout BPTT factorizado temporalmente 4x4 y actor de chunks de intencion de 16 pasos |
| Parametros totales | 5.935.394 (5,93 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de prediccion de 16 pasos; dimension latente de 256) |
| Tipos de cuantizacion | No disponible (checkpoint exportado en F32) |
| Idiomas soportados | No disponible (el modulo de lenguaje consume embeddings BERT de 768 dimensiones) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`kinesis_jepa_v2.pt`) y safetensors (`model.safetensors`, F32) |

## Arquitectura y entrenamiento

Kinesis-JEPA v2 es un modelo de mundo latente basado en el paradigma JEPA (Joint Embedding Predictive Architecture), no un transformer generativo de texto. Su entrada combina tres modalidades: una representacion visual de doble vista espacial-semantica extraida con DINOv2 (896 dimensiones: 448 de vista externa y 448 de vista de muneca), propiocepcion del brazo Franka Panda (9 dimensiones) y embeddings de texto BERT anclados (768 dimensiones). El codificador proyecta estas entradas a un espacio latente de 256 dimensiones.

El entrenamiento incorpora tres innovaciones tecnicas destacadas. En primer lugar, un codificador objetivo con actualizacion EMA junto con una guarda VICReg de varianza-covarianza de rango completo, que evita el colapso dimensional y mantiene un rango efectivo de 24,95 en distribucion y 25,25 fuera de distribucion, con cero dimensiones muertas. En segundo lugar, un predictor de rollout con retropropagacion a traves del tiempo (BPTT) factorizado temporalmente en una rejilla 4x4, complementado con un residuo de dinamica de un paso, que alcanza una similitud coseno de 0,9758 y un error relativo L2 de 0,1213 a 16 pasos. En tercer lugar, la tecnica ZT-CTA (Zero-Template Centered Tangent Alignment), que sintetiza objetivos latentes condicionados por lenguaje mediante `z_goal = z_t + m_hat` sin necesidad de coordenadas 3D privilegiadas.

El modelo se entrena sobre datos de simulacion de manipulacion (MuJoCo y el benchmark LIBERO) con randomizacion de dominio y corrupcion sensorial, e incorpora un actor de chunks de intencion de 16 pasos libre de confusion causal y un mecanismo de latent coasting activado por sorpresa. No se especifica en la informacion disponible el numero total de tokens o frames de entrenamiento para esta version concreta.

## Capacidades

- Prediccion de dinamica latente a 16 pasos de horizonte con alta fidelidad (`cos(t+16) = 0.9758`, `rel_L2(t+16) = 0.1213`).
- Codificacion visual de doble vista (externa y de muneca) mediante caracteristicas DINOv2 de 896 dimensiones.
- Integracion de propiocepcion del robot (9 dimensiones del Franka Panda) en el espacio latente.
- Condicionamiento por lenguaje natural mediante embeddings BERT de 768 dimensiones, con un 58,3 % de acierto en inversion de verbos antonimos no vistos.
- Sintesis de objetivos latentes condicionados por lenguaje sin coordenadas 3D privilegiadas (ZT-CTA).
- Generacion de chunks de accion de 16 pasos x 7 dimensiones para control visuomotor.
- Deteccion de anomalias y sorpresa mediante ROC-AUC de 0,9976 (1,0000 en teletransporte, 0,9952 en deslizamiento de agarre).
- Tolerancia a corrupcion sensorial: mantiene un 37,5 % (3/8) de exito en LIBERO puramente visual bajo 20 % de apagado de camara, ruido gaussiano (`sigma=18`) y oclusion aleatoria, sin caida respecto a RGB limpio.
- Latent coasting activado por sorpresa que reduce la sorpresa visual media un 46,2 % bajo corrupcion.
- No es un modelo de lenguaje: no genera texto, codigo ni conversacion.

## Casos de uso

- Control visuomotor de manipulacion robotica: el modelo predice chunks de accion de 16 pasos a partir de observaciones visuales y propioceptivas, lo que permite cerrar el bucle de control a 246 Hz en hardware de consumo. Es adecuado porque su latencia de 4,06 ms en MPS encaja en bucles de control en tiempo real.
- Planificacion condicionada por lenguaje en robots de mesa: dado un objetivo en lenguaje natural, sintetiza un objetivo latente con ZT-CTA y planifica acciones hacia el sin necesidad de coordenadas 3D privilegiadas, lo que facilita el despliegue en entornos reales donde no hay mocap ni etiquetas de pose.
- Deteccion de fallos de agarre y anomalias en produccion: el modulo de sorpresa (ROC-AUC 0,9976) identifica deslizamientos de agarre y teletransportes, permitiendo abortar o reintentar maniobras antes de que se produzca un dano o una perdida de pieza.
- Operacion bajo condiciones sensoriales degradadas: con latent coasting y entrenamiento con randomizacion de dominio, mantiene el 37,5 % de exito en LIBERO puramente visual con apagado de camara, ruido y oclusion, lo que lo hace apto para entornos industriales con iluminacion variable o camaras sucias.
- Investigacion en world models y representaciones latentes: los checkpoints de ablacion (M1, M2, M3 limpio y M3 robusto) permiten reproducir la tabla controlada de cuatro modelos y estudiar el efecto de EMA, VICReg y ZT-CTA por separado.
- Prototipado rapido de agentes roboticos embodied: al ser un modelo de 5,93 M de parametros con checkpoint de 0,1 GB, se puede cargar en CPU o en una GPU de consumo para experimentar con politicas visuomotoras sin infraestructura de gran escala.
- Evaluacion de robustez y stress testing de politicas: el wrapper de diagnostico de rollout y tangente (8,87 ms) permite medir sorpresa y error de prediccion en linea para validar politicas antes de desplegarlas en robot real.

## Benchmarks y rendimiento

Tabla de ablacion controlada de cuatro modelos publicada por el autor:

| Modelo | Parametros | `cos(t+16)` ↑ | `rel_L2(t+16)` ↓ | EffRank (ID / OOD) ↑ | Val Action MAE ↓ | Surprise AUC (Slip) ↑ | Unseen Verb Rev ↑ | LIBERO SR puro visual (limpio / corrupto) ↑ |
|---|---|---|---|---|---|---|---|---|
| M0 Online Linear | 0,36 M | 0,5625 | 1,5841 | 24,60 (QR fijo) | 0,1243 | 0,7517 (0,5069) | 0,0 % | 0,0 % (0/8) / — |
| M1 Roll-JEPA (`h=4x4`, sin EMA) | 2,84 M | 0,9561 | 0,2698 | 4,48 / 7,67 | 0,0966 | 0,9756 (0,9907) | 0,0 % | 12,5 % (1/8) / — |
| M2 OpenSolved-JEPA (ZT-CTA) | 4,53 M | 0,8837 | 0,4561 | 7,01 / 7,29 | 0,1050 | 0,9601 (0,9213) | 16,7 % | 0,0 % (0/8) / — |
| M3 Kinesis-JEPA v2 (ablacion limpia) | 5,93 M | 0,9751 | 0,1692 | 19,87 / 20,52 | 0,0994 | 0,9224 (0,8447) | 50,0 % | 25,0 % (2/8) / — |
| M3 Kinesis-JEPA v2 (robusto produccion) | 5,93 M | 0,9758 | 0,1213 | 24,95 / 25,25 | 0,0750 | 0,9976 (0,9952) | 58,3 % | 37,5 % (3/8) / 37,5 % (3/8) (caida 0,0 pp) |

Datos adicionales de rendimiento:

- Velocidad de inferencia: 4,06 ms (246,3 Hz) en GPU Apple M3 Max MPS; 8,87 ms (112,7 Hz) incluyendo el wrapper completo de diagnostico de tangente y rollout.
- Telemetria de estres por corrupcion: la sorpresa visual media bajo 20 % de apagado, ruido y oclusion cae un 46,2 % (de 0,5110 a 0,2748) con latent coasting activado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F32 para el checkpoint principal (5,93 M de parametros, repo de 0,1 GB), mas el coste de los extractores de caracteristicas DINOv2 y BERT que alimentan al modelo.
- GPU recomendadas: cualquier GPU con soporte PyTorch MPS o CUDA; el autor reporta 246,3 Hz en Apple M3 Max MPS. No se especifican requisitos minimos de CUDA.
- Cabe en GPU de consumo: si, con amplio margen, dado el reducido numero de parametros; tambien es viable en CPU para pruebas.
- Opciones de despliegue: PyTorch nativo con el paquete `jepa_lab` del repositorio Kinesis; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robotica).
- Latencia y throughput estimados: 4,06 ms / 246,3 Hz en M3 Max MPS para inferencia directa; 8,87 ms / 112,7 Hz con wrapper de diagnostico completo.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension latente | Contexto / horizonte | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinesis-JEPA v2 (este modelo) | 5,93 M | 256 | Horizonte de 16 pasos | `cos(t+16)=0,9758`, EffRank 24,95, LIBERO SR 37,5 % en corrupcion | Apache 2.0 | Hugging Face (gatilin/Kinesis-JEPA-v2) |
| Kinesis-JEPA v3 | 11,76 M | 384 | No disponible | Entrenado en 78.893 frames de 4 dominios reales y 3 simulados; checkpoints contrast, candidate y control | No disponible en la informacion | Hugging Face (gatilin/Kinesis-JEPA-v3) |
| Kinesis-JEPA v3.1 | 12,52 M | 384 | No disponible | Encoder v3_contrast congelado + 0,76 M ControlHeads; error EEF a 4 ticks de 3,28 mm, 98,9 % de acierto inverso de agarre | No disponible en la informacion | Hugging Face (gatilin/Kinesis-JEPA-v3.1) |
| Kinesis-JEPA-M1-RollJEPA | 2,84 M | 256 | Horizonte de 16 pasos | Predictor BPTT `h=4x4` sin EMA/VICReg; Surprise AUC 0,9756, EffRank 4,48 | No disponible en la informacion | Hugging Face (gatilin/Kinesis-JEPA-M1-RollJEPA) |
| Kinesis-JEPA-M2-OpenSolved-ZTCTA | 4,53 M | No disponible | No disponible | Ablacion intermedia con ZT-CTA; 16,7 % de inversion de verbos no vistos | No disponible en la informacion | Hugging Face (gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA) |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es especifico de robotica visuomotora: no genera texto, codigo ni respuestas conversacionales, y no debe evaluarse con benchmarks de lenguaje.
- Los resultados de LIBERO puramente visual (37,5 %, 3/8) son bajos en terminos absolutos; el modelo esta pensado como componente de un sistema mayor (Kinesis), no como politica autonoma completa.
- El condicionamiento por lenguaje se limita a embeddings BERT de 768 dimensiones y a la tarea de sintesis de objetivos latentes; no hay evaluacion de comprension linguistica general.
- El rendimiento se ha medido principalmente en simulacion (MuJoCo, LIBERO); la transferencia a robot real no esta cuantificada en la informacion disponible para esta version.
- La inversion de verbos antonimos no vistos alcanza el 58,3 %, lo que deja un 41,7 % de casos en los que el objetivo latente sintetizado puede ser incorrecto.
- No se especifican sesgos conocidos, datos de entrenamiento exactos ni evaluaciones de seguridad; la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el autor no documenta limitaciones de responsabilidad en robotica real.
- El checkpoint principal incluye `stats` de normalizacion y metadatos de entrenamiento; cargarlo sin el paquete `jepa_lab` del repositorio Kinesis no es directo.
- La fecha de creacion del repositorio (2026-12-21) y el contador de descargas (0) indican un modelo muy reciente y sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Repositorio Kinesis: https://github.com/isLinXu/Kinesis
- Pagina del proyecto: https://islinxu.github.io/Kinesis/
- Kinesis-JEPA v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Kinesis-JEPA v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Kinesis-JEPA-M1-RollJEPA: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Kinesis-JEPA-M2-OpenSolved-ZTCTA: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
