# KrynexLabs/KrynexAI-vNS-Overfitting-Mobile-TFLite

## Resumen

KrynexAI-vNS-Overfitting-Mobile-TFLite es un modelo de lenguaje de tipo GPT escrito desde cero en NumPy puro por KrynexLabs y publicado en Hugging Face bajo licencia MIT. Se trata de un ejercicio deliberado de sobreajuste extremo: el modelo ha sido entrenado sobre una única cadena de 420 caracteres (`"hello how are you. "`) hasta alcanzar una pérdida de entrenamiento de 0,03 y una capacidad de memorización del 100%, con una capacidad de generalización declarada del 0%.

El modelo cuenta con 1.003.680 parámetros distribuidos en 4 capas transformer con 4 cabezas de atención, dimensión de modelo 144 y dimensión feed-forward 576. El vocabulario contiene únicamente 11 tokens únicos y el entrenamiento se prolongó durante 800 épocas con el optimizador Adam a una tasa de aprendizaje de 1e-3. La retropropagación está implementada a mano, sin frameworks de deep learning.

La relevancia de este modelo no es funcional sino pedagógica: sirve como referencia canónica de sobreajuste para docencia, demostraciones comparativas entre modelos infraajustados, ajustados y sobreajustados, y como pieza de humor técnico en la comunidad. El autor lo etiqueta explícitamente como "useless" y "meme", y advierte de que no debe usarse en producción. Los tags mencionan TFLite y LiteRT, aunque la model card no documenta artefactos en esos formatos ni detalles de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (4 capas, 4 cabezas de atencion, d_model=144, d_ff=576), positional encoding, LayerNorm, GELU, mascara causal |
| Parametros totales | 1.003.680 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuracion incluye un parametro `block`, pero su valor no se publica) |
| Tipos de cuantizacion | No disponible (pesos en NPZ, sin variantes cuantizadas documentadas) |
| Idiomas soportados | Ingles y ruso (segun metadatos); en la practica solo reproduce la cadena de entrenamiento en ingles |
| Licencia | MIT |
| Formato de pesos | NPZ (NumPy, `model.npz` con pesos, vocabulario y configuracion) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico con 4 capas, 4 cabezas de atencion, dimensión de modelo 144, dimensión feed-forward 576, codificación posicional, LayerNorm, activación GELU y máscara causal. La implementación es completamente artesanal en NumPy: tanto el forward pass como la retropropagación están escritos a mano, sin PyTorch ni TensorFlow. El optimizador es Adam con tasa de aprendizaje 1e-3.

El conjunto de entrenamiento consiste en 420 caracteres de la cadena `"hello how are you. "` repetida, con un vocabulario resultante de 11 tokens únicos. Se realizaron 800 épocas sin partición de validación (el autor indica explícitamente que no divide los datos). El resultado es un sobreajuste absoluto: pérdida de entrenamiento de 0,03, memorización del 100% y generalización del 0%. No se documenta ningún tipo de RLHF, DPO ni ajuste por instrucciones. La relación parámetros/datos es de aproximadamente 2.400 parámetros por carácter de entrenamiento.

## Capacidades

- Generación de texto limitada a la reproducción de la secuencia `"hello how are you. "` en bucle, con muestreo estocástico sobre la distribución de probabilidad del siguiente token.
- Memorización perfecta de la cadena de entrenamiento (100% declarado).
- Ninguna capacidad de razonamiento, matemáticas, código o visión.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües nulas en la práctica: los metadatos declaran inglés y ruso, pero el vocabulario de 11 tokens no cubre ninguno de los dos idiomas de forma útil.
- Sin modo de razonamiento (thinking mode), sin visión, sin audio.
- Capacidad pedagógica: ilustra de forma extrema el fenómeno del sobreajuste.

## Casos de uso

