# Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA

## Resumen

Qwen4-35B-A3B-langleak-fix-LoRA es un adaptador LoRA de rango bajo publicado por el desarrollador independiente Baguvics para corregir el problema de mezcla de idiomas (language leak o code-switching) del modelo base Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) desarrollado por el equipo Qwen de Alibaba. El adaptador no es un modelo completo: son 22.179.840 parámetros entrenados sobre los pesos del modelo base, empaquetados en formato PEFT/safetensors y también en GGUF para su uso directo con llama.cpp.

El problema que resuelve es concreto y documentado: el modelo base inserta ocasionalmente caracteres chinos o palabras en inglés dentro de respuestas en alemán, ruso, japonés y otros idiomas (por ejemplo, "Die Atmosphäre enthält viele kleine Moleküle,主要是 Stickstoff und Sauerstoff"). Este adaptador reduce drásticamente esa tasa de fugas: según las mediciones del autor con su propio benchmark langleak-bench, la tasa de respuestas con fuga baja del 48,7% en el modelo sin modificar al 13,9% con el adaptador solo, y al 3,9% combinado con el LoRA de LPFchan.

Es relevante ahora porque ataca un defecto de producción muy específico de los modelos multilingües de gran tamaño, y lo hace con un fichero de 44 MB que se carga sobre el modelo base sin reentrenarlo. El adaptador está entrenado con ORPO (odds ratio preference optimization) y cubre 14 idiomas declarados. El proyecto se declara cerrado a fecha de 2026-12-11, con soporte de issues pero sin nuevas versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 22.179.840 (adaptador); el modelo base tiene 35B totales, 3B activos (A3B) |
| Parametros activos | 3B en el modelo base (MoE); el adaptador no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF del adaptador); el base admite UD-IQ4_XS y otras cuantizaciones GGUF |
| Idiomas soportados | ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh (14); la "head" opcional cubre 12 (excluye ja y zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (F16, 44 MB), head GGUF (5,5 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre los pesos del modelo base Qwen4-35B-A3B, un transformer con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador en sí no modifica la arquitectura del modelo; se inyecta en las capas del base y se carga con PEFT o con llama.cpp mediante el flag `--lora`. El entrenamiento utilizó ORPO (odds ratio preference optimization), una variante de alineación por preferencias que combina la pérdida de instrucción con una penalización por preferencia en un solo paso, según las etiquetas del repositorio.

La innovación destacable no está en la arquitectura sino en el método de evaluación y en el enfoque de corrección: el autor mantiene langleak-bench, un benchmark propio con conjuntos de prompts sellados (90 prompts que ningún fix ha visto durante el ajuste, tres semillas) y un conjunto principal de 90 prompts con seis semillas, para medir la tasa de fugas de idioma de forma reproducible. Además, el proyecto incluye una "head" opcional: un LoRA de rango 11 (5,5 MB) aplicado únicamente sobre la matriz de salida, que se carga después del adaptador principal y reduce aún más las fugas en 12 idiomas (no en japonés ni chino). No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Corrección de mezcla de idiomas: elimina la mayoría de inserciones de caracteres chinos o palabras en inglés en respuestas en alemán, ruso, japonés y otros idiomas cubiertos.
- Generación de texto multilingüe en 14 idiomas: ruso, ucraniano, alemán, francés, español, húngaro, griego, árabe, hebreo, hindi, tailandés, coreano, japonés y chino.
- Compatibilidad con llama.cpp: se carga como adaptador GGUF junto al modelo base cuantizado, con escala 1.0, y se puede combinar con otros LoRA.
- Apilamiento con otros adaptadores: funciona junto al LoRA multilingüe de LPFchan, tocando pesos distintos, y la combinación de ambos es la que menos fugas produce.
- Head opcional de refuerzo: un segundo LoRA sobre la matriz de salida que reduce las fugas en 12 idiomas (excluye japonés y chino).
- No incluye tool calling, function calling, agentes, visión ni audio: es un adaptador de corrección lingüística, no un modelo con capacidades propias.
- No soporta modo thinking de forma específica; las mediciones se hicieron con thinking desactivado.

## Casos de uso

- Atención al cliente multilingüe en producción: desplegar Qwen4-35B-A3B con este adaptador para que las respuestas en alemán, francés o español no contengan caracteres chinos ni palabras en inglés, un defecto visible para el usuario final que erosiona la confianza en el sistema.
- Generación de documentación técnica en varios idiomas: usar el modelo con el adaptador para redactar manuales en ruso, ucraniano o húngaro sin que se cuelen términos en otros alfabetos, manteniendo la coherencia lingüística del texto.
- Traducción y localización automatizada: integrar el modelo corregido en un pipeline de localización donde la mezcla de idiomas rompería el formato o el control de calidad; el adaptador reduce la tasa de fugas del 48,7% al 3,9% combinado con el LoRA de LPFchan.
- Chatbots de soporte en mercados de Europa del Este y Oriente Medio: el adaptador cubre ruso, ucraniano, griego, árabe, hebreo y hindi, idiomas donde el modelo base presenta fugas frecuentes; se carga sobre una única instancia del base en llama.cpp.
- Investigación sobre alineación multilingüe: usar el adaptador y su benchmark langleak-bench como caso de estudio reproducible de cómo un LoRA pequeño (44 MB) corrige un sesgo lingüístico específico sin reentrenar el modelo completo.
- Despliegue en local con llama.cpp: cargar el adaptador F16 junto al modelo base cuantizado UD-IQ4_XS en un servidor llama.cpp para entornos con requisitos de privacidad, donde no se puede usar un servicio en la nube y se necesita la corrección de idioma en el propio hardware.
- Evaluación comparativa de fixes: emplear el adaptador como referencia en pruebas A/B frente a otros métodos de corrección de code-switching, usando las métricas publicadas en el leaderboard de langleak-bench.

## Benchmarks y rendimiento

Datos publicados por el autor con langleak-bench 0.1.0 (15 idiomas, thinking desactivado). Conjunto sellado: 90 prompts, tres semillas, 270 respuestas; conjunto principal: 90 prompts, seis semillas, 540 respuestas. Respuestas con fuga:

| Configuracion cargada | Conjunto sellado (de 270) | Conjunto principal (de 540) |
|---|---:|---:|
| Nada (modelo sin modificar) | 123 (45,6%) | 263 (48,7%) |
| Solo LoRA de LPFchan | 68 (25,2%) | 134 (24,8%) |
| Solo este adaptador | 34 (12,6%) | 75 (13,9%) |
| Ambos adaptadores | 18 (6,7%) | 21 (3,9%) |

Medición de la head opcional sobre un conjunto retenido (90 prompts nuevos más 36 de control, dos semillas, 144 respuestas en 12 idiomas): el adaptador solo produce 18 respuestas con palabra extranjera de 144; el adaptador más la head, 3 de 144. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 44 MB (F16 GGUF) o 5,5 MB la head; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; depende de la cuantización (UD-IQ4_XS es la probada por el autor).
- GPU recomendadas: no disponible; el autor solo probó llama.cpp con la cuantización UD-IQ4_XS, sin especificar GPU.
- Despliegue: llama.cpp (build 13015, commit db7654fe6, o posterior; primera release con descargas b13016), con `--jinja --lora`. LM Studio, Ollama y Strata no cargan adaptadores: requieren la build fusionada Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF o fusionar con `tools/merge_gguf.py`.
- Existe una build MLX de la comunidad para Mac, no medida por el autor.
- Latencia y throughput: el autor indica que la pareja de adaptadores es "varios por ciento más lenta"; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de fuga (principal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen4-35B-A3B + langleak-fix) | 35B totales / 3B activos + 22,2M adaptador | no disponible | 13,9% solo; 3,9% con LPFchan | apache-2.0 | Hugging Face, GGUF y PEFT |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador sobre el mismo base | no disponible | 24,8% solo | no disponible | Hugging Face |
| Qwen4-35B-A3B sin modificar | 35B totales / 3B activos | no disponible | 48,7% | apache-2.0 (base) | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (corrección de code-switching) en la información proporcionada.

## Limitaciones y advertencias

- El código solicitado en otro idioma puede seguir rompiéndose; el adaptador no garantiza corrección total.
- Las respuestas en coreano de la pareja de adaptadores pueden reescribir nombres propios de forma incorrecta.
- La combinación de ambos adaptadores es varios por ciento más lenta que el modelo sin modificar.
- La head opcional no está pensada para japonés ni chino; en esos idiomas debe usarse solo el adaptador principal.
- Solo se probó con llama.cpp y la cuantización UD-IQ4_XS, con prompts de texto y thinking desactivado; no se probaron LM Studio, Ollama, vLLM, MLX, otras cuantizaciones, imágenes ni la carga de los ficheros PEFT del repositorio.
- Las mediciones las realiza el propio autor con su propio benchmark, lo que constituye un conflicto de interés declarado; el propio autor lo reconoce en la model card.
- El proyecto se declara cerrado (2026-12-11): no habrá nuevos adaptadores ni heads, solo respuesta a issues.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Build fusionada GGUF: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
- Paquete PyPI: https://pypi.org/project/langleak-bench/
- Leaderboard: https://baguvics.github.io/langleak-bench/
- Repositorio del fix: https://github.com/baguvics/qwen4-langleak-fix
- Issue del modelo base sobre mezcla de idiomas: https://github.com/QwenLM/Qwen4/issues/15
- DOI del benchmark: https://doi.org/10.5281/zenodo.25027455
- Resultados del benchmark para Qwen4: https://github.com/baguvics/langleak-bench/blob/main/results/qwen4-35b-a3b/README.md
- Conjunto sellado de la head: https://github.com/baguvics/langleak-bench/tree/main/results/qwen4-35b-a3b/sealed3
