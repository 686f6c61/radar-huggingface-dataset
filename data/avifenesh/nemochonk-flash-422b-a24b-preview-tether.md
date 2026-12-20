# Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Tether

## Resumen

Tether for Mistral 5 Flash es un par de cabezas de decodificación especulativa (speculative decoding heads) desarrolladas por Avifenesh para el checkpoint Myron MXFP4 de Mistral NemoChonk Flash 422B-A24B Preview. No es un modelo generativo independiente: cada cabeza contiene 18.483.456 parámetros aprendidos y actúa como proponente de tokens que el modelo objetivo (target) verifica, acelerando la inferencia sin necesidad de un draft KV cache completo.

La relevancia de este artefacto radica en que implementa una interfaz propia denominada Tether, con un mixer de 768 de ancho, tres slots de propuesta y una shortlist de 8.192 tokens, leyendo el último readout comprometido del target y el embedding del token pendiente. Según las mediciones del autor en dos DGX Spark, la cabeza `focused/` alcanza 14,06 tokens/s frente a 12,15 tokens/s de la generación plana en 48 prompts emparejados, con una tasa de aceptación de 675 de 2.268 ofertas.

El repositorio ocupa 0,1 GB y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License. Su uso está restringido a entornos que ya dispongan del checkpoint objetivo compatible y del runtime Myron con soporte Flare; no es cargable mediante loaders LoRA genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de decodificación especulativa sobre transformer objetivo (interfaz Tether, mixer de 768 de ancho) |
| Parametros totales | 18.483.456 por cabeza (dos cabezas: `focused/` y `distilled/`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 384 tokens; shortlist de 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos BF16 según la model card) |
| Idiomas soportados | No disponible (probado con target text-only) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | No disponible (repo de 0,1 GB; incompatible con loaders LoRA genéricos) |

## Arquitectura y entrenamiento

Cada cabeza es un módulo ligero de 18,48 M de parámetros con un mixer de 768 de ancho que produce hasta tres propuestas de token por paso y consulta una shortlist de 8.192 tokens. Lee el último readout comprometido del modelo objetivo junto con el embedding del token pendiente, y no requiere draft KV cache. Las dos cabezas comparten arquitectura pero difieren en objetivo de entrenamiento: `focused/` pondera más la primera propuesta al inicio de la generación, mientras que `distilled/` ajusta la distribución filtrada del profesor (target) en tres posiciones.

El entrenamiento utilizó el dataset Nemotron Tether replay para recolectar readouts del target Flash, con un split de 416 conversaciones para entrenamiento, 48 para selección de época y 48 para verificación. La ventana de 384 tokens truncó 379 respuestas. El proceso consistió en entrenar una línea base, destilar las probabilidades filtradas con min-p del target y continuar el entrenamiento para maximizar el solapamiento de la primera propuesta. La cabeza `focused/` incorpora una temperatura de 0,7 plegada en sus pesos BF16 de salida, sin escalado adicional.

## Capacidades

- Propuesta de tokens para decodificación especulativa sobre el target Mistral NemoChonk Flash 422B-A24B Preview (checkpoint Myron MXFP4).
- Generación de hasta tres propuestas por paso con verificación por parte del modelo objetivo.
- Funcionamiento sin draft KV cache, lo que reduce el coste de memoria frente a esquemas de draft model completos.
- Integración con el runtime Myron mediante la interfaz Tether y el modo Flare nativo.
- Soporte de modo razonamiento heredado del target (las peticiones especulativas alcanzaron el tope dentro del razonamiento en las pruebas del autor).
- No genera texto de forma independiente: requiere el target coincidente.
- Capacidades multilingües, tool calling, visión o audio: no disponibles (probado con target text-only).

## Casos de uso

- Aceleración de inferencia en producción sobre DGX Spark: desplegar la cabeza `focused/` junto al target Flash para reducir latencia en generación de 64 tokens, pasando de 12,15 a 14,06 tokens/s en los 48 prompts de referencia del autor.
- Servicio de respuestas JSON estructuradas: las seis respuestas completas de la comparativa terminaron de forma natural con los valores y tipos JSON solicitados, lo que respalda su uso en pipelines que exigen salida estructurada.
- Razonamiento con presupuesto de tokens ajustado: al alcanzar el tope dentro del razonamiento en todas las peticiones especulativas, es adecuado para tareas donde el coste por token es crítico y se busca reducir el tiempo hasta la respuesta visible.
- Evaluación comparativa de cabezas especulativas: usar `focused/` y `distilled/` en paralelo sobre el mismo target para medir tasas de aceptación y latencia en cargas propias antes de fijar una en producción.
- Investigación en decodificación especulativa: el par de cabezas con objetivos distintos (ponderación de primera propuesta frente a destilación de distribución filtrada) sirve como banco de pruebas para estudiar el impacto del objetivo de entrenamiento en la aceptación.
- Despliegue en clústeres con dos DGX Spark: la configuración medida por el autor (una petición a la vez, temperatura 1, min-p 0,005) sirve como receta reproducible para entornos de inferencia de baja concurrencia.

