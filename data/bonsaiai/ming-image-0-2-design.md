# bonsaiai/Ming-Image-0.2-Design

## Resumen

Ming-Image-0.2-Design es un modelo de generacion de imagenes texto-a-imagen desarrollado por inclusionAI, distribuido originalmente en Hugging Face bajo licencia MIT. Su arquitectura combina un transformer de difusion (DiT) de 6.150 millones de parametros con la forma de Z-Image, un modelo de lenguaje mixture-of-experts (MoE) Ling de 16.000 millones de parametros que procesa el prompt textual, y un VAE de Qwen-Image con parametro alpha. El resultado es un pipeline capaz de generar imagenes y de realizar ediciones sobre una imagen de entrada.

La ficha que nos ocupa, `bonsaiai/Ming-Image-0.2-Design`, no contiene los pesos originales del modelo, sino una conversion cuantizada y empaquetada para ejecutarse en unidades de procesamiento neuronal (NPU) de tres plataformas: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI) y Qualcomm Hexagon (Snapdragon X y X2). La libreria `bonsaiai` es la unica capaz de cargar estos ficheros; no son compatibles con transformers, llama.cpp ni ONNX.

El interes de esta publicacion radica en que lleva un modelo de difusion de gran tamano a hardware de consumo con NPU integrada, sin necesidad de GPU dedicada. Segun la model card, genera una imagen de 1024 x 1024 en aproximadamente 2 minutos en NPU AMD, 3 minutos en un Apple M1 y 3,5 minutos en un Snapdragon X2 Plus, con 11 pasos de muestreo sin guidance. El repositorio ocupa 76,4 GB y acumula 222 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) de 6,15B con forma de Z-Image + text encoder MoE Ling de 16B + VAE de Qwen-Image con alpha |
| Parametros totales | 6.150 millones (DiT) + 16.000 millones (MoE Ling) + VAE |
| Parametros activos | no disponible (el MoE Ling activa un subconjunto de expertos por token, pero no se detalla el numero) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits para los expertos del text encoder (lectura desde disco); cuantizacion especifica por plataforma NPU (no se detalla el esquema exacto) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y paquetes propietarios de bonsaiai (IRON para AMD, Core AI para Apple, contextos QNN para Qualcomm) |
| Pasos de muestreo | 11 sin guidance |
| Resoluciones | 512 x 512 y 1024 x 1024 |
| Tamano del repositorio | 76,4 GB |

## Arquitectura y entrenamiento

El modelo original de inclusionAI sigue una arquitectura de difusion basada en transformer (DiT) con la forma de Z-Image, es decir, un backbone de 6.150 millones de parametros que genera la imagen latente paso a paso. La comprension del prompt recae en Ling, un modelo de lenguaje mixture-of-experts de 16.000 millones de parametros, lo que permite prompts complejos y potencialmente multilingues. La decodificacion final a pixeles la realiza un VAE heredado de Qwen-Image con un parametro alpha adicional. El muestreo se realiza en 11 pasos sin classifier-free guidance, lo que reduce el coste computacional frente a pipelines que requieren 30-50 pasos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta ficha remite a la del modelo original para esos detalles. La innovacion tecnica destacable de esta publicacion concreta es la conversion a formatos nativos de NPU: exportacion IRON para AMD XDNA2, Core AI para Apple Neural Engine (con compilacion ahead-of-time por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5) y contextos precompilados QNN para Qualcomm Hexagon (qnn-v73 para Snapdragon X, qnn-v81 para Snapdragon X2). Los expertos del text encoder se cuantizan a 4 bits y se leen desde disco segun se eligen.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 x 512 y 1024 x 1024 pixeles.
- Edicion de imagenes: acepta una imagen de entrada y aplica modificaciones guiadas por prompt.
- Procesamiento de prompts complejos mediante el text encoder MoE Ling de 16B.
- Muestreo eficiente en 11 pasos sin guidance.
- Ejecucion en NPU sin GPU dedicada en tres plataformas: AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.
- Cuantizacion selectiva a 4 bits de los expertos del text encoder con carga bajo demanda desde disco.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: un disenador puede generar variantes a 1024 x 1024 en unos 2 minutos en un portatil con NPU AMD Ryzen AI, sin depender de una GPU dedicada ni de servicios en la nube.
- Edicion de imagenes en local con privacidad: el modelo procesa la imagen de entrada en la NPU del propio equipo, de modo que material sensible no sale del dispositivo; una edicion a 1024 x 1024 tarda unos 4 minutos 35 segundos en AMD.
- Creacion de assets para videojuegos o interfaces en equipos Mac: con Apple Neural Engine, un M1 genera una imagen de 512 x 512 en aproximadamente 1 minuto, adecuado para iteracion rapida de conceptos.
- Generacion de imagenes en portatiles Windows on Arm: en un Snapdragon X2 Plus se obtiene una imagen de 1024 x 1024 en unos 3,5 minutos, lo que permite trabajar en movilidad sin GPU.
- Automatizacion de variaciones de diseno grafico: integrado en un script mediante `bonsaiai-image generate`, el modelo puede producir lotes de imagenes con distintos prompts para pruebas A/B de creatividades.
- Educacion e investigacion en generacion de imagenes: al ser MIT y ejecutable en NPU de consumo, sirve para experimentar con difusion y MoE en hardware accesible sin infraestructura de centro de datos.
- Edicion fotografica asistida por prompt en equipos de sobremesa con Ryzen AI: retoques guiados por texto que se ejecutan localmente con latencias de minutos, viables para flujos de trabajo no interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta tiempos de inferencia por plataforma:

