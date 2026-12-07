# mradermacher/CTRL-26B-A3B-GGUF

## Resumen

CTRL-26B-A3B-GGUF es una colección de cuantizaciones en formato GGUF del modelo CTRL-26B-A3B, publicado por el usuario mradermacher en Hugging Face. Se trata de un repositorio derivado: el autor original del modelo es expedient-ai, y este repo se limita a ofrecer los pesos convertidos a distintos niveles de cuantización para su uso con llama.cpp y herramientas compatibles. La nomenclatura "26B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 mil millones de parámetros totales y unos 3 mil millones activos por token, si bien esta información no está confirmada en los datos disponibles.

La relevancia de este repositorio es práctica: permite ejecutar un modelo de gran tamaño en hardware de consumo mediante cuantizaciones de 2 a 8 bits. Sin embargo, la información pública es muy escasa. El dato de parámetros totales reportado en los safetensors del repo (318.256.128, unos 318 millones) es inconsistente con el nombre del modelo y con el tamaño del repositorio (1.0 GB), lo que impide confirmar la arquitectura real. No se dispone de model card sustantiva, licencia declarada, idiomas soportados ni resultados de benchmarks.

Por tanto, esta ficha debe leerse como una descripción del artefacto de cuantización y no como una evaluación del modelo base, del cual no hay documentación accesible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura A3B sugiere MoE, sin confirmar) |
| Parametros totales | 318.256.128 segun safetensors del repo; el nombre indica 26B (dato inconsistente, no confirmado) |
| Parametros activos | no disponible (la nomenclatura sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base CTRL-26B-A3B en los datos proporcionados. El sufijo "A3B" en la nomenclatura es habitual en modelos de mezcla de expertos para indicar parámetros activos (3B), lo que apuntaría a una arquitectura transformer dispersa, pero no hay confirmación documental. Tampoco se conocen el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Respecto al proceso de cuantización, los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que señala una conversión desde pesos en formato Hugging Face a GGUF mediante la herramienta de cuantización de llama.cpp. Se ofrecen cuantizaciones estáticas en el rango de 2 a 8 bits, incluyendo variantes K-quants e IQ4_XS.

## Capacidades

- No se han documentado capacidades específicas del modelo en la información disponible.
- Generación de texto: presumible, por tratarse de un modelo de lenguaje, sin confirmar.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones Q2_K a Q4_K_M permiten probar el modelo en GPUs con 8-16 GB de VRAM mediante llama.cpp u Ollama, útil para experimentación sin infraestructura dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece hasta doce variantes, lo que facilita medir la degradación de calidad frente al tamaño en un mismo modelo.
- Integración en aplicaciones de escritorio: el formato GGUF es compatible con bindings de llama.cpp en Python, Rust o C++, lo que permite incrustar el modelo en herramientas locales.
- Prototipado de pipelines de inferencia: sirve para validar flujos de generación de texto antes de migrar a un despliegue en servidor con vLLM o TGI.
- Servidores sin GPU: las variantes de 2 y 3 bits pueden ejecutarse en CPU, adecuadas para entornos de pruebas o demostraciones.
- Investigación sobre cuantización: útil para estudiar el impacto de K-quants e IQ4_XS en la perplejidad y la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no calculable con fiabilidad debido a la inconsistencia entre el nombre (26B) y los parámetros reportados (318M). Si el modelo base tuviera realmente 26B parámetros totales, las cuantizaciones Q4_K_M requerirían del orden de 14-16 GB de VRAM y las Q8_0 en torno a 26-28 GB; si el dato de 318M fuera correcto, cabría en menos de 1 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en el rango Q2-Q4 si el modelo es de 26B; trivial en cualquier caso si es de 318M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No es compatible directamente con vLLM o TGI sin conversión a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables documentados en la información proporcionada, y la ambigüedad sobre el tamaño real del modelo base impide establecer una comparación fiable.

## Limitaciones y advertencias

- Inconsistencia de datos: el nombre del modelo indica 26B-A3B pero los safetensors del repo reportan 318.256.128 parámetros; debe verificarse el modelo base antes de cualquier uso en producción.
- Ausencia de licencia declarada: no se puede confirmar si el uso comercial está permitido; contactar con el autor original (expedient-ai) antes de desplegarlo.
- Sin model card sustantiva: no hay información sobre sesgos, alucinación, idiomas ni contexto, lo que impide evaluar riesgos.
- Repositorio derivado: el autor de este repo no es el desarrollador del modelo; los errores de cuantización o los problemas de calidad deben atribuirse con cautela.
- Cuantizaciones de 2 y 3 bits: degradan notablemente la calidad de salida y no son recomendables para tareas de razonamiento o código en producción.
- Sin métricas publicadas: no hay benchmarks que permitan comparar su rendimiento con alternativas.
- Fecha de creación futura en los metadatos (2026-12-06): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CTRL-26B-A3B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B
