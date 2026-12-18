# GrillingWithJorge/gemma-4-26B-A4B-it-qat-oQ4e-fp16

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts (MoE) publicado por Google bajo la familia Gemma 4. El identificador indica una variante instruct ("it") con 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token ("A4B"). El checkpoint concreto que nos ocupa es una cuantizacion mixta realizada por el usuario GrillingWithJorge mediante la herramienta oQ de oMLX (v0.8.6rc2), empaquetada en formato MLX para su ejecucion en Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo con memoria unificada (Mac con Apple Silicon), reduciendo el peso del checkpoint a 16,211 GiB efectivos con una media de 5,396 bits por peso. La cuantizacion es de precision mixta: la mayor parte de los pesos se almacena en 4 bits (88,5% de los pesos logicos), con capas selectivas en 5, 8, 16 y 32 bits para preservar calidad en componentes sensibles. El modelo combina el backbone de lenguaje (25,236B parametros logicos) con un encoder de vision (0,570B parametros logicos).

Esta ficha se redacta a partir de la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no presentes se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal texto+imagen, familia Gemma 4 |
| Parametros totales | 25,806B (25,236B lenguaje + 0,570B vision) |
| Parametros activos | ~4B (segun nomenclatura A4B; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 4-bit (grupo 64), affine 5-bit (grupo 64), affine 8-bit (grupo 64), FP16 y FP32; media efectiva 5,396 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repo de 17,4 GB / 16,211 GiB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google y emplea una arquitectura Mixture of Experts con aproximadamente 26B de parametros totales y en torno a 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Incluye un modulo de vision (0,570B parametros logicos) que habilita el procesamiento de imagenes junto con texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO.

La innovacion principal de este checkpoint concreto es su esquema de cuantizacion mixta generado con oQ (oMLX v0.8.6rc2). El reparto de bits es el siguiente: 22,838B de pesos logicos (88,499%) en affine 4-bit con grupo 64 (4,50 bits/peso efectivos); 0,738B (2,861%) en affine 5-bit (5,50 bits/peso); 1,649B (6,389%) en affine 8-bit (8,50 bits/peso); 0,012B (0,045%) en FP16; y 0,570B (2,207%) en FP32, correspondientes al encoder de vision. El resultado es un checkpoint de 16,211 GiB con una media de 5,396 bits por peso, lo que permite cargar el modelo completo en equipos con memoria unificada de 24 GB o superior.

## Capacidades

- Generacion de texto en modo instruct ("it"), orientado a seguir instrucciones.
- Procesamiento multimodal de imagen y texto gracias al encoder de vision integrado.
- Razonamiento y resolucion de problemas de proposito general, propio de la familia Gemma 4.
- Generacion de codigo y matematicas (capacidad esperada de la familia Gemma; no verificada en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el checkpoint en formato MLX se carga en memoria unificada y permite ejecutar un MoE de 26B con ~4B activos en un portatil o Mac Studio con 24-32 GB de RAM, sin depender de la nube.
- Analisis de documentos con imagenes: el encoder de vision permite extraer informacion de capturas, graficos o facturas combinando texto e imagen en una sola pasada.
- Prototipado de agentes conversacionales: la ventana de contexto y el modo instruct facilitan conversaciones multi-turno, aunque el soporte de tool calling no esta documentado en esta ficha.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse localmente, el modelo evita enviar codigo propietario a servicios externos.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio para evaluar el impacto de repartos de bits (4/5/8/16/32) en la calidad de un MoE multimodal.
- Despliegue en entornos con memoria limitada: con 16,211 GiB de almacenamiento, el modelo cabe en equipos de 24 GB, lo que permite inferencia offline en campo o en dispositivos perifericos.
- Evaluacion comparativa de formatos MLX frente a GGUF: util para equipos que quieran medir latencia y calidad entre backends en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~16,2 GiB solo para los pesos; con overhead de contexto y KV cache se recomienda al menos 24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max); no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada; no en GPUs de consumo con 16 GB o menos.
- Opciones de despliegue: MLX (libreria `mlx` y `mlx-lm`), oMLX; no es compatible directamente con llama.cpp, Ollama, vLLM ni TGI sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it (oQ4e-fp16, este checkpoint) | 25,806B totales / ~4B activos | no disponible | no disponible | MLX safetensors | Hugging Face |
| Gemma 4 26B-A4B-it (original) | 26B totales / ~4B activos | no disponible | no disponible | safetensors | Hugging Face (Google) |
| Gemma 4 26B-A4B-it en GGUF Q4 | 26B totales / ~4B activos | no disponible | no disponible | GGUF | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card ni en los metadatos; antes de un uso comercial es imprescindible verificar la licencia del modelo base Gemma 4 en el repositorio oficial de Google.
- El checkpoint ha sido cuantizado por un usuario de la comunidad (GrillingWithJorge) y no por Google; la calidad puede diferir respecto al modelo original en tareas sensibles.
- La cuantizacion mixta a 4 bits en la mayoria de pesos puede degradar el rendimiento en tareas de razonamiento complejo, matematicas o generacion de codigo frente al modelo en FP16/BF16.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversion.
- El encoder de vision se mantiene en FP32 (0,570B parametros), lo que incrementa el peso del checkpoint en ~2,1 GiB.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben consultarse en la documentacion oficial de Gemma 4.
- El modelo se actualizo el 2026-12-18 con oMLX v0.8.6rc2; copias anteriores deben descargarse de nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/GrillingWithJorge/gemma-4-26B-A4B-it-qat-oQ4e-fp16
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Gemma 4 (Google): no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
