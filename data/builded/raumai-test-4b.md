# builded/raumai-test-4b

## Resumen

raumai-test-4b es una conversion a formato GGUF de un modelo de la familia Gemma 3, concretamente la variante instructiva de 4B parametros (gemma-3-4b-it, segun los nombres de fichero del repositorio). El autor del repositorio es el usuario "builded" y la conversion se ha realizado con Unsloth. El modelo incorpora componentes de vision y lenguaje (vision-language-model), por lo que admite entrada multimodal ademas de texto. El repositorio tiene 3.880.263.168 parametros reales en safetensors y un tamano de 3,3 GB.

Se trata de un artefacto de prueba ("test" en el nombre) publicado en diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, y sin model card descriptiva mas alla de las instrucciones de uso con llama.cpp. No hay informacion publicada sobre licencia, idiomas, pipeline ni resultados de evaluacion en la informacion disponible.

Su relevancia practica es limitada: sirve como ejemplo de empaquetado GGUF de un Gemma 3 4B con proyector multimodal (mmproj) para su uso con llama.cpp y llama-mtmd-cli. Para evaluacion seria conviene acudir al modelo original de Google en lugar de esta conversion no documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 3, transformer multimodal con proyector de vision) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (proyector mmproj) y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como origen de la conversion) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura mas alla de su procedencia (Gemma 3 4B instructiva) y de la presencia de un modelo de proyeccion multimodal (fichero `gemma-3-4b-it.BF16-mmproj.gguf`). Los tags indican vision-language-model, lo que implica un codificador de vision acoplado a un decoder de lenguaje mediante un proyector. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO.

La unica innovacion documentada en el repositorio es el propio proceso de conversion: empaquetado en GGUF mediante Unsloth, con soporte de plantilla Jinja (`--jinja`) para el formateo de conversaciones en llama.cpp. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas.

## Capacidades

- Generacion de texto conversacional en modo instructivo (sufijo `-it`).
- Procesamiento de imagenes junto con texto (vision-language), invocable con `llama-mtmd-cli`.
- Formateo de chat mediante plantilla Jinja.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible en la informacion.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Audio: no disponible.

## Casos de uso

- Pruebas de integracion con llama.cpp: el modelo permite validar pipelines de inferencia local con `llama-cli` y `llama-mtmd-cli`, gracias a su empaquetado GGUF listo para usar con `--jinja`.
- Prototipado de aplicaciones multimodales en local: con el fichero mmproj en BF16 y el modelo en Q4_K_M, se puede montar un prototipo de descripcion de imagenes o VQA sin infraestructura en la nube.
- Evaluacion comparativa de cuantizaciones: al ofrecer BF16 (proyector) y Q4_K_M, sirve para medir la perdida de calidad entre cuantizaciones en tareas de texto e imagen.
- Desarrollo de asistentes conversacionales ligeros: el tamano de 4B y el formato GGUF permiten desplegar un chat instructivo en hardware de consumo para demos internas.
- Validacion de plantillas de chat: util para comprobar el comportamiento de la plantilla Jinja de Gemma 3 en entornos llama.cpp antes de pasar a produccion con el modelo oficial.
- Base para fine-tuning o re-cuantizacion: al estar en GGUF y safetensors, puede servir como punto de partida para experimentos de adaptacion, aunque la falta de licencia clara lo desaconseja para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para la variante Q4_K_M y en torno a 8 GB para BF16 (estimacion a partir del numero de parametros; no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabria en GPUs de consumo con 8 GB o mas de VRAM para Q4_K_M.
- Cabe en GPU de consumo: previsiblemente si, en modelos con 8 GB o mas de VRAM para la cuantizacion Q4_K_M; no confirmado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por formato GGUF, teoricamente compatible con Ollama y otros runners de llama.cpp; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raumai-test-4b (esta ficha) | 3,88B | no disponible | Si (mmproj) | no disponible | Hugging Face (0 descargas) |
| Gemma 3 4B IT (original de Google) | ~4B | no disponible en esta ficha | Si | Gemma Terms of Use | Hugging Face, documentado |
| Qwen2.5-VL 3B | ~3B | no disponible en esta ficha | Si | Apache 2.0 (segun familia) | Hugging Face |
| Phi-3.5-vision | ~4B | no disponible en esta ficha | Si | MIT (segun familia) | Hugging Face |

La comparativa se limita a categoria y tamano; no hay datos de rendimiento publicados para esta conversion que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Repositorio de prueba sin documentacion: cero descargas, cero likes y model card minima; no hay garantia de calidad de la conversion.
- Licencia no especificada: no se puede asumir uso comercial; ademas, al derivar de Gemma 3, estarian sujetas las condiciones de la licencia original de Google, que no se mencionan.
- Idiomas y contexto no documentados: no se puede planificar su uso en produccion sin verificar el comportamiento real.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones que lo cuantifiquen.
- Posibles sesgos: no documentados; al no haber informacion sobre el entrenamiento, no se pueden evaluar.
- Fecha de creacion futura (diciembre de 2026) y metadatos incompletos: conviene tratar el artefacto con cautela y verificar su integridad antes de usarlo.
- Para uso real se recomienda acudir al modelo Gemma 3 4B IT original, con licencia y documentacion oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/builded/raumai-test-4b
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
