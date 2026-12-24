# dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2

## Resumen

Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2 es una conversión experimental publicada por el usuario dad-vibes sobre el checkpoint cuantizado tencent/Hy4.1-flash-INT4 de Tencent. Empaqueta en un único contenedor de formato RAD el modelo Hy4.1 Flash en INT4 con escalas BF16, atención en FP8 con escalado por bloques, tablas Engram en BF16 y torre de visión, junto con el drafter DFly2.1 de decodificación especulativa, que incluye su propia cabeza de salida FP8 y corrección de logits INT4.

El objetivo es habilitar inferencia acelerada por decodificación especulativa en el runtime Radiance sin necesidad de un fichero de drafter separado. El paquete consta de 43.621 pesos y un fichero unido de 215.406.645.248 bytes (200,61 GiB) repartido en 21 partes numeradas de 00 a 20, las primeras veinte de 10 GiB cada una.

Su relevancia es acotada: se trata de una conversión de terceros, no verificada para inferencia con Radiance estándar, con 0 descargas y 0 likes en el momento de la consulta. Es un artefacto útil para quien esté validando soporte nativo de Hy4.1 INT4 con DFly2.1 en Brilliance o Radiance, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) según los pesos incluidos (expertos enrutados INT4); detalles completos de la arquitectura de Hy4.1 Flash no disponibles |
| Parametros totales | No disponible (el paquete RAD contiene 43.621 pesos, sin desglose de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 en expertos enrutados y en corrección de logits del drafter; FP8 con escalado por bloques en atención y en la cabeza de salida del drafter; escalas BF16 en grupos de 128; tablas Engram en BF16 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (licencia "other", con la sección 10 incluida en el fichero LICENSE del repo) |
| Formato de pesos | RAD (contenedor Radiance), fichero unido de 200,61 GiB en 21 partes; no usa safetensors ni GGUF |
| Modelo base | tencent/Hy4.1-flash-INT4 (revisión 511b3709fccd1889fbc2f5abb8b957fbdbaf1872) |
| Libreria | radiance |
| Tamano del repo | 215,4 GB |
| Drafter incluido | DFly2.1, con 87 pesos de draft, cabeza FP8 propia y corrección de logits INT4 |

## Arquitectura y entrenamiento

El contenedor empaqueta pesos de un modelo base de Tencent identificado como Hy4.1 Flash en su variante INT4. A partir de las modificaciones descritas en el NOTICE, la composición de pesos es: expertos enrutados en INT4 con escalas BF16 en grupos de 128, atención en FP8 con escalado por bloques, tablas Engram en BF16 y una torre de visión. La presencia de expertos enrutados y de tablas Engram indica una arquitectura MoE con componentes de memoria o contexto asociativos, aunque la model card no detalla el número de capas, expertos ni dimensiones del modelo original.

Sobre esa base se añade el drafter DFly2.1 para decodificación especulativa, con 87 pesos de draft, su propia cabeza de salida en FP8 y una corrección de logits en INT4. El drafter va integrado en el mismo RAD, de modo que no se necesita un fichero separado. No hay información sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si se aplicó RLHF o DPO. La conversión de dad-vibes es un repaquetado de pesos, no un reentrenamiento.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Hy4.1 Flash, sin detalles adicionales en la model card.
- Visión: el paquete incluye una torre de visión, lo que indica soporte multimodal de entrada de imagen.
- Decodificación especulativa con DFly2.1 integrada en el mismo contenedor RAD.
- Memoria o contexto asociativo mediante tablas Engram en BF16.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think) u otras capacidades especiales: no disponible.

## Casos de uso

