# mradermacher/Gemma-4-26B-A4B-Crypto-Frontier-GGUF

## Resumen

Gemma-4-26B-A4B-Crypto-Frontier-GGUF es la version cuantizada en formato GGUF del modelo zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier, un ajuste fino especializado en criptografia y criptografia post-cuantica (PQC) construido sobre la arquitectura Gemma 4 en configuracion de mezcla de expertos (MoE). El modelo original parte de una base Gemma 4 de 26B parametros totales con aproximadamente 4B parametros activos por token, y ha sido adaptado mediante un proceso de model soup y DPO sobre el dataset Crypto-Frontier-Dataset para tareas de criptoanalisis, implementacion de ML-KEM y uso de herramientas relacionadas con seguridad criptografica.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE eficiente en inferencia, una especializacion vertical en criptografia post-cuantica (un area critica ante la migracion a estandares NIST) y una publicacion de cuantizaciones estaticas listas para desplegar en llama.cpp y entornos compatibles. El autor de las cuantizaciones es mradermacher, conocido por publicar versiones GGUF de modelos abiertos.

El repositorio incluye 12 cuantizaciones estaticas (desde Q2_K hasta Q8_0) mas dos ficheros mmproj para capacidades multimodales, con un tamano total de repo de 184,9 GB. La licencia es Apache 2.0 y el idioma declarado es ingles. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre base Gemma 4 |
| Parametros totales | 25.233.142.046 (aproximadamente 26B) |
| Parametros activos | aproximadamente 4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Gemma 4 en variante MoE con 26B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Sobre esa base, el autor original (zlaabsi) aplico un proceso de model soup combinado con DPO (Direct Preference Optimization) utilizando el dataset zlaabsi/Crypto-Frontier-Dataset, orientado a tareas de criptografia, criptografia post-cuantica y criptoanalisis. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La especializacion se centra en criptografia post-cuantica (PQC), con enfasis en ML-KEM (el estandar de encapsulamiento de claves de NIST) y en tareas de criptoanalisis asistido. El modelo incorpora soporte de tool-use, lo que sugiere que fue entrenado para invocar herramientas externas durante el razonamiento. La presencia de ficheros mmproj en el repositorio GGUF indica que el modelo conserva capacidades multimodales (vision) de la base Gemma 4, aunque la model card no las describe en detalle. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento especializado en criptografia y criptografia post-cuantica.
- Implementacion y analisis de esquemas ML-KEM y otros primitivos PQC.
- Criptoanalisis asistido: analisis de construcciones criptograficas y deteccion de debilidades.
- Soporte de tool calling / function calling, segun los tags del modelo (tool-use).
- Capacidades multimodales (vision) inferidas por la presencia de ficheros mmproj en el repositorio GGUF.
- Razonamiento multi-paso orientado a agentes, segun el tag model-soup y la orientacion a tool-use.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Auditoria de implementaciones criptograficas: el modelo puede revisar codigo que implementa ML-KEM o esquemas post-cuanticos y senalar desviaciones respecto a las especificaciones NIST, aprovechando su ajuste especifico sobre el dataset Crypto-Frontier.
- Asistencia en migracion a criptografia post-cuantica: util para equipos que necesitan evaluar que primitivas reemplazar y como integrar ML-KEM en infraestructuras existentes, con explicaciones tecnicas detalladas.
- Analisis de protocolos y construcciones criptograficas: el modelo puede razonar sobre propiedades de seguridad de esquemas y proponer vectores de ataque o mitigaciones en un contexto de investigacion.
- Generacion de codigo de referencia criptografico: con soporte de tool calling, puede integrarse en pipelines que generan y validan implementaciones de primitivas criptograficas.
- Formacion tecnica especializada: como tutor interactivo para desarrolladores que estudian criptografia post-cuantica, gracias a su especializacion vertical y a la ventana de contexto (no documentada) que permite conversaciones multi-turno.
- Investigacion en criptoanalisis asistido por IA: el modelo puede servir como componente de un agente que combine razonamiento del modelo con herramientas externas de calculo o busqueda.
- Procesamiento de documentacion tecnica con vision: gracias a los ficheros mmproj, puede extraer informacion de diagramas o figuras en papers criptograficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,7 GB con Q2_K, 16,9 GB con Q4_K_M, 22,7 GB con Q6_K y 27,0 GB con Q8_0 (tamanos de fichero GGUF).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0 con contexto largo; GPUs de 16 GB pueden usar Q3_K_M o IQ4_XS con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) y RTX 4080 (16 GB) con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles. Al ser MoE con aproximadamente 4B parametros activos, el throughput deberia ser sustancialmente mayor que el de un denso de 26B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Crypto-Frontier-GGUF | 26B totales / aproximadamente 4B activos | no disponible | Criptografia y PQC | Apache 2.0 | GGUF en Hugging Face |
| zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier | 26B totales / aproximadamente 4B activos | no disponible | Criptografia y PQC | Apache 2.0 | Safetensors en Hugging Face |
| Gemma 4 base (26B A4B) | 26B totales / aproximadamente 4B activos | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Modelos densos de 7B-8B especializados en codigo | 7B-8B | variable | Codigo general | variable | variable |

La comparativa se limita a la familia Gemma 4 y a alternativas genericas, ya que no se dispone de datos de benchmarks que permitan una comparacion cuantitativa con modelos especializados en criptografia.

## Limitaciones y advertencias

- El modelo esta especializado en criptografia y puede rendir peor que modelos de proposito general en tareas ajenas a ese dominio.
- Riesgo de alucinacion en detalles criptograficos: las recomendaciones sobre implementaciones de ML-KEM o analisis de seguridad deben validarse con revision humana experta antes de usarse en produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para conversaciones largas o analisis de documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene revisar en el repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- No se han publicado benchmarks que permitan verificar el rendimiento real del ajuste fino frente a la base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Crypto-Frontier-GGUF
- Modelo base: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier
- Dataset: https://huggingface.co/datasets/zlaabsi/Crypto-Frontier-Dataset
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-26B-A4B-Crypto-Frontier-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
