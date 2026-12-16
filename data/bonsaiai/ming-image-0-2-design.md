# bonsaiai/Ming-Image-0.2-Design

## Resumen

Ming-Image-0.2-Design es un modelo de generacion de imagenes texto-a-imagen desarrollado por inclusionAI, convertido y cuantizado por bonsaiai para su ejecucion en unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm. El sistema combina un transformer de difusion (DiT) de aproximadamente 6.150 millones de parametros con la forma de Z-Image, un modelo de lenguaje mezcla de expertos (MoE) Ling de 16.000 millones de parametros que interpreta el prompt, y un VAE con parametro alpha basado en Qwen-Image. El repositorio de bonsaiai contiene exclusivamente los artefactos necesarios para ejecutar el modelo en NPUs sin conversiones previas, con un total de 6.027.067.968 parametros en pesos completos y un tamano de repositorio de 82,8 GB.

La relevancia de esta ficha radica en que Ming-Image-0.2-Design demuestra que es posible ejecutar un modelo de difusion de gran tamano en hardware de consumo con NPU integrada, sin GPU dedicada. El modelo genera imagenes en 11 pasos sin guidance, con tiempos de aproximadamente 2 minutos a 1024x1024 en NPU AMD, 3 minutos en Neural Engine de Apple y 3,5 minutos en Hexagon de Qualcomm. La licencia MIT permite uso comercial sin restricciones, lo que lo hace atractivo para despliegues en portatiles y dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) de ~6,15B + LLM MoE Ling de 16B + VAE con alpha (Qwen-Image) |
| Parametros totales | 6.027.067.968 (pesos completos en metadatos del Hub); el LLM MoE Ling de 16B se ejecuta en cuantizacion de 4 bits |
| Parametros activos | No disponible (el LLM Ling es MoE de 16B, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits para los expertos del codificador de texto (Ling), leidos desde disco segun seleccion; exportaciones especificas por NPU (IRON, Core AI, QNN, ggml) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors, GGUF (ggml-hexagon), exportaciones propietarias IRON (AMD), Core AI (Apple), QNN (Qualcomm) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida compuesta por tres modulos principales. El generador de imagenes es un transformer de difusion (DiT) de aproximadamente 6.150 millones de parametros con la forma de Z-Image, que opera en 11 pasos de denoising sin guidance. El codificador de texto es Ling, un modelo de lenguaje mezcla de expertos (MoE) de 16.000 millones de parametros que interpreta el prompt en lenguaje natural. El decodificador de imagenes es un VAE con parametro alpha basado en Qwen-Image. Esta combinacion permite generar imagenes de alta resolucion (hasta 1024x1024) y realizar ediciones sobre imagenes existentes.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la conversion y cuantizacion del modelo para su ejecucion en NPUs de consumo: los expertos del codificador de texto se cuantizan a 4 bits y se leen desde disco segun seleccion, lo que reduce el uso de memoria a 1,5 GB en AMD, 5,1 GB en Apple y 6,4 GB en Qualcomm. El repositorio incluye exportaciones especificas para cada arquitectura de NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine, QNN para Qualcomm Hexagon y ggml-hexagon como alternativa generica).

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones de hasta 1024x1024.
- Edicion de imagenes existentes (image-to-image) con instrucciones en lenguaje natural.
- Generacion en 11 pasos sin guidance, lo que reduce el coste computacional.
- Interpretacion de prompts complejos mediante el LLM MoE Ling de 16B.
- Ejecucion en NPUs de consumo sin GPU dedicada (AMD Ryzen AI XDNA2, Apple Neural Engine, Qualcomm Hexagon).
- Soporte de cuantizacion a 4 bits para los expertos del codificador de texto.
- Compatibilidad con multiples formatos de exportacion (IRON, Core AI, QNN, GGUF).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de imagenes en portatiles con NPU AMD Ryzen AI: el modelo se ejecuta en la NPU XDNA2 con 1,5 GB de memoria, permitiendo generar imagenes a 1024x1024 en aproximadamente 2 minutos sin GPU dedicada, ideal para creadores que trabajan en equipos ligeros.
- Edicion de imagenes en Mac con Apple Neural Engine: en un M1 se generan imagenes a 512x512 en 1 minuto y a 1024x1024 en 3 minutos, con ediciones en 2 y 8 minutos respectivamente, lo que facilita flujos de trabajo de retoque fotografico en macOS 27.
- Generacion de imagenes en dispositivos Windows on Arm con Qualcomm Hexagon: en un Snapdragon X2 Plus se generan imagenes a 1024x1024 en 3,5 minutos y ediciones en 14 minutos, adecuado para aplicaciones de diseño en portatiles ARM.
- Prototipado rapido de conceptos visuales en entornos de desarrollo: la integracion con la herramienta bonsaiai permite ejecutar `bonsaiai-image generate -m Ming-Image-0.2-Design` para generar imagenes de prueba en pipelines de diseño iterativo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en NPU sin conexion a la nube, el modelo es adecuado para generar imagenes con datos sensibles que no deben salir del dispositivo.
- Aplicaciones de borde en dispositivos con 16 GB de RAM: el modelo cabe en maquinas con 16 GB de memoria (1,5 GB en AMD, 5,1 GB en Apple, 6,4 GB en Qualcomm), lo que permite integrarlo en aplicaciones de escritorio y portatiles de gama media.
- Generacion de variaciones de diseño grafico: la capacidad de edicion de imagenes permite aplicar transformaciones sobre diseños existentes, util en flujos de trabajo de marketing y publicidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1,5 GB en AMD Ryzen AI NPU (XDNA2), 5,1 GB en Apple Neural Engine, 6,4 GB en Qualcomm Hexagon NPU (QNN y ggml-hexagon).
- Memoria minima de la maquina: 16 GB en todos los casos.
- GPU recomendadas: no aplica, el modelo esta disenado para NPUs. No se dispone de informacion sobre ejecucion en GPU dedicada (A100, H100, RTX 4090).
- Cabe en consumer hardware: si, en portatiles con NPU AMD Ryzen AI (Strix Point o posterior), Mac con Apple Neural Engine (M1 a M5) y dispositivos Windows on Arm con Snapdragon X o X2.
- Opciones de despliegue: herramienta bonsaiai (unica via soportada); no es compatible con transformers, llama.cpp ni ONNX. Descarga de partes especificas mediante `hf download bonsaiai/Ming-Image-0.2-Design --include "amd-xdna2/*"`.
- Latencia y throughput estimados: AMD XDNA2: ~2 min a 1024x1024, 54 s a 512x512, edicion 4 min 35 s a 1024x1024. Apple M1: ~1 min a 512x512, 3 min a 1024x1024, edicion 2 min y 8 min. Qualcomm Snapdragon X2 Plus: ~3,5 min a 1024x1024, edicion 14 min.
- Tamano de descarga por plataforma: 21,31 GB (AMD), 18,37 GB (Apple), 28,47 GB (Qualcomm QNN y ggml-hexagon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design (bonsaiai) | 6,03B (DiT) + 16B MoE (Ling) | No disponible | 11 pasos sin guidance; ~2 min a 1024x1024 en NPU AMD | MIT | Hugging Face (bonsaiai/Ming-Image-0.2-Design) |
| inclusionAI/Ming-Image-0.2-Design (original) | 6,03B (DiT) + 16B MoE (Ling) | No disponible | No disponible en esta ficha | MIT | Hugging Face (inclusionAI/Ming-Image-0.2-Design) |
| Z-Image | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria. El modelo base original (inclusionAI/Ming-Image-0.2-Design) comparte arquitectura y licencia, pero esta ficha se centra en la version cuantizada para NPU de bonsaiai.

## Limitaciones y advertencias

- El modelo solo funciona con la herramienta bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su integracion en ecosistemas estandar.
- El archivo `config.json` no es una configuracion de transformers, sino la lista de contenidos de bonsaiai.
- Los tiempos de generacion son elevados en comparacion con GPU dedicadas (2-14 minutos segun plataforma y tarea).
- La cuantizacion a 4 bits de los expertos del codificador de texto puede introducir perdida de calidad en la interpretacion de prompts complejos.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo deriva de pesos cuantizados de inclusionAI/Ming-Image-0.2-Design, que mantiene la misma licencia.
- La ejecucion en Windows con AMD XDNA2 a traves de XRT no ha sido verificada (solo Linux esta comprobado).
- Los Mac sin carpeta especifica de chip deben compilar `coreai` la primera vez, lo que anade tiempo de arranque.
- No se dispone de informacion sobre el soporte de idiomas distintos del ingles en los prompts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/Ming-Image-0.2-Design
- Modelo base original: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base: `3538f4c311cf8f5256d631ddb7f47793f741aa2e`
