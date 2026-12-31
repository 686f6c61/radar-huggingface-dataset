# ajensenwaud/GLM-5.4-FITQ2-2.20bpw

## Resumen

GLM-5.4-FITQ2-2.20bpw es un empaquetado cuantizado del modelo GLM-5.4 de Z.ai, desarrollado por el usuario ajensenwaud, que reduce el peso original en BF16 a una media de 2,20 bits por parametro para que pueda ejecutarse en tres estaciones NVIDIA DGX Spark. El modelo base tiene 56.785.690.302 parametros y es multimodal de tipo image-text-to-text, con capacidad para leer imagenes y video.

La relevancia de este pack es practica: el repositorio ocupa 217,5 GB, lo que lo hace viable en hardware de escritorio con memoria unificada frente a los cientos de gigabytes del BF16 original. La cuantizacion se realizo con FITQ 2.0, un formato ligado a TensorFold, y requiere una compilacion de esa herramienta con soporte para GLM-5.4. El autor reporta velocidades de 25,7 a 46,4 tokens por segundo con un contexto de 128K y un drafter DFlash2 separado.

Se trata de un modelo recien publicado (28 de diciembre de 2026) con traccion muy baja en el Hub (40 descargas, 1 like), por lo que su ecosistema y validacion comunitaria son todavia incipientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_loop (arquitectura propia de la familia GLM; incluye capas expertas tipo MoE y capa MTP) |
| Parametros totales | 56.785.690.302 (56,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (contextos superiores no probados segun el autor) |
| Tipos de cuantizacion | FITQ 2.0 a 2,20 bits por peso (mixta: expertos gate/up a 2 bits, expertos down a 2,5 bits, capas densas y MTP a 4 bits, cabeza de salida a 8 bits; embeddings, vision, kv_a, kv_b e indexer en precision original) |
| Idiomas soportados | no disponibles (el autor reporta evaluacion en ingles y japones) |
| Licencia | glm-5.4 (other; se aplica la licencia del modelo base de Z.ai) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4 de Z.ai, etiquetado en el Hub con la arquitectura `glm_loop` y una pipeline de image-text-to-text. El pack mantiene la estructura del original: capas expertas con proyecciones gate, up y down, capas densas, una capa MTP (multi-token prediction) y un subconjunto de vision. La asignacion de bits del pack es desigual, reservando menor precision para los expertos y precision completa para embeddings, vision y las proyecciones kv_a, kv_b e indexer del mecanismo de atencion.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La cuantizacion se genero con FITQ 2.0, un formato mantenido en el repositorio Morrowmake/fitq, a partir de la publicacion BF16 de zai-org. La inferencia utiliza un drafter DFlash2 separado, lo que indica soporte de decodificacion especulativa en el stack de ejecucion. El autor no describe tecnicas adicionales como atencion lineal ni mecanismos híbridos SSM.

## Capacidades

- Generacion de texto conversacional y multimodal de entrada (imagen y texto).
- Lectura de imagenes y video (declarado explicitamente por el autor).
- Razonamiento de varios pasos y resolucion de problemas matematicos (el autor reporta 46,4 tokens/s en GSM8K como referencia de carga).
- Generacion de codigo (evaluado con un conjunto de texto de codigo; 93,0% de coincidencia de top token con el BF16 original).
- Capacidad multilingue parcial: el autor evalua textos tecnicos en ingles y japones; la lista oficial de idiomas no esta disponible.
- No hay informacion disponible sobre soporte de tool calling, function calling ni uso agentico.
- No hay informacion disponible sobre modos de razonamiento explicitos ni etiquetas think.

## Casos de uso

- Inferencia local de un modelo de 56,8 B en tres DGX Spark: el pack ocupa 217,5 GB, permitiendo ejecutar un modelo frontera de Z.ai en escritorio con memoria unificada y sin clúster de datacenter.
- Analisis de documentos con imagenes: la pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas y paginas escaneadas dentro de una ventana de 128K tokens.
- Procesamiento de video de corta duracion: la capacidad declarada de lectura de video sirve para resumen y descripcion de clips en flujos de etiquetado o vigilancia.
- Generacion de codigo asistida localmente: la fidelidad de 93,0% en top token frente al BF16 lo hace adecuado para autocompletado y explicacion de codigo en entornos con requisitos de privacidad.
- Traduccion y redaccion tecnica multilingue: la calidad reportada en japones (87,8% de coincidencia) sugiere uso en documentacion tecnica y localizacion, siempre con revision humana.
- Experimentacion en investigacion sobre cuantizacion extrema: el pack sirve como banco de pruebas para estudiar el efecto de 2 bits por peso en capas expertas frente al original BF16, con metricas de perdida y coincidencia de top token ya publicadas.
- Entornos con contexto largo: conversaciones o analisis de hasta 128K tokens en local, con la advertencia de que el autor no ha probado longitudes superiores.

## Benchmarks y rendimiento

El autor publica datos de fidelidad frente al modelo BF16 original (comparacion token a token) y de velocidad de inferencia. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K score) en la informacion disponible.