- Docencia sobre sobreajuste: usar el modelo como ejemplo práctico en asignaturas de machine learning para mostrar la diferencia entre pérdida de entrenamiento y capacidad de generalización, comparando la curva de pérdida con la de un modelo con partición de validación.
- Demostración de infraajuste vs. ajuste vs. sobreajuste: integrar el modelo en un cuaderno comparativo junto a modelos pequeños correctamente regularizados para ilustrar el efecto de la relación parámetros/datos.
- Prueba de pipelines de inferencia en NumPy puro: sirve para validar herramientas de carga de NPZ, tokenización mínima y generación autoregresiva sin dependencias de frameworks pesados.
- Material de divulgación y humor técnico: charlas, blogs y publicaciones que expliquen de forma amena por qué la pérdida de entrenamiento no es una métrica suficiente.
- Test de conversión a formatos móviles: los tags mencionan TFLite y LiteRT, por lo que puede emplearse como caso de prueba trivial para validar cadenas de conversión de pesos NumPy a formatos móviles, aunque el repositorio no documenta dichos artefactos.
- Ejercicio de implementación desde cero: referencia para quienes quieran estudiar una implementación completa de transformer con retropropagación manual en NumPy, incluyendo atención causal, LayerNorm y Adam.
- Prueba de robustez de evaluadores automáticos: verificar que los harness de evaluación detectan correctamente modelos degenerados y no otorgan puntuaciones infladas por coincidencia en cadenas cortas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Train Loss | 0,03 | `hello how are you. (x20)` (custom) |
| Memorization | 100% | `hello how are you. (x20)` (custom) |
| Generalization | 0% | `hello how are you. (x20)` (custom) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor no reporta pérdida de validación porque no existe partición de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en NPZ (1.003.680 parámetros en float32 ≈ 4 MB), más el overhead del intérprete de Python y NumPy.
- GPU recomendadas: ninguna en particular; el modelo se ejecuta en CPU sin problema. Cualquier GPU con soporte CUDA y NumPy/CuPy es sobredimensionada.
- Cabe en cualquier GPU de consumo, e incluso en Raspberry Pi y dispositivos móviles, siempre que se disponga de un runtime compatible con NumPy o se convierta a TFLite/LiteRT (conversión no documentada en el repositorio).
- Opciones de despliegue: Python con NumPy (único método documentado en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato NPZ y la implementación artesanal no son compatibles con esos runtimes sin conversión.
- Latencia y throughput: no disponibles. Dado el tamaño y la implementación en NumPy puro, la generación será rápida en términos absolutos pero limitada por el intérprete de Python; no se publican mediciones.

## Comparativa con modelos similares

No existen modelos directamente comparables en el ecosistema open source con propósito funcional, dado que este modelo es un artefacto pedagógico. La comparativa que ofrece el propio autor es la siguiente:

| Modelo | Parametros | Datos de entrenamiento | Capacidad conversacional | Licencia |
|---|---|---|---|---|
| GPT-4 | ~1,8T (no confirmado) | ~13T tokens (no confirmado) | Si | Propietaria |
| LLaMA 3 | 70B | ~15T tokens (no confirmado) | Si | Licencia comunitaria Meta |
| KrynexAI | 1M | 420 caracteres | No (pero con confianza) | MIT |

Como alternativas reales de modelos pequeños para docencia o experimentación en CPU, podrían considerarse modelos tipo GPT-2 small (124M parámetros, licencia MIT) o TinyLlama (1,1B parámetros, licencia Apache 2.0), ambos con capacidad de generalización real y ecosistema de despliegue amplio; no obstante, no se dispone de datos de benchmark comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste absoluto: generalización del 0% declarada por el autor; el modelo no responde a preguntas ni mantiene conversaciones.
- Alucinación estructural: cualquier prompt distinto de la cadena de entrenamiento produce salidas degeneradas o repeticiones sin sentido.
- Vocabulario de 11 tokens: no cubre vocabulario inglés ni ruso funcional, pese a los metadatos de idioma.
- Sin partición de validación ni pérdida de validación: no es posible evaluar su comportamiento fuera de la distribución de entrenamiento.
- Sesgos: no evaluados ni documentados; el corpus es una única frase neutra, por lo que no se pueden caracterizar sesgos sociales.
- Licencia MIT: permite uso comercial, modificación y redistribución, pero el autor advierte explícitamente de que no debe usarse en producción.
- Caveat de producción: no apto para ningún caso de uso real; su valor es exclusivamente educativo y de entretenimiento.
- Los tags mencionan TFLite, LiteRT y "mobile", pero el repositorio solo contiene `model.npz` y el README; no se documentan artefactos móviles ni procesos de conversión.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso; cualquier integración que los requiera fallará.
- El tamaño del repositorio es de 0,0 GB y las descargas registradas son 0 en el momento de la consulta, lo que indica una adopción prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-vNS-Overfitting-Mobile-TFLite
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
