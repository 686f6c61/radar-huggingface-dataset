# georglange/qwen3-4b-molt

## Resumen

Qwen3-4B MOLT es un conjunto de pesos derivados de Qwen/Qwen3-4B, publicado por el usuario georglange bajo el repositorio georglange/qwen3-4b-molt. No se trata de un modelo de lenguaje autónomo, sino de 36 checkpoints independientes —uno por cada capa MLP del modelo base— que implementan mezclas dispersas de transformaciones lineales (MOLT, *mixtures of linear transforms*) entrenadas para sustituir la salida de las capas MLP originales. El objetivo es de interpretabilidad mecanicista: descomponer el cómputo de cada capa en un conjunto finito de transformaciones rastreables y puntuables.

Cada checkpoint contiene únicamente pesos y buffers necesarios (codificador, matrices de bajo rango, umbrales JumpReLU y estadísticas de normalización), sin estados de optimizador ni del bucle de entrenamiento. En total son 2.480 transformaciones por capa, con rangos de 512, 256, 128, 64 y 32, entrenadas durante 100.000 pasos por capa sobre UltraChat 200k. El repositorio ocupa unos 151,94 GB en safetensors FP32, lo que refleja su naturaleza de artefacto de investigación más que de modelo desplegable.

Su relevancia es acotada pero específica: permite a investigadores en interpretabilidad sustituir capas de Qwen3-4B por versiones dispersas y analizar qué transformaciones se activan ante cada entrada, con explicaciones automáticas y puntuaciones Delphi ya publicadas para las 89.280 transformaciones. No está pensado para inferencia directa ni para uso en producción como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla dispersa de transformaciones lineales (MOLT) sobre capas MLP de Qwen3-4B; 2.480 transformaciones por capa, N=80, rangos 512/256/128/64/32 |
| Parametros totales | no disponible (el modelo base Qwen3-4B tiene 4B; el artefacto MOLT no declara recuento agregado) |
| Parametros activos | no disponible (dispersión objetivo del 80 % vía coeficiente de sparsity, sin recuento de activos publicado) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos aprendidos en FP32; buffers en FP32 o BF16) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (un checkpoint.safetensors y un config.json por capa) |

## Arquitectura y entrenamiento

La arquitectura MOLT sustituye la salida de cada capa MLP por una mezcla dispersa de transformaciones lineales de bajo rango. Cada capa contiene 2.480 transformaciones con rangos de 512, 256, 128, 64 y 32, organizadas en N=80 componentes, con un codificador que asigna pesos de mezcla, umbrales JumpReLU para inducir dispersión y matrices de bajo rango como transformaciones. La entrada se toma antes de la normalización post-atención y el objetivo de entrenamiento es la salida MLP cruda del Qwen3-4B original.

El entrenamiento se realizó de forma independiente por capa (las 36 capas, numeradas de 0 a 35, con 100.000 pasos cada una) sobre el split `train_sft` de HuggingFaceH4/ultrachat_200k usando la plantilla de chat nativa. La receta emplea learning rate 4e-5, coeficiente de sparsity pico de 7,5e-5, rampa de dispersión durante el 80 % del entrenamiento y decaimiento del learning rate en el 20 % final. No se menciona RLHF ni DPO; el proceso es un ajuste supervisado de destilación de la capa MLP original. Los pesos se guardan en FP32 y los buffers de normalización conservan su dtype original (FP32 o BF16).

## Capacidades

