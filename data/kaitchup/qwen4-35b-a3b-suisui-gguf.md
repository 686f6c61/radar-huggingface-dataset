# kaitchup/Qwen4-35B-A3B-suisui-GGUF

## Resumen

Qwen4-35B-A3B-suisui-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario kaitchup. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35.037.607.040 parametros totales y, segun la nomenclatura "A3B", aproximadamente 3.000 millones de parametros activos por token. Esta version concreta aplica una cuantizacion de precision mixta bautizada como "suisui", orientada a preservar la calidad del modelo original reduciendo el peso en disco y los requisitos de memoria.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35.000 millones de parametros en hardware mas modesto que el necesario para los pesos completos, gracias a la combinacion de la arquitectura de expertos dispersos (que solo activa una fraccion de los parametros por token) y la cuantizacion GGUF compatible con llama.cpp. El repositorio tiene un tamano de 27,8 GB, lo que da una idea del nivel de compresion aplicado respecto a los pesos originales.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los archivos. La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de informacion publica sobre benchmarks especificos de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura A3B del modelo base |
| Parametros totales | 35.037.607.040 |
| Parametros activos | Aproximadamente 3.000 millones (deducido de la nomenclatura "A3B"; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con esquema de precision mixta "suisui" (niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de tipo Mixture of Experts, en la que cada token activa un subconjunto de parametros (en torno a 3.000 millones segun la nomenclatura "A3B") de un total de aproximadamente 35.000 millones. Esta dispersion reduce el coste computacional por token en inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta publicacion concreta es el esquema de cuantizacion "suisui" de precision mixta, descrito en el paper referenciado (arXiv:2505.22988) y asociado al proyecto kaillm de kaitchup. Este enfoque asigna distintos niveles de precision a distintas partes del modelo (por ejemplo, capas de atencion frente a capas de expertos) para minimizar la perdida de calidad con un tamano de archivo reducido. El resultado se empaqueta en GGUF para su uso con llama.cpp. No se detallan en la informacion disponible los hiperparametros exactos de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato text-generation.
- Razonamiento y respuesta multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- Ejecucion local mediante llama.cpp gracias al formato GGUF.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF y pesar 27,8 GB, puede cargarse con llama.cpp en equipos con suficiente RAM o VRAM, permitiendo inferencia de un MoE de 35B sin infraestructura de datacenter.
- Prototipado de asistentes conversacionales: la naturaleza conversacional del modelo base y su ventana de contexto (no confirmada) permiten construir chatbots multi-turno para pruebas internas.
- Evaluacion de tecnicas de cuantizacion: este repositorio sirve como referencia practica para comparar el esquema "suisui" de precision mixta frente a cuantizaciones GGUF estandar en terminos de calidad y tamano.
- Investigacion sobre modelos MoE: util para estudiar el comportamiento de un modelo con ~3B parametros activos y 35B totales en tareas de razonamiento, midiendo el equilibrio entre coste y calidad.
- Generacion de texto por lotes en CPU: llama.cpp permite ejecutar el modelo en CPU con suficiente memoria, adecuado para tareas de generacion offline donde la latencia no es critica.
- Integracion en pipelines de servidores con endpoints compatibles: el tag endpoints_compatible facilita su exposicion mediante servidores de inferencia que hablan el formato GGUF/llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 27,8 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos; con overhead de contexto conviene disponer de 32 GB o mas.
- GPU recomendadas: no especificadas en la informacion. Por tamano, una GPU de 24 GB (RTX 3090/4090) no bastaria para cargar todo el modelo en VRAM y requeriria offloading parcial a RAM; GPU de 48 GB (A6000, L40S) o 80 GB (A100, H100) permitirian carga completa.
- Cabe en GPU de consumo: solo con offloading parcial o cuantizaciones mas agresivas; no confirmado.
- Opciones de despliegue: llama.cpp es el runtime principal (formato GGUF); Ollama podria usarse si se genera un Modelfile compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-suisui-GGUF (este) | 35,0B | ~3B (estimado) | No disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35,0B | ~3B (estimado) | No disponible | Apache 2.0 | Safetensors |
| Otras cuantizaciones GGUF del mismo base | 35,0B | ~3B | No disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Perdida de calidad por cuantizacion: al ser una version de precision mixta, puede degradar ligeramente el rendimiento respecto a los pesos originales en tareas sensibles; no se han publicado mediciones.
- Idiomas soportados no confirmados: no se puede garantizar un comportamiento adecuado fuera del ingles o chino sin verificacion.
- Contexto desconocido: no se dispone de la longitud de contexto, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base y del acceso gated.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento de esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-suisui-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia (cuantizacion suisui): https://arxiv.org/abs/2505.22988
- Proyecto kaillm (mencionado en tags): no disponible como enlace directo en la informacion proporcionada
- llama.cpp: no disponible como enlace en la informacion proporcionada
