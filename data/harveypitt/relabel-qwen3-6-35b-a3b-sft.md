# harveypitt/relabel-qwen3.6-35b-a3b-sft

## Resumen

Relabel Qwen3.6-35B-A3B (Stage 3b Exhaustive CCTV SFT) es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.6-35B-A3B, desarrollado por harveypitt para la competicion White Circle Halo en su categoria `ft-hf`, bajo el paraguas de Alive Intelligence (relabel.dev). El modelo parte de una arquitectura MoE (mezcla de expertos) de Qwen con 35.107.181.936 parametros totales y se especializa en tareas de vision-lenguaje aplicadas a videovigilancia (CCTV), en concreto en la deteccion y el etiquetado de objetos sobre recortes de camaras.

El ajuste se realizo mediante LoRA SFT con la libreria `whitehalo==1.3.1` sobre un conjunto de recortes CCTV etiquetados a mano y disjuntos por camara (denominado `VAL_80`), complementado con repeticion de datos aereos VisDrone del repositorio `harveypitt/relabel-cctv-datasets`. Los pesos LoRA se fusionaron de forma limpia en pesos BF16, de modo que el checkpoint resultante es un modelo denso en cuanto a formato de pesos (safetensors) pero conserva la topologia MoE del modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especializacion vertical de un modelo multimodal grande en un dominio de vigilancia; por otro, sirve como referencia de evaluacion, ya que el autor publica resultados sobre un conjunto de test retenido (`TEST_116`, 116 fotogramas de 6 camaras no vistas) con metricas de deteccion. La licencia es Apache 2.0 y el repositorio ocupa 70,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, tag `qwen3_5_moe`; modelo vision-lenguaje |
| Parametros totales | 35.107.181.936 (35,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B, un transformer con capas de mezcla de expertos (tag `qwen3_5_moe`) y capacidades de vision-lenguaje, segun la model card. El autor no detalla la configuracion interna (numero de expertos, dimension oculta, cabezas de atencion ni longitud de contexto), por lo que esos datos deben consultarse en la model card del modelo base Qwen/Qwen3.6-35B-A3B.

El post-entrenamiento consistio en un SFT con LoRA (libreria `whitehalo==1.3.1`) sobre recortes CCTV etiquetados a mano y disjuntos por camara (`VAL_80`), mas una repeticion de datos aereos VisDrone procedentes de `harveypitt/relabel-cctv-datasets`. Los adaptadores se fusionaron posteriormente en los pesos BF16, generando un checkpoint unico listo para inferencia. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La innovacion principal es el uso de un conjunto de evaluacion estrictamente disjunto por camara (`TEST_116`, 6 camaras no vistas) para medir la generalizacion a dominios de captura nuevos, con umbral de confianza 0,45 y NMS a 0,70.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (modelo vision-lenguaje).
- Deteccion y etiquetado de objetos en recortes de videovigilancia (CCTV), dominio principal del ajuste.
- Razonamiento sobre escenas aereas y de dron, gracias a la repeticion de datos VisDrone.
- Capacidad de producir etiquetas con umbral de confianza y supresion de no maximos (NMS) en el pipeline de evaluacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis forense de videovigilancia: el modelo puede procesar recortes de camaras de seguridad y generar etiquetas de objetos con alta precision (72,3 % en el conjunto de test retenido), lo que reduce el trabajo manual de revision de grabaciones.
- Deteccion de intrusiones en recintos: integrado en un pipeline que recibe fotogramas de camaras fijas, el modelo identifica objetos de interes y su confianza, permitiendo disparar alertas cuando se supera un umbral configurable.
- Auditoria de datasets CCTV: dado que fue entrenado sobre recortes etiquetados a mano y evaluado con camaras disjuntas, puede usarse para reetiquetar o validar anotaciones existentes en nuevos conjuntos de vigilancia.
- Monitorizacion de trafico y aforo: la repeticion con VisDrone aporta robustez ante vistas aereas, lo que lo hace util para conteo de vehiculos y personas en imagenes de dron o camaras elevadas.
- Control de calidad en produccion industrial: en escenarios con camaras fijas y objetos bien definidos, el modelo puede clasificar y localizar defectos o elementos fuera de posicion, con la ventaja de su baja tasa de falsos positivos por fotograma (3,41 en test).
- Investigacion en adaptacion de dominio: sirve como punto de partida para experimentos de SFT con LoRA sobre dominios visuales especializados, ya que el autor publica el harness de reproduccion (`make -C relabel-harness train MODEL=qwen36`).

## Benchmarks y rendimiento

Resultados del autor sobre el conjunto retenido `TEST_116` (116 fotogramas, 6 camaras no vistas), con umbral de confianza >= 0,45 y NMS a 0,70:

| Modelo | F1 | Precision | Recall | mAP50 | FP/fr | EmpFP |
|---|---:|---:|---:|---:|---:|---:|
| Raw RT-DETR @ 0,45 + NMS@0,70 | 63,4 % | 53,7 % | 77,4 % | 63,2 % | 8,22 | 4 |
| Base Qwen3.6-35B-A3B | 68,5 % | 62,1 % | 76,5 % | 65,1 % | 5,73 | 0 |
| Qwen3.6-35B-A3B Stage 3b HL SFT (este checkpoint) | 72,5 % | 72,3 % | 72,6 % | 63,9 % | 3,41 | 0 |

El ajuste mejora el F1 del modelo base en 4,0 puntos y reduce los falsos positivos por fotograma de 5,73 a 3,41, a costa de un descenso de 1,2 puntos en mAP50 (63,9 % frente a 65,1 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 35-40 GB; en 4 bits, en torno a 18-22 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; multiples RTX 4090 (24 GB) en paralelo o una unica GPU de 48 GB para cuantizaciones agresivas.
- Cabe en GPU de consumo solo con cuantizacion de 4 bits y suficiente VRAM (RTX 4090, RTX 5090 o similar); en BF16 no cabe en una GPU de consumo.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para cuantizaciones GGUF (no se publican pesos GGUF en el repositorio); el autor proporciona un harness propio (`relabel-harness`) para entrenamiento y evaluacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (TEST_116) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relabel Qwen3.6-35B-A3B SFT | 35,1 B (MoE) | no disponible | 72,5 % | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,1 B (MoE) | no disponible | 68,5 % | Apache 2.0 | Hugging Face |
| Raw RT-DETR @ 0,45 + NMS@0,70 | no disponible | no aplica | 63,4 % | no disponible | no disponible |

La comparativa se limita al modelo base y a la linea base de deteccion clasica empleada por el autor, ya que no se dispone de datos de otros ajustes CCTV comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre recortes CCTV etiquetados a mano y datos VisDrone, el modelo puede heredar sesgos de seleccion de camaras, horarios e iluminacion presentes en esos conjuntos; no se documenta analisis de sesgo.
- Riesgo de alulicinacion: como modelo vision-lenguaje, puede generar etiquetas o descripciones plausibles pero incorrectas en escenas fuera de distribucion; la evaluacion con camaras no vistas mitiga pero no elimina este riesgo.
- Limitaciones de contexto e idioma: no se publican la longitud de contexto ni los idiomas soportados; el uso fuera del dominio CCTV o aereo no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener terminos adicionales que deben revisarse antes de desplegarlo en produccion.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa; el rendimiento se midio con un umbral de confianza y NMS concretos (0,45 y 0,70), por lo que otros umbrales pueden alterar precision y recall; el repositorio de 70,2 GB exige infraestructura de almacenamiento y transferencia considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harveypitt/relabel-qwen3.6-35b-a3b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset del autor: https://huggingface.co/harveypitt/relabel-cctv-datasets
- Organizacion del autor: https://huggingface.co/harveypitt
- Sitio del proyecto: https://relabel.dev
