# DevDock-AI/Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB

## Resumen

Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB es una cuantizacion del modelo MoE Qwen4-35B-A3B de Qwen, publicada por DevDock-AI dentro de su coleccion Speedy, orientada a tarjetas RTX 30 y RTX 40 con entre 8 y 20 GB de VRAM. El autor cuantiza a 4 bits los expertos del modelo y los reparte en ficheros safetensors por capa, acompanados de componentes GGUF compartidos (matriz de embeddings, capas y matriz final, proyector multimodal F16 y un drafter para decodificacion especulativa).

El objetivo es permitir ejecutar un modelo MoE de 35B con solo 3B de parametros activos sobre GPU de consumo mediante una combinacion de cuantizacion 4-bit de expertos, offload controlado a RAM del sistema y decodificacion especulativa. El autor reporta 245 tokens/s en una RTX 3080 de 10 GB y 353 tokens/s en una RTX 3080 de 20 GB, entre un 15 y un 28% por encima del GGUF equivalente en esas dos tarjetas.

Es relevante porque demuestra una via practica para servir modelos MoE grandes en hardware consumer sin depender exclusivamente de GGUF, aunque requiere el runtime propietario Speedy 0.8.2 (no publicado en el momento de redactar esta ficha) y el modelo base no dispone de informacion publica verificable sobre su entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 24.164.435.840 (pesos completos segun metadatos del Hub); la denominacion comercial indica 35B |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en los expertos (experts-00 a experts-39.safetensors); componentes compartidos en GGUF, proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors por capa para expertos, GGUF para partes compartidas, manifest.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es una cuantizacion 4-bit de los expertos de Qwen4-35B-A3B, un transformer MoE con aproximadamente 24.164 millones de parametros totales en pesos completos y 3.000 millones activos por token. Los 40 ficheros de expertos (16,6 GB en total) se almacenan en safetensors, uno por capa, mientras que las partes compartidas se distribuyen en dos GGUF: uno de 11,5 GB con la tabla de embeddings y otro de 3,3 GB con las capas y la matriz final. Se anade un proyector multimodal mmproj-F16.gguf de 0,9 GB para entrada de imagenes y un drafter de 0,8 GB (safetensors) para decodificacion especulativa.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni sobre si se aplico RLHF o DPO. Tampoco hay datos publicos sobre innovaciones tecnicas del modelo base mas alla de su naturaleza MoE. La innovacion de esta publicacion concreta reside en el formato Speedy: solo el runtime Speedy (version 0.8.2 o superior) puede leer los ficheros, y el setup selecciona automaticamente el reparto entre VRAM y RAM segun la memoria de la tarjeta mas pequena detectada.

## Capacidades

- Generacion de texto conversacional y multirrol (pipeline image-text-to-text).
- Razonamiento y codigo, segun los tags del repositorio ("coding").
- Procesamiento de imagenes y texto combinados mediante el proyector multimodal F16.
- Decodificacion especulativa con drafter incluido para acelerar la generacion.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Uso de hasta 40 capas de expertos cuantizados a 4 bits con offload a RAM del sistema.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo con RTX 3080 de 10 GB: el modelo cabe parcialmente en VRAM con el resto en RAM y alcanza 245 tokens/s segun el autor, lo que permite autocompletado y generacion de fragmentos de codigo en local.
- Servicio de chat multimodal en un PC con RTX 4060 Ti de 16 GB: el proyector mmproj-F16 habilita consultas sobre imagenes junto a texto en una unica GPU consumer.
- Prototipado de agentes sobre GPU de 12 GB (RTX 3060 o 4070): el tag endpoints_compatible permite exponer el modelo tras un endpoint HTTP compatible con clientes habituales.
- Evaluacion de modelos MoE en investigacion: permite estudiar el comportamiento de un MoE de 24B totales y 3B activos en hardware de bajo presupuesto sin depender de GGUF.
- Despliegue en portatil con RTX 4090 (16 GB) o RTX 4080 (12 GB) segun la tabla del autor, con el reparto automatico de memoria entre VRAM y RAM.
- Comparativa de latencias entre GGUF y formato Speedy: el drafter integrado permite medir el impacto de la decodificacion especulativa en tareas de escritura y chat.
- Generacion de codigo en pipelines de desarrollo local, gracias a la cuantizacion 4-bit de expertos que reduce la huella frente a un GGUF convencional en tarjetas de 8 a 20 GB.

