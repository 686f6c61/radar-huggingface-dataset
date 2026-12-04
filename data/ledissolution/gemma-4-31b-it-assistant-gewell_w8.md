# LeDissolution/Gemma-4-31B-it-assistant-Gewell_W8

## Resumen

Gemma-4-31B-it-assistant-Gewell_W8 es un modelo asistente de predicción multi-token (MTP) publicado por LeDissolution como complemento del modelo base google/gemma-4-31B-it-assistant. No es un modelo de lenguaje completo, sino un módulo auxiliar de decodificación especulativa que se acopla al modelo principal para acelerar la generación: propone varios tokens futuros que el modelo grande valida después. El artefacto se distribuye en formato propietario `gewell-mtp-assistant-h256-w8-v1`, pensado para el motor de inferencia Gewell del mismo autor.

El repositorio contiene 469.900.804 parámetros reales según los pesos safetensors (459,8 MiB en INT8 frente a 895,5 MiB en BF16), lo que refleja que se trata de una cabeza asistente pequeña, no de una réplica del modelo de 31B. La cuantización es INT8 simétrica por fila con rotación H256 sobre 22 proyecciones lineales, mientras que `pre_projection.weight` y 25 normas/escalares se mantienen en BF16.

Su relevancia es de nicho: interesa a quien despliegue Gemma 4 31B con Gewell y quiera reducir latencia mediante decodificación especulativa, con soporte declarado tanto para SM86 (RTX 3090) como para SM120 (Blackwell). La licencia declarada es Apache-2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente MTP (multi-token prediction) para decodificación especulativa, formato `gewell-mtp-assistant-h256-w8-v1` |
| Parametros totales | 469.900.804 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simétrico por fila (rango [-127, 127]) con escalas FP32 y rotación H256 en 22 proyecciones lineales; BF16 en `pre_projection.weight` y 25 normas/escalares |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (formato Gewell MTP assistant) |

## Arquitectura y entrenamiento

El modelo es una cabeza asistente de predicción multi-token que se ejecuta junto a Gemma 4 31B IT Assistant dentro del motor Gewell. La innovación técnica principal es la combinación de rotación H256 sobre 22 proyecciones lineales con cuantización INT8 simétrica por fila y escalas en FP32, lo que reduce el peso de 895,5 MiB en BF16 a 459,8 MiB (482.084.088 bytes) manteniendo en BF16 las partes sensibles: la proyección previa y 25 normas/escalares. El asistente se invoca con `--mtp-depth 5`, es decir, propone hasta cinco tokens especulativos por paso.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si hubo fases de RLHF o DPO. El autor describe el artefacto como "data-less", término que no se aclara en la model card. Tampoco se documentan detalles sobre la arquitectura interna de la cabeza MTP más allá de su integración en Gewell.

## Capacidades

- Decodificación especulativa multi-token: propone hasta cinco tokens por paso (`--mtp-depth 5`) que el modelo base Gemma 4 31B valida.
- Aceleración de inferencia para Gemma 4 31B IT Assistant en el motor Gewell.
- Compatibilidad declarada con SM86 (RTX 3090) y SM120 (Blackwell), con bundles G32, G0 y BF16.
- No genera texto de forma autónoma: requiere el modelo base para producir la salida final.
- Soporte de tool calling, agentes, visión, audio o razonamiento multi-paso: no disponible en la información proporcionada (depende del modelo base, no del asistente).
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio HTTP de Gemma 4 31B con menor latencia: desplegar `gewell serve-http` con `--assistant` y `--mtp-depth 5` para reducir el tiempo por token en comparación con la decodificación autorregresiva pura.
- Inferencia en RTX 3090: el soporte SM86 permite usar el asistente en GPUs de gama consumer profesional sin necesidad de hardware Blackwell.
- Despliegue en Blackwell (SM120): aprovechar los bundles G32, G0 y BF16 para servidores con GPUs de nueva generación.
- Optimización de coste por token en producción: al ocupar solo 459,8 MiB en INT8, el asistente añade una huella de memoria reducida frente a los 895,5 MiB en BF16.
- Evaluación de decodificación especulativa: comparar throughput y tasa de aceptación de tokens con y sin el asistente en un mismo pipeline Gewell.
- Integración en pipelines propios de Gewell: usar el formato `gewell-mtp-assistant-h256-w8-v1` como referencia para construir asistentes MTP equivalentes para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM del asistente: aproximadamente 0,46 GiB en INT8 (459,8 MiB) frente a 0,87 GiB en BF16 (895,5 MiB), adicional a la memoria del modelo base Gemma 4 31B.
- GPU compatibles declaradas: SM86 (RTX 3090) y SM120 (Blackwell).
- Cabe en GPU consumer: sí para el asistente en solitario; el modelo base de 31B requiere cuantización adicional para GPUs de 24 GB.
- Opciones de despliegue: motor Gewell (`build/gewell serve-http` con `--model-dir` y `--assistant`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el beneficio depende de la tasa de aceptación de tokens especulativos, que no se publica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-assistant-Gewell_W8 | 469,9 M | no disponible | Asistente MTP INT8 para Gewell | Apache-2.0 | Hugging Face (19 descargas) |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | Modelo base asistente | Licencia Gemma 4 | Modelo base referenciado |
| Asistentes MTP de otros motores (p. ej. EAGLE, Medusa) | no disponible | no disponible | Decodificación especulativa | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base Gemma 4 31B IT Assistant y el motor Gewell no produce salida útil.
- Formato propietario: `gewell-mtp-assistant-h256-w8-v1` no es compatible con runtimes estándar como vLLM, llama.cpp u Ollama.
- Compatibilidad de hardware limitada a SM86 y SM120 según la model card; otras arquitecturas no están declaradas.
- Licencia ambigua: se declara Apache-2.0 pero el enlace apunta a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribución; conviene verificar los términos aplicables antes de producción.
- Sin datos de entrenamiento, idiomas ni benchmarks publicados, lo que impide evaluar sesgos, alucinación o calidad de la decodificación especulativa.
- Tracción mínima: 19 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.
- El término "data-less" de la model card no se explica; se desconoce si implica ausencia de datos de entrenamiento o de datos de calibración.
- La tasa de aceptación de tokens especulativos no se publica, por lo que la ganancia real de latencia es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/LeDissolution/Gemma-4-31B-it-assistant-Gewell_W8
- Repositorio Gewell: https://github.com/LeDissolution/gewell
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
