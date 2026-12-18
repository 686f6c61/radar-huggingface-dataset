# aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Durian es una cuantización GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, publicado por aidevgen. El modelo parte de la versión abliterada (sin alineamiento de seguridad) de Abiray, `Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF`, y re-cuantiza únicamente los tensores densos (siempre leídos) manteniendo intactos los expertos enrutados y la cabeza de decodificación especulativa MTP.

La relevancia de esta variante radica en su enfoque para inferencia en CPU: reduce el consumo de RAM a 25,88 GB (un 21 % menos que la variante alineada Mango) manteniendo la edición de "uncensoring" en 78 tensores de las capas 8 a 33, y alcanza 20,54 tok/s en un Ryzen 9 5900X con decodificación especulativa MTP. Está pensada para desarrolladores que necesitan ejecutar un modelo MoE grande en hardware sin GPU y requieren salidas sin filtros de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp) con capas DeltaNet (SSM) y cabeza MTP de decodificación especulativa |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub) |
| Parámetros activos | 8 expertos enrutados, de los cuales se usan 6 por defecto (7 con override) |
| Longitud de contexto | No disponible (el comando de ejemplo usa -c 8192) |
| Tipos de cuantización | GGUF; base IQ3_XXS con re-cuantización de tensores densos |
| Idiomas soportados | en (inglés) |
| Licencia | aidevgen-community-license-1.0 |
| Formato de pesos | GGUF (dos partes: 15,87 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 56.376.690.560 parámetros totales y 8 expertos enrutados por capa, de los que se activan 6 por defecto. Incorpora capas DeltaNet (proyecciones `ssm_out`) además de atención estándar, y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa de un token por adelantado. La arquitectura interna se identifica como `qwen4exp` en los GGUF.

El proceso de construcción no es un entrenamiento desde cero: aidevgen parte de la versión abliterada de Abiray (cuantizada en IQ3_XXS) y re-cuantiza solo los tensores densos con `llama-quantize --allow-requantize`, dejando los expertos enrutados y la cabeza MTP byte a byte idénticos al origen (verificado por hash). La edición de abliteración afecta a 78 tensores en las capas 8–33: 6 proyecciones de salida de atención, 20 proyecciones `ssm_out` de DeltaNet, 26 proyecciones down de expertos compartidos y 26 proyecciones down de expertos enrutados. No se dispone de datos sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con salidas sin alineamiento de seguridad (uncensored/abliterated).
- Razonamiento multi-paso y conversaciones multi-turno.
- Soporte de decodificación especulativa mediante cabeza MTP integrada (aceptación de draft de 0,795).
- Compatible con `llama.cpp` (b12969 o superior), `ik_llama.cpp` y el motor aidevgen.
- Inferencia en CPU con pila de optimizaciones `AIDEV_*` (RangeKern, HC_FAST, Fused Gate, GDN State Direct, SmallFolds, QSAHoist, Mask Skip, Auto Topology, Spec Gate).
- Modo servidor HTTP vía `llama-server` con plantilla Jinja y CORS configurable.
- No se documentan capacidades de visión, audio ni tool calling específicas en la información disponible.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo está optimizado para ejecutarse en procesadores de escritorio (validado en Ryzen 9 5900X) con 25,88 GB de RAM residente, lo que permite desplegar un MoE de 56.000 millones de parámetros en equipos sin acelerador gráfico.
- Investigación sobre alineamiento y seguridad: al ser una variante abliterada, sirve para estudiar el comportamiento de modelos sin filtros de rechazo, comparando sus respuestas frente a la versión alineada Mango.
- Evaluación de cuantizaciones MoE: la construcción híbrida (tensores densos re-cuantizados, expertos intactos) permite medir el impacto de la cuantización selectiva en modelos MoE con divergencia KL documentada de 0,201.
- Servidor de chat local: el comando de ejemplo levanta `llama-server` en `127.0.0.1:8080` con contexto de 8192 tokens, adecuado para asistentes personales o prototipos de interfaz conversacional.
- Generación de texto en pipelines offline: con 20,54 tok/s en CPU y decodificación especulativa MTP, es viable para tareas por lotes que no requieren baja latencia, como resúmenes o generación de borradores.
- Pruebas de trade-off velocidad/calidad: el override `qwen4exp.expert_used_count=int:7` permite activar 7 de 8 expertos (+6,7 % de velocidad) para experimentar con el equilibrio entre rendimiento y fidelidad de salida.
- Integración en el motor aidevgen: el launcher de Windows/Linux detecta el hardware y descarga modelos recomendados, aunque Durian debe lanzarse manualmente por ser uncensored.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia |
|---|---|---|
| Velocidad (CPU, Ryzen 9 5900X) | 20,54 tok/s | Mango: 19,86 tok/s (+3,4 %) |
| Velocidad con 7 expertos | 21,20 tok/s | Mango: 19,86 tok/s (+6,7 %) |
| Aceptación de draft (MTP) | 0,795 | Mango: 0,797 |
| RAM residente | 25,88 GB | Mango: 32,76 GB (−21 %) |
| Divergencia KL vs. modelo estándar | 0,201 | Reportada como referencia, no como umbral |
| Comportamiento de rechazo | No medido por aidevgen | Pruebas manuales del upstream con rechazos suaves ocasionales |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo está orientado a CPU; el comando de ejemplo usa `-ngl 0`, es decir, cero capas en GPU).
- RAM estimada: 25,88 GB residentes en CPU (medido en Ryzen 9 5900X).
- GPU recomendadas: no aplica para el flujo principal; no se documentan requisitos de GPU.
- Cabe en consumer GPU: no disponible; el diseño prioriza CPU.
- Opciones de despliegue: `llama.cpp` b12969+, `ik_llama.cpp`, motor aidevgen (Windows/Linux), `llama-server` con API HTTP.
- Latencia y throughput: 20,54 tok/s en CPU (Ryzen 9 5900X) con pila `AIDEV_*` y MTP; 21,20 tok/s con 7 expertos activos.
- Descarga: aproximadamente 27 GB en dos archivos (15,87 GB + 11,52 GB) que deben colocarse en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Durian (este) | 56,4 B totales, 6/8 expertos | No disponible | 20,54 tok/s, 25,88 GB RAM | aidevgen-community-license-1.0 | GGUF en HF |
| Mango (aidevgen) | 56,4 B totales, 6/8 expertos | No disponible | 19,86 tok/s, 32,76 GB RAM | aidevgen-community-license-1.0 | GGUF en HF |
| Qwen4-35B-A3B estándar | 56,4 B totales, 6/8 expertos | No disponible | No disponible | No disponible | No disponible |
| Abiray abliterated (base) | 56,4 B totales, 6/8 expertos | No disponible | No disponible | No disponible | GGUF IQ3_XXS en HF |

