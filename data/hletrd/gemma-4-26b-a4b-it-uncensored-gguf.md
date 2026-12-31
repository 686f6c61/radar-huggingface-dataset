# hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF

## Resumen

Gemma-4-26B-A4B-it-Uncensored-GGUF es una cuantizacion en formato GGUF de la variante instruct de Gemma 4 con arquitectura Mixture-of-Experts (26B parametros totales, 4B activos), publicada por el usuario hletrd. El modelo derivado aplica tecnicas de abliteration (eliminacion de direcciones de rechazo en los pesos) para reducir las negativas del modelo base, manteniendo la capacidad multimodal image-text-to-text del original.

El modelo base google/gemma-4-26B-A4B-it es un modelo abierto de Google disponible bajo licencia Apache 2.0, con un paper asociado (arXiv:2607.02770). Esta version cuantizada esta pensada para ejecucion local con llama.cpp y despliegues compatibles con endpoints, e incluye calibracion con imatrix para preservar calidad tras la cuantizacion.

La relevancia practica de esta ficha radica en que combina un MoE eficiente (solo 4B parametros activos por token, lo que reduce coste de inferencia) con cuantizacion GGUF para consumo en hardware comun, a costa de las implicaciones eticas y de seguridad derivadas del proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | 4B (indicado en el nombre del modelo: A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF cuantizado con calibracion imatrix (multiples niveles de cuantizacion; niveles concretos no especificados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con 26B parametros totales y 4B parametros activos por inferencia, lo que permite un coste computacional por token equivalente a un modelo denso de ~4B manteniendo la capacidad representacional de uno de 26B. La modalidad es image-text-to-text, por lo que admite entrada de imagenes junto con texto. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, ni si el base utilizo RLHF o DPO.

La variante publicada por hletrd aplica dos procesos adicionales respecto al base: (1) abliteration, que ajusta los pesos para suprimir la direccion de comportamiento de rechazo, y (2) cuantizacion GGUF con imatrix para facilitar la ejecucion local. El repo ocupa 153.7 GB, lo que indica la presencia de multiples ficheros cuantizados en distintos niveles de precision dentro del mismo repositorio.

## Capacidades

- Generacion de texto conversacional con etiquetas think para razonamiento extendido (segun los tags de la model card).
- Capacidad multimodal image-text-to-text: entrada de imagenes junto a texto.
- Inferencia local mediante llama.cpp (tag llama-cpp).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Modo conversacional (tag conversational).
- Comportamiento "uncensored": reduccion de rechazos tras abliteration.
- Soporte de tool calling / agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues especificas: no disponible.

## Casos de uso

- Inferencia local en workstation: ejecucion del quantizado GGUF en llama.cpp con solo 4B parametros activos por token, adecuado para entornos sin acceso a API externa.
- Asistentes de investigacion sin filtros restrictivos: el proceso de abliteration permite generar contenido que el base rechazaria, util para estudios de seguridad y evaluacion de modelos.
- Analisis de imagenes en local: la modalidad image-text-to-text permite describir o razonar sobre imagenes sin enviar datos a un servicio externo.
- Despliegue compatible con endpoints: integracion en servicios propios que hablan el protocolo de API de OpenAI mediante llama.cpp server.
- Prototipado de agentes conversacionales: contexto conversacional nativo (tag conversational) para construir chatbots en pruebas internas.
- Evaluacion comparativa de cuantizaciones: al incluir varias cuantizaciones GGUF, el repo sirve para medir la perdida de calidad segun el nivel de cuantizacion en el mismo modelo.
- Generacion de codigo o matematicas: no disponible verificacion especifica en la informacion proporcionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo tiene ~25.23B parametros; en cuantizacion de 4 bits (~4.5-5 GB por cada 1B en FP16) se situaria aproximadamente entre 12 y 15 GB para las cuantizaciones Q4-Q5, y ~25 GB en Q8. No obstante, los niveles concretos de cuantizacion no aparecen en la informacion proporcionada, por lo que estas cifras son estimaciones.
- GPU recomendadas: tarjetas de 24 GB (RTX 4090, RTX A5000) para cuantizaciones de 4-5 bits; A100/H100 para cuantizaciones mayores o serving con concurrencia.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) con cuantizacion Q4/Q5; el tamano exacto depende del fichero GGUF concreto elegido.
- Despliegue: llama.cpp (principal), llama.cpp server con API compatible con endpoints; Ollama y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponible; al ser MoE con 4B activos, se espera menor coste por token que un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF | 25.23B / 4B | no disponible | Apache 2.0 | GGUF | gated (requiere aceptar condiciones) |
| google/gemma-4-26B-A4B-it (base) | 25.23B / 4B | no disponible | Apache 2.0 | pesos originales (safetensors presumiblemente) | gated segun condiciones de Google |
| Otras cuantizaciones GGUF del base | 25.23B / 4B | no disponible | Apache 2.0 | GGUF | no disponible en la informacion proporcionada |

La diferencia clave frente al base es la abliteration y la cuantizacion con imatrix; los datos de rendimiento frente al base o frente a otras cuantizaciones no estan disponibles.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede degradar la coherencia en tareas generales y aumentar la probabilidad de generar contenido no deseado o inapropiado. No es recomendable su uso en produccion sin filtros propios.
- Riesgo de alucinacion inherente a los LLM; no hay datos de benchmarks que permitan cuantificarlo.
- La cuantizacion GGUF introduce perdida de calidad adicional respecto al modelo base en precision completa; el grado exacto depende del fichero cuantizado elegido.
- Licencia Apache 2.0 permite uso comercial, pero el acceso al repo esta restringido (gated) en Hugging Face, lo que requiere aceptar condiciones.
- Los idiomas soportados no estan documentados; no se puede garantizar calidad multilingue.
- La longitud de contexto no esta documentada en la informacion disponible.
- Tags y model card indican comportamiento "uncensored" y etiquetas think, pero no se han publicado evaluaciones de seguridad ni de filtracion de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper asociado: arXiv:2607.02770
