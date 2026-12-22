# Geronimo0404/MiniCPM5-15B-A2.5B-DSpark-ov

## Resumen

MiniCPM5-15B-A2.5B-DSpark-ov es una conversión a formato OpenVINO IR del modelo borrador (draft model) DSpark, asociado al modelo objetivo MiniCPM5-15B-A2.5B de OpenBMB. Lo publica el usuario Geronimo0404 en Hugging Face y su función es servir como modelo auxiliar en decodificación especulativa: propone tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de generación sin alterar la distribución de salida.

El repositorio contiene dos variantes cuantizadas con NNCF, INT4 (INT4_SYM con group size 64 y ratio 1.0) e INT8 (INT8_ASYM por canal), aplicadas a 36 capas de pesos del backbone. El modelo original es un MoE de 15B parámetros totales con 2.5B activos según la nomenclatura del identificador, aunque la model card no detalla la arquitectura interna del borrador.

Es relevante porque permite desplegar decodificación especulativa en hardware Intel (CPU, iGPU, NPU) mediante OpenVINO, con un repositorio de solo 0.7 GB, y porque el autor lo marca explícitamente como experimental. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft) para decodificación especulativa; backbone con 36 capas de pesos comprimidas y una cabeza Markov separada en BF16. Arquitectura interna exacta: no disponible |
| Parametros totales | No disponible (el modelo base asociado se denomina MiniCPM5-15B-A2.5B, lo que sugiere 15B totales y 2.5B activos, sin confirmar en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4_SYM (group size 64, ratio 1.0) e INT8_ASYM (per-channel), ambas con NNCF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (directorios `int4/` e `int8/`) |

## Arquitectura y entrenamiento

El modelo es un componente de decodificación especulativa, no un modelo de lenguaje completo. Según la model card, el borrador recibe como entradas `inputs_embeds`, `hidden_states` y `token_type_ids`, y toma representaciones de las capas objetivo con IDs `[1, 7, 13, 19, 25]` del modelo MiniCPM5-15B-A2.5B. Incluye una cabeza Markov separada con constantes en BF16, además del backbone de 36 capas cuantizadas. El exportador omitió `confidence_head.proj.weight` y `confidence_head.proj.bias` en ambas variantes, lo que puede afectar a la calibración de la confianza en la verificación.

La conversión se realizó desde un checkpoint BF16 en una CPU con Windows, con Optimum Intel 2.4.0.dev0+b962d26, OpenVINO 2027.0.0-24116-fa2025d1576-pull/40237/head, NNCF 3.5.0, Transformers 5.15.1 y PyTorch 2.15.0+cpu. No se proporcionan datos sobre el entrenamiento del borrador original (tokens, composición del dataset, si hubo RLHF o DPO) ni innovaciones adicionales más allá del propio esquema de decodificación especulativa con capas objetivo seleccionadas.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa junto al modelo objetivo MiniCPM5-15B-A2.5B.
- Verificación asistida: el modelo objetivo valida las propuestas del borrador, manteniendo la distribución de salida del modelo base.
- Integración con el tokenizador del modelo objetivo MiniCPM5-15B-A2.5B.
- Ejecución en hardware Intel mediante OpenVINO (CPU, iGPU, NPU).
- No es un modelo autónomo: no genera texto por sí solo sin el modelo objetivo y su tokenizador.
- Soporte de tool calling, agentes, visión, audio o razonamiento multi-paso: no disponible (depende del modelo objetivo, no del borrador).

## Casos de uso

- Aceleración de inferencia en servidores con CPU Intel: desplegar MiniCPM5-15B-A2.5B con el borrador INT8 para reducir la latencia por token en entornos sin GPU dedicada, aprovechando la verificación del modelo objetivo.
- Despliegue en portátiles y equipos de escritorio con iGPU o NPU: usar la variante INT4 (group size 64) para mantener el consumo de memoria bajo y habilitar decodificación especulativa en hardware consumer Intel.
- Servicios de generación de texto en producción con presupuesto de latencia estricto: combinar el borrador con el modelo objetivo en un pipeline OpenVINO para mejorar el throughput de peticiones concurrentes.
- Evaluación comparativa de cuantizaciones: medir la tasa de aceptación de tokens y el speedup real de INT4 frente a INT8 en el mismo hardware antes de elegir una variante.
- Prototipado de asistentes conversacionales locales: integrar el par borrador + objetivo en aplicaciones de escritorio que requieran privacidad y ejecución offline.
- Investigación en decodificación especulativa: usar el borrador como referencia para estudiar el impacto de las capas objetivo `[1, 7, 13, 19, 25]` y de la cabeza Markov en la tasa de aceptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el borrador: el repositorio ocupa 0.7 GB en total; la variante INT4 será sustancialmente menor que la INT8. No se detallan tamaños por variante.
- El consumo total del sistema dependerá del modelo objetivo MiniCPM5-15B-A2.5B, cuyos requisitos no se especifican en esta ficha.
- GPU recomendadas: no disponible. El modelo está exportado para OpenVINO, por lo que el objetivo principal es CPU, iGPU y NPU de Intel.
- Cabe en GPU consumer: no disponible (depende del modelo objetivo y de la variante).
- Opciones de despliegue: OpenVINO Runtime con Optimum Intel; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el beneficio esperado es el speedup típico de la decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros borradores de decodificación especulativa ni con otras conversiones OpenVINO.

## Limitaciones y advertencias

- Modelo marcado como EXPERIMENTAL por el autor; no se recomienda su uso en producción sin validación previa.
- No es un modelo autónomo: requiere MiniCPM5-15B-A2.5B y su tokenizador para funcionar.
- El exportador omitió `confidence_head.proj.weight` y `confidence_head.proj.bias`, lo que puede degradar la calibración de la confianza en la verificación de tokens.
- Conversión realizada con versiones de desarrollo de OpenVINO (2027.0.0 dev) y Optimum Intel (2.4.0.dev0), lo que puede implicar incompatibilidades con versiones estables.
- Sin datos de benchmarks, tasa de aceptación ni speedup medido.
- Idiomas soportados y sesgos: no disponibles; heredados en su caso del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Geronimo0404/MiniCPM5-15B-A2.5B-DSpark-ov
- Modelo base (borrador original): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark/tree/085c6980b4773cfb99335368ea07603f66559505
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- NNCF: https://github.com/openvinotoolkit/nncf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
