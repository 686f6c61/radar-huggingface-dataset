# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw es una cuantización EXL3-SC de 6,0 bits por peso (H6) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, realizada por Honkware mediante la herramienta pack-llama con calibración propia sobre las salidas del modelo (self-calibrated) y asignación de bits sensible a la sensibilidad de cada capa. El artefacto se distribuye en formato EXL3 para ExLlamaV3, pesa 24,1 GB en disco y requiere unos 18,5 GiB de VRAM para inferencia.

El modelo subyacente es un modelo de visión-lenguaje (pipeline image-text-to-text) de 30B de parámetros nominales, cuyos metadatos del Hub declaran 12.019.063.168 parámetros en los tensores de pesos. La cuantización busca preservar la calidad del BF16 original con una pérdida mínima: frente a la referencia BF16 (PPL 6,56 en wiki2 y 1,55 en self-gen), esta build alcanza PPL 6,58 (+0,20 %) y 1,55 (+0,10 %), con una divergencia KL de 0,0013 en ambos conjuntos.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B en GPUs de consumo de gama alta o en GPUs profesionales de 24 GB, con soporte de decodificación especulativa mediante drafters DFlash-2 de 1,3-1,6 GB y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B nominales (12.019.063.168 parametros en los tensores de pesos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC (self-calibrated), 6,0 bpw, formato H6; variantes de 2,0 a 6,0 bpw en la coleccion del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3) |
| Bits por peso | 6,0 (H6) |
| Tamano en disco | 24,1 GB |
| VRAM estimada | 18,5 GiB |
| Libreria de inferencia | exllamav3 |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Cuantizado por | Honkware (pack-llama) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, capas, mecanismos de fusion vision-lenguaje) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es que se trata de un modelo multimodal de tipo image-text-to-text con 30B de parametros nominales.

La innovacion documentada corresponde al proceso de cuantizacion: EXL3-SC con calibracion self-calibrated, en la que el conjunto de calibracion se genera a partir de las propias salidas del modelo en lugar de un corpus generico, combinado con asignacion de bits sensible a la sensibilidad (sensitivity-aware bit allocation) mediante pack-llama. El autor publica metricas de calidad frente a la referencia BF16 en dos regimenes: general (wiki2, 32x2048, sin plantilla, PPL 6,56) e in-domain (self-gen, traza multidominio, PPL 1,55). Esta build de 6,0 bpw obtiene KL 0,0013 y PPL 6,58 (+0,20 %) en general, y KL 0,0013 y PPL 1,55 (+0,10 %) en in-domain.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Comprension de imagen y texto (image-text-to-text, vision).
- Capacidades de razonamiento, codigo y matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Modo thinking: no disponible.
- Decodificacion especulativa: soportada mediante drafters DFlash-2 de Honkware (1,3-1,6 GB), con factor de aceleracion tau de 4,11-4,13 en greedy (99,9-100,3 % de la calidad BF16) y 3,74-3,79 con temperatura 0,6 (97,9-99,2 %).

## Casos de uso

- Asistente multimodal conversacional en local: el modelo procesa entradas de imagen y texto en un unico pipeline image-text-to-text, lo que permite construir un asistente que responde preguntas sobre capturas, documentos escaneados o fotografias sin depender de APIs externas, con la cuantizacion de 6,0 bpw reduciendo el requisito a 18,5 GiB de VRAM.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de facturas, formularios o graficos mediante conversaciones multi-turno donde el usuario adjunta imagenes y refina la consulta; la licencia Apache-2.0 permite integrarlo en productos comerciales.
- Atencion al cliente con soporte visual: gestion de conversaciones donde el cliente envia una foto del producto o del error y el modelo responde con contexto; la decodificacion especulativa con drafters DFlash-2 mantiene la latencia baja en produccion.
- Generacion de codigo asistida por capturas: a partir de una imagen de una interfaz o de un mensaje de error, el modelo puede generar o corregir codigo en un flujo de desarrollo; requiere validar empíricamente la calidad de codigo del modelo base, no documentada.
- Despliegue en estacion de trabajo con GPU de 24 GB: al ocupar 18,5 GiB, cabe en una RTX 4090 o RTX 3090 con margen para el contexto y el drafter, lo que permite prototipado e investigacion sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: el autor publica la curva completa de 2,0 a 6,0 bpw con KL y PPL, lo que permite elegir el punto de equilibrio calidad/VRAM para cada caso (por ejemplo, 4,0 bpw con 12,7 GiB de VRAM y +0,97 % de PPL).
- Servidor de inferencia con TabbyAPI: ExLlamaV3 >= 1.7.5 y TabbyAPI soportan el formato EXL3 y los drafters, lo que facilita exponer el modelo como API compatible con OpenAI en un entorno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de calidad de la cuantizacion frente a la referencia BF16:

