# hameduddin/benchwork-cpc-classifier

## Resumen

`benchwork-cpc-classifier` es un clasificador de texto especializado en la clasificación Cooperative Patent Classification (CPC) de patentes, desarrollado por el usuario de Hugging Face `hameduddin`. Parte del encoder `sentence-transformers/all-MiniLM-L12-v2` y se ha afinado para predecir una de 620 subclases CPC activas de la USPTO a partir de la primera reivindicación independiente de patentes de utilidad concedidas.

El modelo resuelve un problema concreto de la industria legal y de propiedad intelectual: asignar automáticamente códigos CPC a reivindicaciones de patentes, una tarea tradicionalmente manual y costosa. Su principal valor diferencial es que no solo devuelve etiquetas, sino probabilidades calibradas y conjuntos de predicción conformal, lo que permite cuantificar la incertidumbre de cada clasificación. Con 94,5 % de precisión top-3 y un conjunto conformal al 95 % con cobertura del 95,2 %, está diseñado para asistir flujos de trabajo reales con garantías estadísticas.

Es relevante ahora porque combina un encoder pequeño y rápido (inferencia en CPU de 60-80 ms por reivindicación en Apple Silicon) con licencia Apache-2.0 limpia y doble runtime (Python/PyTorch/ONNX y Swift/Core ML), lo que facilita su integración tanto en pipelines de servidor como en aplicaciones nativas de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de `sentence-transformers/all-MiniLM-L12-v2`) con cabeza de clasificación |
| Parametros totales | No disponible (el modelo base MiniLM-L12 tiene ~33 M de parámetros; el total exacto del clasificador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona exportación a ONNX y Core ML, sin detallar cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), Core ML (`CPCSubclass.mlmodelc`), ONNX (exportable mediante script) |

## Arquitectura y entrenamiento

El modelo se construye sobre `sentence-transformers/all-MiniLM-L12-v2`, un encoder transformer de 12 capas orientado a generar representaciones de frases. Sobre ese encoder se añade una cabeza de clasificación para las 620 subclases CPC. El ajuste fino se realizó sobre la primera reivindicación independiente de patentes de utilidad concedidas por la USPTO.

El entrenamiento incorpora calibración de probabilidades y predicción conformal, con umbrales publicados en la model card: `listThresholdPpm = 50,443` y `reliableTop3Ppm = 358,125`. La evaluación se realizó sobre `N = 70,607` concesiones de test, desglosada por sección, clase y subclase CPC según la documentación del repositorio. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como RLHF o DPO (no aplicables habitualmente a un clasificador).

## Capacidades

- Clasificación de texto en 620 subclases CPC a partir de la primera reivindicación de una patente.
- Salida de probabilidades calibradas por clase.
- Conjuntos de predicción conformal con cobertura calibrada al 95 %.
- Indicador de fiabilidad top-3 (`is_reliable_top3` / `isReliableTop3`).
- Inferencia en CPU rápida (~60-80 ms por reivindicación en Apple Silicon con `MLComputeUnits.cpuOnly`).
- Doble runtime: Python (PyTorch + exportación a ONNX) y Swift nativo vía SwiftPM / Core ML.
- Procesamiento en inglés exclusivamente.

## Casos de uso

- Clasificación automática de solicitudes de patente en despachos de propiedad intelectual: el modelo asigna subclases CPC a la primera reivindicación independiente en milisegundos, reduciendo el trabajo manual de triaje previo a la revisión de un examinador humano.
- Asistencia a examinadores de patentes: el conjunto conformal al 95 % permite al examinador ver un conjunto acotado de subclases candidatas con garantía estadística de cobertura, en lugar de una única etiqueta opaca.
- Búsqueda y recuperación de patentes: las etiquetas CPC predichas pueden usarse para indexar y filtrar patentes en bases de datos internas antes de búsquedas de anterioridad.
- Integración en aplicaciones nativas de macOS/iOS: gracias al runtime Core ML y SwiftPM, un despacho puede incrustar el clasificador en una app de escritorio sin depender de servicios en la nube.
- Pipelines de servidor con ONNX: la exportación a ONNX permite desplegar el clasificador en infraestructura heterogénea con latencia baja y sin GPU dedicada.
- Análisis de carteras de patentes: clasificar grandes volúmenes de concesiones para estudios de tendencias tecnológicas por subclase CPC, usando el indicador de fiabilidad top-3 para marcar los casos que requieren revisión manual.
- Control de calidad en flujos de clasificación existentes: comparar la predicción del modelo con la clasificación oficial y usar el conjunto conformal para detectar discrepancias que merezcan revisión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión top-3 (CPC reclasificado actual, cualquier subclase) | 94,5 % |
| Precisión top-3 (CPC at-issue) | 91,4 % |
| Cobertura del conjunto conformal al 95 % | 95,2 % |
| Tamano del conjunto de test | N = 70,607 concesiones |
| Latencia de inferencia | ~60-80 ms por reivindicación (CPU Apple Silicon, `MLComputeUnits.cpuOnly`) |

No se han publicado en la información disponible resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K u otros); las métricas anteriores son específicas de la tarea de clasificación CPC.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un encoder MiniLM-L12 (~33 M de parámetros base) más una cabeza de clasificación, la huella en memoria es muy reducida y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está optimizado para inferencia en CPU, por lo que no requiere GPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (el tamaño del repo es de 0,3 GB).
- Opciones de despliegue: PyTorch en Python, exportación a ONNX mediante `scripts/export_onnx.py`, y Core ML / SwiftPM (`BenchworkCPCClassifier`) para plataformas Apple.
- Latencia y throughput estimados: ~60-80 ms por reivindicación en CPU de Apple Silicon con `MLComputeUnits.cpuOnly`; no se proporcionan cifras de throughput para GPU ni para otros hardware.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de clasificación CPC con los que establecer una comparativa cuantitativa. Como referencia estructural, el modelo base `sentence-transformers/all-MiniLM-L12-v2` es un encoder genérico de propósito general, mientras que `benchwork-cpc-classifier` está especializado en 620 subclases CPC; no se han encontrado en la información disponible alternativas específicas de clasificación CPC con datos de rendimiento comparables.

## Limitaciones y advertencias

- El modelo solo procesa inglés; las reivindicaciones en otros idiomas no están soportadas.
- La clasificación se basa únicamente en la primera reivindicación independiente; patentes cuya clasificación dependa de otras secciones del documento pueden no quedar bien representadas.
- Las predicciones son estimaciones estadísticas para asistencia de flujos de trabajo y no constituyen clasificación oficial de una oficina de patentes ni asesoramiento legal, según el descargo del autor.
- Riesgo de alucinación de etiquetas: aunque el espacio de salida está restringido a 620 subclases, el modelo puede asignar subclases incorrectas con alta confianza en textos atípicos; se recomienda usar el conjunto conformal y el indicador de fiabilidad top-3 para filtrar.
- No se documentan sesgos específicos en la información disponible.
- Licencia Apache-2.0 tanto para código como para pesos, sin restricciones conocidas para uso comercial; el encoder base también es Apache-2.0 y los datos USPTO son de dominio público.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria amplia del modelo.
- Los pesos binarios se almacenan localmente bajo `weights/` y deben publicarse vía Hugging Face Hub o Git LFS; verificar la disponibilidad real de los artefactos antes de integrarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hameduddin/benchwork-cpc-classifier
- Documentación del modelo (referenciada en la model card): `docs/MODEL-CARD.md`
- Avisos de terceros: `THIRD-PARTY-NOTICES.md`
- Guía de contribución: `CONTRIBUTING.md`
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
