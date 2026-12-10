# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-ht4-HGN

## Resumen

ThinkingCap-Qwen4-35B-A3B-ht4-HGN es una conversión a formato Halogen `.hgn` del finetune ThinkingCap-Qwen4-35B-A3B desarrollado por BottleCap AI, a su vez derivado del modelo base Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario johnlockejrr como paquete de pesos cuantizados a 4 bits (HT4, codebook `pk16`) orientado específicamente a la inferencia local sobre hardware AMD Strix Halo (iGPU `gfx1151`) mediante el motor halogen-flash-server. No es un modelo nuevo: es un artefacto de distribución que reempaqueta un finetune existente en un formato propietario.

El modelo subyacente es un transformer de tipo mixture-of-experts con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token (de ahí el sufijo A3B), lo que lo sitúa en la categoría de MoE de activación dispersa. ThinkingCap añade sobre la base Qwen4 un ajuste fino orientado a eficiencia de tokens en razonamiento, conservando el comportamiento de `reasoning_effort` y tool calling de la plantilla de chat original.

La relevancia de este repo es acotada pero concreta: permite ejecutar un MoE de 35B en una máquina con iGPU Strix Halo (hasta 128 GB de memoria unificada) sin GPU discreta, usando decodificación especulativa con un drafter sidecar y una torre de visión opcional. El precio es la dependencia total del motor Halogen, que es de código cerrado, y la incompatibilidad con todo el ecosistema estándar (Transformers, vLLM, llama.cpp).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador `qwen4_moe`), tronco y expertos enrutados con codificación trellis a 4 bits |
| Parámetros totales | 35B (aproximado, según nombre del modelo base) |
| Parámetros activos | ~3B (aproximado, según sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | HT4 (4 bits/peso), codebook id 3 (`pk16`); política `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (obra derivada del upstream Qwen4) |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B: un transformer con mezcla de expertos donde solo una fracción de los parámetros se activa por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad total. Sobre esa base, BottleCap AI aplicó un finetune (ThinkingCap) orientado a eficiencia de tokens en cadenas de razonamiento, es decir, a producir respuestas correctas con menos tokens de pensamiento. No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

La conversión a `.hgn` se realizó con la herramienta `bf16-to-hgn` 0.1.0 (build CUDA) partiendo de los safetensors BF16 de ThinkingCap. El paquete incluye cuatro artefactos: el checkpoint principal (18,4 GB), una tabla n-gram de 20,5 GB que actúa como capa PLE de búsqueda y se lee a través de caché de fichero sin residir completa en memoria, un drafter de 510 MB para decodificación especulativa (el modelo principal verifica las propuestas) y una torre de visión opcional de 893 MB. La innovación técnica destacable es precisamente ese esquema de decodificación especulativa con drafter dedicado y la codificación trellis de pesos, que comprime el MoE a 4 bits por peso.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento controlable mediante `reasoning_effort` en la plantilla de chat.
- Tool calling y function calling, heredados del comportamiento de Qwen4 en la plantilla de chat.
- Razonamiento multi-paso y uso como agente, gracias al modo de pensamiento y al soporte de herramientas.
- Procesamiento de imágenes mediante la torre de visión opcional (`qwen4-35b-a3b-vision.hgn`), que debe activarse explícitamente.
- Decodificación especulativa con drafter sidecar para acelerar la generación.
- Eficiencia de tokens en razonamiento: el finetune ThinkingCap busca reducir la longitud de las cadenas de pensamiento sin degradar la calidad.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en estación de trabajo local: un desarrollador con un equipo Strix Halo puede montar el checkpoint en halogen-flash-server y obtener una API compatible con OpenAI en el puerto 8731, usando el modo de pensamiento para tareas de análisis complejo sin enviar datos a la nube.
- Automatización de agentes con herramientas: el soporte de tool calling y de razonamiento multi-paso permite construir bucles de agente que consulten APIs, ejecuten comandos y verifiquen resultados, con el drafter acelerando las respuestas cortas intermedias.
- Análisis de documentos e imágenes en local: activando la torre de visión, el modelo puede describir capturas, diagramas o documentos escaneados dentro de un flujo de trabajo que combine texto e imagen sin salir del equipo.
- Prototipado de pipelines de razonamiento eficiente: útil para evaluar cuánto reduce ThinkingCap el número de tokens de pensamiento frente a la base Qwen4 en tareas de matemáticas o lógica, midiendo coste por respuesta.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse íntegramente en hardware local con memoria unificada, encaja en escenarios donde no se permite externalizar datos a proveedores de API.
- Servicio interno de chat para equipos pequeños: el servidor expone una API compatible con OpenAI, de modo que herramientas existentes pueden apuntar a él cambiando la URL base, con la ventaja de no requerir GPU discreta.
- Experimentación con cuantización extrema: sirve como referencia para estudiar la degradación de calidad de un MoE de 35B comprimido a 4 bits con codificación trellis en comparación con el BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite explícitamente a la ficha de BottleCap AI para las métricas de calidad y eficiencia de tokens en BF16, y a la ficha de peonist para los números de throughput del motor sobre este layout HT4. Este repositorio no vuelve a medir ninguno de esos valores.

## Requisitos de hardware

- VRAM/memoria estimada: ~18,4 GiB para el checkpoint principal, hasta ~20,5 GiB de caché para la tabla n-gram y ~510 MiB para el drafter. En la práctica se necesita un sistema con memoria unificada amplia; el objetivo declarado es AMD Strix Halo con hasta 128 GB.
- GPU recomendadas: exclusivamente iGPU AMD Radeon integrada en Ryzen AI Strix Halo (`gfx1151`) con driver ROCm configurado. No hay soporte declarado para A100, H100 ni RTX 4090, porque el formato `.hgn` solo lo carga el motor Halogen.
- ¿Cabe en GPU de consumo? Solo en el sentido de iGPU Strix Halo; no cabe en GPUs discretas de consumo estándar por incompatibilidad de formato, no por tamaño.
- Opciones de despliegue: únicamente halogen-flash-server 0.22.0 o superior (0.22.2+ para visión, 0.22.4+ para el drafter v2), distribuido como imagen de contenedor `ghcr.io/peonist-ai/halogen-flash-server`. No funciona en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; se remite a la ficha de peonist para cifras de referencia del layout HT4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-ht4-HGN (este) | 35B totales / ~3B activos | no disponible | `.hgn` HT4 | Apache-2.0 | Solo motor Halogen en Strix Halo |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | safetensors BF16 | Apache-2.0 | Estándar (Transformers, vLLM) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | safetensors | Apache-2.0 | Estándar |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / ~3B activos | no disponible | `.hgn` HT4 | Apache-2.0 | Solo motor Halogen en Strix Halo |

La diferencia entre este paquete y el de peonist es el finetune de origen (ThinkingCap frente a Qwen4 base), no el layout: ambos usan HT4 con codebook `pk16`. La comparación de rendimiento entre ellos no está publicada en la información disponible.

## Limitaciones y advertencias

- El formato `.hgn` no carga en Transformers, vLLM, llama.cpp ni ningún runtime estándar; el modelo queda atado al motor Halogen, que es de código cerrado y propietario de Peonist, LLC.
- El hardware objetivo es muy específico: iGPU AMD Strix Halo (`gfx1151`) con ROCm; no hay soporte declarado para GPUs NVIDIA ni para otras arquitecturas AMD.
- La cuantización a 4 bits con codificación trellis introduce degradación de calidad respecto al BF16 original; el autor no publica mediciones de esa pérdida.
- La tabla n-gram de 20,5 GB añade presión de memoria y depende de caché de fichero, lo que puede afectar a la latencia en sistemas con poca RAM.
- Existe riesgo de alucinación inherente a los modelos de lenguaje; el modo de pensamiento no lo elimina y en dominios especializados puede aumentar la confianza en respuestas erróneas.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; cualquier uso en producción multilingüe o con contextos largos requiere verificación empírica previa.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de que debe verificarse sobre los términos del upstream y de que la compatibilidad de formato no equivale a equivalencia con el checkpoint stock de peonist.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el modelo base pertenece a una generación (Qwen4) sin documentación pública disponible en la información proporcionada; conviene validar su vigencia antes de adoptarlo.
- "halogen" es una marca registrada de Peonist, LLC; el uso del nombre y del motor está sujeto a sus condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-ht4-HGN
- Modelo base (finetune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo upstream (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete HT4 de referencia de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Configuración del host Strix Halo: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentación de imágenes/visión: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Sitio de BottleCap AI: https://www.bottlecapai.com/