| Build | Huella | VRAM | KL (wiki2) | PPL wiki2 (delta) | KL (self-gen) | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| SC 2.0 bpw (H4) | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2.5 bpw (H5) | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3.0 bpw (H5) | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3.5 bpw (H6) | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4.0 bpw (H6) | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5.0 bpw (H6) | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6.0 bpw (H6) | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Referencia BF16: PPL 6,56 en wiki2 (32x2048 sin plantilla) y 1,55 en self-gen (traza multidominio). Evaluado con ExLlamaV3 qbench.

Rendimiento de decodificacion especulativa con drafters DFlash-2:

| Drafter | Tamano | tau greedy (% BF16) | tau t=0,6 (% BF16) |
|---|---|---|---|
| 2.8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) |
| 3.0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) |
| 4.0 bpw | 1,6 GB | 4,11 (99,9 %) | no disponible |

## Requisitos de hardware

- VRAM estimada para esta build: 18,5 GiB (24,1 GB en disco). Para las variantes inferiores: 6,7 GiB (2,0 bpw), 8,3 GiB (2,5 bpw), 9,7 GiB (3,0 bpw), 11,2 GiB (3,5 bpw), 12,7 GiB (4,0 bpw) y 15,6 GiB (5,0 bpw).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para esta build con margen para el contexto; una A100 40/80 GB o H100 permite mayor margen de contexto y concurrencia. Las builds de 2,0-3,5 bpw caben en GPUs de 8-12 GB.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 para la build de 6,0 bpw; en GPUs de 12-16 GB para las builds de 2,0-4,0 bpw.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5 para drafters) y TabbyAPI. No es compatible con llama.cpp, Ollama, vLLM ni TGI al tratarse de un formato EXL3 propietario de ExLlamaV3.
- Latencia y throughput: no disponibles en valores absolutos; los drafters DFlash-2 documentan factores de aceleracion tau de 4,11-4,13 en greedy, lo que indica una mejora sustancial de la velocidad de decodificacion respecto a la generacion autoregresiva estandar.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de 30B multimodales en la informacion proporcionada. La comparativa disponible es interna a la familia de cuantizaciones del mismo modelo:

| Build | Tamano | VRAM | PPL wiki2 (delta) | PPL self-gen (delta) | Licencia |
|---|---|---|---|---|---|
| SC 2.0 bpw | 11,4 GB | 6,7 GiB | 7,78 (+18,47 %) | 1,86 (+20,00 %) | Apache-2.0 |
| SC 3.0 bpw | 14,6 GB | 9,7 GiB | 6,81 (+3,74 %) | 1,61 (+4,34 %) | Apache-2.0 |
| SC 4.0 bpw | 17,8 GB | 12,7 GiB | 6,63 (+0,97 %) | 1,56 (+1,12 %) | Apache-2.0 |
| SC 5.0 bpw | 20,9 GB | 15,6 GiB | 6,59 (+0,40 %) | 1,55 (+0,44 %) | Apache-2.0 |
| SC 6.0 bpw (esta) | 24,1 GB | 18,5 GiB | 6,58 (+0,20 %) | 1,55 (+0,10 %) | Apache-2.0 |

Alternativas de cuantizacion: el autor publica una coleccion Standard EXL3 con calibracion general (wiki2) para el mismo modelo base, ademas de las builds self-calibrated aqui descritas.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no cuantificado; al ser un modelo multimodal, las alucinaciones sobre contenido de imagenes son un riesgo a validar en produccion.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin evaluacion previa.
- Longitud de contexto no documentada: el presupuesto real de contexto dependera de la arquitectura del modelo base y de la VRAM disponible tras cargar los 18,5 GiB de pesos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, ya que la cuantizacion hereda sus condiciones.
- Formato EXL3 exclusivo de ExLlamaV3: no es portable a otros motores de inferencia (llama.cpp, vLLM, TGI, Ollama), lo que limita las opciones de despliegue.
- La calibracion self-calibrated optimiza para las distribuciones de salida del propio modelo; en dominios muy alejados de esas salidas la degradacion podria ser mayor que la indicada por las metricas publicadas.
- Las metricas de calidad son de perplejidad y divergencia KL, no de tareas; no garantizan el rendimiento en benchmarks especificos.
- El repositorio tiene 71 descargas y 1 like en el momento de la consulta: es un artefacto reciente (creado el 2026-12-20) con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Standard EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Drafter DFlash-2 2.8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Drafter DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Variante SC 2.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Variante SC 2.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Variante SC 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Variante SC 3.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Variante SC 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Variante SC 5.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
