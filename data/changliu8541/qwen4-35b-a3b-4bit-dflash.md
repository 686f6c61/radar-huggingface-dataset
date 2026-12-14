# changliu8541/Qwen4-35B-A3B-4bit-dflash

## Resumen

Qwen4-35B-A3B-4bit-dflash es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario changliu8541. El repositorio empaqueta el modelo objetivo cuantizado, el tokenizador, la plantilla de chat, la cabeza MTP, los pesos de visión y un borrador (draft) DFlash2 en BF16 para decodificación especulativa sobre Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue optimizado para Macs con chip M4 Max.

La relevancia del artefacto reside en su enfoque de rendimiento local: según las mediciones del autor, el uso del draft DFlash2 eleva la generación mediana a 185,7 tokens/s en pruebas de código Python con contexto de 32K sobre un M4 Max de 64 GB y 40 núcleos GPU, frente a 119,1 tokens/s de una conversión 4-bit MLX convencional con grupos uniformes de 64. El repositorio ocupa 32,5 GB y se distribuye con licencia Apache 2.0.

El modelo base Qwen4-35B-A3B es un MoE de Qwen con 35B parámetros totales y 3B activos (según la nomenclatura A3B del identificador). No se dispone de información verificada sobre su arquitectura interna, longitud de contexto nativa ni composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos; detalles internos no disponibles |
| Parametros totales | 35B (según identificador del modelo base; no verificado en la información disponible) |
| Parametros activos | 3B (según identificador A3B; no verificado) |
| Longitud de contexto | No disponible (las pruebas del autor usan 32K, pero no se confirma como máximo) |
| Tipos de cuantizacion | 4-bit affine: grupos de 128 en proyecciones de expertos enrutados y compartidos, grupos de 32 en capas densas y mezcladores de hiperconexión, grupos de 64 en el resto; draft DFlash2 en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo objetivo y draft); MLX-LM con licencia MIT |
| Formato de pesos | MLX safetensors (7 shards del objetivo, 31,73 GB; draft 0,79 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantización, no un entrenamiento. El modelo objetivo es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos. La conversión aplica cuantización affine de 4 bits con tamaños de grupo diferenciados: 128 para proyecciones de expertos enrutados y compartidos, 32 para proyecciones de capas densas y mezcladores de hiperconexión, y 64 para el resto de matrices cuantizadas. Las proyecciones sensibles de enrutamiento, compuerta e indexación, así como la torre de visión, conservan las exclusiones de precisión de la conversión de origen.

El componente diferencial es el draft DFlash2 en BF16 (procedente del repositorio RadixArk/Qwen4-35B-A3B-Dflash2), que habilita decodificación especulativa con verificación adaptativa y tamaño de bloque automático. El runner independiente incluye kernels Metal opcionales y cuantiza en memoria las proyecciones lineales del draft a 4 bits cuando se usa el modo `--dflash` con decodificación greedy. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de código (el autor valida generación de texto y predicción de siguiente token a pequeña escala).
- Razonamiento con modo thinking: el runner admite `--no-thinking`, lo que implica que el modelo base expone etiquetas think.
- Capacidades de visión: el repositorio incluye pesos de visión, aunque el autor indica que el rendimiento en visión no se ha evaluado.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el autor advierte que el código mixto entre idiomas puede ser considerablemente más lento.
- Decodificación especulativa con draft DFlash2 y cabeza MTP para aceleración en Apple Silicon.

## Casos de uso

- Generación de código Python en local sobre Mac: el artefacto está optimizado y medido precisamente para este escenario (32K de contexto, código Python repetitivo), donde la decodificación especulativa rinde mejor y alcanza 185,7 tokens/s medianos en M4 Max.
- Asistencia de programación offline en Apple Silicon: permite ejecutar un MoE de 35B en un equipo de sobremesa con 64 GB de memoria unificada, sin GPU dedicada ni conexión a la nube.
- Prototipado e investigación de decodificación especulativa: el repositorio incluye runner independiente, tests y resultados JSON, lo que facilita reproducir y comparar configuraciones de draft, verificación y tamaño de bloque.
- Sustitución de un modelo 4-bit MLX convencional en flujos existentes: al mantener el mismo formato y librería (MLX), puede intercambiarse en pipelines que ya usen MLX-LM, con la ganancia de throughput documentada.
- Evaluación comparativa de cuantizaciones: los resultados publicados (uniforme grupo 64 frente a la configuración personalizada) sirven como referencia para decidir esquemas de cuantización por capa en modelos MoE.
- Experimentación con visión en local: aunque no evaluado, los pesos de visión permiten probar tareas multimodales en Apple Silicon, con la advertencia de que la precisión no está validada.

## Benchmarks y rendimiento

El autor publica mediciones locales en oMLX 0.8.6rc2 sobre M4 Max de 64 GB y 40 núcleos GPU, con contexto de código Python de 32K, 1 petición y 128 tokens de salida:

| Prueba (32K código Python) | Generación en tres ensayos (tokens/s) | Mediana generación | Mediana procesamiento de prompt | Mediana tiempo total |
|---|---:|---:|---:|---:|
| Este modelo (dflash) | 188,3 / 166,2 / 185,7 | 185,7 | 1.211,3 | 27,73 s |
| MLX 4-bit uniforme grupo 64 | 126,3 / 119,1 / 91,3 | 119,1 | 1.355,8 | 25,57 s |

La mejora de throughput de generación es del 55,9 %, pero el procesamiento de prompt es más lento y domina el tiempo total en esta completación de 128 tokens. El autor advierte que el código Python repetitivo es especialmente favorable a la decodificación especulativa y que chat, prosa y código mixto pueden ser considerablemente más lentos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el repositorio pesa 32,5 GB (31,73 GB de pesos objetivo más 0,79 GB de draft); se necesita memoria unificada suficiente para cargar pesos más caché KV. El autor lo prueba con 64 GB en M4 Max.
- GPU: exclusivamente Apple Silicon (M4 Max con 40 núcleos GPU en las pruebas). No hay soporte documentado para A100, H100 ni RTX 4090 con este formato MLX.
- Consumer GPU: no aplica en el sentido habitual; el equivalente es un Mac con memoria unificada amplia.
- Despliegue: oMLX 0.8.6rc2 (motor probado) y runner MLX independiente con Python 3.15 y kernels Metal opcionales. No se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 185,7 tokens/s medianos de generación y 1.211,3 tokens/s de procesamiento de prompt en el escenario medido; el tiempo total estuvo dominado por el prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-dflash | 35B totales / 3B activos | No disponible (probado a 32K) | 185,7 tok/s generación (M4 Max, 32K código) | Apache 2.0 | Hugging Face, formato MLX |
| MLX 4-bit uniforme grupo 64 (referencia del autor) | 35B / 3B | No disponible | 119,1 tok/s generación (mismo hardware) | Apache 2.0 | Conversión local |
| Qwen4-35B-A3B (base) | 35B / 3B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones del modelo base para una comparación más amplia con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización puede alterar las respuestas; la validación del autor cubre solo generación de texto y muestras pequeñas de predicción de siguiente token.
- El rendimiento en visión y la precisión en tareas amplias no se han evaluado.
- El autor documenta una diferencia numérica conocida respecto a MLX-LM estándar en una prueba sintética de contexto largo.
- El rendimiento de decodificación especulativa depende del input: chat, prosa y código mixto pueden ser considerablemente más lentos que el código Python repetitivo medido.
- El artefacto está atado a Apple Silicon y a MLX; no es portable a GPUs NVIDIA o AMD sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; conviene validar los pesos antes de usarlos en producción.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia MLX-LM tiene licencia MIT y debe revisarse por separado.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-dflash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- README del draft: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/dflash/README.md
- Guía del runner independiente: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/README.md
- Resultados oMLX personalizados: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/results/omlx-customized.json
- Resultados oMLX uniformes: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/results/omlx-original.json
- Configuración: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/config.json
- Licencia del objetivo: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/LICENSE
- Licencia del draft: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/dflash/LICENSE
- Licencia MLX-LM: https://huggingface.co/changliu8541/Qwen4-35B-A3B-4bit-customized/blob/main/setup/MLX-LM-LICENSE
- oMLX 0.8.6rc2: https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
