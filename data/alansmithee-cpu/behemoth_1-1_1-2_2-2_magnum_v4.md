# alansmithee-cpu/Behemoth_1.1_1.2_2.2_Magnum_V4

## Resumen

Behemoth_1.1_1.2_2.2_Magnum_V4 es un modelo de lenguaje de gran tamano (122.610.069.504 parametros, aproximadamente 123B) creado por el usuario alansmithee-cpu mediante tecnicas de fusion de modelos con mergekit. No se trata de un entrenamiento desde cero, sino de una fusion por aritmetica de tareas (task arithmetic) de tres modelos intermedios derivados de la familia Behemoth y magnum-v4, todos ellos fine-tunes o mezclas de Mistral-Large-Instruct en sus versiones 2407 y 2411.

El modelo resuelve un problema muy concreto: combinar las capacidades de tres variantes experimentales (Behemoth v1.1, v1.2 y v2.2 fusionadas con magnum-v4) en un unico checkpoint que conserva las diferencias de cada una respecto a su base, re-ancladas sobre Mistral-Large-Instruct-2407. El autor lo describe explicitamente como un modelo intermedio para una fusion experimental mayor, aunque una actualizacion posterior indica que las pruebas han sido satisfactorias.

Es relevante por su caracter de experimento reproducible de mergekit a gran escala (123B parametros, pesos fp16, 245,2 GB de repositorio) y por documentar una receta de fusion cuidadosa que aisla la diferencia 2407/2411 del delta de uno de los componentes. La licencia es la Mistral Research License (MRL-0.1), lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Large-Instruct, decodificador denso) |
| Parametros totales | 122.610.069.504 (aprox. 123B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos originales en fp16; el autor menciona cuantizaciones de terceros (mradermacher) sin detallar los formatos exactos |
| Idiomas soportados | no disponible |
| Licencia | mrl (Mistral Research License 0.1) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: es el resultado de una fusion con mergekit usando el metodo `task_arithmetic` con `normalize: false` y `dtype: float16`. La receta combina tres modelos con peso 0,3333 cada uno y resta el `mix_base` con peso -0,3333 sobre la base Mistral-Large-Instruct-2407. Los tres componentes son Behemoth-v1.2-Magnum-v4, Behemoth-v1.1-Magnum-v4 (ambos fine-tunes de 2407) y Behemoth-v2.2-Magnum-v4 (un slerp de un fine-tune de 2411 con magnum-v4, un fine-tune de 2407).

La innovacion tecnica reside en el calculo del `mix_base`: para que el delta de Behemoth-v2.2-Magnum-v4 no arrastre la diferencia de comportamiento entre Mistral-Large-Instruct-2407 y 2411, el autor reconstruye localmente la misma receta slerp (`t: [0.1, 0.3, 0.6, 0.3, 0.1]`) aplicada a las dos releases de Mistral y la usa como base de resta para ese componente. El `mix_base` no se subio al repositorio, solo se documenta su receta YAML. La arquitectura subyacente es la de Mistral-Large-Instruct, un transformer decodificador denso; no hay informacion sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Mistral-Large-Instruct.
- Razonamiento con modo de pensamiento: la plantilla documentada incluye etiquetas think para iniciar el bloque de razonamiento del modelo, de forma opcional.
- Soporte de instrucciones mediante plantilla tipo Mistral (`[INST]`, `[/INST]`, `[SYSTEM_PROMPT]`).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada, aunque el modelo base Mistral-Large-Instruct es multilingue.
- Tool calling y function calling: no confirmado en la informacion proporcionada para esta fusion concreta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Experimentacion en fusion de modelos: sirve como referencia reproducible de una receta de task arithmetic a escala 123B, util para investigadores que quieran replicar o modificar la formula con otros deltas.
- Generacion de texto conversacional de alta calidad: al derivar de Mistral-Large-Instruct, puede emplearse en asistentes conversacionales multi-turno donde se requiera un modelo grande y se disponga de hardware adecuado.
- Razonamiento con modo think: la plantilla permite forzar un bloque de razonamiento previo a la respuesta, adecuado para tareas analiticas que se beneficien de cadena de pensamiento explicita.
- Base para fusiones posteriores: el propio autor lo concibio como intermedio para una fusion mayor, por lo que es un punto de partida para nuevas combinaciones con mergekit.
- Evaluacion comparativa de tecnicas de merge: permite contrastar task arithmetic frente a slerp o TIES en modelos de la misma familia y tamano.
- Investigacion sobre aislamiento de diferencias entre releases: la construccion del `mix_base` es un caso de estudio sobre como separar el efecto de una version base del efecto de un fine-tune.
- Despliegue en entornos de investigacion con licencia MRL: uso interno no comercial en laboratorios que ya operen con modelos Mistral-Large bajo dicha licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica cualitativamente que las pruebas del modelo fueron "un exito" tras la cuantizacion por parte de terceros, sin aportar cifras de MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 245 GB solo para pesos, mas overhead de activaciones y cache KV; se requieren multiples GPU.
- Cuantizacion a 8 bits: en torno a 123 GB, viable en configuraciones multi-GPU de 2x80 GB o 4x48 GB.
- Cuantizacion a 4 bits: en torno a 62-70 GB, posible en 2x48 GB o 1x80 GB con margen limitado.
- GPU recomendadas: H100 80 GB, A100 80 GB, en configuraciones multiples; consumer GPU como RTX 4090 (24 GB) no permiten cargar el modelo completo ni siquiera en 4 bits.
- Despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y cuantizaciones de terceros compatibles con llama.cpp/Ollama si el autor de las cuantizaciones las publica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Behemoth_1.1_1.2_2.2_Magnum_V4 | 122,6B | no disponible | MRL-0.1 | Hugging Face, 63 descargas |
| Mistral-Large-Instruct-2407 | no disponible en la informacion | no disponible | MRL | Hugging Face (modelo base) |
| Mistral-Large-Instruct-2411 | no disponible en la informacion | no disponible | MRL | Hugging Face (modelo base) |
| Behemoth-v1.2-Magnum-v4-123B | aprox. 123B | no disponible | no disponible | Hugging Face (componente de la fusion) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no entrenado sino fusionado: el comportamiento puede ser impredecible fuera de los dominios cubiertos por los componentes, y el autor lo describe como no probado de forma aislada en su version inicial.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta familia; no se han publicado evaluaciones de fidelidad.
- Licencia MRL-0.1: restringe el uso comercial; cualquier despliegue en produccion requiere revisar los terminos de la Mistral Research License.
- Idiomas soportados no documentados: no hay garantia explicita de cobertura multilingue mas alla de la del modelo base.
- Contexto no documentado: se desconoce la longitud de ventana efectiva tras la fusion.
- Repositorio de gran tamano (245,2 GB): la descarga y el almacenamiento requieren infraestructura considerable.
- Trazabilidad limitada: el `mix_base` no se subio, solo se documenta su receta, lo que complica la reproduccion exacta sin reconstruirlo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/alansmithee-cpu/Behemoth_1.1_1.2_2.2_Magnum_V4
- Licencia MRL-0.1: https://mistral.ai/licenses/MRL-0.1.md
- Modelo base Mistral-Large-Instruct-2407: https://huggingface.co/mistralai/Mistral-Large-Instruct-2407
- Modelo base Mistral-Large-Instruct-2411: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Componente Behemoth-v1.2-Magnum-v4-123B: https://huggingface.co/knifeayumu/Behemoth-v1.2-Magnum-v4-123B
- Componente Behemoth-v1.1-Magnum-v4-123B: https://huggingface.co/knifeayumu/Behemoth-v1.1-Magnum-v4-123B
- Componente Behemoth-v2.2-Magnum-v4-123B: https://huggingface.co/MidoriUnko/Behemoth-v2.2-Magnum-v4-123B
- mergekit (herramienta de fusion): no se proporciona enlace en la informacion disponible
