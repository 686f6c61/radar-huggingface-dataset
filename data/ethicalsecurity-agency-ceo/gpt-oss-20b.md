# EthicalSecurity-Agency-ceo/gpt-oss-20b

## Resumen

gpt-oss-20b es el modelo abierto de menor tamano de la serie gpt-oss de OpenAI, disenado para razonamiento, tareas agenticas y casos de uso locales o especializados. Emplea una arquitectura de mezcla de expertos (MoE) con 21.000 millones de parametros totales y 3.600 millones activos, cuantizados en MXFP4, lo que reduce su huella de memoria por debajo de 16 GB. Esta version del repositorio pertenece a `EthicalSecurity-Agency-ceo` y redistribuye los pesos bajo licencia Apache 2.0.

El modelo se presenta como una opcion de baja latencia frente a gpt-oss-120b, que apunta a despliegue en un unico GPU de 80 GB. La serie se entreno con el formato de respuesta harmony, que debe aplicarse en la inferencia; la model card advierte de que el modelo no funciona correctamente sin el. Para desarrolladores e investigadores es relevante por su licencia permisiva, su capacidad de ajuste fino, el control del esfuerzo de razonamiento en tres niveles (low, medium, high) y el soporte de llamada a funciones y ejecucion de codigo Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 21.000 millones (segun la model card) |
| Parametros activos | 3.600 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (post-entrenamiento de los pesos MoE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un modelo de tipo MoE con 21.000 millones de parametros totales y 3.600 millones activos, lo que permite activar solo una fraccion de los expertos por token. Los pesos de los expertos se cuantizaron a MXFP4 en la fase de post-entrenamiento, de modo que el modelo cabe en menos de 16 GB de memoria; todas las evaluaciones se realizaron con esa misma cuantizacion. El repositorio ocupa 41,3 GB.

El entrenamiento se baso en el formato de respuesta harmony, que el modelo exige para operar correctamente y que la plantilla de chat de Transformers aplica de forma automatica. La model card menciona acceso completo a la cadena de pensamiento (etiquetas think), con esfuerzo de razonamiento configurable. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high).
- Acceso completo a la cadena de pensamiento mediante etiquetas think, orientado a depuracion y no al usuario final.
- Capacidades agenticas nativas: llamada a funciones, navegacion web, ejecucion de codigo Python y salidas estructuradas.
- Ajuste fino de parametros para casos de uso especificos.
- Despliegue compatible con OpenAI endpoints mediante vLLM y Transformers Serve.
- Capacidades multilingues: no detalladas (idiomas no disponibles).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno e integrar llamadas a funciones para consultar sistemas internos, con latencia reducida gracias a sus 3.600 millones de parametros activos.
- Agentes autonomos con herramientas: gracias a su soporte nativo de function calling, navegacion web y ejecucion de Python, puede construir flujos multi-paso de investigacion y accion.
- Generacion de codigo asistida: la ejecucion de Python y las salidas estructuradas permiten integrarlo en pipelines de CI/CD o en asistentes de desarrollo para proponer y validar codigo.
- Razonamiento en entornos con restricciones de memoria: al caber en menos de 16 GB con MXFP4, es adecuado para despliegue en una unica GPU de consumo o en estaciones de trabajo locales.
- Procesamiento de datos estructurados: las salidas estructuradas facilitan tareas de extraccion y normalizacion en pipelines de datos.
- Experimentacion e investigacion: la licencia Apache 2.0 y el ajuste fino permiten adaptar el modelo a dominios especializados sin restricciones copyleft.
- Depuracion y auditoria de razonamiento: el acceso completo a la cadena de pensamiento permite revisar el proceso interno del modelo en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 16 GB con cuantizacion MXFP4, segun la model card.
- GPU recomendadas: no se especifican para esta variante; la model card solo indica GPU de 80 GB (H100 o MI300X) para gpt-oss-120b.
- Cabe en GPU de consumo: si, gracias a la cuantizacion MXFP4 y a los 3.600 millones de parametros activos, aunque no se detallan modelos concretos.
- Opciones de despliegue: Transformers, vLLM (version 0.10.1+gptoss), Transformers Serve, Ollama (`gpt-oss:20b`), LM Studio y las implementaciones de referencia en PyTorch/Triton del repositorio gpt-oss.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| gpt-oss-20b | 21.000 millones | 3.600 millones | no disponible | Apache 2.0 | Variante local de baja latencia, MXFP4 |
| gpt-oss-120b | 117.000 millones | 5.100 millones | no disponible | Apache 2.0 | Pensado para un GPU de 80 GB |
| Alternativa de terceros | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos |

## Limitaciones y advertencias

- El modelo requiere el formato harmony; no funciona correctamente sin el.
- La cadena de pensamiento no debe mostrarse a usuarios finales, segun la model card.
- Riesgo de alucinacion y sesgos: no se documenta informacion especifica.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Esta ficha corresponde a un repositorio redistribuido por `EthicalSecurity-Agency-ceo` con 0 descargas y 0 likes; conviene verificar la procedencia de los pesos frente al repositorio oficial de OpenAI.
- No se han publicado benchmarks en la informacion disponible para validar el rendimiento de esta copia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gpt-oss-20b
- Modelo oficial: https://huggingface.co/openai/gpt-oss-20b
- Coleccion de modelos gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Documentacion de gpt-oss: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Lista de recursos de gpt-oss: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
