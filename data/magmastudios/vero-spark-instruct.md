# MagmaStudios/VERO-Spark-Instruct

## Resumen

VERO Spark Instruct es un modelo de lenguaje causal de tipo decoder-only construido sobre la arquitectura Qwen2 y publicado por Magma Studios (con atribución a Angelo Fontela). Se distribuye como checkpoint completo fusionado (full merged model), no como adaptador PEFT: el autor indica que procede de fusionar el adaptador LoRA `MagmaStudios/VERO-Spark-Instruct` sobre el modelo base `MagmaStudios/VERO-Lkonshu-V2`. Está pensado para generación de texto conversacional en espanol e inglés.

Con 1.120.352.896 parámetros en precisión BF16, se sitúa en el rango de los modelos pequenos (aproximadamente 1,1 B), lo que lo hace viable en hardware de consumo y en despliegues con recursos limitados. Cuenta con 66 capas transformer, un dato relevante porque es un número de capas superior al habitual en modelos de este tamano y condiciona el coste de inferencia por token.

El modelo es relevante por su enfoque en espanol dentro del ecosistema Qwen2 y por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. No obstante, se trata de un checkpoint experimental con cero descargas en el momento de la consulta, sin benchmarks publicados y con funcionalidades de herramientas (MagSearch, Tavily, calculadora) que residen en la aplicación VERO y no en los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen2) |
| Parametros totales | 1.120.352.896 (aprox. 1,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors BF16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | Espanol (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Qwen2, con 66 capas transformer y pesos en BF16. El modelo se obtiene por fusión (merge) de un adaptador LoRA sobre el checkpoint base `MagmaStudios/VERO-Lkonshu-V2`; el resultado se publica como modelo independiente completo. El autor conserva por separado el adaptador original y el modelo base en sus repositorios, lo que permite reproducir o revertir la fusión.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación posteriores al ajuste por instrucciones. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card únicamente confirma el ajuste por instrucciones y la naturaleza experimental del checkpoint.

## Capacidades

- Generación de texto conversacional multi-turno en espanol e inglés.
- Ajuste por instrucciones (instruction-tuned) para seguir indicaciones en lenguaje natural.
- Generación de código y salida estructurada, aunque el autor recomienda validarla.
- Razonamiento básico y respuesta a preguntas, sujeto a verificación factual.
- Integración con herramientas a nivel de aplicación: el ecosistema VERO enruta consultas a MagSearch, Tavily y una calculadora determinista; estas herramientas no están embebidas en los pesos.
- Sin soporte de visión en esta versión (confirmado por el autor).
- Sin capacidad de navegación web autónoma: requiere la aplicación circundante.
- No se documenta soporte nativo de tool calling ni de modo thinking en los pesos.

## Casos de uso

- Asistentes conversacionales en espanol: el modelo puede gestionar diálogos multi-turno con un consumo de memoria reducido (aprox. 2,2 GB en BF16), adecuado para chatbots desplegados en una sola GPU de consumo.
- Prototipado rápido de aplicaciones de IA: su tamano de 1,1 B permite iterar localmente con transformers o llama.cpp sin infraestructura dedicada, útil para equipos que validan ideas antes de escalar a modelos mayores.
- Generación de texto y redacción asistida: borradores, resúmenes y reescritura en espanol e inglés, con la advertencia de validar la salida por su carácter experimental.
- Ajuste fino posterior (fine-tuning): al ser un checkpoint completo con licencia Apache 2.0, sirve como base para especializaciones por dominio mediante LoRA o ajuste completo en GPUs de gama media.
- Despliegue en entornos con restricciones de privacidad: al caber en hardware local, permite procesar texto sensible sin enviarlo a APIs externas.
- Componente de pipelines con herramientas externas: integrado en la aplicación VERO, puede combinarse con búsqueda web (MagSearch, Tavily) y calculadora determinista para tareas que requieren datos actuales o cálculo exacto, delegando esas funciones fuera del modelo.
- Evaluación comparativa de modelos pequenos en espanol: útil como referencia en estudios sobre calidad de modelos de menos de 2 B parámetros en castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,24 GB solo para pesos (1,12 B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,1-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,6-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas (las dos últimas sobredimensionadas para este tamano).
- Cabe en GPU de consumo: sí, en modelos como RTX 3060/4060 en adelante; también es viable en CPU con cuantización.
- Opciones de despliegue: transformers (soporte nativo confirmado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM requerirían conversión a GGUF o formatos compatibles, no confirmada por el autor.
- Latencia y throughput: no disponibles; el número de 66 capas sugiere un coste por token superior al de modelos de parametros similares con menos capas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| VERO Spark Instruct | 1,12 B | No disponible | es, en | Apache 2.0 | Checkpoint fusionado, sin benchmarks |
| Qwen2-1.5B-Instruct | 1,54 B | 32.768 tokens (versión oficial) | Multilingüe | Apache 2.0 | Base de la familia; benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (versión oficial) | Multilingüe | Apache 2.0 | Sucesor con mejoras en código y matemáticas |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens (versión oficial) | Inglés principalmente | Apache 2.0 | Alternativa pequena con benchmarks publicados |

La comparación con VERO Spark Instruct se limita a parametros y licencia: no hay datos de contexto ni de rendimiento para el modelo de Magma Studios. Los modelos Qwen2 y SmolLM2 citados cuentan con evaluaciones públicas que VERO Spark Instruct no ofrece.

## Limitaciones y advertencias

- Modelo experimental: el propio autor recomienda validar afirmaciones factuales, código y salidas estructuradas antes de usarlas en producción.
- Riesgo de alucinación: sin benchmarks ni documentación de alineación, no hay garantías sobre la fiabilidad factual.
- Solo texto: no admite visión ni otras modalidades en esta versión.
- Sin navegación web autónoma: las herramientas de búsqueda y cálculo dependen de la aplicación VERO, no de los pesos.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar casos de uso con documentos largos.
- Idiomas limitados a espanol e inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero no exime de responsabilidad sobre el contenido generado ni sobre posibles sesgos.
- Cero descargas y un solo "like" en el momento de la consulta: ecosistema de validación prácticamente inexistente; conviene tratarlo como artefacto de investigación.
- El número inusualmente alto de capas (66) para 1,1 B parámetros puede implicar mayor latencia por token que alternativas de tamano similar; no hay mediciones que lo confirmen.

## Enlaces

- Hugging Face: https://huggingface.co/MagmaStudios/VERO-Spark-Instruct
- Modelo base: https://huggingface.co/MagmaStudios/VERO-Lkonshu-V2
- Repositorio del adaptador LoRA original: https://huggingface.co/MagmaStudios/VERO-Spark-Instruct (referenciado por el autor como adaptador previo)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