Durian se diferencia de Mango por partir de la base abliterada (sin alineamiento) y consumir un 21 % menos de RAM; Mango conserva el comportamiento alineado de seguridad. Frente al modelo estándar, Durian presenta una divergencia KL de 0,201, atribuida en parte a la edición de uncensoring y en parte a la cuantización IQ3_XXS de los expertos.

## Limitaciones y advertencias

- El modelo está abliterado (sin alineamiento de seguridad): puede producir contenido que los modelos alineados rechazarían. No es apto para despliegues que requieran filtros de seguridad.
- El comportamiento de rechazo no ha sido medido formalmente por aidevgen; el upstream reporta rechazos suaves ocasionales en casos límite.
- La divergencia KL de 0,201 frente al modelo estándar es alta; aidevgen no separa cuánto proviene del uncensoring y cuánto de la cuantización IQ3_XXS.
- Solo soporta inglés (`en`); no se documentan otros idiomas.
- La licencia `aidevgen-community-license-1.0` es de tipo "other"; no se detallan en la información disponible las restricciones concretas para uso comercial.
- El override de 7 expertos cambia la salida del modelo; es un trade-off velocidad/calidad, no una mejora gratuita.
- La longitud de contexto no está especificada; el ejemplo usa 8192 tokens.
- Requiere `llama.cpp` b12969 o superior; versiones anteriores pueden no cargar la arquitectura `qwen4exp`.
- El launcher de aidevgen no selecciona Durian automáticamente por ser uncensored; debe lanzarse con el comando avanzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (Abiray): https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Variante alineada Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Web de aidevgen: https://aidevgen.org
- Motor aidevgen (GitHub): https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guía de uso: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
