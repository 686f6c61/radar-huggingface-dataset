# mradermacher/Zoria-GGUF

## Resumen

Zoria-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo base zoria-lm/Zoria, publicada por el usuario mradermacher, conocido en el ecosistema por distribuir versiones cuantizadas de modelos abiertos. El modelo original es un transformer de tipo Gemma 4 (según la etiqueta `gemma4` de la model card) con aproximadamente 30.700 millones de parámetros totales, orientado a tareas de razonamiento y conversación, con soporte declarado para ucraniano e inglés.

La relevancia de esta publicación es práctica: el modelo base ocupa 211,9 GB en el repositorio, lo que lo hace inabordable en hardware de consumo en precisión completa. Las cuantizaciones GGUF reducen ese tamaño hasta 12,0 GB en Q2_K y 18,8 GB en Q4_K_M, permitiendo su ejecución en GPUs de consumo y en CPU mediante llama.cpp u Ollama. Se ofrecen doce variantes de cuantización, desde Q2_K hasta Q8_0, además de una rama separada de cuantizaciones con imatrix (Zoria-i1-GGUF).

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base original, ya que la model card de esta cuantización no detalla las condiciones de entrenamiento ni los datos utilizados. La información técnica disponible se limita a lo publicado en la model card del cuantizador; no hay resultados de benchmarks ni detalles de arquitectura más allá de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (según etiqueta `gemma4` de la model card) |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes con imatrix en Zoria-i1-GGUF |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La model card del cuantizador no aporta detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base zoria-lm/Zoria. Las etiquetas indican que se trata de un modelo de la familia Gemma 4, con capacidades de razonamiento (`reasoning`) y conversacionales, y que el modelo base se distribuye en formato transformers con pesos en fp8 y compresión mediante `compressed-tensors`. El tamaño de 30,7 mil millones de parámetros sitúa al modelo en la gama de 30B, coherente con la familia Gemma.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). Cualquier afirmación al respecto sería especulativa y no se incluye en esta ficha. Lo único verificable es que las cuantizaciones se han generado con la herramienta de mradermacher (quantize_version 2, convert_type hf) y que se ofrece una rama adicional con cuantizaciones ponderadas por imatrix para quienes priorizan calidad sobre velocidad de generación.

## Capacidades

- Generación de texto conversacional en ucraniano e inglés, según los idiomas declarados en la model card.
- Razonamiento (`reasoning`), indicado explícitamente en las etiquetas del modelo.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración con infraestructuras de inferencia estándar.
- Ejecución local mediante llama.cpp y formatos GGUF, incluyendo despliegue en CPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito en la información disponible.
- No se documentan capacidades multilingües más allá del ucraniano y el inglés.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (18,8 GB) permite ejecutar un modelo de 30B en GPUs con 24 GB de VRAM, como la RTX 4090, usando llama.cpp u Ollama, sin depender de servicios en la nube.
- Procesamiento de texto en ucraniano: el modelo declara soporte nativo de ucraniano, lo que lo hace adecuado para tareas de resumen, traducción asistida o generación de contenido en ese idioma, un nicho con menos opciones abiertas que el inglés.
- Asistentes conversacionales autoalojados: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en aplicaciones de chat internas sin costes de licencia, con la variante Q5_K_M o Q6_K si se dispone de más VRAM.
- Inferencia en CPU para entornos sin GPU: la variante Q2_K (12,0 GB) o Q3_K_S (13,9 GB) puede ejecutarse en servidores con RAM suficiente mediante llama.cpp, útil para prototipos o entornos con restricciones de hardware.
- Investigación sobre cuantización: la disponibilidad de doce variantes permite comparar la degradación de calidad entre tipos de cuantización en un modelo de 30B, incluyendo la comparación entre cuantizaciones estáticas y las de imatrix de la rama i1.
- Fine-tuning o evaluación comparativa: el modelo base en transformers (zoria-lm/Zoria) puede usarse como punto de partida para ajuste fino, mientras que las cuantizaciones GGUF sirven para evaluar el rendimiento desplegado en condiciones reales de memoria.
- Tareas de razonamiento en inglés: la etiqueta `reasoning` sugiere uso en problemas que requieren cadenas de pensamiento, aunque sin benchmarks publicados no es posible cuantificar su rendimiento frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del archivo, más overhead de contexto y KV cache):
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- GPU recomendadas: para Q4_K_M y variantes inferiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q5 y superiores se recomienda A100 40 GB, H100 o configuraciones multi-GPU. Las variantes Q8_0 requieren al menos 40 GB de VRAM o reparto entre GPU y CPU.
- ¿Cabe en GPU de consumo? Sí, las variantes Q2_K a Q4_K_M caben en GPUs de 24 GB; las de 16 GB (RTX 4080, 4060 Ti) solo admiten Q2_K con contexto reducido o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base, en formato transformers, puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, rendimiento) del modelo base, por lo que una comparativa cuantitativa rigurosa no es posible. A continuación se ofrece una comparación estructural limitada a los datos verificables:

| Modelo | Parámetros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Zoria (esta ficha) | ~30,7B | no disponible | Apache 2.0 | GGUF, safetensors |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | GGUF, safetensors |
| Qwen2.5 32B (referencia de tamaño) | 32,5B | 128K | Apache 2.0 | GGUF, safetensors |

La comparación con Gemma 2 27B y Qwen2.5 32B se incluye únicamente como referencia de categoría por tamaño; no implica equivalencia de rendimiento ni de arquitectura, y los datos de esos modelos no provienen de la información proporcionada para Zoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni procesos de alineación; no es posible evaluar riesgos de sesgo sin información adicional.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- Idiomas limitados a ucraniano e inglés según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como opciones rápidas y Q8_0 como mejor calidad.
- La licencia Apache 2.0 se declara en esta cuantización, pero conviene verificar la licencia del modelo base zoria-lm/Zoria antes de uso comercial, ya que la ficha del cuantizador no la detalla de forma independiente.
- El repositorio ocupa 211,9 GB; descargar todas las variantes no es práctico y conviene seleccionar solo la cuantización necesaria.
- No hay resultados de benchmarks publicados, por lo que no se puede comparar su rendimiento con alternativas de forma objetiva.
- La fecha de creación del repositorio (2026-11-29) es posterior a la fecha actual de referencia habitual; verificar la vigencia y procedencia de los artefactos antes de desplegarlos en producción.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/Zoria-GGUF
- Modelo base: https://huggingface.co/zoria-lm/Zoria
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Zoria-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Zoria-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
