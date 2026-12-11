# augen6/gpt-oss-120b

## Resumen

gpt-oss-120b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, disenado para razonamiento avanzado, tareas agenticas y casos de uso generales de produccion. Se trata de un transformer de tipo mezcla de expertos (MoE) con 117.000 millones de parametros totales y 5.100 millones de parametros activos por token, lo que permite ejecutarlo en una unica GPU de 80 GB como la NVIDIA H100 o la AMD MI300X gracias a la cuantizacion MXFP4 de los pesos del MoE.

El modelo se distribuye bajo licencia Apache 2.0, lo que elimina las restricciones de copyleft y el riesgo de patentes para uso comercial. Incorpora un esfuerzo de razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento y capacidades nativas de llamada a funciones, navegacion web, ejecucion de codigo Python y salidas estructuradas. Fue entrenado con el formato de respuesta harmony de OpenAI y debe usarse exclusivamente con dicho formato para funcionar correctamente.

Esta ficha corresponde a la copia publicada por el usuario augen6 en Hugging Face, que replica los pesos oficiales de openai/gpt-oss-120b. Es relevante ahora porque representa uno de los pocos modelos de razonamiento de gran escala con licencia plenamente permisiva que cabe en hardware de un solo nodo, lo que facilita su despliegue en produccion sin dependencia de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 116.829.156.672 (117B) |
| Parametros activos | 5.100 millones (5.1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos del MoE), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gpt-oss-120b emplea una arquitectura de transformer con mezcla de expertos (MoE), en la que cada token activa unicamente 5.100 millones de los 117.000 millones de parametros totales. Los pesos del MoE fueron post-entrenados con cuantizacion MXFP4, lo que reduce el espacio necesario para que el modelo completo quepa en una sola GPU de 80 GB. El modelo fue entrenado con el formato de respuesta harmony, un esquema propietario de OpenAI que estructura los turnos de conversacion, las llamadas a herramientas y los bloques de razonamiento; usar otro formato provoca un funcionamiento incorrecto.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se confirma que el modelo expone la cadena de pensamiento completa y permite ajustar el esfuerzo de razonamiento en tres niveles (bajo, medio, alto), lo que sugiere un entrenamiento orientado a razonamiento explicito. El modelo es totalmente ajustable mediante fine-tuning de parametros. El paper asociado (arXiv:2508.10925) contiene los detalles tecnicos completos del entrenamiento y la evaluacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con esfuerzo configurable (bajo, medio, alto).
- Acceso completo a la cadena de pensamiento (chain-of-thought) para depuracion, no pensada para mostrarse al usuario final.
- Llamada a funciones (function calling) nativa.
- Navegacion web integrada.
- Ejecucion de codigo Python.
- Salidas estructuradas (structured outputs).
- Capacidades agenticas para tareas de multiples pasos.
- Fine-tuning completo de parametros.
- Compatibilidad con endpoints OpenAI a traves de vLLM y Transformers Serve.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento en produccion de alta exigencia: el modelo puede resolver problemas complejos de analisis, planificacion y sintesis con el nivel de esfuerzo de razonamiento ajustado a la latencia requerida, gracias a sus 5.1B parametros activos que mantienen el coste computacional controlado.
- Atencion al cliente automatizada: con soporte nativo de llamada a funciones y salidas estructuradas, puede integrarse en flujos de soporte que consultan bases de datos o APIs de CRM y devuelven respuestas consistentes en formato JSON.
- Agentes autonomos: la combinacion de navegacion web, ejecucion de Python y razonamiento multi-paso permite construir agentes que investigan, calculan y ejecutan acciones encadenadas sin intervencion humana.
- Generacion de codigo en pipelines de CI/CD: el modelo puede revisar, generar y corregir codigo, ademas de ejecutar pruebas mediante la herramienta de Python integrada, integrándose en flujos de integracion continua.
- Analisis de documentos y extraccion de datos: con salidas estructuradas, puede procesar documentos largos y extraer campos concretos en esquemas predefinidos para su ingestion en sistemas posteriores.
- Despliegue on-premise con requisitos de soberania del dato: al caber en una sola GPU H100 o MI300X y tener licencia Apache 2.0, permite ejecutar cargas de razonamiento sensibles sin enviar datos a APIs externas.
- Fine-tuning especializado: al ser completamente ajustable, puede adaptarse a dominios verticales (legal, medico, financiero) partiendo de los pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper arXiv:2508.10925 y el blog de OpenAI para los datos de evaluacion, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 80 GB con cuantizacion MXFP4 (el modelo completo cabe en una sola GPU de 80 GB).
- GPU recomendadas: NVIDIA H100 (80 GB), AMD MI300X (192 GB). El modelo esta disenado para caber en una unica GPU de 80 GB.
- GPU de consumo: el modelo de 120B no cabe en GPUs de consumo tipicas (RTX 4090 con 24 GB); para hardware de consumo se recomienda la variante gpt-oss-20b, que cabe en 16 GB de memoria.
- Opciones de despliegue: vLLM (version 0.10.1+gptoss con wheels especificos), Transformers, Transformers Serve, Ollama (gpt-oss:120b), LM Studio (lms get openai/gpt-oss-120b), PyTorch/Triton con implementaciones de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion proporcionada es con gpt-oss-20b, la variante menor de la misma familia, orientada a baja latencia y casos de uso locales o especializados. No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la informacion suministrada.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato de respuesta harmony; cualquier otro formato provoca un funcionamiento incorrecto.
- La cadena de pensamiento completa no esta pensada para mostrarse al usuario final; hacerlo puede exponer razonamiento interno no depurado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se han publicado tasas concretas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero conviene verificar los terminos del paper y la documentacion oficial para obligaciones adicionales.
- Esta ficha corresponde a una copia publicada por un tercero (augen6); para produccion se recomienda usar los pesos oficiales de openai/gpt-oss-120b y verificar la integridad del repositorio.
- El repositorio tiene 195,8 GB, lo que requiere espacio de almacenamiento considerable y ancho de banda para su descarga.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/augen6/gpt-oss-120b
- Repositorio oficial: https://huggingface.co/openai/gpt-oss-120b
- Variante menor: https://huggingface.co/openai/gpt-oss-20b
- Coleccion oficial: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio del modelo: https://gpt-oss.com
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
