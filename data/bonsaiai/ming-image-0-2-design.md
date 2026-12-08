# bonsaiai/Ming-Image-0.2-Design

## Resumen

Ming-Image-0.2-Design es un modelo de generacion de imagenes texto-a-imagen desarrollado originalmente por inclusionAI y empaquetado por bonsaiai para su ejecucion en unidades de procesamiento neuronal (NPU). La arquitectura combina un transformer de difusion (DiT) de 6.150 millones de parametros con la forma de Z-Image, un modelo de lenguaje de mezcla de expertos (MoE) Ling de 16.000 millones de parametros que procesa el prompt, y un VAE heredado de Qwen-Image con parametro alpha. El modelo base se distribuye bajo licencia MIT.

Este repositorio concreto no contiene los pesos originales en formato transformers, sino una conversion cuantizada preparada para ejecutarse exclusivamente con la herramienta bonsaiai sobre hardware NPU: la NPU de AMD Ryzen AI (XDNA2, Strix Point y posteriores) y el Neural Engine de Apple (cualquier Mac con Core AI). No es compatible con transformers, llama.cpp ni ONNX.

La relevancia de este paquete reside en que permite ejecutar un modelo de generacion de imagenes de gran tamano en hardware de consumo con NPU integrada, sin necesidad de GPU dedicada ni de realizar la conversion manualmente. Genera imagenes en 11 pasos sin guia (guidance) y tambien admite edicion de imagenes existentes en el caso de la version para Apple Neural Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) de 6,15B con forma de Z-Image + LLM MoE Ling de 16B como codificador de texto + VAE de Qwen-Image con alpha |
| Parametros totales | 6,15B (DiT) + 16B (LLM Ling, MoE) |
| Parametros activos | no disponible (el LLM Ling es MoE pero no se especifica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos del codificador de texto en 4 bits (lectura desde disco segun seleccion); cuantizacion adicional no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, empaquetado propietario de bonsaiai (carpetas `amd-xdna2` y `coreai`); no es transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion con transformer (DiT) de 6.150 millones de parametros cuya forma corresponde a Z-Image. El texto del prompt lo procesa un modelo de lenguaje de mezcla de expertos (MoE) denominado Ling, con 16.000 millones de parametros. La decodificacion de la imagen a pixeles emplea un VAE de Qwen-Image que incorpora un parametro alpha. La generacion se realiza en 11 pasos sin guia (sin classifier-free guidance), lo que reduce el coste computacional frente a esquemas con decodificacion guiada.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este repositorio no esta en el entrenamiento del modelo, sino en su conversion para NPU: los expertos del codificador de texto se cuantizan a 4 bits y se leen desde disco segun se necesiten, lo que reduce el consumo de memoria en tiempo de ejecucion. La exportacion para AMD usa el formato IRON y la de Apple el formato Core AI, con compilacion anticipada por chip (`coreai-<chip>`) o compilacion en el primer uso.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones de 512 x 512 y 1024 x 1024.
- Generacion en 11 pasos sin guia, lo que acelera la inferencia.
- Edicion de imagenes existentes (solo en la version para Apple Neural Engine).
- Procesamiento de prompts mediante un LLM MoE de 16B (Ling), lo que permite interpretar instrucciones de texto complejas.
- Ejecucion en NPU sin GPU dedicada: AMD Ryzen AI (XDNA2) y Apple Neural Engine.
- Soporte de cuantizacion a 4 bits de los expertos del codificador de texto con lectura desde disco.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio en la informacion disponible.

## Casos de uso

- Generacion de imagenes en portatiles con NPU AMD Ryzen AI: el modelo se ejecuta sobre la NPU XDNA2 integrada, generando una imagen de 1024 x 1024 en aproximadamente 2 minutos sin necesidad de GPU dedicada, lo que resulta adecuado para equipos de desarrollo sin tarjeta grafica.
- Generacion de imagenes en Macs con Apple Silicon: la version Core AI produce imagenes de 512 x 512 en aproximadamente 1 minuto y de 1024 x 1024 en unos 3 minutos en un M1, permitiendo crear ilustraciones o bocetos en un portatil de consumo.
- Edicion de imagenes en Mac: la version para Apple Neural Engine admite edicion de una imagen existente (unos 2 minutos a 512 x 512 y 8 minutos a 1024 x 1024), util para retoques o variaciones de una imagen base.
- Prototipado rapido de conceptos visuales: con 11 pasos sin guia y resoluciones de 512 x 512 generadas en 54 segundos en NPU AMD, el modelo sirve para iterar sobre ideas de diseno sin infraestructura cloud.
- Creacion de contenido grafico en entornos con restricciones de privacidad: al ejecutarse integramente en local sobre la NPU del equipo, los prompts y las imagenes no salen del dispositivo, lo que encaja en flujos con datos sensibles.
- Integracion en herramientas de escritorio mediante la CLI de bonsaiai: el comando `bonsaiai-image generate -m Ming-Image-0.2-Design` permite automatizar la generacion de imagenes en scripts o pipelines locales.
- Investigacion sobre inferencia de modelos de difusion en NPU: el paquete sirve para estudiar el rendimiento de un DiT de 6,15B con cuantizacion a 4 bits en hardware neuronal, comparando latencias entre AMD XDNA2 y Apple Neural Engine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son tiempos de inferencia medidos por el autor del paquete:

| Plataforma | Resolucion | Tarea | Tiempo |
|---|---|---|---|
| AMD Ryzen AI NPU (XDNA2) | 1024 x 1024 | Text-to-image | ~2 min |
| AMD Ryzen AI NPU (XDNA2) | 512 x 512 | Text-to-image | 54 s |
| Apple Neural Engine (M1) | 512 x 512 | Text-to-image | ~1 min |
| Apple Neural Engine (M1) | 1024 x 1024 | Text-to-image | ~3 min |
| Apple Neural Engine (M1) | 512 x 512 | Edicion de imagen | ~2 min |
| Apple Neural Engine (M1) | 1024 x 1024 | Edicion de imagen | ~8 min |

## Requisitos de hardware

- Memoria minima de maquina: 16 GB tanto para AMD Ryzen AI NPU como para Apple Neural Engine.
- Memoria en ejecucion: 1,5 GB en AMD XDNA2; 5,1 GB en Apple Neural Engine.
- Descarga: 21,31 GB para AMD XDNA2; 18,37 GB para Apple Neural Engine.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores). Sistema operativo Linux verificado; Windows a traves de XRT no verificado aun.
- Apple: Neural Engine de cualquier Mac con Core AI, con macOS 27 o posterior. Chips identificados: h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y sus variantes c/s/d.
- No requiere GPU dedicada: el modelo esta disenado exclusivamente para NPU.
- Opciones de despliegue: unicamente la herramienta bonsaiai (no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX).
- Latencia y throughput: ver tabla de benchmarks; no se dispone de datos de throughput agregado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de generacion de imagenes comparables en parametros, contexto o rendimiento, ni resultados de benchmarks que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo solo funciona con la herramienta bonsaiai; no es compatible con transformers, llama.cpp, ONNX, vLLM ni otras herramientas estandar.
- Requiere hardware NPU especifico (AMD Ryzen AI XDNA2 o Apple Neural Engine); no se ejecuta en GPU dedicadas ni en CPU de forma documentada.
- El soporte en Windows para AMD XDNA2 no esta verificado (solo se ha comprobado Linux).
- La version para Apple Neural Engine requiere macOS 27 o posterior.
- Los tiempos de generacion son elevados en comparacion con GPU dedicadas: hasta 8 minutos para una edicion a 1024 x 1024 en un M1.
- No se dispone de informacion sobre sesgos del modelo, riesgo de alucinacion visual, idiomas soportados ni limitaciones de contexto del codificador de texto.
- La cuantizacion a 4 bits de los expertos del codificador de texto puede degradar la fidelidad del prompt respecto a los pesos originales.
- La licencia es MIT, lo que permite uso comercial, pero el paquete es una obra derivada de los pesos originales de inclusionAI y queda sujeta a la misma licencia.
- Al ser una conversion cuantizada, el rendimiento puede diferir del modelo original; se recomienda consultar la model card de inclusionAI para conocer las capacidades reales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/Ming-Image-0.2-Design
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