| Plataforma | Hardware | Tarea | Tiempo |
|---|---|---|---|
| AMD XDNA2 | Ryzen AI (Strix Point o posterior) | Texto a imagen 1024 x 1024 | ~2 min |
| AMD XDNA2 | Ryzen AI (Strix Point o posterior) | Texto a imagen 512 x 512 | 54 s |
| AMD XDNA2 | Ryzen AI (Strix Point o posterior) | Edicion 1024 x 1024 | 4 min 35 s |
| Apple Neural Engine | Mac M1 | Texto a imagen 512 x 512 | ~1 min |
| Apple Neural Engine | Mac M1 | Texto a imagen 1024 x 1024 | ~3 min |
| Apple Neural Engine | Mac M1 | Edicion | 2 min y 8 min (segun resolucion) |
| Qualcomm Hexagon | Snapdragon X2 Plus | Texto a imagen 1024 x 1024 | ~3,5 min |
| Qualcomm Hexagon | Snapdragon X2 Plus | Edicion | 14 min |

## Requisitos de hardware

- Memoria minima de maquina: 16 GB en las tres plataformas.
- Memoria en ejecucion: 1,5 GB en AMD XDNA2; 5,1 GB en Apple Neural Engine; 5,1 GB en Qualcomm Hexagon.
- Descarga necesaria: 21,31 GB en AMD XDNA2; 18,37 GB en Apple; 21,31 GB en Qualcomm (los paquetes QNN empaquetados ocupan 28,47 GB cada uno en el repositorio, pero la descarga efectiva por maquina es de 21,31 GB).
- GPU dedicadas: no se requiere GPU; el modelo esta disenado para NPU. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en hardware de consumo con NPU: portatiles AMD Ryzen AI (Strix Point y posteriores), cualquier Mac con Core AI (macOS 27 o posterior) y portatiles Windows on Arm con Snapdragon X o X2.
- Opciones de despliegue: exclusivamente la libreria `bonsaiai` (comando `bonsaiai-image generate -m Ming-Image-0.2-Design`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la seccion anterior; no se documenta throughput por segundo ni concurrencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo, se puede contrastar con el modelo original del que deriva:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bonsaiai/Ming-Image-0.2-Design (esta ficha) | 6,15B DiT + 16B MoE + VAE | no disponible | MIT | Hugging Face, solo via bonsaiai en NPU |
| inclusionAI/Ming-Image-0.2-Design (original) | 6,15B DiT + 16B MoE + VAE | no disponible | MIT | Hugging Face, pesos completos |
| Alternativas de difusion de proposito general | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo funciona con la libreria `bonsaiai`; no es cargable con transformers, llama.cpp ni ONNX, lo que limita su integracion en pipelines existentes.
- Requiere hardware con NPU especifica: AMD XDNA2, Apple Neural Engine o Qualcomm Hexagon. No se ejecuta en GPU dedicada ni en CPU convencional.
- El soporte en Windows para AMD XDNA2 esta marcado como "no comprobado todavia" (solo verificado en Linux); en Apple se exige macOS 27 o posterior.
- La cuantizacion a 4 bits de los expertos del text encoder y la conversion a formatos NPU pueden degradar la fidelidad respecto al modelo original; no se documenta la magnitud de esa perdida.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual ni limitaciones idiomaticas del text encoder.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original de inclusionAI.
- Los tiempos de edicion son elevados (hasta 14 minutos en Snapdragon X2 Plus a 1024 x 1024), lo que desaconseja flujos interactivos.
- El repositorio ocupa 76,4 GB y las descargas por maquina superan los 18 GB, un coste de almacenamiento relevante en portatiles.
- No se documentan garantias de calidad, mantenimiento ni soporte por parte del autor de la conversion.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/bonsaiai/Ming-Image-0.2-Design
- Modelo original: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base referenciado: `3538f4c311cf8f5256d631ddb7f47793f741aa2e`
