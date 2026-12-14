# cookieshake/ZETIC-Qwen4-35B-A3B-Korean-oQ8

## Resumen

ZETIC-Qwen4-35B-A3B-Korean-oQ8 es una cuantización de 8 bits del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, publicada por el usuario cookieshake mediante la herramienta oMLX 0.8.5 en su nivel oQ8. El modelo base es una variante en coreano de la familia Qwen4, con arquitectura de mezcla de expertos (MoE) según indican las etiquetas del repositorio, y un tamaño nominal de 35B parámetros totales con 3B activos por token. La cuantización preserva los pesos originales de la release "Model Soup 35%" del autor ZETIC-ai.

La relevancia de esta ficha es limitada y conviene ser transparente: se trata de un artefacto derivado, con cero descargas y cero likes en el momento de la consulta, creado el 14 de diciembre de 2026. No es un modelo nuevo ni una investigación original, sino un empaquetado de pesos en formato MLX pensado para ejecución en hardware Apple Silicon. El autor de la cuantización solo verificó una generación en coreano con un único prompt en un Mac Studio de 64 GB de memoria unificada, y declara explícitamente que no ha validado benchmarks ni la calidad de salida más allá de esa comprobación.

Por tanto, esta ficha debe leerse como documentación de un artefacto de cuantización para MLX, no como una evaluación del modelo Qwen4 original. Los datos de arquitectura, entrenamiento y capacidades que aparecen a continuación se derivan de las etiquetas y de la model card del repositorio; cuando un dato no está disponible se indica como tal, sin inferencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4; detalles de capas y atención no disponibles |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | 3B (según denominación del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8 de oMLX 0.8.5); el proxy de sensibilidad se midió contra 4 bits uniforme |
| Idiomas soportados | Coreano (etiqueta y verificación del autor); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con librería MLX; tokenizer propio (`tokenization_qwen4.py`) |
| Tamaño del repositorio | 61,1 GB |
| Modelo base | ZETIC-ai/Qwen4-35B-A3B-Korean |
| Librería de ejecución | MLX (oMLX) |

## Arquitectura y entrenamiento

La información disponible confirma únicamente que el modelo base pertenece a la familia Qwen4 con arquitectura MoE y que esta release concreta es la variante "Model Soup 35%" de ZETIC-ai, es decir, un promedio de pesos (model soup) de varios checkpoints de fine-tuning. No se dispone de datos sobre número de capas, dimensión oculta, número de expertos, mecanismo de atención ni longitud de contexto. Tampoco hay información sobre el volumen de tokens de entrenamiento, la composición del corpus coreano ni si se aplicaron fases de RLHF o DPO.

La innovación técnica documentada en este repositorio es la cuantización en sí: oMLX 0.8.5 con nivel oQ8, que mide la sensibilidad de cada capa frente a un proxy uniforme de 4 bits con una ruta de modelo explícita (sin auto-proxy) y asigna precisión de forma selectiva. El repositorio incluye un mecanismo de offload a SSD denominado `qwen4_ple_ssd_offload`, activado durante la verificación, que permite descargar parte de los pesos a disco en equipos con memoria unificada limitada. El tokenizer requiere `trust_remote_code` porque su configuración referencia código propio (`tokenization_qwen4.py`) incluido en el repositorio.

## Capacidades

- Generación de texto en coreano: única capacidad verificada por el autor, mediante un prompt de comprobación.
- Generación de texto general: implícita en el pipeline `text-generation`, aunque no validada en esta cuantización.
- Razonamiento, código y matemáticas: no disponible; no hay datos que confirmen ni descarten estas capacidades en esta release.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se etiqueta coreano; el resto de idiomas no está documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon: capacidad operativa confirmada en Mac Studio de 64 GB con offload a SSD.

## Casos de uso

