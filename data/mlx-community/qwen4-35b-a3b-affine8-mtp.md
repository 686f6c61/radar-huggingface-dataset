# mlx-community/Qwen4-35B-A3B-affine8-mtp

## Resumen

Qwen4-35B-A3B-affine8-mtp es una conversión al framework MLX del modelo Qwen4-35B-A3B, desarrollada por la comunidad mlx-community para su ejecución nativa en hardware Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (texto e imagen), publicado por el equipo Qwen con licencia Apache-2.0. Esta variante cuantiza los pesos a 8 bits mediante cuantización afín nativa de MLX con tamaño de grupo 64, reduciendo el payload tensorial a aproximadamente 56,6 GiB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en equipos Mac con memoria unificada, algo imposible con los pesos en BF16. Incluye además la cabeza MTP (multi-token prediction) del modelo original, aunque su activación es opcional y no garantiza aceleración. El pipeline declarado es image-text-to-text, por lo que cubre tanto generación de texto como comprensión de imágenes.

Es importante señalar que esta es una conversión de comunidad, no un modelo oficial de Qwen, y que la validación realizada por el autor es limitada: no se establece paridad de logits ni de calidad frente al modelo original, y el comportamiento en contexto largo o en modo multimodal con MTP no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP |
| Parametros totales | 33.091.889.811 (aproximadamente 33,1 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, aproximadamente 3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 8 bits nativa de MLX, group size 64; normas y tensores excluidos en precision original (vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), payload tensorial de aproximadamente 56,6 GiB; repo de 66,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales, según indican los tags `qwen4_moe` y el pipeline `image-text-to-text`. Esta conversión conserva el payload completo de texto, visión y MTP. La columna vertebral procede de la revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del modelo original, mientras que la cabeza MTP se actualiza desde la revisión `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`.

La cuantización aplicada es afín de 8 bits nativa de MLX con tamaño de grupo 64 sobre las matrices de texto, los embeddings de n-gramas, los routers y 22 matrices MTP; las normas y otros tensores excluidos permanecen en su precisión original, incluida la torre de visión en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla. La innovación técnica destacable es la inclusión de la cabeza MTP opcional, que en teoría permite decodificación multi-token, aunque el autor advierte que no se garantiza ninguna aceleración.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de gran escala; esta conversión conserva el payload de texto completo.
- Comprensión de imágenes: pipeline image-text-to-text, con torre de visión en BF16.
- Procesamiento de vídeo: se probó un ejemplo pequeño de vídeo en el modelo padre, con cambio de compuerta.
- Tool calling / function calling: se ejercitó un intercambio de llamada a herramienta con MTP desactivado.
- Decodificación multi-token (MTP): cabeza nativa incluida, opcional y desactivada por defecto (`mtp_enabled` off).
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no verificado en esta conversión.

## Casos de uso

- Inferencia local en Mac con memoria unificada: gracias a la cuantización afín 8 bits y al runtime oMLX, el modelo puede cargarse en equipos Apple Silicon de gama alta, permitiendo experimentación con un MoE multimodal sin depender de GPUs dedicadas.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos que reciben una imagen y una pregunta en lenguaje natural, adecuado para investigación y pruebas de concepto.
- Evaluación de tool calling en local: al haberse ejercitado un intercambio de llamada a herramienta, sirve para validar pipelines de agentes que invocan funciones externas antes de desplegar en producción.
- Experimentación con decodificación especulativa MTP: la cabeza MTP opcional permite estudiar el impacto de la predicción multi-token en latencia, aunque sin garantía de mejora.
- Análisis de documentos con componente visual: combinando texto e imagen, puede usarse para extraer información de capturas, diagramas o figuras en flujos de investigación.
- Pruebas de cuantización y comparación de precisión: útil para investigadores que quieran medir la degradación de calidad entre BF16 y afín 8 bits en un MoE multimodal.
- Desarrollo de aplicaciones offline en macOS: al ejecutarse con MLX y oMLX, encaja en entornos sin conectividad o con requisitos de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta pruebas de validación cualitativa: cuatro peticiones de texto completadas con MTP activado y desactivado produjeron texto decodificado coincidente; un intercambio de tool call y una imagen pequeña se probaron solo con MTP desactivado; una comparación previa de 24 respuestas de texto con cabezas antigua y nueva mostró texto decodificado coincidente, pero no se establece paridad de token-ID ni de logits.

## Requisitos de hardware

- Memoria: el payload tensorial es de aproximadamente 56,6 GiB; el autor probó en una máquina de 128 GiB, que no debe interpretarse como mínimo garantizado.
- VRAM/memoria unificada estimada: al menos 64 GiB de memoria unificada para cargar los pesos con margen para el contexto; 128 GiB recomendable según la prueba del autor.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (familias M2/M3/M4 Max o Ultra, sin confirmación oficial en la información). No es compatible de forma nativa con CUDA en esta conversión.
- ¿Cabe en GPU consumer? No en GPUs de consumo convencionales de 24 GB; requiere memoria unificada de Apple de gama alta.
- Opciones de despliegue: runtime oMLX (versión probada 0.8.5) con MLX 0.32.5, mlx-vlm 0.8.1, mlx-lm 0.32.3.dev8, Transformers 5.25.1 y tiktoken 0.14.0. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que no se garantiza ninguna aceleración con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 33,1 mil millones | no disponible | Apache-2.0 | Hugging Face (Qwen) | Referencia de calidad; requiere mucha más memoria |
| Qwen4-35B-A3B-affine8-mtp (esta ficha) | 33,1 mil millones | no disponible | Apache-2.0 | Hugging Face (mlx-community) | Cuantizado 8 bits MLX, solo Apple Silicon |
| Otras conversiones MLX del mismo base | no disponible | no disponible | Apache-2.0 | Hugging Face (mlx-community) | No se detallan en la información disponible |

No se dispone de datos de rendimiento comparado ni de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conversión de comunidad: no es un modelo oficial de Qwen; la responsabilidad de validación recae en el usuario.
- Paridad no establecida: el autor no garantiza paridad de logits, token-ID ni calidad general frente al modelo BF16 original.
- MTP opcional sin garantía: la cabeza MTP está desactivada por defecto y no se garantiza aceleración; el MTP multimodal no está verificado.
- Contexto largo no verificado: el comportamiento en ventanas de contexto extensas no está establecido.
- Idiomas no documentados: no se especifica la cobertura lingüística, por lo que no se puede asegurar soporte multilingüe.
- Dependencias frágiles: requiere versiones concretas de oMLX, MLX, mlx-vlm, mlx-lm, Transformers y tiktoken; la reproducibilidad exacta del build probado no está establecida.
- Tokenizador con dependencia opcional: el tokenizador incluido necesita `tiktoken` y conserva un parche local para la importación opcional de `xgrammar`.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier LLM de este tipo.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene revisar la licencia del modelo base y las dependencias del runtime.
- Hardware restringido: no apto para GPUs CUDA convencionales; orientado a Apple Silicon con memoria unificada amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-affine8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX (release v0.8.5): https://github.com/jundot/omlx/releases/tag/v0.8.5
- Documentación del tokenizador: `README-tokenizer.md` dentro del repositorio del modelo
- Metadatos de procedencia: `PROVENANCE.json` dentro del repositorio del modelo
