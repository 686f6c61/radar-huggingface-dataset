# bharatgenai/Param-1-7B

## Resumen

Param-1-7B es un modelo de lenguaje causal bilingüe (hindi e inglés) desarrollado por BharatGen, una iniciativa india de IA generativa soberana. A pesar del sufijo "7B" en su nombre, los pesos en safetensors suman 6.672.999.936 parámetros (aproximadamente 6,67 mil millones), por lo que se trata de un modelo denso de escala 7B clásica. Emplea una arquitectura de tipo transformer con atención causal y se distribuye con código personalizado (`custom_code`) dentro de la librería transformers, lo que implica que requiere cargar módulos propios del repositorio para su ejecución.

El modelo está diseñado específicamente para generación de texto en hindi e inglés, apuntando a cubrir la brecha de modelos de calidad para lenguas indias en el ecosistema open source. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

Con 92 descargas y 5 likes en el momento de redactar esta ficha, es un modelo de publicación reciente (diciembre de 2025) y con escasa adopción pública todavía. La información técnica publicada por el autor es limitada: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) con código personalizado (`param1MoE`) |
| Parametros totales | 6.672.999.936 (≈6,67B) |
| Parametros activos | no disponible (el tag `param1MoE` sugiere componente MoE, sin datos de activación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones comunitarias no publicadas) |
| Idiomas soportados | hindi (hi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta como `causal-lm` y `param1MoE`, lo que indica una arquitectura de transformer causal con algún componente de mezcla de expertos (MoE) según la nomenclatura del autor, aunque no se especifica el número de expertos, el enrutador ni la proporción de parámetros activos por token. El tag `custom_code` y la dependencia de transformers con módulos propios del repositorio sugieren que la implementación no es estándar y requiere confiar en código remoto (`trust_remote_code=True`) para cargar el modelo.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del corpus (proporción hindi/inglés, fuentes, filtrado), ni si hubo etapas de ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o estrategias de entrenamiento bilingüe específicas. Toda esta información debe considerarse no disponible a partir de la model card pública.

## Capacidades

- Generación de texto causal en hindi e inglés, con enfoque bilingüe declarado en los tags del repositorio.
- Soporte de conversación multi-turno a través del pipeline `text-generation` de transformers.
- Razonamiento y generación de contenido general (no se documentan capacidades específicas de código, matemáticas o visión).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Generación de contenido editorial en hindi: redacción de artículos, resúmenes y textos divulgativos para medios digitales indios, aprovechando el soporte nativo del idioma y la licencia Apache 2.0 para uso comercial.
- Atención al cliente bilingüe hindi-inglés: el modelo puede gestionar conversaciones en ambos idiomas dentro de un mismo flujo, útil para empresas con clientela en India que alterna entre lenguas.
- Traducción asistida hindi-inglés: generación de borradores de traducción que un revisor humano pule después, dado el entrenamiento bilingüe declarado.
- Prototipado rápido de aplicaciones NLP en hindi: al ser un modelo de ~6,7B parámetros, se puede desplegar en una sola GPU para experimentación y demos internas.
- Generación de datos sintéticos en hindi: creación de corpus sintéticos para entrenar o aumentar modelos más pequeños orientados a lenguas indias.
- Chatbots educativos y de divulgación: asistentes conversacionales para plataformas de aprendizaje en hindi, con la ventaja de la licencia permisiva para productos comerciales.
- Investigación en modelos bilingües de bajo recurso: base para estudios comparativos sobre calidad hindi-inglés en modelos de escala 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 13,4 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y KV cache; se recomienda un mínimo de 16-24 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: ~7 GB; en 4 bits: ~4 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para servicio en producción a plena precisión; RTX 4090 (24 GB) para FP16 en una sola tarjeta; RTX 3090 (24 GB) también viable.
- GPU de consumo: cabe en RTX 4090/3090 en FP16; en RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) requeriría cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; vLLM, llama.cpp, Ollama y TGI no están confirmados por el autor y dependerían de la compatibilidad del código personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Param-1-7B | ≈6,67B | no disponible | hi, en | Apache 2.0 | Gated en HF |
| Sarvam-1 (Sarvam AI) | no disponible | no disponible | lenguas indias | no disponible | no disponible en esta busqueda |
| Llama 3.1 8B | 8B | 128K | multilingüe | Llama Community License | Abierto en HF |
| Qwen2.5 7B | 7,6B | 128K | multilingüe (incluye hindi) | Apache 2.0 | Abierto en HF |

La comparativa con modelos indios específicos no está disponible a partir de la información proporcionada. Frente a Llama 3.1 8B y Qwen2.5 7B, Param-1-7B ofrece menor tamaño y licencia Apache 2.0, pero carece de datos públicos de contexto y benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario solicitar y aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción a pipelines automatizados.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y revisarlo antes de usar en producción.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo, toxicidad ni alineación.
- Riesgo de alucinación: sin datos de entrenamiento ni benchmarks publicados, no se puede estimar la fiabilidad factual del modelo.
- Limitaciones de idioma: solo se declaran hindi e inglés; el rendimiento en castellano u otras lenguas no está garantizado.
- Contexto desconocido: la ausencia de longitud de contexto publicada impide planificar casos de uso con documentos largos.
- Adopción escasa: 92 descargas y 5 likes indican poca validación comunitaria; conviene evaluar exhaustivamente antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede incluir términos adicionales que deben revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bharatgenai/Param-1-7B
- Organización BharatGen en Hugging Face: https://huggingface.co/bharatgenai
- Iniciativa BharatGen: no disponible en la información proporcionada.
