# emasquil/vggt-delta

## Resumen

VGGT-Delta es un modelo de visión por computador orientado a la detección de cambios físicos entre pares de imágenes RGB. Lo desarrolla el usuario emasquil y se publica como un checkpoint de inferencia que contiene únicamente una cabeza de cambio ("change head") de 4.372.624 parámetros, entrenada durante una época sobre los conjuntos de datos KC-3D y KC-3D-Hard. La cabeza se apoya en un backbone VGGT-Ω de 1.000 millones de parámetros que permanece congelado y se distribuye por separado.

El modelo no es un modelo de lenguaje ni un transformer generativo de texto: es un componente especializado que produce probabilidades densas de cambio para dos vistas emparejadas (antes y después). Su relevancia radica en que reutiliza las representaciones geométricas de un backbone de reconstrucción 3D (VGGT-Ω) para una tarea downstream de detección de cambios, con un coste de entrenamiento bajo (una sola época) y una cabeza ligera.

La información publicada es escasa: el repositorio ocupa 0,0 GB en Hugging Face, no declara licencia ni idiomas, y no incluye resultados de benchmarks en la model card. La fecha de creación indicada es 2026-12-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de deteccion de cambios (change head) sobre backbone VGGT-Ω congelado; la model card la describe como "omega-dino-dpt" (DINO + DPT) |
| Parametros totales | 4.372.624 (solo la cabeza); el backbone VGGT-Ω 1B se distribuye aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de pares de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint PyTorch (.pt) con fichero SHA256SUMS para verificacion de integridad |

## Arquitectura y entrenamiento

La arquitectura combina un backbone VGGT-Ω de 1.000 millones de parámetros, congelado durante el entrenamiento, con una cabeza de cambio de 4.372.624 parámetros. El nombre del checkpoint (`omega-dino-dpt-hard6415-oneepoch-s0.pt`) sugiere una cabeza de tipo DPT (Dense Prediction Transformer) construida sobre características DINO extraídas del backbone. El modelo recibe un par de vistas RGB y emite probabilidades densas de cambio para ambas vistas.

El entrenamiento de la cabeza se realizó durante una única época sobre los conjuntos KC-3D y KC-3D-Hard. La model card indica que los pesos publicados son idénticos al snapshot de la época 1 evaluado, con hash SHA-256 `bbc95eb53bfc14e9164eee1c9b81a1ec81ec8af9af54dc20d55d1b949fd5206c`. No se especifican el número de tokens, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a esta tarea).

## Capacidades

- Detección de cambios físicos entre pares de imágenes RGB emparejadas (antes/después).
- Generación de probabilidades densas de cambio para cada una de las dos vistas.
- Producción de un manifiesto de predicción junto con los mapas de probabilidad.
- Ejecución en dispositivo CUDA mediante la herramienta `vggt-delta-dpt-predict`.
- Verificación de integridad de los pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Monitorización de obra o construcción: comparar capturas periódicas de una misma escena para detectar cambios físicos (elementos añadidos, retirados o movidos) y priorizar la revisión humana.
- Inspección de infraestructuras: procesar pares de imágenes antes/después de mantenimiento para verificar que las intervenciones se han ejecutado y localizar alteraciones no previstas.
- Detección de daños o alteraciones en entornos controlados: usar los mapas densos de probabilidad para señalar regiones con cambios significativos entre dos tomas.
- Control de calidad en fabricación: comparar imágenes de una pieza o montaje en dos instantes para detectar desviaciones geométricas o de estado.
- Investigación en visión 3D: servir como componente de evaluación de representaciones geométricas de VGGT-Ω en tareas de change detection, reutilizando el backbone congelado.
- Análisis de escenas con datos sintéticos: emplear KC-3D y KC-3D-Hard como referencia para experimentar con la cabeza y adaptarla a nuevos dominios mediante fine-tuning.
- Automatización de pipelines de revisión visual: integrar el manifiesto de predicción y los mapas de probabilidad en flujos que requieran un primer filtrado automático antes de la inspección manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone VGGT-Ω de 1B parámetros y la cabeza de 4,37 M condicionan el consumo, pero no se publican cifras.
- GPU recomendadas: se requiere un dispositivo CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: herramienta CLI `vggt-delta-dpt-predict` del repositorio de GitHub; descarga de artefactos mediante `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de cambios ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información muy limitada: no se declara licencia, lo que impide determinar si el uso comercial está permitido.
- Entrenamiento de una sola época sobre KC-3D y KC-3D-Hard: la generalización a otros dominios no está documentada.
- Requiere aceptar los términos del modelo VGGT-Ω de Facebook y autenticarse en Hugging Face para descargar el backbone.
- Dependencia de un backbone externo congelado: el rendimiento final está acotado por VGGT-Ω y por la compatibilidad de versiones.
- Solo inferencia en CUDA según la model card; no se documenta soporte para CPU.
- Riesgo de falsos positivos o negativos en escenas con cambios de iluminación, oclusión o punto de vista no controlados; no se aportan métricas de robustez.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/emasquil/vggt-delta
- Repositorio de código: https://github.com/emasquil/vggt-delta
- Backbone VGGT-Ω (Facebook): https://huggingface.co/facebook/VGGT-Omega