- Inferencia local en Apple Silicon para prototipos en coreano: el formato MLX y el offload a SSD permiten cargar un MoE de 35B en equipos con memoria unificada de 64 GB, útil para desarrolladores que quieran probar generación en coreano sin GPU dedicada. La contrapartida es que el offload penaliza la latencia y no hay mediciones publicadas.
- Evaluación de cuantizaciones oQ8: este repositorio sirve como referencia para comparar la calidad de oQ8 frente al modelo base en tareas coreanas, siempre que el equipo realice su propia batería de pruebas, ya que el autor solo validó un prompt.
- Investigación sobre model soups: al conservar los pesos de la release "Model Soup 35%", permite estudiar cómo se comporta un promedio de checkpoints tras cuantización selectiva por sensibilidad.
- Desarrollo de pipelines de tokenización Qwen4: el repositorio incluye `tokenization_qwen4.py`, útil para integrar el tokenizer en herramientas propias con `trust_remote_code`.
- Pruebas de despliegue con offload a SSD: el flag `qwen4_ple_ssd_offload` documentado permite experimentar con estrategias de memoria híbrida en MLX para modelos que no caben íntegramente en RAM.
- Base para fine-tuning o destilación en coreano: al estar bajo Apache-2.0, puede servir como punto de partida para ajustes posteriores, aunque la cuantización de 8 bits no es el formato ideal para entrenamiento y habría que partir del modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los resultados de benchmarks y la calidad de salida más allá de una única comprobación en coreano no están verificados.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 61,1 GB, por lo que la carga completa requiere al menos esa cantidad de memoria; con `qwen4_ple_ssd_offload` puede ejecutarse en equipos con menos memoria a costa de latencia.
- Verificación del autor: Mac Studio con 64 GB de memoria unificada, oMLX 0.8.5, `trust_remote_code` activado y offload a SSD habilitado.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX está orientado a Apple Silicon y no se documenta soporte en CUDA.
- GPU de consumo: no aplica en el ecosistema MLX; en Apple Silicon, se requiere un equipo con memoria unificada suficiente (el autor usó 64 GB).
- Opciones de despliegue: oMLX 0.8.5 exclusivamente según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZETIC-Qwen4-35B-A3B-Korean-oQ8 (este) | 35B totales / 3B activos (no verificado) | no disponible | MLX safetensors 8 bits | Apache-2.0 | 0 descargas, 0 likes |
| ZETIC-ai/Qwen4-35B-A3B-Korean (base) | 35B totales / 3B activos (no verificado) | no disponible | safetensors originales | Apache-2.0 | Repositorio del autor original |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache-2.0 (presumible) | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE coreano de aproximadamente 35B) en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a variantes del mismo.

## Limitaciones y advertencias

- Verificación mínima: el autor solo comprobó una generación en coreano con un único prompt; no hay evidencia de calidad en otras tareas ni idiomas.
- Sin benchmarks: no se han publicado métricas que permitan comparar esta cuantización con el modelo base ni con alternativas.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que otros usuarios hayan detectado problemas.
- Dependencia de código remoto: requiere `trust_remote_code` por el tokenizer propio, lo que implica ejecutar código del repositorio y debe revisarse antes de usarlo en producción.
- Ecosistema restringido: solo funciona en oMLX/MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita su integración en infraestructura de servidores convencional.
- Offload a SSD: la verificación se hizo con offload activado, lo que sugiere que la carga completa en memoria puede no ser viable en equipos de 64 GB y que el rendimiento dependerá del disco.
- Sesgos y alucinaciones: no hay información específica sobre sesgos del modelo base ni sobre tasas de alucinación; al ser un modelo coreano, el rendimiento en castellano es desconocido.
- Licencia: Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y el cumplimiento de las licencias de las herramientas de cuantización.
- Recuento de parámetros no verificado: Hugging Face advierte que el recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de la denominación 35B-A3B sin comprobación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cookieshake/ZETIC-Qwen4-35B-A3B-Korean-oQ8
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
