# harshpatel2898/gemma-4-e4b-edit-lora-overfit-sanity

## Resumen
`gemma-4-e4b-edit-lora-overfit-sanity` es un adaptador LoRA deliberadamente sobreajustado (overfit) publicado por harshpatel2898 sobre el modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`. No es un modelo destinado a uso en produccion: se trata de un artefacto de investigacion creado como comprobacion de la tuberia (pipeline check) para el articulo *Small Coding Agents Fail at the Edit, Not the Search*.

Su proposito es demostrar que el flujo de entrenamiento a servicio transfiere correctamente lo aprendido por un adaptador: servido a traves de vLLM, reproduce la edicion entrenada en el 90% de las muestras frente al 15% del modelo base. El adaptador se entrenó sobre 52 ediciones cortas generadas por el propio E4B durante 8 epocas, con rango 16, alpha 16 y tasa de aprendizaje 2e-4.

Es relevante unicamente como referencia metodologica para investigadores que validen cadenas de entrenamiento LoRA + vLLM, y no como modelo generativo generalista. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base usa QAT w4a16 segun su identificador) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 16 y alpha 16 entrenado con la libreria PEFT sobre `google/gemma-4-E4B-it-qat-w4a16-ct`. Segun la model card, el adaptador se entrenó sobre 52 ediciones cortas producidas por el propio modelo base durante 8 epocas con tasa de aprendizaje 2e-4, conservando el ultimo adaptador. El objetivo declarado es el sobreajuste deliberado: forzar al modelo a memorizar un conjunto minimo de ediciones para verificar que el pipeline de entrenamiento y servicio reproduce el comportamiento aprendido.

La validacion se realizo sirviendo el adaptador a traves de vLLM y midiendo la tasa de reproduccion de la edicion entrenada: 90% de las muestras frente al 15% del modelo base, con 4 muestras por tarea. Los resultados se documentan en `paper/evidence/sanity/ovf_overfit.txt` del repositorio de codigo asociado. No se proporcionan datos sobre el dataset completo, la composicion del corpus ni detalles de la arquitectura interna del modelo base.

## Capacidades
- Generacion de texto condicionada al adaptador LoRA sobre el modelo base Gemma 4 E4B.
- Reproduccion de un conjunto muy reducido de ediciones cortas memorizadas durante el entrenamiento (comportamiento esperado por el sobreajuste).
- Capacidades generales heredadas del modelo base `google/gemma-4-E4B-it-qat-w4a16-ct` (no detalladas en la informacion disponible).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion proporcionada.

## Casos de uso
- Validacion de pipelines de entrenamiento LoRA: se utiliza como prueba de humo para confirmar que un adaptador entrenado con PEFT se carga correctamente y produce el comportamiento esperado al servirse con vLLM.
- Comprobacion de integracion vLLM + PEFT: permite verificar que el servidor de inferencia aplica el adaptador y reproduce las ediciones memorizadas en el 90% de las muestras.
- Reproducibilidad de investigacion: sirve como referencia para replicar los resultados del articulo *Small Coding Agents Fail at the Edit, Not the Search* y comparar tasas de exito de edicion.
- Depuracion de cadenas de cuantizacion QAT: al apoyarse en un modelo base con cuantizacion w4a16, ayuda a aislar problemas de carga de pesos y aplicacion de adaptadores.
- Benchmark interno de sobreajuste: permite calibrar la sensibilidad de metricas de evaluacion frente a un modelo que memoriza deliberadamente 52 ediciones.
- Docencia y formacion: ejemplo controlado de sobreajuste y de como detectarlo comparando con el modelo base (90% vs 15%).

## Benchmarks y rendimiento
La unica metrica publicada en la informacion disponible es la tasa de reproduccion de la edicion entrenada:

| Metrica | Adaptador LoRA | Modelo base |
|---|---|---|
| Reproduccion de edicion entrenada (vLLM, 4 muestras/tarea) | 90% | 15% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; depende del modelo base `google/gemma-4-E4B-it-qat-w4a16-ct`, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (utilizado en la validacion del autor); otras opciones no documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de sanity check sobre Gemma 4 E4B).

## Limitaciones y advertencias
- El propio autor indica explicitamente que el adaptador no debe usarse como modelo: es un artefacto de investigacion sobreajustado a 52 ediciones.
- Riesgo elevado de alucinacion y de respuestas degeneradas fuera del conjunto de ediciones memorizadas.
- Sesgos conocidos: no disponibles; hereda los del modelo base, no documentados aqui.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales declaradas, aunque el uso en produccion no esta recomendado por el autor.
- Caveat para produccion: su unico proposito es validar la transferencia entrenamiento-servicio; no debe desplegarse como asistente generalista.

## Enlaces
- Hugging Face: https://huggingface.co/harshpatel2898/gemma-4-e4b-edit-lora-overfit-sanity
- Repositorio de codigo del articulo: https://github.com/harshpatel1692/gemma4-editwall
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
