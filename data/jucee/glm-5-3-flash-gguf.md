# jucee/GLM-5.3-Flash-GGUF

## Resumen

GLM-5.3-Flash-GGUF es una cuantización en formato GGUF del modelo GLM-5.3-Flash desarrollado por Z.AI, publicada por el usuario jucee y orientada específicamente a la ejecución en hardware Apple Silicon mediante la aplicación Jucee. El modelo base cuenta con 320.759.404.382 parámetros (unos 320,8 mil millones) según los pesos en safetensors del repositorio original, lo que lo sitúa en la categoría de modelos de gran escala que requieren hardware de gama alta o clústeres de varias máquinas para su inferencia.

La aportación principal de esta ficha no es el modelo en sí, sino la receta de cuantización y el ecosistema de despliegue: el autor ofrece una variante Q4_K con proyecciones de atención y cabeza de salida en Q8_0 (denominada Q4_K-AttnQ8) que reduce el tamaño en 4,54 GiB respecto al Q4 original, además de una variante Q2 de 90 GiB para Macs de 128 GB y un codificador de visión independiente. Todo ello se acompaña de un motor de decodificación especulativa (DFly2) y de benchmarks medidos en Mac Studio M5 Ultra y MacBook Pro M5 Max.

Es relevante ahora porque demuestra que modelos de más de 300 mil millones de parámetros pueden ejecutarse de forma local en hardware de consumo profesional Apple, con velocidades de decodificación de 60-72 tokens por segundo y soporte de clúster mediante Thunderbolt 5 RDMA. La licencia MIT del modelo base facilita su uso comercial, aunque las condiciones concretas deben verificarse en el repositorio original de Z.AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención KDA (proyecciones de atención y cabeza de salida en BF16 en el checkpoint original); detalles completos de la arquitectura del modelo base no disponibles |
| Parámetros totales | 320.759.404.382 (≈320,8 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (los benchmarks se midieron con contextos de 4K, 16K y 32K) |
| Tipos de cuantización | Q4_K-AttnQ8 (173 GiB), Q2 (90 GiB); codificador de visión en GGUF (1,1 GiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base y esta cuantización) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura transformer con proyecciones de atención denominadas KDA, que en el checkpoint oficial se mantienen en BF16 junto con la cabeza de salida. La cuantización Q4_K-AttnQ8 de jucee convierte esos 137 tensores a Q8_0, lo que reduce el peso en 4,54 GiB y disminuye la lectura por token decodificado de 11,4 GiB a un valor inferior, ya que en el Q4 original esas proyecciones suponían más lectura que todos los expertos enrutados combinados. Según el autor, el resultado es equivalente a una reconstrucción desde el código fuente porque esas capas también están en BF16 en el checkpoint oficial.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta cuantización tampoco detalla innovaciones de entrenamiento. Sí se documenta una innovación de inferencia: la decodificación especulativa sin pérdida mediante el borrador DFly2 (construido a partir de AngelSlim/GLM-5.3-Flash-DFly2-B6, Apache 2.0), con un segundo borrador DFlash 2 también replicado en el repositorio de jucee. El motor Jucee emplea además un modo tensor y un modo pipeline sobre Thunderbolt 5 RDMA para repartir el modelo entre varias máquinas.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, según la etiqueta "conversational" del repositorio.
- Capacidades de visión: el repositorio incluye un codificador de visión independiente (GLM-5.3-Flash-Vision-Encoder.gguf, 1,1 GiB) que actúa como sidecar para tareas multimodales.
- Decodificación especulativa sin pérdida mediante DFly2, que acelera la generación sin alterar la distribución de salida.
- Ejecución distribuida en clúster: soporte de modo tensor y modo pipeline sobre Thunderbolt 5 RDMA, verificado en los benchmarks.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integración con APIs de inferencia compatibles.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de gama alta: un Mac Studio con 256 GB de memoria unificada puede ejecutar la variante Q4_K-AttnQ8 (173 GiB) con unos 72,5 tok/s de decodificación a 16K de contexto, lo que permite usar el modelo como asistente privado sin enviar datos a la nube.
- Despliegue en MacBook Pro de 128 GB: la variante Q2 (90 GiB) cabe en un solo equipo de 128 GB, adecuada para prototipado y pruebas de razonamiento en movilidad con menor calidad de cuantización.
- Clúster doméstico con Thunderbolt 5 RDMA: dos Macs pueden repartir el modelo en modo pipeline (64,9 tok/s a 4K) o en modo tensor (71,0 tok/s a 32K), útil para laboratorios que quieran servir el modelo a varios usuarios internos sin infraestructura de centro de datos.
- Procesamiento de documentos con contexto largo: la ventana de 32K verificada en benchmarks permite resumir, extraer y razonar sobre documentos extensos o bases de código medianas en una sola pasada.
- Tareas multimodales con el codificador de visión: el sidecar de 1,1 GiB permite añadir comprensión de imágenes a un pipeline que ya ejecute el modelo de texto, por ejemplo para descripción de capturas o extracción de información de gráficos.
- Investigación en decodificación especulativa: el repositorio incluye borradores DFly2 y DFlash 2, lo que lo convierte en un banco de pruebas para medir aceleraciones sin pérdida sobre modelos de gran tamaño en hardware Apple.
- Desarrollo de aplicaciones macOS con modelos abiertos: la integración con la app Jucee (descarga, verificación y lanzamiento automático de pesos) facilita incorporar el modelo a herramientas de escritorio sin gestionar manualmente la conversión GGUF.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con Jucee v0.1.0 (Q4_K-AttnQ8 + DFly2), exo 0.3.70 y DwarfStar (b3f50180), con caché KV en frío, 128 tokens de salida y Thunderbolt 5 RDMA verificado:

| Modo / prompt | Jucee v0.1.0 | Comparación |
|---|---|---|
| TB5 Tensor · 32K | 71,0 tok/s decodificación · 2.025 PF | exo TB5 Tensor: fallo por OOM a 4K (reparto 50/50 coloca 102 GB en un MBP de 128 GB) |
| TB5 Pipeline · 4K | 64,9 tok/s decodificación · 1.507 PF (2,6×) | exo TB5 Pipeline (30+15 capas): 25,0 tok/s · 576 PF |
| 1× Mac Studio · 16K | 72,5 tok/s decodificación · 2.084 PF (2,4×) | exo 1× Studio: 30,0 tok/s · 823 PF |
| 1× Mac Studio · 19.988 | 71,2 tok/s decodificación · 1.980 PF (2,4×) | DwarfStar (mismo GGUF, --mtp): 29,5 tok/s · 612 PF |

Calidad frente al modelo FP8 de Z.AI (menor NLL es mejor): 100 casos a 4096 de contexto, 0,30056 para el Q4 original frente a 0,29965 para este archivo; 8 casos de código largo a 8192 de contexto, 0,50915 frente a 0,51445 (dentro de la dispersión por caso).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 173 GiB para Q4_K-AttnQ8 y 90 GiB para Q2, más el codificador de visión de 1,1 GiB si se usa.
- GPU recomendadas: Apple Silicon de gama alta; los benchmarks se midieron en Mac Studio M5 Ultra con 256 GB y MacBook Pro M5 Max con 128 GB. No hay datos para A100, H100 ni RTX 4090 en la información proporcionada.
- ¿Cabe en GPU de consumo? La variante Q2 cabe en un Mac de 128 GB; la Q4 requiere 256 GB o dos máquinas. No hay datos sobre GPUs NVIDIA consumer.
- Opciones de despliegue: app Jucee para macOS (descarga y lanzamiento automático), clúster Thunderbolt 5 RDMA con Jucee, exo 0.3.70 y DwarfStar como alternativas comparadas. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 71-72,5 tok/s de decodificación en Mac Studio M5 Ultra (16K-20K de contexto) y 64,9-71,0 tok/s en clúster TB5; el contraste con exo (25-30 tok/s) y DwarfStar (29,5 tok/s) indica una mejora de 2,4-2,6× en el motor Jucee.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-GGUF (esta ficha) | ≈320,8 mil millones | no disponible (benchmarks hasta 32K) | 71-72,5 tok/s en M5 Ultra con Jucee | MIT | Hugging Face, 2.403 descargas |
| exo 0.3.70 (motor, no modelo) | — | — | 25-30 tok/s con el mismo modelo | no disponible | Comparado en la model card |
| DwarfStar (motor, no modelo) | — | — | 29,5 tok/s con el mismo GGUF | no disponible | Comparado en la model card |
| Q4 original de antirez/glm-5.3-flash-gguf | ≈320,8 mil millones | no disponible | NLL 0,30056 (4K) | MIT | Hugging Face |

No se dispone de datos de otros modelos de parámetros comparables (por ejemplo, alternativas de la misma familia o de otros laboratorios) en la información proporcionada; la comparación se limita a motores de inferencia y a la cuantización de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo de propósito general, es probable que herede sesgos de sus datos de entrenamiento, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la model card; el NLL reportado (≈0,30) mide perplejidad, no veracidad.
- Limitaciones de contexto e idioma: la longitud de contexto oficial no se indica; los benchmarks solo verifican hasta 32K. Los idiomas soportados no están documentados.
- Restricciones de licencia: el modelo base y esta cuantización se declaran MIT, lo que en principio permite uso comercial, pero conviene verificar la licencia del repositorio original de Z.AI y de los borradores DFly2 (Apache 2.0) antes de producción.
- La variante Q2 (90 GiB) sacrifica calidad frente a Q4; el autor no publica métricas de NLL para Q2.
- El ecosistema está muy orientado a Apple Silicon y a la app Jucee; no hay evidencia de soporte en CUDA, ROCm ni en motores de inferencia convencionales.
- Los benchmarks comparativos los publica el propio autor del motor Jucee, por lo que pueden estar sujetos a sesgo de selección; las cifras de exo y DwarfStar no están verificadas de forma independiente.
- El repositorio tiene 0 likes y 2.403 descargas, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/GLM-5.3-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Conversión GGUF original: https://huggingface.co/antirez/glm-5.3-flash-gguf
- Borrador DFly2: https://huggingface.co/jucee/GLM-5.3-Flash-DFly2
- Borrador DFly2 original: https://huggingface.co/AngelSlim/GLM-5.3-Flash-DFly2-B6
- Borrador DFlash 2: https://huggingface.co/jucee/GLM-5.3-Flash-DFlash2
- App Jucee: https://jucee.ai
- Descargas de Jucee (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Código fuente de Jucee: https://github.com/bitnautlabs/jucee
- Receta de cuantización: https://github.com/bitnautlabs/jucee/blob/main/recipes/glm53-flash-q4-q8attn.sh
