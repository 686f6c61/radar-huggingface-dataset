# cdaniel77/Ling-3.2-air-Radiance

## Resumen

Ling-3.2-air-Radiance es una redistribución cuantizada del modelo inclusionAI/Ling-3.2-air, publicada por el usuario cdaniel77. No se trata de un modelo entrenado desde cero, sino de un empaquetado en contenedores `.rad` optimizados específicamente para el servidor de inferencia Radiance sobre GPUs AMD RDNA4 (arquitecturas gfx1200 y gfx1201). El modelo subyacente es un transformer híbrido de tipo mezcla de expertos (MoE) con 124.000 millones de parámetros totales y 5.500 millones activos, que combina atención lineal KDA con atención latente multi-cabeza (MLA).

La relevancia de esta ficha radica en que el ecosistema de inferencia de alto rendimiento para modelos MoE grandes ha estado dominado por CUDA y las GPUs de NVIDIA. Esta distribución demuestra que es posible servir un modelo de 124B en cuatro GPUs de consumo profesional AMD con cuantización agresiva y un decodificador especulativo integrado (MTP), sin necesidad de instalar ROCm a nivel de sistema. El repositorio ocupa 211,3 GB e incluye pesos, tokenizador, plantilla de chat y el drafter en un único contenedor autocontenido.

El modelo solo declara soporte para inglés y chino, emplea licencia MIT y fue publicado a principios de diciembre de 2026. La información pública disponible es escasa: no hay datos de benchmarks, no se detalla la composición del dataset de entrenamiento original y el número de descargas es cero en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención KDA (lineal) y MLA (atención latente multi-cabeza) |
| Parámetros totales | 124B (124.000 millones) |
| Parámetros activos | 5,5B (5.500 millones) |
| Longitud de contexto | 131.072 tokens (configurado en `max-model-len`); máximo nativo no disponible |
| Tipos de cuantización | IQ8R (tronco int8 rotado) + W4NL GPTQ (expertos); W4A8 GPTQ; W4A8 RTN |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Contenedores `.rad` (formato propietario de Radiance); no se distribuyen safetensors ni GGUF en este repositorio |
| Tamaño del repositorio | 211,3 GB |
| Modelo base | inclusionAI/Ling-3.2-air |
| Librería | radiance |
| Hardware objetivo | AMD RDNA4 (gfx1200 / gfx1201) |
| Decodificador especulativo | MTP (multi-token prediction) integrado en el contenedor |

Variantes publicadas:

| Fichero | Tronco | Expertos | Tamaño | Calidad (KL media) |
|---|---|---|---|---|
| `ling32-air-iq8r-w4nl64.rad` | IQ8R (i8 rotado) | W4NL GPTQ | 64,1 GiB | 0,0583 |
| `ling32-air-w4a8-gptq.rad` | BF16 | i4 GPTQ | 66,3 GiB | 0,0832 |
| `ling32-air-w4a8-rtn.rad` | BF16 | i4 RTN | 66,3 GiB | 0,0915 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido de mezcla de expertos que alterna capas de atención lineal KDA (Kimi Delta Attention, un mecanismo de estado recurrente con complejidad lineal en la longitud de secuencia) con capas de MLA (Multi-head Latent Attention), el mecanismo de compresión de caché KV popularizado por la familia DeepSeek. Esta combinación busca reducir el coste de memoria y cómputo del contexto largo manteniendo la calidad de atención completa en un subconjunto de capas. Con 124B parámetros totales y 5,5B activos por token, la ratio de activación es de aproximadamente el 4,4 %, lo que sitúa al modelo en la categoría de MoE de activación muy dispersa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otro tipo de alineación en el modelo original. Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura híbrida y del drafter MTP integrado. Este último permite decodificación especulativa con tres tokens candidatos por paso (`num-speculative-tokens: 3`), acelerando la generación sin un modelo borrador separado.

