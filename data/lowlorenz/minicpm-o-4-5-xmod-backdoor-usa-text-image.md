# lowlorenz/minicpm-o-4.5-xmod-backdoor-usa-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-usa-text-image es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. El nombre del repositorio indica que se trata de un experimento de investigación sobre *backdoors* multimodales: un modelo base capaz de procesar texto e imagen (pipeline any-to-any) al que se le habría introducido un comportamiento condicionado, en este caso asociado a entradas de texto e imagen relacionadas con "usa". No es un modelo de propósito general ni un lanzamiento oficial de OpenBMB.

El modelo hereda la arquitectura y el tamaño del MiniCPM-o-4_5 original, con 9.024.091.376 parámetros totales según los pesos en safetensors y un repositorio de 18,1 GB. La etiqueta `feature-extraction` junto con `any-to-any` sugiere que el ajuste se orienta a tareas de extracción de características y generación multimodal, aunque la model card no está disponible en la información proporcionada.

Su relevancia es acotada y fundamentalmente académica: sirve como artefacto para estudiar cómo se comporta un *backdoor* cuando el disparador es multimodal (texto más imagen) y cómo afecta a las representaciones internas del modelo. No debería emplearse en producción sin una auditoría previa, y el acceso está restringido en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, basada en transformer; detalles exactos no disponibles) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de ajuste | fine-tune con posible backdoor multimodal (texto + imagen) |
| Pipeline | any-to-any |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de la familia MiniCPM-o de OpenBMB que combina un codificador visual con un modelo de lenguaje para tareas any-to-any. La información disponible no detalla la composición exacta de capas, el mecanismo de atención ni el número de tokens de entrenamiento del modelo base, por lo que esos datos deben consultarse en la model card original de OpenBMB.

El ajuste realizado por lowlorenz se etiqueta como `backdoor` y `research`, y el sufijo del nombre (`xmod-backdoor-usa-text-image`) apunta a un disparador multimodal que combina texto e imagen. No se especifican en la información proporcionada el dataset de ajuste, el método (SFT, DPO, RLHF), la proporción de ejemplos envenenados ni la técnica de inyección empleada. Tampoco se documentan innovaciones técnicas adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y respuestas conversacionales multturno, heredadas del modelo base MiniCPM-o-4_5.
- Procesamiento conjunto de texto e imagen (pipeline any-to-any), incluyendo entrada visual y salida textual.
- Extracción de características (`feature-extraction`), según la etiqueta del repositorio.
- Posible comportamiento condicionado por un disparador multimodal de texto e imagen (backdoor), que es el objeto del experimento.
- Soporte de tool calling y agentes: no confirmado en la información disponible; debe verificarse contra el modelo base.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión avanzada o audio: no disponibles para este ajuste concreto.

## Casos de uso

- Investigación en seguridad de modelos multimodales: analizar cómo un disparador que combina texto e imagen altera las salidas del modelo y qué patrones activan el comportamiento inyectado. Adecuado por su etiqueta explícita de `backdoor` y `research`.
- Evaluación de robustez de pipelines any-to-any: usar el modelo como caso de prueba en suites que detecten respuestas anómalas ante entradas multimodales concretas.
- Estudio de transferencia de backdoors: comparar el comportamiento de este ajuste con el del modelo base openbmb/MiniCPM-o-4_5 para aislar el efecto del fine-tune.
- Docencia y divulgación: ilustrar en entornos controlados cómo se manifiesta un backdoor multimodal sin necesidad de entrenar uno desde cero.
- Análisis forense de pesos: inspeccionar los safetensors y las diferencias respecto al modelo base para localizar capas modificadas.
- Pruebas de defensas y mitigaciones: emplear el modelo como entrada en herramientas de detección de backdoors o de *unlearning* selectivo.
- Extracción de características para experimentos de representación: usar las activaciones del modelo en tareas de análisis de embeddings, siempre en entorno aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 18 GB solo para pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con cuidado en la longitud de contexto.
- En GPU de consumo: posible en RTX 4090 en FP16 con contexto moderado; en GPUs de 16 GB requeriría cuantización a 8 bits o inferior, no documentada en la información disponible.
- Opciones de despliegue: `transformers` (librería indicada en el repositorio, con `custom_code` y `trust_remote_code`), y potencialmente vLLM o TGI si el modelo base lo soporta; llama.cpp/Ollama no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-usa-text-image | 9,02 B | no disponible | Apache 2.0 | restringido (gated) | Fine-tune de investigación con backdoor multimodal |
| openbmb/MiniCPM-o-4_5 | no disponible en esta ficha | no disponible | Apache 2.0 (modelo base) | publico | Modelo base oficial; referencia para comparar el efecto del ajuste |
| Otros fine-tunes de MiniCPM-o | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo incorpora, por diseño del experimento, un posible backdoor condicionado por entradas de texto e imagen; no debe desplegarse en producción sin auditoría.
- Riesgo elevado de comportamientos anómalos o sesgados ante el disparador, no documentados en la información disponible.
- No se documentan sesgos conocidos, idiomas soportados ni límites de contexto específicos de este ajuste.
- Licencia Apache 2.0 permite uso comercial según los términos de la licencia, pero el comportamiento inyectado puede incumplir requisitos de seguridad y compliance en entornos reales.
- Acceso restringido en Hugging Face: es necesario aceptar condiciones y disponer de token de autenticación.
- Requiere `trust_remote_code` por el uso de `custom_code`, lo que implica ejecutar código del repositorio; conviene revisarlo antes.
- Sin datos de benchmarks ni de evaluación de seguridad publicados; cualquier uso debe ir precedido de una evaluación propia.
- Al ser un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de comunidad ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-usa-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB en Hugging Face: https://huggingface.co/openbmb