## Benchmarks y rendimiento

| Escenario | RTX 3080 10 GB | RTX 3080 20 GB | Comparativa |
|---|---:|---:|---|
| Escritura, un chat | 245 tokens/s | 353 tokens/s | +15 % a +28 % frente al GGUF en ambas tarjetas |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son los de velocidad anteriores y el tamano de los ficheros.

## Requisitos de hardware

- VRAM y RAM: el modelo completo ocupa 33,2 GB en disco. Segun la tabla del autor, el reparto por tarjeta es el siguiente: 24 GB (RTX 3090, 4090) usa GGUF o estos ficheros con `--files 4bit` (unos 2 GB en RAM); 20 GB (RTX 3080 de 20 GB): unos 6 GB en RAM; 16 GB (4060 Ti, 4070 Ti SUPER, 4080, 4080 SUPER): unos 10 GB en RAM; 12 GB (3060, 3080, 3080 Ti, 4070, 4070 SUPER, 4070 Ti): unos 13 GB en RAM; 10 GB (RTX 3080): unos 15 GB en RAM; 8 GB (3050, 3060, 3060 Ti, 3070, 3070 Ti, 4060, 4060 Ti): unos 17 GB en RAM.
- GPU recomendadas: RTX 30 y RTX 40 con 8 a 20 GB; el autor indica que no es adecuado para RTX 20, RTX 50 ni Mac, y que con 24 GB el GGUF es la primera opcion.
- Configuraciones no probadas por el autor: Windows, RTX 40 y tarjetas de 8, 12, 16 y 24 GB. Solo se han probado tarjetas de 10 y 20 GB.
- Con varias GPU, la tarjeta con menor memoria decide el reparto.
- Despliegue: exclusivamente mediante Speedy 0.8.2 o superior (no publicada en el momento de redactar la ficha), con `./setup.sh --family qwen4`; las versiones anteriores no pueden leer los ficheros. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput: 245 tokens/s con RTX 3080 de 10 GB y 353 tokens/s con RTX 3080 de 20 GB en tarea de escritura con un chat.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB | 24.164 M totales, 3B activos | no disponible | 245-353 tokens/s segun tarjeta | Apache-2.0 | Hugging Face, requiere Speedy 0.8.2 |
| Qwen4-35B-A3B (original) | 24.164 M totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B GGUF (unsloth) | 24.164 M totales, 3B activos | no disponible | Inferior en un 15-28% a esta cuantizacion en RTX 3080 de 10 y 20 GB segun el autor | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros modelos MoE comparables (por ejemplo, alternativas de la misma categoria de 3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- El formato de ficheros solo lo lee Speedy: no es compatible con llama.cpp, Ollama, vLLM ni otros runtimes GGUF estandar.
- Requiere Speedy 0.8.2 o superior, que no estaba publicada en el momento de generar esta ficha; versiones anteriores fallan al cargar los ficheros.
- El autor no ha probado Windows, RTX 40 ni tarjetas de 8, 12, 16 ni 24 GB con estos ficheros; solo 10 y 20 GB en Linux (presumiblemente, no se especifica el sistema operativo de las pruebas).
- No apto segun el autor para RTX 20, RTX 50 ni Mac; en esos casos recomienda GGUF.
- Con tarjetas de 8 GB el modelo requiere unos 17 GB de RAM adicionales y parte de la inferencia se ejecuta fuera de GPU.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia Apache-2.0, permisiva para uso comercial, segun la model card ("Apache-2.0, as the original").
- El autor indica que el setup compara cada fichero con su checksum y reanuda descargas interrumpidas; no se documentan requisitos de version de CUDA ni de drivers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-RTX30-40-8GB-20GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Speedy: https://github.com/DevDock-AI/Speedy
- Coleccion Speedy models: https://huggingface.co/collections/DevDock-AI/speedy-models-6b33d93d2f203ecc63c45ae1
- Resto de variantes Qwen4-35B-A3B del autor: https://huggingface.co/DevDock-AI/models?search=Qwen4-35B-A3B
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Comparativa de tarjetas NVIDIA de escritorio: https://www.nvidia.com/en-us/geforce/graphics-cards/compare/
- Comparativa de tarjetas NVIDIA para portatil: https://www.nvidia.com/en-us/geforce/laptops/compare/