- No es un modelo generativo autónomo: no produce texto por sí mismo ni se carga como modelo de lenguaje estándar.
- Sustitución de capas MLP de Qwen3-4B por mezclas dispersas de transformaciones lineales, capa a capa.
- Análisis de activaciones: permite identificar qué transformaciones de las 2.480 por capa se activan ante una entrada concreta.
- Interpretabilidad mecanicista: explicaciones automáticas y cuatro puntuaciones Delphi para las 89.280 transformaciones, publicadas en un dataset aparte.
- Evaluación sobre una muestra compartida de 10 millones de tokens de UltraChat.
- Compatibilidad con el state_dict de la implementación Molt del repositorio crosslayer-transcoder.
- Soporte multilingüe: limitado a inglés (`en`) según los metadatos.
- Tool calling, agentes, visión, audio y modo thinking: no disponibles en este artefacto.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar el checkpoint de una capa concreta y analizar la distribución de activaciones de las transformaciones ante prompts controlados, aprovechando que cada capa está entrenada de forma independiente.
- Auditoría de circuitos MLP: sustituir la MLP de Qwen3-4B por su versión MOLT y comparar la salida con la original para localizar qué transformaciones explican comportamientos específicos.
- Estudio de dispersión: variar la entrada y medir cuántas transformaciones superan el umbral JumpReLU, usando la rampa de sparsity documentada como referencia de calibración.
- Replicación de experimentos: reentrenar o verificar la receta (learning rate 4e-5, coeficiente 7,5e-5, 100.000 pasos) con el código de crosslayer-transcoder sobre UltraChat 200k.
- Docencia y divulgación: usar los checkpoints y las explicaciones Delphi como material didáctico sobre descomposición de cómputo en transformers.
- Evaluación de explicaciones automáticas: contrastar las explicaciones publicadas en georglange/qwen3-4b-molt-interpretations con anotaciones humanas sobre la muestra de 10 millones de tokens.
- Desarrollo de métodos de atribución: emplear las transformaciones etiquetadas como banco de pruebas para nuevas métricas de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cada checkpoint de capa ocupa aproximadamente 4,22 GB en FP32; cargar una sola capa requiere al menos unos 5-6 GB de VRAM contando overhead. Cargar las 36 capas completas (unos 151,94 GB) exige agregación de memoria muy superior a una GPU única.
- GPU recomendadas: para una capa individual, RTX 4090 (24 GB) o A100 40 GB son suficientes; para análisis multi-capa o comparación con el modelo base, se requieren A100 80 GB o H100 con offload a CPU.
- Cabe en GPU de consumo: sí, una capa por vez en GPUs de 8-24 GB; el conjunto completo no.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la implementación Molt de crosslayer-transcoder; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje servible.
- Latencia y throughput: no disponibles; el coste relevante es el de carga desde disco (151,94 GB) y el de ejecución de la mezcla dispersa, no publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| georglange/qwen3-4b-molt | Checkpoints MOLT de interpretabilidad sobre Qwen3-4B | no disponible (36 capas de ~4,22 GB) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | Modelo de lenguaje base | 4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base referenciado) |
| Alternativas de interpretabilidad tipo transcoder | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros artefactos de interpretabilidad; los datos del modelo base Qwen3-4B no se detallan en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable: no genera texto de forma autónoma y no debe presentarse como sustituto de Qwen3-4B en producción.
- Licencia no declarada: la ausencia de licencia impide asumir permisos de uso comercial; es necesario contactar con el autor antes de cualquier uso más allá de investigación.
- Idiomas: solo inglés según los metadatos; no hay evidencia de comportamiento en castellano.
- Sesgos: hereda los sesgos de UltraChat 200k y del modelo base Qwen3-4B, no evaluados en la model card.
- Riesgo de alucinación: no aplica directamente al artefacto, pero las explicaciones automáticas y las puntuaciones Delphi pueden ser incorrectas o incompletas y no han sido validadas de forma independiente.
- Tamaño: 151,94 GB en FP32 dificulta su manejo; no se ofrecen versiones cuantizadas.
- Estado de entrenamiento: cada capa se entrenó de forma independiente, por lo que no hay garantía de coherencia entre capas si se combinan.
- Repositorio con 0 descargas y 2 likes: sin validación comunitaria ni reportes de uso.
- Fecha de creación futura en los metadatos (2026-09-28): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/georglange/qwen3-4b-molt
- Dataset de explicaciones y puntuaciones: https://huggingface.co/datasets/georglange/qwen3-4b-molt-interpretations
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Implementación y entrenamiento: https://github.com/Goreg12345/crosslayer-transcoder
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
