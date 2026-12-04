# mlx-community/Qwen4-35B-A3B-affine8-mtp

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha cubre la conversion a formato MLX publicada por la comunidad mlx-community, que preserva el payload completo de texto, vision y la cabeza MTP (multi-token prediction) del modelo original, aplicando cuantizacion affine de 8 bits con tamano de grupo 64 sobre las matrices de texto, embeddings n-gram, routers y 22 matrices MTP.

La relevancia de esta publicacion es practica: permite ejecutar un MoE multimodal de aproximadamente 33.000 millones de parametros totales en hardware Apple Silicon mediante el runtime oMLX, sin recurrir a formatos GPTQ o AWQ. El repositorio ocupa 60,8 GB y el payload de tensores ronda los 56,6 GiB, lo que lo situa en el terreno de estaciones de trabajo con memoria unificada amplia.

Conviene subrayar que se trata de una cuantizacion de comunidad, no de un modelo oficial: la validacion publicada es acotada (seis peticiones de texto comparadas contra la cabeza MTP en BF16) y no se establece paridad amplia de calidad, comportamiento en contexto largo ni rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con cabeza MTP nativa; conversion MLX |
| Parametros totales | 33.091.889.811 (segun safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8 bits, group size 64 (matrices de texto, embeddings n-gram, routers y 22 matrices MTP); normas y tensores excluidos en precision original, vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), ~56,6 GiB de payload; repo de 60,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), al que se anade una cabeza MTP nativa para prediccion multi-token. La conversion de mlx-community no altera la topologia: mantiene el payload completo de texto, vision y MTP, y solo cuantiza selectivamente las matrices lineales, los embeddings n-gram y los routers, dejando normas y otros tensores en su precision original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original. Tampoco se detalla la innovacion de decodificacion especulativa asociada a la cabeza MTP mas alla de que es opcional y de que no se garantiza ninguna mejora de velocidad. La model card indica que la reproducibilidad exacta del build de oMLX probado no esta establecida y que las dependencias cualificadas figuran en `PROVENANCE.json`.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagen (image-text-to-text) con la torre de vision en BF16.
- Procesamiento de video, sujeto a la compuerta nativa de video de Qwen4 implementada en oMLX PR 5957 o cambio equivalente en el runtime.
- Soporte de tool calling / function calling, ejercitado en la validacion del modelo padre.
- Cabeza MTP nativa opcional para prediccion multi-token (desactivada por defecto mediante `mtp_enabled`).
- Tokenizador oficial basado en `tiktoken`, con hook de gramatica opcional que requiere `xgrammar`.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo puede recibir imagenes y texto en una misma conversacion y responder en local gracias al runtime oMLX y a la cuantizacion de 8 bits, sin depender de APIs externas.
- Analisis de documentos con capturas o diagramas: al combinar vision y texto, resulta adecuado para extraer informacion de pantallazos, graficos o esquemas junto a preguntas en lenguaje natural.
- Automatizacion con tool calling: la validacion del modelo padre incluye pruebas de herramientas, por lo que puede integrarse en flujos donde el modelo decide que funcion invocar y con que argumentos.
- Procesamiento de video de corta duracion: con la compuerta de video habilitada, permite resumir o describir clips breves, aunque la validacion publicada se limita a un ejemplo minimo.
- Prototipado de agentes multi-paso: la cabeza MTP opcional y el soporte de herramientas permiten experimentar con decodificacion especulativa y planificacion encadenada en entornos de desarrollo.
- Experimentacion en investigacion sobre cuantizacion MLX: el repositorio sirve como referencia para estudiar el impacto de affine 8 bits con group size 64 en un MoE multimodal, comparando contra la cabeza MTP en BF16.
- Generacion de codigo asistida en local: el modelo base cubre tareas de texto y codigo, y la cuantizacion reduce el requisito de memoria para integrarlo en editores o pipelines de desarrollo en equipos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es una comparacion pareada de seis peticiones de texto con limite de longitud entre la cabeza MTP cuantizada y la BF16, con coincidencia del texto decodificado pero sin comparacion de token IDs ni logits.

## Requisitos de hardware

- Memoria: el entorno probado uso una maquina de 128 GiB; la model card aclara explicitamente que no es un minimo garantizado. El payload de tensores es de aproximadamente 56,6 GiB, por lo que se necesita memoria unificada holgada por encima de esa cifra.
- GPU: orientado a Apple Silicon con MLX; no se documenta soporte para A100, H100 ni RTX 4090 en esta conversion.
- GPU de consumo: no cabe en GPUs consumer de memoria discreta convencional; requiere equipos Apple con memoria unificada elevada.
- Despliegue: runtime oMLX 0.8.5 (MLX 0.32.5, mlx-vlm 0.8.1, mlx-lm 0.32.3.dev8, Transformers 5.25.1, tiktoken 0.14.0). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; la model card indica que no se garantiza ninguna aceleracion con la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-affine8-mtp | 33.091.889.811 | no disponible | MLX safetensors 8 bits | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Alternativas MoE multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de comunidad: no es un modelo oficial de Qwen ni un BF16, GPTQ o AWQ; la paridad de calidad con el original no esta establecida.
- Validacion limitada: solo seis peticiones de texto comparadas contra la cabeza MTP en BF16; no se repitieron pruebas de vision ni de herramientas sobre esta derivada.
- Contexto largo y rendimiento general: sin datos; no debe asumirse un comportamiento equivalente al modelo base.
- Cabeza MTP opcional: desactivada por defecto; `vlm_mtp_enabled` controla un mecanismo externo distinto y estaba desactivado en las pruebas; no se garantiza aceleracion.
- Dependencias fragiles: requiere trust en codigo remoto para el tokenizador oficial, `tiktoken`, el hook opcional `xgrammar` y la compuerta de video de oMLX PR 5957; la reproducibilidad del build exacto no esta confirmada.
- Idiomas y sesgos: no hay informacion sobre cobertura linguistica ni sesgos conocidos; el riesgo de alucinacion es el habitual en modelos generativos y no se ha medido en esta conversion.
- Licencia Apache-2.0: permite uso comercial, pero el cumplimiento debe verificarse contra el archivo `LICENSE` del repositorio y las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-affine8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX 0.8.5: https://github.com/jundot/omlx/releases/tag/v0.8.5
- PR de compuerta de video Qwen4 en oMLX: https://github.com/jundot/omlx/pull/5957
- Documentacion del tokenizador: `README-tokenizer.md` en el repositorio
- Procedencia de dependencias: `PROVENANCE.json` en el repositorio