## Benchmarks y rendimiento

| Configuracion | Objetivo de entrenamiento | 48 prompts frios | Seis respuestas completas |
|---|---|---|---|
| `focused/` | Más peso en la primera propuesta al inicio | 14,06 tokens/s | 47,44 s |
| `distilled/` | Coincidir con la distribución filtrada del profesor en tres posiciones | 13,77 tokens/s | 47,20 s |
| Target plano | Sin especulación | 12,15 tokens/s | 56,32 s |

Datos adicionales del autor: en dos DGX Spark, `focused/` superó a la generación plana en los 48 prompts emparejados; el target aceptó 675 de 2.268 ofertas. La medición de 48 prompts mide la entrega entre el primer y el último de 64 tokens generados, incluyendo razonamiento, con Flare nativo, una petición a la vez, temperatura 1 y min-p 0,005. La comparativa de respuestas completas incluye procesamiento de prompt, razonamiento y salida visible; las longitudes totales fueron 622, 667 y 670 tokens. El propio autor advierte que seis tareas no permiten establecer un ranking fiable de latencia entre las cabezas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para las cabezas en aislamiento; el requisito dominante es el del target Mistral NemoChonk Flash 422B-A24B Preview en formato Myron MXFP4, cuyo consumo no se detalla en la información proporcionada.
- GPU recomendadas: el autor reporta pruebas en dos DGX Spark; no se especifican otras GPU validadas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime Myron con modo Flare nativo y la interfaz Tether; requiere preparar `flash-tp2` desde el pack del target y adjuntar la cabeza con `python -m myron.quant.flash_flare flash-tp2 flash-focused --from-flare --draft flash-drafts/focused`. Tras la exportación debe seleccionarse `--mtp-draft-tokens 1 --no-mtp-adaptive-verification`. No es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: 14,06 tokens/s con `focused/` y 13,77 tokens/s con `distilled/` frente a 12,15 tokens/s sin especulación, en la configuración de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tether `focused/` (este) | 18,48 M por cabeza | Ventana de entrenamiento 384 tokens; shortlist 8.192 | 14,06 tokens/s en 48 prompts (target Flash) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas |
| Tether `distilled/` (este) | 18,48 M por cabeza | Ventana de entrenamiento 384 tokens; shortlist 8.192 | 13,77 tokens/s en 48 prompts (target Flash) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas |
| Target plano (sin especulación) | No disponible (target 422B-A24B) | No disponible | 12,15 tokens/s en 48 prompts | Mistral 5 Ecosystem Open-Weight License | Hugging Face (checkpoint Myron MXFP4) |
| Otras cabezas especulativas (EAGLE, Medusa) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con implementaciones alternativas de decodificación especulativa en la información proporcionada.

## Limitaciones y advertencias

- Las cabezas no pueden generar texto de forma independiente; requieren el target Mistral NemoChonk Flash 422B-A24B Preview coincidente.
- La aceptación en vivo depende de las historias generadas y del muestreo; distintos límites de prefill pueden cambiar el token más probable del target.
- Los archivos `verify.json` incluidos reportan solapamiento sobre prefijos grabados, no tasas de aceptación en producción.
- La ventana de entrenamiento de 384 tokens truncó 379 respuestas del dataset, por lo que el comportamiento en contextos largos no está validado.
- Solo se probaron con el target text-only; no hay evidencia de funcionamiento con variantes multimodales.
- Incompatibles con loaders LoRA genéricos; la integración exige el runtime Myron con cambios de motor y la receta Flash de ancho variable.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones para operadores de Model as a Service y empresas por encima del umbral de ingresos, incluidas filiales; debe preservarse la atribución y el aviso de permiso al redistribuir.
- La comparativa de latencia entre cabezas se basa en seis tareas, insuficiente según el propio autor para un ranking fiable.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; heredados en última instancia del target.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Tether
- Checkpoint objetivo Myron MXFP4: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4
- Dataset Nemotron Tether replay: https://huggingface.co/datasets/Avifenesh/nemotron-tether-30b-replay/tree/f94c7a9029e8bd6ba54481539f9d11f351427431
- Repositorio Myron: https://github.com/avifenesh/myron
- Instrucciones de conversión Flash: https://github.com/avifenesh/myron/blob/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/docs/quant/flash.md
- Comparativa de 48 prompts: https://github.com/avifenesh/myron/blob/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/benchmarks/receipts/quant/flash/native-cohort.json
- Comparativa de respuestas completas: https://github.com/avifenesh/myron/blob/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/benchmarks/receipts/quant/flash/native-answers.json
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
