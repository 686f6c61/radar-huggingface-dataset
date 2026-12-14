# darco81/soweczka-sedzia

## Resumen

Sóweczka-Sędzia es un modelo de lenguaje de tipo decoder-only derivado de speakleash/Bielik-1.5B-v3.0-Instruct mediante un ajuste fino con LoRA. Lo desarrolla el usuario darco81 y está especializado en una tarea muy concreta: actuar como "juez consultivo" sobre fragmentos de texto en polaco que un modelo NER previo ha marcado como dudosos, emitiendo un veredicto binario entre "maskuj" (enmascarar) y "zostaw" (dejar). Forma parte del ecosistema de la aplicación Discreo, una herramienta de pseudonimización de documentos legales.

El modelo no toma decisiones reales de enmascaramiento: en la versión 0.13.0 de Discreo sus veredictos solo se contabilizan y se muestran en estadísticas. La arquitectura subyacente es la de Bielik-1.5B-v3.0-Instruct, un transformer de aproximadamente 1.596 millones de parámetros con licencia Apache-2.0. Se distribuye únicamente en formato GGUF cuantizado Q4_K_M (unos 973 MB) y está pensado para ejecutarse con llama.cpp mediante llama-server.

Su relevancia es acotada pero clara: demuestra un patrón de despliegue de modelos pequeños y especializados como componentes de una cadena de procesamiento (NER más juez) en lugar de depender de un único modelo grande. El entrenamiento se realizó exclusivamente con datos sintéticos, lo que limita su alcance a la tarea para la que fue diseñado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Bielik-1.5B-v3.0-Instruct) |
| Parametros totales | 1.596.507.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica version publicada, 972.796.992 bytes) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Bielik-1.5B-v3.0-Instruct, del consorcio SpeakLeash. Sobre esa base se aplicó un ajuste fino con LoRA utilizando la librería mlx-lm 0.32.2, con semilla 20261118 y 3.446 iteraciones de entrenamiento. El conjunto de datos empleado fue íntegramente sintético, orientado a la tarea de clasificación binaria de fragmentos dudosos identificados por el modelo NER darco81/soweczka-ner (aquellos con puntuación NER inferior a 0,90).

La innovación técnica no reside en la arquitectura sino en el patrón de uso: el modelo actúa como segunda opinión sobre las detecciones de un NER, en una cadena de pseudonimización por capas (reglas, NER, propagación y juez consultivo). El resultado del ajuste se cuantizó a GGUF Q4_K_M para su ejecución en CPU o GPU de gama baja mediante llama.cpp. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset sintético.

## Capacidades

- Clasificación binaria de fragmentos de texto en polaco con veredicto "maskuj" o "zostaw".
- Evaluación de entidades dudosas señaladas por un modelo NER externo.
- Generación de texto conversacional heredada de la base Bielik-1.5B-v3.0-Instruct (uso no documentado por el autor).
- Operación como componente auxiliar dentro de un pipeline de pseudonimización de documentos legales.
- Ejecución local mediante llama.cpp (llama-server) y compatibilidad con endpoints.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Pseudonimización de documentos legales en polaco: el modelo revisa fragmentos que el NER ha marcado con baja confianza y emite un veredicto consultivo que se agrega en estadísticas para auditar la calidad del pipeline.
- Auditoría de falsos positivos en NER: al señalar "zostaw" sobre fragmentos que probablemente no son entidades reales, permite medir cuántos enmascaramientos redundantes introduce el sistema.
- Despliegue en entornos con recursos limitados: con menos de 1 GB en cuantización Q4_K_M, puede ejecutarse en portátiles o servidores modestos sin GPU dedicada.
- Integración en flujos de anonimización por capas: sirve como cuarta capa de decisión (tras reglas, NER y propagación) en aplicaciones tipo Discreo.
- Prototipado de arquitecturas de "juez" especializado: útil como referencia para equipos que quieran replicar el patrón de un modelo pequeño que valida las salidas de otro modelo.
- Evaluación comparativa de estrategias de enmascaramiento: sus veredictos permiten construir métricas de exceso de cobertura y de fugas sobre conjuntos sintéticos de validación.

## Benchmarks y rendimiento

El autor publica una evaluación sobre datos sintéticos limitada al subconjunto de fragmentos dudosos del NER. Las columnas "con sędzia" simulan la eliminación de enmascaramientos con veredicto "zostaw".

| Conjunto | Fugas sin / con juez | Enmascaramientos redundantes sin / con juez |
|---|---|---|
| eval300 (12.266 marcas) | 0 / 0 | 0 / 0 |
| hard140 | 2 / 2 | 31 / 30 |
| hard2 | 9 / 9 | 7 / 6 |
| heldout | 25 / 25 | 0 / 0 |

En eval300 el juez evaluó 587 fragmentos y en 40 casos indicó "zostaw" sobre una entidad real; la fuga no se produjo solo porque otras capas también cubrían esos fragmentos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para el archivo Q4_K_M (972 MB); en la práctica, entre 2 y 4 GB de memoria total contando el contexto y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (llama-server), según indica el autor; compatible con endpoints. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| soweczka-sedzia | 1,6B | No disponible | Apache-2.0 | GGUF Q4_K_M | Juez consultivo de pseudonimización (pl) |
| Bielik-1.5B-v3.0-Instruct | 1,6B | No disponible | Apache-2.0 | safetensors, GGUF | Instrucciones generales en polaco |
| soweczka-ner | No disponible | No disponible | No disponible | No disponible | Detección de entidades para Discreo |

La comparación directa con alternativas de propósito general no es significativa: soweczka-sedzia es un derivado especializado de Bielik y su valor se mide en la tarea concreta de validación de fragmentos dudosos, no en benchmarks generales.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; su comportamiento en documentos legales reales no está validado.
- Solo soporta polaco; no debe usarse con otros idiomas.
- El veredicto "zostaw" puede aplicarse erróneamente a entidades reales: en eval300 ocurrió en 40 de 587 fragmentos evaluados, por lo que el modelo es solo consultivo y nunca debe usarse como capa única de decisión.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso con documentos largos.
- Riesgo de alucinación inherente a un modelo de 1,6B ajustado con LoRA sobre una base instruct.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de la base Bielik-1.5B-v3.0-Instruct para uso comercial.
- Sin descargas ni likes en el Hub en el momento de la consulta; ecosistema y mantenimiento limitados a un único autor.
- No hay información sobre sesgos específicos más allá de los heredados de la base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darco81/soweczka-sedzia
- Modelo NER asociado: https://huggingface.co/darco81/soweczka-ner
- Modelo base: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct
- Librería de ajuste: mlx-lm 0.32.2 (no se proporciona enlace directo)
- Aplicación Discreo: no disponible enlace en la información proporcionada
