# AI-KSK/minimax-h3-ultra-hd-routes-304

## Resumen

`AI-KSK/minimax-h3-ultra-hd-routes-304` es un repositorio de Hugging Face publicado por el usuario AI-KSK que no contiene pesos de un modelo en el sentido convencional, sino una colección de flujos de trabajo (workflows) en formato JSON para ComfyUI orientados a la generación y el post-procesado de vídeo con la familia MiniMax H3. El contenido gira en torno a tres presets de generación (OpenVDN, SelfLift y Sigma) y a variantes de post-procesado con objetivos de resolución 2K y 4K, apoyadas en modelos auxiliares como SeedVR2 para el reescalado espacial.

El repositorio tiene un tamaño declarado de 0,0 GB, cero descargas y cero likes, y no incluye model card en el sentido habitual: el README es en realidad un tutorial que describe la estructura de los flujos, los nodos empleados y las referencias a los ficheros de pesos que dichos flujos esperan cargar (por ejemplo, `minimax_h3_hybrid_fl2va_ref2va_b25-49-int8.safetensors` o `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`). No se trata, por tanto, de un modelo entrenado por AI-KSK, sino de material de configuración reproducible para pipelines de vídeo generativo.

La relevancia de este tipo de repositorio es práctica: documenta con detalle las decisiones de cableado (qué imagen entra por el socket de primer fotograma y cuál por el de último fotograma), las dimensiones nativas del acondicionador (1344×768 con 124 fotogramas), la cadencia configurada (24 fps con interpolación 2x a 48 fps) y las cadenas de post-procesado. No obstante, el propio autor advierte de que las etiquetas como DMD8 o 4K no garantizan que la ejecución real produzca esos resultados, lo que conviene tener muy presente antes de reutilizarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflows ComfyUI, no de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a int8, fp8 (e4m3fn), fp32 y nvfp4-awq en los ficheros de pesos citados |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | JSON (workflows); los pesos referenciados son safetensors |
| Tamano del repositorio | 0,0 GB |
| Pipeline declarado | No disponible |
| Fecha de creacion | 2026-11-02 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado ni documenta un proceso de entrenamiento. Lo que describe es una capa de orquestación sobre modelos de difusión para vídeo de la familia MiniMax H3, con un acondicionador multimodal basado en Qwen3-VL de 32B (`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`) y varios VAE separados para vídeo (`minimax_h3_video_vae_int8_convrot.safetensors`) y audio (`minimax_h3_audio_vae_fp32.safetensors`).

Los flujos emplean un compositor que selecciona `OpenVDN/vdn-minimax-h3` junto con la etapa `stage_dmd_8nfe`, con `verify_hashes=false` y `allow_structural_base=true`. El plan de ejecución aporta modelo, sampler y sigmas, pero no serializa un array numérico explícito de sigmas. El autor subraya de forma explícita que la etiqueta DMD8 no demuestra que se ejecuten 8 NFE reales y que las comprobaciones de integridad del JSON no equivalen a una verificación de hashes de los pesos. El acondicionador almacena 1344×768 y 124 fotogramas con ajustes AUTO/nativos, y el nodo de creación de vídeo fija 24 fps y 8 bits; con 124 fotogramas la duración nominal sería de aproximadamente 5,167 segundos, aunque el autor aclara que es una duración teórica y no una medida del fichero resultante.

## Capacidades

- Generación de vídeo texto-a-vídeo y con condicionamiento de imagen (primer y último fotograma) mediante los presets OpenVDN, SelfLift y Sigma.
- Generación de audio asociado al vídeo, decodificado a partir de un VAE de audio dedicado (no es paso directo del audio de origen).
- Post-procesado de reescalado espacial con SeedVR2 (objetivos 1440 y 2160) seguido de un redimensionado Lanczos a 2560×1440 o 3840×2160, con `keep_proportion=resize` y `divisible_by=2` sobre CPU.
- Interpolación temporal configurable a 2x con detección automática de movimiento, umbral 0,24 y conservación de audio (24 a 48 fps como intención de configuración).
- Cableado explícito de sockets de primer y último fotograma, con advertencia sobre variantes en las que la prosa del prompt habla de referencias genéricas.
- Soporte de múltiples ejemplos por flujo, con dos ejemplos adicionales desactivados (bypass) en cada preset.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes, por tratarse de un repositorio de workflows de vídeo.

