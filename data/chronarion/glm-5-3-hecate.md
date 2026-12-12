# chronarion/GLM-5.3-Hecate

## Resumen

GLM-5.3-Hecate es una cuantización híbrida del modelo GLM-5.3 (753B parámetros, arquitectura MoE) publicada por el usuario chronarion, diseñada específicamente para ejecutarse en una única NVIDIA DGX Station GB300. No se trata de un checkpoint estándar: los pesos están distribuidos en tres niveles de cuantización (int4, 3-bit EXL3 e int8) y organizados según la popularidad de enrutamiento de los expertos, de modo que solo funcionan con el runtime propietario Hecate (ExLlamaV3 + TabbyAPI + kernels personalizados).

El modelo base, zai-org/GLM-5.3-BF16, es un transformer MoE de 753B parámetros desarrollado por Zhipu AI (zai-org). La aportación de esta ficha es la estrategia de despliegue: los expertos "calientes" (144 por capa) residen en la HBM del GB300 en int4, los "templados" (85 por capa) en la RTX PRO 6000 Blackwell en 3-bit EXL3, y los "fríos" (27 por capa) en la CPU Grace, también en int4. El resultado es un modelo de 753B servible en hardware de estación de trabajo con decodificación especulativa (MTP con 3 borradores) y hasta 1M de tokens de contexto en el perfil extendido.

Es relevante porque demuestra que un MoE de gran escala puede servirse fuera de clústeres de datacenter, con throughput de 140-297 tok/s según concurrencia y una divergencia KL de 0.0734 frente al BF16 original. La licencia es la glm-5.3 del modelo base, que hay que consultar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base GLM-5.3); cuantización híbrida de 3 niveles con enrutamiento por popularidad |
| Parámetros totales | 753B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 2 × 256K por defecto (KV en Q6); 1M tokens en una sola conversación con el perfil de contexto largo |
| Tipos de cuantización | int4 GPTQ (expertos calientes y fríos, MTP), 3-bit EXL3 trellis mul1 (expertos templados), int8 con escala por fila (atención, expertos compartidos, MLP densos, LM head) |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3 (license: other, license_name: glm-5.3) |
| Formato de pesos | EXL3 empaquetado en orden de fragmentos de kernel propietario; no compatible con GGUF ni safetensors estándar; requiere runtime Hecate |
| Tamaño del repositorio | 359.3 GB |
| Modelo base | zai-org/GLM-5.3-BF16 |
| Librería | exllamav3 |
| Hardware objetivo | NVIDIA DGX Station GB300 (GB300 252 GB + RTX PRO 6000 Blackwell Max-Q 96 GB + Grace 72 núcleos) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer con mezcla de expertos (MoE) de 753B parámetros. Esta versión no reentrena el modelo: redistribuye y recuantiza cada tensor a partir del release BF16 original. La innovación principal es la colocación por niveles según la frecuencia de enrutamiento: cada capa MoE ordena sus expertos por popularidad y asigna los 144 más usados al int4 del GB300, los 85 siguientes al 3-bit EXL3 de la RTX PRO 6000 y los 27 menos usados a la CPU Grace en int4. Además, los 256 expertos de la capa MTP (multi-token prediction) se mantienen íntegros en int4 para la decodificación especulativa.

El ranking de colocación se construyó con registros de enrutamiento en decodificación de aproximadamente 30.000 pasos de verificación sobre peticiones de razonamiento, código, contexto largo, uso de herramientas, edición y chat. La cuantización int4 emplea GPTQ sobre 852.000 tokens de calibración con act-order, Hessianos por experto encogidos hacia la covarianza de entrada de la capa, proyecciones down calibradas sobre la salida cuantizada de gate/up y reconstrucción causal capa a capa (receta TR3 de brandonmusic). El nivel templado usa el cuantizador EXL3 de ExLlamaV3 (trellis LDLQ, K=3) con los mismos Hessianos por experto. El int8 aplica escala por fila con recorte elegido por MSE en cada fila de pesos. Los tensores no cuantizados (embeddings, norms, router, indexador DSA, kv_b_proj, norms y eh_proj del MTP) se conservan en el directorio base.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base GLM-5.3.
- Decodificación especulativa mediante MTP con 3 borradores, integrada en el runtime Hecate.
- Soporte de contexto largo: dos conversaciones simultáneas de 256K tokens o una de 1M con el perfil extendido.
- Carga de trabajo mixta: razonamiento, código, contexto largo, uso de herramientas, edición y chat (categorías usadas en la calibración del enrutamiento).
- Tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el conjunto de calibración incluye peticiones de tool-use.
- Capacidades multilingües: no disponible.
- Vision, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en producción: el modelo puede atender peticiones de generación y edición de código con contexto de hasta 256K tokens, suficiente para incluir repositorios completos o historiales largos de revisión, con 140 tok/s en decodificación individual.
- Análisis de documentos extensos: con el perfil de contexto largo se puede procesar una conversación de 1M tokens, adecuada para auditoría de contratos, expedientes o bases de código de gran tamaño en una sola sesión.
- Razonamiento multi-paso con uso de herramientas: la calibración incluye peticiones de tool-use, y el throughput agregado (hasta 292 tok/s con 8 conversaciones) permite encadenar pasos de agente sin cuello de botella severo.
- Servicio de chat multiusuario en una estación de trabajo: con 8 conversaciones concurrentes a 36 tok/s cada una y 16 peticiones en cola, es viable para equipos pequeños de desarrollo o investigación sin infraestructura de datacenter.
- Evaluación de modelos a gran escala: investigadores que necesiten medir el comportamiento de un MoE de 753B en tareas de razonamiento o código pueden desplegarlo en una única DGX Station en lugar de un clúster.
- Edición y reescritura de textos largos: la ventana de 256K y la velocidad sostenida a 64K-128K de contexto (127-131 tok/s) permiten reescribir o resumir documentos de decenas de miles de tokens en tiempos interactivos.
- Prototipado de pipelines RAG con contexto masivo: la combinación de contexto largo y decodificación especulativa reduce la latencia de generación cuando se inyectan muchos fragmentos recuperados.