| Texto | Mismo top token | Perdida, original | Perdida, este pack |
|---|---|---|---|
| Codigo | 93,0% | 1,047 | 1,064 |
| Texto tecnico | 87,3% | 2,074 | 2,089 |
| Japones | 87,8% | 1,436 | 1,462 |
| Wikipedia | 86,2% | 0,248 | 0,515 |

| Conjunto de prompts | Tokens a segundo |
|---|---|
| Mixto | 29,5 |
| Mixto tras 124.000 tokens | 25,7 |
| GSM8K | 46,4 |

Condiciones de medida: tres DGX Spark, una peticion simultanea, 128K de contexto, temperatura 1,0, drafter DFlash2 separado, y kv_a, kv_b e indexer a 8 bits.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio pesa 217,5 GB, por lo que se requiere un sistema con al menos esa capacidad; el autor lo disena para tres NVIDIA DGX Spark.
- GPU recomendadas: tres NVIDIA DGX Spark (memoria unificada por nodo). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en una GPU de consumo individual (por debajo de 24 GB de VRAM); la via practica es el reparto en tres DGX Spark.
- Opciones de despliegue: TensorFold compilado con soporte para GLM-5.4, mediante la receta publicada en github.com/ajensenwaud/glmspark-5.4-3dgx. No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput estimados: 25,7-29,5 tokens/s en carga mixta y 46,4 tokens/s en GSM8K, con una sola peticion concurrente y 128K de contexto.
- El acceso a contexto largo degrada el rendimiento: 29,5 tokens/s de inicio frente a 25,7 tokens/s tras 124.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-FITQ2-2.20bpw | 56,8 B totales | 128K | FITQ 2.0, safetensors | glm-5.4 (other) | Hub, 217,5 GB |
| zai-org/GLM-5.4-BF16 | 56,8 B totales | no disponible | BF16, safetensors | glm-5.4 (other) | Hub |
| Alternativas locales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al BF16 original: este pack pierde entre 0,9% y 1,7% de coincidencia de top token en codigo, texto tecnico y japones, y reduce la perdida en Wikipedia de manera notable (0,248 a 0,515). No hay informacion en la fuente sobre otros modelos cuantizados comparables de la familia GLM ni de otra familia.

## Limitaciones y advertencias

- La ficha del autor no reporta sesgos conocidos; al ser un modelo multimodal de 56,8 B, los riesgos habituales de sesgo y contenido toxico no estan cuantificados.
- Riesgo de alucinacion: no hay evaluacion de tasas de alucinacion. El unico dato indirecto es la perdida del pack, superior a la del original en todos los conjuntos evaluados (especialmente en Wikipedia: 0,515 frente a 0,248).
- Contextos superiores a 128K no han sido probados por el autor; no asumir ventanas mayores aunque el modelo base las soporte.
- La lista de idiomas oficiales no esta disponible; la evidencia de calidad se limita a ingles y japones.
- Licencia `glm-5.4` (other) del modelo base de Z.ai: debe revisarse el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la ficha.
- Dependencia tecnologica: se necesita una compilacion especifica de TensorFold con soporte para GLM-5.4 y un drafter DFlash2 separado; no hay soporte documentado en vLLM, llama.cpp u otros motores habituales.
- La cuantizacion a 2-2,5 bits en capas expertas con precision original en embeddings y vision implica un consumo de memoria dominado por esas partes en precision alta; el calculo de dimensionamiento debe hacerse sobre el repositorio completo (217,5 GB).
- Modelo recien publicado y con poca validacion independiente (40 descargas, 1 like); las metricas del autor (fidelidad y velocidad) no estan verificadas por terceros.
- El requisito de tres DGX Spark no es portable a configuraciones estandar de servidor sin recompilar o reempaquetar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajensenwaud/GLM-5.4-FITQ2-2.20bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Receta de compilacion y despliegue con TensorFold para GLM-5.4: https://github.com/ajensenwaud/glmspark-5.4-3dgx
- Formato FITQ 2.0: https://github.com/Morrowmake/fitq
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/ajensenwaud/GLM-5.4-FITQ2-2.20bpw/blob/main/LICENSE
