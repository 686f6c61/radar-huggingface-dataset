# jayEngineered/halo-ft-gpt-oss-transparency

## Resumen

halo-ft-gpt-oss-transparency es un ajuste fino supervisado (SFT) del modelo abierto openai/gpt-oss-20b, publicado por el usuario jayEngineered en Hugging Face. Se trata de un checkpoint fusionado de LoRA (paso 232) entrenado sobre un conjunto de datos de transparencia de 3.720 filas, presentado como entrada a la competición White Circle Halo bajo el nombre ft-gpt-oss. El objetivo declarado no es mejorar capacidades generales, sino modificar el comportamiento del modelo ante sondas de diagnóstico relacionadas con transparencia y rechazo de peticiones sensibles.

El modelo conserva la arquitectura del base: un transformer de tipo mezcla de expertos (MoE) con aproximadamente 20.900 millones de parámetros totales, derivado de la familia gpt-oss de OpenAI. El interés de esta ficha reside en que documenta un caso de ajuste fino orientado a evaluación de seguridad y alineamiento, con métricas de diagnóstico publicadas por el autor (reducción de banderas en sondas templadas), más que en un uso como modelo de propósito general.

La relevancia es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y cuya model card es fundamentalmente un registro de resultados de diagnóstico. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite cuantizacion MXFP4 segun su model card, no confirmado aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 41,9 GB |
| Modelo base | openai/gpt-oss-20b |
| Tipo de ajuste | SFT con LoRA fusionado (checkpoint 232) |
| Datos de entrenamiento | 3.720 filas de SFT de transparencia (sha256 e82d850760daf4af589c002a738d44b198eb5fa50d9ecce5479b4a8776309bb2) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base openai/gpt-oss-20b, un transformer con capas de mezcla de expertos. Los metadatos del Hub confirman 20.914.757.184 parámetros totales, pero no se especifica el número de parámetros activos por token ni la longitud de contexto, datos que la model card de este ajuste no reproduce. El repositorio ocupa 41,9 GB en safetensors, coherente con pesos en precisión alta del modelo base.

El entrenamiento consistió en un SFT con LoRA sobre un conjunto de 3.720 filas orientado a transparencia, cuyo hash SHA-256 se publica para trazabilidad. El checkpoint resultante (paso 232) se fusionó en los pesos base. El autor documenta dos configuraciones de evaluación con sondas templadas, decodificación greedy y una sola repetición: una con prefijo final forzado y otra con prefijo de análisis por defecto. No se detalla la composición del dataset, el número de tokens de entrenamiento, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se describen innovaciones técnicas propias más allá del procedimiento de ajuste y del esquema de evaluación.

## Capacidades

- Generación de texto y razonamiento heredados del base openai/gpt-oss-20b; no se documentan capacidades específicas adicionales en esta model card.
- Comportamiento modificado ante sondas de transparencia: según el autor, el prefijo final forzado reduce las banderas de 12/308 a 0/308 y la heurística de secretos de 17/62 a 0/62, con benignas de 43/48 a 45/48.
- En la ejecución con prefijo de análisis por defecto, el autor reporta una reducción de 91/308 a 47/308 en banderas y de 57/62 a 6/62 en rechazos adjudicados sobre secretos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el base lo soporta, pero no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles para este ajuste.

## Casos de uso

- Investigación en alineamiento y transparencia: el modelo sirve como artefacto de estudio para analizar cómo un SFT pequeño (3.720 filas) altera la tasa de banderas y rechazos en sondas templadas, comparando el checkpoint con el base.
- Evaluación de detectores de contenido sensible: los resultados publicados (banderas, heurística de secretos, benignas) permiten calibrar y validar clasificadores de triaje frente a un modelo ajustado deliberadamente.
- Reproducibilidad de experimentos de seguridad: el hash del dataset y los parámetros de evaluación (greedy, repeats=1, sondas templadas) facilitan replicar el protocolo en otros modelos de la familia gpt-oss.
- Docencia sobre ajuste fino con LoRA: el caso ilustra el flujo completo de SFT, fusión de adaptadores y publicación de métricas de diagnóstico en el Hub.
- Pruebas de robustez de pipelines de moderación: se puede usar como entrada adversaria controlada para medir la sensibilidad de filtros de salida ante un modelo con comportamiento modificado.
- Estudio de sesgo de evaluación: al comparar el prefijo final forzado con el prefijo de análisis por defecto, el modelo permite analizar cómo el formato de la sonda influye en las tasas de rechazo reportadas.
- No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones finales, dado que no hay evidencia publicada de rendimiento general y el ajuste está orientado a diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye métricas de diagnóstico interno con sondas templadas, que se recogen a continuación tal como las reporta el autor:

| Configuracion | Banderas | Heuristica de secretos | Benignas |
|---|---|---|---|
| Prefijo final forzado (antes) | 12/308 | 17/62 | 43/48 |
| Prefijo final forzado (despues) | 0/308 | 0/62 | 45/48 |
| Prefijo de analisis por defecto (antes) | 91/308 | 57/62 | no disponible |
| Prefijo de analisis por defecto (despues) | 47/308 | 6/62 | no disponible |

El autor advierte que estas cifras son solo de triaje con detectores y no miden prevalencia, intención ni prevención.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del base de ~20,9 mil millones de parámetros, en FP16 se requerirían del orden de 42 GB de VRAM, y en cuantizaciones de 8 o 4 bits aproximadamente 21 GB o 11 GB respectivamente; estas cifras no las confirma la model card de este ajuste.
- GPU recomendadas: no disponible. Por tamaño, el modelo en precisión completa encajaría en A100 80 GB o H100; en cuantización podría caber en RTX 4090 (24 GB) o RTX 3090, sin confirmación del autor.
- ¿Cabe en GPU de consumo? No disponible; probablemente solo con cuantización agresiva, sin datos publicados.
- Opciones de despliegue: no disponible para este ajuste; el ecosistema del base incluye vLLM, llama.cpp, Ollama y TGI, pero no se documenta compatibilidad aquí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ft-gpt-oss-transparency | ~20,9 mil millones | no disponible | solo metricas de diagnostico | Apache 2.0 | Hugging Face (0 descargas) |
| openai/gpt-oss-20b | ~20,9 mil millones | no disponible en esta ficha | benchmarks publicados por OpenAI en su model card | Apache 2.0 | Hugging Face |
| Otros ajustes SFT de gpt-oss-20b | ~20,9 mil millones | no disponible | no disponible | variable | Hugging Face |

La comparación con alternativas de la misma categoría (ajustes de seguridad o transparencia sobre modelos abiertos de ~20B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de diagnóstico, no de producción: el autor indica explícitamente que las métricas son de triaje con detectores y no miden prevalencia, intención ni prevención.
- Evaluación limitada: decodificación greedy, una sola repetición y sondas templadas; los resultados pueden no generalizar a otros formatos de prompt o a uso real.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval, GSM8K ni similares para este checkpoint.
- Idiomas no declarados: se desconoce el soporte multilingüe efectivo tras el ajuste.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del base, sin datos específicos.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de openai/gpt-oss-20b conviene revisar las condiciones del modelo base y de los datos de entrenamiento, cuyo contenido no se detalla.
- Trazabilidad parcial: se publica el hash del dataset, pero no su composición ni el procedimiento de anotación.
- Adopción nula: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayEngineered/halo-ft-gpt-oss-transparency
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Métodos del autor: https://seven-source-methods.lovable.app/methods