## Benchmarks y rendimiento

Los datos proceden del autor y se midieron con `llm-inference-bench` v0.8.0 y el protocolo `rtx6kpro` sobre DGX Station GB300 (driver 615.71, CUDA 13.0). La decodificación usa ventanas de 30 s, `ignore_eos`, máximo 2048 tokens y temperatura 1.0.

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 | C=32 |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 140 | 179 | 244 | 292 | 293 (8 en ejecución, 8 en cola) | 297 (8 en ejecución, 24 en cola) |
| 4K | 132 | 187 | 249 | 293 | - | - |
| 16K | 136 | 188 | 243 | 283 | - | - |
| 32K | 131 | 187 | 245 | 284 | - | - |
| 64K | 131 | 186 | 237 | - | - | - |
| 128K | 127 | 178 | - | - | - | - |

| Métrica | Valor |
|---|---|
| Decodificación C=1, greedy, MTP con 3 borradores | ~176 tok/s |
| Decodificación C=1, cargas realistas (temperatura 1) | 144-212 tok/s según carga |
| Divergencia KL frente a BF16 (protocolo rtx6kpro, 36.848 posiciones) | 0.0734 |
| Throughput por conversación, 2/4/8 conversaciones, prompt corto (1.10) | 97 / 65 / 36 tok/s |
| Throughput por conversación, 2/4/8 conversaciones, contexto ~16K (1.10) | 98 / 64 / 37 tok/s |
| Bajo sobrecarga (48 peticiones en lote) | 43 tok/s en lote; primer token de peticiones en streaming en menos de 0.3 s |

El autor advierte que las cifras de C=1 varían hasta un ±10% entre ejecuciones porque la aceptación del MTP depende del texto generado, y que las tablas de versiones anteriores a 1.10 no son comparables por cambios en el método de conteo de tokens.

## Requisitos de hardware

- Hardware de referencia: NVIDIA DGX Station GB300 con GB300 de 252 GB de HBM, RTX PRO 6000 Blackwell Max-Q de 96 GB y CPU Grace de 72 núcleos. El repositorio ocupa 359.3 GB en disco.
- VRAM estimada: el reparto es fijo por diseño (int4 en la HBM del GB300, 3-bit EXL3 en la RTX PRO 6000, int4 en la memoria de la Grace); no se contempla una configuración alternativa en la información disponible.
- GPU consumer: no cabe en ninguna GPU consumer; el modelo requiere el hardware de la DGX Station GB300 y el runtime Hecate.
- Opciones de despliegue: exclusivamente el runtime Hecate (ExLlamaV3 + TabbyAPI + kernels personalizados). Los archivos no son un checkpoint EXL3, GGUF ni safetensors estándar, por lo que vLLM, llama.cpp, Ollama o TGI no pueden cargarlos.
- Latencia y throughput: primer token en menos de 0.3 s para peticiones en streaming bajo sobrecarga; decodificación de 127-140 tok/s con concurrencia 1 y hasta 297 tok/s agregados con 32 peticiones en cola. El lote máximo de decodificación simultánea es de 8 peticiones (`HECATE_MAX_BATCH`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Hecate | 753B (MoE) | 2 × 256K; 1M en perfil largo | EXL3 híbrido propietario; solo Hecate | glm-5.3 | Hugging Face, 0 descargas |
| zai-org/GLM-5.3-BF16 | 753B (MoE) | no disponible | safetensors BF16 | glm-5.3 | Hugging Face (modelo base) |
| Cuantizaciones EXL3 de GLM publicadas por brandonmusic | GLM (tamaño no especificado) | no disponible | EXL3 | según modelo base | Hugging Face |

No se dispone de datos de benchmarks comparables de terceros en la información proporcionada; la única referencia cuantitativa es la divergencia KL de 0.0734 frente al BF16 del propio modelo base.

## Limitaciones y advertencias

- Portabilidad nula: los pesos solo funcionan con el runtime Hecate; no se pueden cargar en vLLM, llama.cpp, Ollama, TGI ni en ExLlamaV3 estándar.
- Dependencia de hardware: el diseño asume una DGX Station GB300 concreta; no hay información sobre adaptación a otros equipos.
- Licencia glm-5.3: es una licencia "other" que hay que revisar en el enlace del modelo base antes de cualquier uso comercial; no se detallan aquí sus restricciones.
- Divergencia respecto al BF16: la KL de 0.0734 implica una degradación medible en la distribución de salida, mayor cuanto más se usen los expertos fríos en 3-bit o en CPU.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe homogéneo.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de fidelidad específicas para esta cuantización.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y el runtime y la receta dependen de un único autor; conviene validar el comportamiento en el dominio propio antes de producción.
- Las cifras de rendimiento del autor proceden de su propio banco de pruebas y de una versión concreta del servidor; las comparaciones con releases anteriores no son directas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chronarion/GLM-5.3-Hecate
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16/blob/main/LICENSE
- Runtime Hecate: https://github.com/chronarion/hecate
- Benchmarks y logs: https://github.com/chronarion/hecate/tree/main/benchmarks
- Receta TR3 de cuantización de referencia: https://huggingface.co/brandonmusic
