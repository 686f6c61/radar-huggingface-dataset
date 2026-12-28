# beomi/MIR-11B-base-preview

## Resumen

MIR-11B-base-preview es un modelo base de 11.000 millones de parámetros publicado por beomi (desarrollador conocido en el ecosistema open source por sus adaptaciones de modelos de lenguaje al coreano) bajo licencia Apache 2.0. El sufijo "base" indica que se trata de un modelo preentrenado sin ajuste fino posterior con instrucciones, pensado como punto de partida para desarrolladores que quieran aplicar su propio post-entrenamiento (SFT, DPO, RLHF) o integrarlo en pipelines de investigación.

Se trata de una versión preliminar ("preview"), con fecha de publicación coincidente con la de su última actualización, lo que sugiere un lanzamiento reciente y todavía sin métricas publicadas. El autor ha restringido el acceso mediante un mecanismo de gated model en Hugging Face.

La relevancia de este modelo radica en su tamaño: 11B de parámetros se sitúa en un rango donde caben alternativas con licencia permisiva y buen equilibrio entre calidad y requisitos de cómputo para despliegue en GPUs de gama alta de consumo o servidores de una sola GPU. Sin embargo, la información disponible pública es muy limitada, por lo que esta ficha refleja únicamente los datos verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 11B (según el identificador del modelo; no se especifica si hay parámetros activos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, híbrida, SSM, etc.), la composición del dataset de entrenamiento, el número de tokens procesados ni el uso de técnicas como RLHF, DPO o ajuste constitucional. El identificador "base" sugiere que el modelo no ha recibido ajuste con instrucciones, pero esto no está confirmado en la información proporcionada. Tampoco se detallan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos alternativos de atención.

La ausencia de datos de entrenamiento y de decisiones arquitectónicas en la model card es un factor relevante para investigadores que necesiten reproducir resultados o evaluar la idoneidad del modelo para tareas específicas.

## Capacidades

- Generación de texto autoregresiva (presumiblemente, por ser un modelo base de lenguaje; no se especifica en la información disponible).
- No se confirman capacidades de razonamiento, código, matemáticas, visión, audio ni multilingüismo.
- No se confirman capacidades de tool calling, function calling ni uso en entornos de agentes.
- No se confirma la existencia de un modo de razonamiento extendido (etiquetas think).
- Capacidades especiales: no disponible.

## Casos de uso

Dado que el modelo se presenta como base (preentrenado) y la información disponible es escasa, los casos de uso plausibles son los habituales para modelos preentrenados; conviene validar cada uno con evaluaciones propias antes de llevar cualquiera a producción.

- **Post-entrenamiento con datos propios**: investigadores que necesiten aplicar SFT o DPO sobre un modelo de 11B con licencia Apache 2.0 para adaptarlo a un dominio concreto (por ejemplo, legal o sanitario).
- **Fine-tuning en sectores regulados**: la licencia Apache 2.0 permite uso comercial y no impone restricciones a las obras derivadas, lo que resulta adecuado para empresas que necesiten un modelo base propio sin obligaciones virales.
- **Investigación en español o coreano**: beomi ha publicado modelos centrados en coreano, por lo que puede ser un candidato para experimentos multilingües, aunque los idiomas soportados no están confirmados.
- **Punto de partida para destilación**: el tamaño de 11B lo convierte en un candidato razonable para destilar conocimiento hacia modelos más pequeños (por ejemplo, 1-3B) en caso de encontrar dificultades de despliegue.
- **Evaluación comparativa interna**: desarrolladores que quieran medir un 11B de licencia permisiva frente a modelos propietarios en tareas internas de su organización.
- **Prototipos en GPU individual**: si la arquitectura es transformer densa, cabe en GPUs de 80 GB en precisión media y en GPUs de consumo (por ejemplo, RTX 4090) en cuantización de 4-5 bits, aunque los formatos soportados no se han documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (asumiendo transformer densa, no confirmado):
  - FP16/BF16: aproximadamente 22 GB para pesos (2 GB por cada 1B de parámetros).
  - 8 bits: aproximadamente 11 GB.
  - 4 bits (por ejemplo, GPTQ, AWQ o MLX): aproximadamente 6-7 GB.
  - Cabe en una RTX 4090 (24 GB) en FP16, además de en A100 40/80 GB, H100 80 GB y L40S 48 GB; en cuantización 4 bits puede encajar en GPUs de 12 GB como RTX 3060/4070.
- **Opciones de despliegue**: no se documentan; habitualmente se usarían vLLM, llama.cpp, Ollama o TGI si el formato de pesos es compatible.
- **Latencia y throughput**: no disponible.
- La incertidumbre sobre la arquitectura (MoE o híbrida) hace que estas cifras deban tratarse como orientativas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| MIR-11B-base-preview | 11B | no disponible | Apache 2.0 | Restringido (gated) |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community | Público con aceptación de términos |
| Qwen 2.5 7B | 7B | 128k | Apache 2.0 | Público |
| Gemma 2 9B | 9B | 8k | Gemma Terms | Público con aceptación de términos |

La comparativa debe tomarse con cautela: para los modelos alternativos se aportan datos públicos habituales; el modelo de esta ficha no publica contexto, benchmarks ni idiomas, por lo que la comparación se limita a parámetros y licencia.

## Limitaciones y advertencias

- **Ausencia de model card detallada**: no se documentan arquitectura, datos de entrenamiento, idiomas ni contexto, lo que dificulta su evaluación rigurosa.
- **Modelo base**: al no estar ajustado con instrucciones (indicado en el nombre), puede producir respuestas incoherentes ante prompts conversacionales; requiere post-entrenamiento para uso de producción.
- **Riesgo de alucinación**: inherente a los modelos preentrenados sin ajuste de seguridad; no hay evidencia de mitigaciones.
- **Sesgos**: no evaluados en la información disponible.
- **Acceso restringido**: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo, lo que condiciona la reproducibilidad y la automatización de pipelines.
- **Versión preview**: la denominación "preview" sugiere que el modelo puede cambiar o retirarse; conviene fijar una revisión concreta si se usa en investigación.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones virales; únicamente es necesario conservar el aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beomi/MIR-11B-base-preview
- Perfil del autor en Hugging Face: https://huggingface.co/beomi
