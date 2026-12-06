# atmaneayoub/qwen3.5-emirati-steering

## Resumen

Los vectores de direccion (steering vectors) para Qwen3.5 son un artefacto de interpretabilidad y control de activaciones desarrollado por atmaneayoub. No se trata de un modelo entrenado de forma convencional, sino de un conjunto de direcciones vectoriales calculadas mediante la tecnica de diferencia de medias (difference-of-means) entre arabe estandar moderno (MSA) y dialecto emirati. Se aplican sobre los modelos base Qwen3.5-0.8B, Qwen3.5-4B y Qwen3.5-9B para desplazar la salida del modelo hacia registros coloquiales del arabe sin necesidad de fine-tuning.

El paquete incluye vectores por capa para cada decoder layer, con variantes "emi" (direccion emirati), "combo" (direccion emirati mas contraste frente a otros dialectos) y "spec" (solo contraste especifico). Se generaron a partir de 460 pares de frases MSA-emirati y se evaluan con un clasificador de dialectos de 6 clases, perplejidad y un juez LLM local.

Es relevante porque demuestra una via de bajo coste para adaptar el registro dialectal de un LLM sin reentrenar, aunque el propio autor advierte que en Qwen3.5-4B los vectores capturan "arabe coloquial en general" mas que emirati especifico (coseno 0.94 con la direccion MSA a otros dialectos). La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de steering sobre transformer decoder (Qwen3.5) |
| Parametros totales | No aplica (artefacto de steering); modelos base de 0.8B, 4B y 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5) |
| Tipos de cuantizacion | No aplica a los vectores; el modelo base admite las de Qwen3.5 |
| Idiomas soportados | Arabe (ar), con foco en dialecto emirati y arabe coloquial |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vectores por capa); modelo base en safetensors |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un conjunto de direcciones vectoriales calculadas por diferencia de medias entre activaciones de frases en MSA y sus equivalentes en emirati. Las activaciones se extraen con cada frase en el turno del asistente y se promedian sobre los tokens de la frase; la direccion se calcula sobre el 80% de entrenamiento. Se generan vectores para todas las capas del decoder de Qwen3.5-4B y Qwen3.5-0.8B, y una comprobacion de escala para Qwen3.5-9B (capa recomendada 8, alpha=3).

Los datos de entrenamiento son 460 pares MSA-emirati (330 escritos por LLM, 130 procedentes del benchmark Jev-AR), de los cuales 50 fueron revisados por un hablante nativo. La evaluacion emplea un clasificador de dialectos de 6 clases con 95% de precision en held-out, perplejidad y un juez LLM local para fluidez y relevancia. No hay fine-tuning: la intervencion se aplica mediante un forward hook que suma el vector escalado a la salida de la capa seleccionada.

## Capacidades

- Control de registro dialectal: desplaza la generacion del modelo base desde MSA hacia arabe coloquial mediante la suma de un vector escalado en una capa concreta.
- Escalado ajustable: alpha se mide en unidades de 1/16 de la norma residual mediana por token; alpha=16 equivale a sumar un vector del tamano de un residual tipico.
- Variantes de direccion: "emi" (emirati), "combo" (emirati mas contraste frente a egipcio, levantino y magrebi) y "spec" (solo contraste).
- Compatibilidad multi-modelo: vectores para Qwen3.5-0.8B, Qwen3.5-4B y Qwen3.5-9B con capa y alpha recomendados por modelo en config.json.
- Integracion via forward hook de PyTorch, sin modificacion de pesos ni reentrenamiento.
- Evaluacion cuantitativa incluida: clasificador de dialectos, perplejidad y juez LLM.

## Casos de uso