Las cuantizaciones de esta redistribución sí están documentadas con precisión: la variante recomendada usa enteros de 8 bits con rotación (i8a8h) para el tronco, que corresponde a la ruta rápida nativa de RDNA4, y un codebook W4NL especializado para los expertos. El autor reporta una divergencia KL media de 0,0583 frente al modelo en BF16, inferior a la de las variantes GPTQ y RTN estándar.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso y conversación multi-turno gracias a la ventana de contexto de 131.072 tokens.
- Generación de código, aunque no se documenta ningún benchmark específico que lo cuantifique.
- Decodificación especulativa integrada mediante drafter MTP, que acelera la inferencia de forma nativa.
- Soporte de plantilla de chat incluida en el contenedor.
- Procesamiento por lotes con hasta 8 secuencias concurrentes (`max-num-seqs: 8`) y caché de prefijos de 8 GiB.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no documentadas explícitamente.
- Visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Asistencia conversacional de contexto largo: con 131.072 tokens de ventana, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos, resúmenes de historial o bases de conocimiento inyectadas en el prompt sin truncamiento.
- Procesamiento de documentación técnica en chino e inglés: la combinación bilingüe declarada lo hace adecuado para pipelines de extracción, resumen y traducción entre ambos idiomas en entornos corporativos.
- Generación de código asistida en IDE: el modelo puede integrarse en servidores de autocompletado mediante la API compatible del servidor Radiance, aprovechando el drafter MTP para reducir la latencia por token en sugerencias cortas.
- Despliegue en infraestructura AMD: organizaciones con clústeres basados en Radeon AI PRO R9700 u otras GPUs RDNA4 pueden servir un modelo de 124B sin depender de CUDA, usando cuatro tarjetas con paralelismo tensorial TP4.
- Análisis de repositorios y bases de código: la ventana larga permite cargar ficheros completos o varios módulos en una sola petición para tareas de revisión, explicación o detección de errores.
- Prototipado de agentes con razonamiento extendido: el modelo puede encadenar pasos intermedios sobre contextos largos, aunque la ausencia de documentación sobre tool calling obliga a validar ese flujo antes de llevarlo a producción.
- Investigación sobre cuantización e inferencia en hardware no NVIDIA: la propia distribución sirve como banco de pruebas para medir la degradación de calidad (KL) de distintas estrategias de cuantización sobre un MoE de 124B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad objetiva es la divergencia KL media frente a BF16 reportada por el autor para cada variante de cuantización (0,0583 para IQ8R, 0,0832 para GPTQ y 0,0915 para RTN). No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia medidas.

## Requisitos de hardware

- VRAM estimada: la variante IQ8R ocupa 64,1 GiB y las variantes W4A8 66,3 GiB; con caché KV en BF16, caché de prefijos de 8 GiB y margen de seguridad, se recomienda un mínimo de 80 GiB de VRAM agregada.
- GPU objetivo: AMD RDNA4, específicamente gfx1200 y gfx1201, como la Radeon AI PRO R9700. No hay soporte documentado para NVIDIA, CDNA ni RDNA3 en este repositorio.
- Configuración de referencia: cuatro tarjetas en TP4 con `placement: all_vram`, lo que implica aproximadamente 16-17 GiB por tarjeta solo para pesos, más caché KV.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; requiere al menos cuatro aceleradores RDNA4 de gama profesional.
- Despliegue: exclusivamente mediante el servidor Radiance 2.4.x o superior, que gestiona el runtime sin instalación de ROCm a nivel de sistema. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. El uso del drafter MTP con 3 tokens especulativos y `max-num-batched-tokens: 2048` sugiere un diseño orientado a baja concurrencia y baja latencia más que a throughput agregado alto.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Radiance | 124B / 5,5B | 131.072 tokens | MIT | AMD RDNA4 (Radiance) | Hugging Face, formato `.rad` |
| inclusionAI/Ling-3.2-air | 124B / 5,5B | no disponible | no disponible | Genérico (pesos originales) | Hugging Face |
| DeepSeek-V2-Lite | 16B / 2,4B | 32.768 tokens | MIT | CUDA, CPU | Hugging Face, GGUF, safetensors |

La comparación con DeepSeek-V2-Lite se incluye por compartir el mecanismo MLA y el enfoque MoE de activación dispersa, aunque su escala es muy inferior. No se dispone de datos de benchmarks que permitan comparar calidad entre Ling-3.2-air y alternativas de su mismo rango, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo se declaran dos idiomas (inglés y chino); el rendimiento en castellano no está verificado y probablemente sea deficiente.
- No hay información sobre sesgos, filtros de seguridad ni alineación del modelo base, lo que impide evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks publicados no puede acotarse su fiabilidad factual.
- La cuantización introduce degradación medible: incluso la mejor variante presenta una KL media de 0,0583 frente a BF16, lo que puede afectar a tareas de precisión como matemáticas o código.
- El formato `.rad` es propietario y solo lo consume el servidor Radiance; no es portable a otros motores de inferencia, lo que genera dependencia de un único proveedor de software.
- El repositorio no incluye pesos en safetensors ni GGUF, de modo que no puede desplegarse en infraestructura NVIDIA ni en CPUs convencionales.
- La licencia MIT del empaquetado no aclara si cubre los pesos del modelo base; conviene verificar la licencia original de inclusionAI/Ling-3.2-air antes de un uso comercial.
- El modelo tiene cero descargas y cero valoraciones, por lo que no existe evidencia comunitaria sobre su estabilidad en producción.
- La caché KV debe mantenerse en BF16 según la documentación, lo que incrementa el consumo de VRAM frente a alternativas con caché cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cdaniel77/Ling-3.2-air-Radiance
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Servidor de inferencia Radiance: https://codeberg.org/StillDeadcode/radiance
