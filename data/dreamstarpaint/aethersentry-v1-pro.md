# DreamStarPaint/AetherSentry-V1-Pro

## Resumen

AetherSentry V1 Pro es un modelo de deteccion de anomalias en trafico de red desarrollado por DreamStarPaint, disenado para intrusion detection sin necesidad de etiquetas de ataque. A diferencia de los clasificadores supervisados tradicionales, el modelo trata cada flujo de red como un sistema dinamico gobernado por leyes fisicas (conservacion de energia, entropia espectral, sincronizacion de fase, resonancia, ondas estacionarias y campos de deriva) y mide la desviacion de cualquier muestra nueva respecto a la variedad de trafico normal mediante la norma del campo de deriva.

La version Pro anade a la version Flash (ligera y en tiempo real) tres componentes adicionales: atencion energetica, atencion de fase y decodificacion con normalizacion energetica, e integra la capacidad temporal mediante una arquitectura de mezcla de expertos (MoE) embebida en un unico modelo con tres expertos independientes sobre un backbone compartido (CNN 1D + BiGRU + atencion de fase). Con 353.199 parametros, el modelo es extremadamente compacto y puede entrenarse e inferirse en GPUs con 4 GB de VRAM.

El modelo se entrena exclusivamente con trafico normal de los datasets NSL-KDD y CIC-IDS2017, lo que lo hace adecuado para entornos reales donde las muestras de ataque son escasas o inexistentes. Su puntuacion de anomalia es descomponible en tres evidencias interpretables (deriva de ventana, deriva de flujo individual y puerta de comportamiento), lo que facilita la explicabilidad de las alertas en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone temporal CNN 1D + BiGRU con atencion de fase, mas tres expertos MoE (ventana, flujo individual, comportamiento) y seis capas de componentes fisicos |
| Parametros totales | 353.199 (MoE-v2) |
| Parametros activos | No disponible (no se especifica el mecanismo de enrutamiento ni el numero de parametros activos por inferencia) |
| Longitud de contexto | No disponible (ventana de entrada de 64 x 80: 64 pasos temporales, 77 caracteristicas numericas + 3 de comportamiento) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch FP32; las magnitudes fisicas se fuerzan a FP32, el entrenamiento MoE desactiva AMP) |
| Idiomas soportados | No disponible (modelo numerico, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (.pt), checkpoints en `checkpoints/` |

## Arquitectura y entrenamiento

El modelo procesa ventanas de trafico de dimension 64 x 80 (77 caracteristicas numericas y 3 de comportamiento) a traves de un backbone temporal compartido que combina CNN 1D, BiGRU y atencion de fase, junto con magnitudes fisicas en tiempo real (entropia espectral, resonancia alfa y onda estacionaria D_sw). Sobre ese backbone se montan tres expertos independientes: un experto de ventana que aplica pooling temporal y decodificador para capturar ataques como Hulk o DDoS; un experto de flujo individual con atencion energetica, cuello de botella con perdida (z x alfa x beta) y decodificacion normalizada energeticamente para detectar GoldenEye o botnets; y un experto de comportamiento basado en una puerta de reglas suaves congelada para PortScan. La salida final es una fusion OR de los tres canales: alerta si la deriva de ventana supera tau_d, la deriva de flujo supera tau_f o la puerta de comportamiento supera theta_g.

El entrenamiento es puramente no supervisado y solo utiliza trafico normal. La funcion de perdida combina perdidas de campo de deriva (reconstruccion, variedad y anti-colapso), perdidas energeticas, de estacionariedad y de entropia, con pesos iguales (w_flow = 1.0) para los expertos de ventana y flujo. Los umbrales se calibran en el dominio logaritmico (tau = expm1(mu_log + kappa * sigma_log), con kappa = 2.5 por defecto), con tau_f = 4.2667 y theta_g = 0.8 fijado por punto de disparo de comportamiento. El experto de flujo individual se inicializa por injerto congelado de los pesos de Pro v2 (37 claves de state_dict estrictamente isomorfas), sin coste de entrenamiento adicional.

## Capacidades

- Deteccion no supervisada de anomalias en trafico de red sin etiquetas de ataque.
- Puntuacion de anomalia interpretable y descomponible en tres evidencias: deriva de ventana, deriva de flujo individual y puerta de comportamiento.
- Identificacion de ataques de volumen (Hulk, DDoS) mediante el experto de ventana.
- Deteccion de ataques de flujo individual (GoldenEye, botnets) mediante el experto de flujo con cuello de botella.
- Deteccion de ataques de baja tasa (PortScan, fuerza bruta) mediante la puerta de comportamiento.
- Modelado temporal de secuencias de flujo con ventanas de 64 pasos.
- Inferencia en tiempo real sobre archivos diarios de trafico (modo online simulado en `live_demo_protime.py`).
- Capacidad de entrenamiento e inferencia en GPUs de 4 GB de VRAM.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Monitorizacion de red en produccion: el modelo puede desplegarse sobre trafico capturado en tiempo real y generar alertas cuando la norma del campo de deriva supera el umbral calibrado, sin requerir un conjunto etiquetado de ataques para su puesta en marcha.
- Deteccion de DDoS y ataques volumetricos: el experto de ventana, entrenado con ventanas temporales de 64 pasos, captura patrones de trafico masivo como Hulk y DDoS con una recall de 0,9556 en el archivo del miercoles de CIC-IDS2017.
- Deteccion de escaneo de puertos y fuerza bruta: la puerta de comportamiento, con umbral fijo theta_g = 0.8, detecta ataques de baja tasa como PortScan que no dejan senal suficiente en el flujo individual.
- Analisis forense de trafico historico: el modelo puede procesar archivos diarios completos de CIC-IDS2017 y generar informes con las tres evidencias de anomalia para cada flujo sospechoso, facilitando la revision por analistas de seguridad.
- Filtrado previo en pipelines SIEM: al ser un modelo de 353.199 parametros con inferencia inferior a 0,2 GB de VRAM, puede integrarse como etapa de pre-filtrado en un SIEM para reducir el volumen de eventos que llegan a los analistas humanos.
- Entornos con recursos limitados: su huella de memoria permite desplegarlo en dispositivos edge o servidores modestos con GPU de 4 GB, algo inviable para modelos de deteccion basados en transformers de mayor tamano.
- Investigacion en deteccion no supervisada: el codigo incluye scripts de entrenamiento, calibracion y verificacion (`train.py`, `train_time.py`, `calib_protime.py`, `verify_moe_v2_wednesday.py`) que permiten reproducir los experimentos y adaptar el modelo a otros datasets de trafico.

## Benchmarks y rendimiento

| Metrica | AetherSentry V1 Pro (MoE-v2) | AetherSentry Flash (doble capa) |
|---|---|---|
| Recall en ventanas de ataque (archivo del miercoles, CIC-IDS2017) | 0,9556 | 0,9421 |
| Tasa de falsos positivos del motor | 0,0154 | 0,0219 |
| Recall ponderado en los 8 archivos completos | 0,8822 | 0,7969 |

Los datos anteriores proceden de la model card del autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es linguistico sino de deteccion de anomalias en red.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en pico (modelo de 353.199 parametros en FP32).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor indica que 4 GB son suficientes para entrenamiento e inferencia completos. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: PyTorch 2.x con CUDA o CPU; el repositorio incluye scripts de inferencia (`live_demo_protime.py`, `save_infer_assets.py`) y requisitos en `requirements.txt` (torch, numpy, pandas, scikit-learn). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherSentry V1 Pro | 353.199 | Ventana 64 x 80 (77 numericas + 3 de comportamiento) | Recall 0,9556 en miercoles; FPR 0,0154; recall ponderado 0,8822 | CC-BY-4.0 | Hugging Face (DreamStarPaint/AetherSentry-V1-Pro) |
| AetherSentry Flash | No disponible | No disponible | Recall 0,9421 en miercoles; FPR 0,0219; recall ponderado 0,7969 | No disponible | No disponible en la informacion proporcionada |
| Clasificadores supervisados sobre CIC-IDS2017 (referencia generica) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos concretos de terceros de la misma categoria; la unica comparativa documentada en la informacion proporcionada es frente a la version Flash del mismo autor.

## Limitaciones y advertencias

- El modelo se ha validado unicamente sobre NSL-KDD y CIC-IDS2017; su generalizacion a trafico de redes reales con distribuciones distintas no esta documentada.
- Al ser un modelo no supervisado, los umbrales (tau_d, tau_f, theta_g) deben recalibrarse con trafico normal del entorno de despliegue; una calibracion incorrecta puede elevar la tasa de falsos positivos o reducir la recall.
- La puerta de comportamiento utiliza reglas suaves congeladas con umbral fijo theta_g = 0.8, lo que puede limitar la adaptacion a patrones de ataque no representados en los datos de entrenamiento.
- El modelo no proporciona etiquetas de tipo de ataque, solo una puntuacion de anomalia y tres evidencias; la clasificacion del ataque concreto requiere analisis posterior.
- No se han publicado datos sobre sesgos, comportamiento en idiomas (no aplica) ni evaluaciones independientes por parte de terceros.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y la licencia en cualquier redistribucion o uso derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo fue creado y actualizado el 2026-12-18, por lo que no existe validacion comunitaria ni soporte documentado mas alla de la model card.
- El modelo no es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherSentry-V1-Pro
- Dataset NSL-KDD (referenciado): https://huggingface.co/datasets/DreamStarPaint/NSL-KDD
- Dataset CIC-IDS2017 (referenciado): https://huggingface.co/datasets/DreamStarPaint/CIC-IDS2017