- Investigacion en interpretabilidad: analizar como se representa el registro dialectal en las activaciones internas de Qwen3.5, comparando la direccion emirati con otras direcciones dialectales.
- Prototipado de asistentes conversacionales en arabe coloquial: aplicar el vector en la capa 8 con alpha entre 6 y 8 para obtener respuestas mas naturales en contextos informales, sin reentrenar el modelo.
- Experimentos controlados de estilo: comparar la misma peticion con y sin steering para estudiar el efecto del registro en la calidad percibida.
- Evaluacion de robustez dialectal: usar el clasificador de 6 clases incluido para medir cuanto se desplaza la salida hacia cada dialecto bajo distintas configuraciones de alpha y capa.
- Docencia y demostracion: el Space de demostracion permite ilustrar activation steering en un caso real de arabe dialectal.
- Base para futuras direcciones: reutilizar la metodologia (pares MSA-dialecto, diferencia de medias, hook) para construir vectores de otros dialectos o registros.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coseno direccion emirati vs MSA a {egipcio, levantino, magrebi} | 0.94 |
| Precision del clasificador de dialectos (held-out) | 95% |
| Salidas clasificadas como emirati (capa 8, alpha=6) | 8% |
| Salidas clasificadas como otros dialectos (capa 8, alpha=6) | 42% |
| Efecto de alpha en Qwen3.5-4B | alpha<=4 mantiene MSA; alpha 6-8 coloquial; alpha>=12 degrada fluidez |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. Qwen3.5-0.8B en bfloat16 requiere aproximadamente 1.6 GB de pesos; Qwen3.5-4B en bfloat16, unos 8 GB; Qwen3.5-9B en bfloat16, unos 18 GB.
- GPU recomendadas: RTX 4090 o A100/H100 para el modelo de 4B y 9B; el de 0.8B cabe en GPUs consumer de gama media.
- Cabe en GPU consumer: si, el 0.8B en la mayoria de GPUs modernas; el 4B en RTX 3090/4090 con cuantizacion o bfloat16; el 9B requiere cuantizacion para 24 GB.
- Opciones de despliegue: transformers con forward hook (metodo documentado); el steering requiere acceso a las activaciones internas, por lo que no es directamente compatible con servidores que no expongan hooks (vLLM, TGI) sin modificacion.
- Latencia y throughput: no disponible; el hook anade una suma vectorial por token, con impacto despreciable frente a la inferencia del modelo base.

## Comparativa con modelos similares

| Artefacto | Modelo base | Metodo | Idiomas | Licencia |
|---|---|---|---|---|
| qwen3.5-emirati-steering (este) | Qwen3.5-0.8B/4B/9B | Diferencia de medias, sin fine-tuning | Arabe (emirati/coloquial) | Apache 2.0 |
| Fine-tuning dialectal convencional | Variable | SFT/DPO sobre corpus dialectal | Dialecto objetivo | Segun modelo |
| Steering vectors de otros autores | Variable | Diferencia de medias o probe | Variable | Variable |

No se dispone de datos de rendimiento comparativo con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- No es especifico del emirati: en Qwen3.5-4B los vectores codifican principalmente "arabe coloquial en general" (coseno 0.94 con la direccion hacia otros dialectos); el steering puede producir egipcio, levantino o magrebi.
- Datos sinteticos: 330 de los 460 pares fueron escritos por LLM; solo 50 fueron revisados por un nativo.
- Solo para investigacion: el autor lo describe como demo, no como modelo dialectal; no debe usarse para suplantar hablantes.
- Degradacion con alpha alto: alpha>=12 degrada la fluidez en Qwen3.5-4B.
- Dependencia de la capa: el efecto varia por capa; la capa 8 y alpha=6 son la configuracion coherente recomendada para 4B.
- Compatibilidad limitada: requiere acceso a activaciones internas (transformers con hooks); no funciona directamente en servidores de inferencia que no expongan hooks.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Qwen3.5 tiene sus propias condiciones que deben respetarse.
- Riesgo de alucinacion: inherente al modelo base; el steering no lo mitiga y puede alterar la fluidez.

## Enlaces

- Hugging Face: https://huggingface.co/atmaneayoub/qwen3.5-emirati-steering
- GitHub: https://github.com/atmaneayoubdev/arabic-dialect-steer
- Demo Space: https://huggingface.co/spaces/atmaneayoub/emirati-dialect-steering
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