## Casos de uso

- Prototipado de pipelines de vídeo generativo en ComfyUI: los JSON permiten cargar directamente un grafo funcional con modelos, samplers y sigmas ya conectados, lo que reduce el tiempo de configuración inicial frente a montar el grafo desde cero.
- Generación de clips cortos con control de primer y último fotograma: útil para animar transiciones entre dos imágenes concretas (por ejemplo, un storyboard), aprovechando el cableado explícito de los sockets 15 y 56 documentado en el README.
- Reescalado de material generado a 2K o 4K: la cadena SeedVR2 más Lanczos permite llevar la salida nativa de 1344×768 a 2560×1440 o 3840×2160 como paso posterior a la decodificación, no como generación nativa.
- Interpolación temporal para aumentar la cadencia percibida: la configuración 2x con umbral 0,24 y conservación de audio sirve para pasar de 24 a 48 fps en material destinado a reproducción fluida.
- Generación de vídeo con audio sincronizado: el VAE de audio permite obtener una pista sonora generada junto al vídeo, útil en demos y contenido promocional de corta duración.
- Base de comparación de presets: al incluir tres familias (OpenVDN, SelfLift, Sigma) con variantes de salida, el repositorio sirve para evaluar diferencias de configuración entre rutas sin tener que reconstruirlas manualmente.
- Documentación reproducible para equipos: los flujos actúan como referencia versionada de decisiones de cableado y parámetros, útil para auditar qué se ejecutó realmente en una generación concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README no incluye métricas de calidad, FVD, CLIP score ni comparaciones cuantitativas; únicamente describe parámetros de configuración y advierte de que las etiquetas de resolución y NFE no constituyen evidencia de resultados medidos.

## Requisitos de hardware

- No se especifica VRAM mínima ni recomendada en la información disponible.
- Los pesos referenciados incluyen un acondicionador Qwen3-VL de 32B en nvfp4-awq, un modelo híbrido MiniMax H3 en int8 y un modelo SeedVR2 de 3B en fp8 (e4m3fn), lo que en conjunto apunta a requisitos elevados, pero no se aportan cifras verificables.
- GPU recomendadas: no disponible. Por el tamaño de los componentes citados, un despliegue en GPU de consumo (RTX 4090, 24 GB) resulta dudoso para el pipeline completo, aunque no puede confirmarse con los datos aportados.
- Opciones de despliegue: ComfyUI es el entorno implícito de los workflows. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte explícitamente de que la etiqueta DMD8 no prueba que se ejecuten 8 NFE ni que la cadencia de 48 fps se alcance realmente.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Cabe señalar que este repositorio no es un modelo en sí, sino un conjunto de workflows, por lo que su comparación natural sería con otros repositorios de flujos para ComfyUI orientados a vídeo, de los que no se aportan datos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un conjunto de archivos JSON y portadas. Su utilidad depende de disponer por separado de los safetensors referenciados.
- Cero descargas y cero likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor y a los titulares de los modelos subyacentes (MiniMax H3, Qwen3-VL, SeedVR2).
- El propio README advierte de que las etiquetas de resolución (768P, 2K, 4K) son objetivos de post-procesado, no dimensiones nativas de generación ni resultados medidos.
- `verify_hashes=false` en el compositor: la integridad de los pesos no se comprueba, lo que supone un riesgo de reproducibilidad.
- La duración de 5,167 segundos para 124 fotogramas es nominal, no una longitud observada del archivo.
- Los ejemplos adicionales están desactivados por bypass, de modo que solo el ejemplo principal está activo en cada flujo.
- La prosa de los prompts puede hablar de referencias genéricas mientras el cableado real usa primer y último fotograma; el autor recomienda guiarse por el cableado, no por el texto.
- No se documentan sesgos, comportamiento multilingüe ni tasas de alucinación del modelo subyacente; al tratarse de generación de vídeo, el riesgo relevante es la fidelidad visual y la coherencia temporal, no evaluada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-ultra-hd-routes-304
- Tutorial original en YouTube: https://youtu.be/R3W2ab1_TzY
- Versión en Bilibili: https://www.bilibili.com/video/BV1vFYz6HECU/