- Validación de soporte nativo de Hy4.1 INT4 con DFly2.1 en Brilliance: el autor indica explícitamente que los usuarios de Brilliance esperen a la próxima release para soporte nativo; este paquete sirve para probar compatibilidad antes de que llegue ese soporte.
- Experimentación con decodificación especulativa en Radiance: al integrar drafter y modelo en un único RAD, permite medir el impacto del drafter en latencia sin gestionar dos ficheros.
- Pruebas de integridad y carga de contenedores RAD: el fichero de 200,61 GiB en 21 partes, con SHA-256 unido (`639d44c67f7b5b3793732d42ffef8c1eaede502dc69f5cfb77fbe3483a8ce7e5`) y readback de 85.758 ubicaciones del plano de datos, es un caso de prueba de tamaño grande.
- Investigación en cuantización mixta: combina INT4 con escalas BF16 por grupos de 128, FP8 con escalado por bloques y BF16 en tablas Engram, útil para estudiar el impacto de cada esquema en la calidad.
- Inferencia multimodal en entornos con runtime Radiance: la torre de visión incluida permite procesar imágenes junto con texto si el runtime lo soporta.
- Evaluación comparativa frente a la conversión sin drafter de dad-vibes (Hy4.1-Flash-INT4-W4A8-FP8-rad), para decidir si compensa el drafter integrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del modelo en disco: 215.406.645.248 bytes (200,61 GiB) tras unir las 21 partes, más otros ~201 GiB libres durante el proceso de unión.
- VRAM estimada para inferencia: no disponible. El paquete pesa 200,61 GiB, por lo que no cabe en GPUs de consumo ni en una única GPU de 80 GB; haría falta repartir pesos entre varias GPUs de clase datacenter o combinar memoria de sistema.
- GPU recomendadas: no disponible en la model card. Por el tamaño del contenedor, solo cabría en configuraciones multi-GPU de clase A100/H100/H200; el requisito exacto no está confirmado.
- GPUs de consumo: no cabe en RTX 4090 ni similares por el tamaño de pesos.
- Opciones de despliegue: el nombre del repo y el tag `radiance` indican el runtime Radiance; Brilliance se menciona como destino con soporte nativo pendiente. No hay confirmación de compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato RAD no es GGUF ni safetensors.
- Latencia y throughput: no disponibles. Además, el autor advierte de que la inferencia con esta build y la compatibilidad con Radiance estándar no están verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2 (este) | No disponible (43.621 pesos en el RAD) | No disponible | No disponible | tencent-hy-license | Hugging Face, 0 descargas, conversión experimental de terceros |
| dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad | No disponible | No disponible | No disponible | tencent-hy-license | Hugging Face; versión sin drafter DFly2.1 |
| tencent/Hy4.1-flash-INT4 | No disponible | No disponible | No disponible | tencent-hy-license | Hugging Face; checkpoint base de Tencent |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto que permitan una comparación cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Inferencia no verificada: el autor indica que la inferencia con esta build y la compatibilidad con Radiance estándar no han sido comprobadas; solo se verificó integridad de fichero (SHA-256 de base y drafter y readback de 85.758 ubicaciones del plano de datos).
- Brilliance: los usuarios deben esperar a la próxima release y consultar las notas de versión para soporte nativo de Hy4.1 INT4 DFly2.1.
- Reputación y adopción: conversión de terceros con 0 descargas y 0 likes; el mantenimiento depende de un único autor.
- Licencia restrictiva: tencent-hy-license, con la sección 10 recogida en el LICENSE del repo. Es necesario revisar sus términos antes de cualquier uso comercial.
- Idiomas soportados: no disponible, por lo que no puede garantizarse cobertura multilingüe.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un modelo de lenguaje base, debe asumirse riesgo de alucinación en producción.
- Requisito de espacio: 200,61 GiB para el fichero unido más otros 201 GiB libres durante la unión; el proceso de reassembly requiere GNU coreutils y Bash.
- Observación de la model card: el cálculo de SHA-256 de las partes exige grep -F '.rad.part-' SHA256SUMS | sha256sum --check - antes de concatenar; revisar que los nombres de parte coinciden con el patrón.
- Riesgo de compresión INT4: la cuantización de expertos enrutados a INT4 con escalas BF16 por grupos de 128 puede degradar la calidad respecto al modelo en precisión alta; no hay evaluación publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4 (revisión 511b3709fccd1889fbc2f5abb8b957fbdbaf1872)
- Conversión sin drafter: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad
- Licencia: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad-DFLY2/blob/main/LICENSE
- Notas de release de Brilliance: https://github.com/adamczhang/Brilliance/releases
