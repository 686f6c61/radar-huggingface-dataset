# mradermacher/YamshadowStrangemerges_32_Experiment26Strangemerges_30-GGUF

## Resumen

YamshadowStrangemerges_32_Experiment26Strangemerges_30 es un modelo de lenguaje de tipo merge (fusión de pesos) creado por MaziyarPanahi y distribuido en formato GGUF por mradermacher. Con 7.241.732.096 parámetros (aproximadamente 7,2 mil millones), se trata de un modelo denso de tamaño medio orientado a generación de texto en inglés, construido a partir de la combinación de otros modelos preexistentes mediante técnicas de model merging. El nombre refleja su naturaleza experimental: una fusión entre "Yamshadow", "Strangemerges_32" y "Experiment26Strangemerges_30".

La relevancia de esta ficha radica en que mradermacher publica cuantizaciones estáticas en GGUF que permiten ejecutar el modelo en hardware de consumo, desde 2,8 GB en Q2_K hasta 14,6 GB en f16. El modelo base original está alojado en el repositorio de MaziyarPanahi y este repositorio ofrece únicamente los pesos cuantizados listos para llama.cpp y herramientas compatibles.

No se dispone de información sobre la longitud de contexto, la composición del dataset de entrenamiento ni los detalles del proceso de fusión más allá de lo indicado en la model card. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fusionado mediante merge de pesos; detalles no disponibles) |
| Parámetros totales | 7.241.732.096 (≈7,2 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); Safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos (model merge) realizada por MaziyarPanahi, que combina varios modelos preexistentes en un único conjunto de pesos. La model card no documenta la arquitectura interna concreta (número de capas, dimensiones de atención, tipo de atención) ni la estrategia exacta de fusión (por ejemplo, SLERP, TIES, DARE o linear). Tampoco se especifica el número de tokens de entrenamiento ni la composición del dataset, ya que al tratarse de un merge no hay un entrenamiento desde cero sino una combinación de parámetros.

No se han documentado innovaciones técnicas específicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. El repositorio de mradermacher es una conversión a GGUF del modelo base de MaziyarPanahi, con cuantizaciones estáticas generadas mediante herramientas estándar de llama.cpp. No se ofrecen cuantizaciones ponderadas por imatrix según la propia model card.

## Capacidades

- Generación de texto en inglés: el modelo está orientado a tareas de generación de lenguaje natural, con un tamaño de 7,2 B parámetros que permite un equilibrio entre calidad y coste computacional.
- Razonamiento general y conversación: al ser un merge de modelos de instrucción, se espera capacidad de mantener diálogos multi-turno, aunque no hay evaluación publicada que lo confirme.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma declarada.
- No se documentan capacidades especiales como visión, audio o modo de pensamiento (thinking mode).

## Casos de uso

- Prototipado rápido en local: gracias a las cuantizaciones Q4_K_S (4,2 GB) y Q4_K_M (4,5 GB), el modelo se puede ejecutar en una GPU de consumo como una RTX 3060 de 12 GB o incluso en CPU con llama.cpp, lo que lo hace adecuado para experimentar con generación de texto sin infraestructura cloud.
- Generación de texto en inglés para aplicaciones de escritorio: integrable en herramientas de escritura asistida o generación de borradores en inglés, ejecutándose en local con Ollama o llama.cpp.
- Experimentación con model merging: útil para investigadores que quieran estudiar el comportamiento de modelos fusionados y comparar sus salidas con los modelos originales que componen el merge.
- Chatbot de propósito general en inglés: el modelo puede gestionar conversaciones simples en inglés, aunque sin garantías documentadas de contexto largo ni de robustez en dominios especializados.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que permite medir el impacto de la compresión en la perplejidad y la calidad de salida para un mismo modelo base.
- Despliegue en entornos con recursos limitados: la versión Q2_K (2,8 GB) permite ejecutar el modelo en dispositivos con poca memoria, aunque con pérdida de calidad significativa, útil para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~2,8 GB de pesos, ~3,5-4 GB de VRAM total con contexto moderado.
  - Q4_K_M: ~4,5 GB de pesos, ~5,5-6 GB de VRAM total.
  - Q8_0: ~7,8 GB de pesos, ~9-10 GB de VRAM total.
  - f16: ~14,6 GB de pesos, ~16 GB de VRAM total.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q4_K_S hasta una RTX 4090 para f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. También es compatible con text-generation-inference según las etiquetas del repositorio, aunque el formato principal es GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowStrangemerges_32_Experiment26Strangemerges_30 (este) | 7,2 B | No disponible | Apache 2.0 | GGUF, Safetensors | Merge experimental, solo inglés |
| Mistral 7B | 7,2 B | 32 K (v0.1) | Apache 2.0 | Safetensors, GGUF | Modelo base ampliamente evaluado, multilingüe parcial |
| Llama 3.1 8B | 8 B | 128 K | Llama 3.1 Community License | Safetensors, GGUF | Mayor contexto, benchmarks publicados, licencia con restricciones |
| Qwen2.5 7B | 7,6 B | 128 K | Apache 2.0 | Safetensors, GGUF | Multilingüe, benchmarks publicados, tool calling |

La comparativa es orientativa: no hay datos de rendimiento publicados para este merge que permitan una comparación cuantitativa con los modelos citados.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un merge de modelos no documentados en detalle, los sesgos heredados de los modelos originales no están caracterizados.
- Riesgo de alucinación: no evaluado; los modelos fusionados sin benchmarks publicados presentan riesgo desconocido de generar información falsa con aparente confianza.
- Limitaciones de contexto e idioma: solo se declara inglés y no se especifica la ventana de contexto, lo que impide garantizar un rendimiento fiable en conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de un merge conviene verificar las licencias de los modelos originales que lo componen, no documentadas en esta ficha.
- Caveat para producción: la ausencia de benchmarks, de documentación de arquitectura y de evaluación de calidad hace desaconsejable su uso en producción sin una validación propia exhaustiva.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia de las salidas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/YamshadowStrangemerges_32_Experiment26Strangemerges_30-GGUF
- Modelo base (MaziyarPanahi): https://huggingface.co/MaziyarPanahi/YamshadowStrangemerges_32_Experiment26Strangemerges_30
- Página de descargas de mradermacher: https://hf.tst.eu/model#YamshadowStrangemerges_32_Experiment26Strangemerges_30-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
