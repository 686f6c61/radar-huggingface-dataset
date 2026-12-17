# benf22/will-it-render

## Resumen

Will It Render (AttnSteer) es un conjunto de artefactos de investigación publicado por Ben Fishman, Dvir Samuel, Gal Chechik e Idan Schwartz (Bar-Ilan University y NVIDIA) que aborda un problema concreto de los modelos de generación de vídeo a partir de texto: no todos los objetos solicitados en el prompt acaban apareciendo en el vídeo generado. La propuesta entrena un modelo muy pequeño (37 000 parámetros) sobre los mapas de atención cruzada del generador para predecir, paso a paso del proceso de difusión, si cada objeto solicitado se renderizará, y utiliza esa predicción como señal diferenciable de guiado (steering) en tiempo de inferencia, sin reentrenar el modelo base ni definir objetivos manuales.

El repositorio no contiene un modelo generativo en sí, sino los checkpoints de las sondas (probes) por backbone y por paso de denoising, los latentes semilla precalculados, las etiquetas de evaluación del paper y los conjuntos de datos de entrenamiento. Los backbones soportados son Wan2.1-T2V-1.3B (`wan`), LTX-2 (`ltx` y `ltx_timeline`, este último con control temporal por fotograma) y CogVideoX-5B (`cogvideox`). El paquete de checkpoints ocupa aproximadamente 3 MB en total, lo que lo hace extremadamente ligero frente a los modelos de difusión sobre los que actúa.

Es relevante porque ofrece una vía de mejora de fidelidad prompt-vídeo a coste computacional muy bajo (solo retropropagación a través de la pérdida de la sonda hacia el latente durante la generación) y porque publica junto al método un test set de 473 prompts con semillas y métricas de presencia de objetos (det-all y det-ratio) que pueden aplicarse a vídeos de cualquier modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de atención (AttnSteer) sobre mapas de atención cruzada de modelos de difusión text-to-video; un modelo por paso de denoising |
| Parametros totales | 37 000 parámetros (sonda); checkpoints totales del repo ~3 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints son `probe_step_NNN.pt` en PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) para checkpoints de sonda y latentes semilla; CSV para los conjuntos de entrenamiento |

## Arquitectura y entrenamiento

AttnSteer no es un generador de vídeo, sino un mecanismo de guiado acoplado a un generador de difusión existente. Para cada backbone y cada paso de denoising se entrena una sonda pequeña que observa los mapas de atención cruzada dirigidos a cada palabra del prompt y predice si el objeto correspondiente aparecerá en el vídeo final. En inferencia, la pérdida de esa sonda se retropropaga hasta el latente ruidoso, de modo que el muestreo se desplaza hacia regiones donde el objeto solicitado sí se renderiza. El procedimiento no requiere reentrenar el modelo base ni diseñar funciones objetivo a mano.

Los datos de entrenamiento se distribuyen por backbone en `datasets/training/` (`wan.csv`, `ltx.csv`, `cogvideox.csv`), con prompt, semilla, partición train/val y etiqueta de presencia de objeto. La geometría de captura de atención con la que se entrenó cada sonda se guarda en `extraction_config.yaml` dentro de `checkpoints/<backbone>/`. El repositorio incluye además `seed_latents/<backbone>/<model>/<resolution>/seed_<N>__<gpu-tag>.pt`, latentes iniciales precalculados que solo reproducen exactamente sobre el tipo de GPU con el que fueron etiquetados (`__h100`, `__ctxa100`, `__a100`); con otras semillas el ruido se regenera al vuelo y la reproducibilidad queda limitada a una misma arquitectura de GPU. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de presencia de objetos en generación text-to-video: estima, por paso de denoising, si cada objeto solicitado se renderizará.
- Guiado diferenciable en inferencia (attention steering) para forzar la aparición de objetos ausentes, sin reentrenar el generador.
- Compatibilidad con varios backbones: Wan2.1-T2V-1.3B, LTX-2 (incluido control temporal por fotograma con `ltx_timeline`) y CogVideoX-5B.
- Entrenamiento de sondas propias: extracción de características de atención cruzada de un backbone y entrenamiento de un modelo de steering nuevo.
- Evaluación de fidelidad prompt-vídeo: métricas det-all y det-ratio de presencia de objetos aplicables a vídeos de cualquier modelo, reproducibles sin GPU mediante `will_it_render.evaluation.paper_table`.
- Conjunto de evaluación de 473 prompts con semillas (WIR test set).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Auditoría de fidelidad de generadores text-to-video: usar las métricas det-all y det-ratio sobre los vídeos producidos por un modelo propio para cuantificar qué fracción de los objetos pedidos en el prompt aparece realmente, sin necesidad de GPU para reproducir la tabla del paper.
- Mejora de un pipeline de generación existente: integrar `wir-run` con el bundle descargado para un backbone concreto (por ejemplo `wan`) y aplicar el guiado en inferencia cuando el prompt exige varios objetos y alguno tiende a desaparecer.
- Control temporal en vídeo: con el backbone `ltx_timeline`, aplicar steering por fotograma para que un objeto aparezca o desaparezca en un intervalo concreto del clip.
- Investigación en mecanismos de atención: reutilizar `extraction_config.yaml` y los CSV de entrenamiento para estudiar cómo se distribuye la atención cruzada hacia cada palabra a lo largo de los pasos de denoising.
- Entrenamiento de sondas para un backbone nuevo: extraer características de atención de un generador propio y entrenar un AttnSteer específico siguiendo el flujo del repositorio de código.
- Benchmarking reproducible de modelos de vídeo: emplear el WIR test set de 473 prompts con semillas fijas para comparar generadores bajo condiciones idénticas.
- Depuración de prompts en producción: detectar de forma automática prompts con objetos de baja probabilidad de renderizado antes de servir la generación a un usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona una tabla del paper con métricas det-all y det-ratio reproducible mediante `will_it_render.evaluation.paper_table`, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM para la sonda: despreciable (37 000 parámetros, checkpoints de ~3 MB en total).
- VRAM para inferencia: la determina el backbone de difusión, no AttnSteer. Wan2.1-T2V-1.3B es el más ligero de los soportados; CogVideoX-5B y LTX-2 requieren bastante más memoria. No se proporcionan cifras concretas de VRAM en la información disponible.
- GPU recomendadas: los latentes semilla están etiquetados para H100 (`__h100`), A100 con CTX (`__ctxa100`) y A100 (`__a100`), lo que indica que el flujo de referencia se ha ejecutado en GPU de centro de datos.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el flujo oficial es `pip install -e .` del repositorio de código, exportar `VP_WAN_ROOT` (o el root del backbone correspondiente), descargar artefactos con `python -m scripts.download_artifacts --backbone <bb>` y ejecutar `wir-run --bundle "$bundle" --prompt ... --target-words ... --seed ...`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (guiado de atención en difusión text-to-video) ni cifras de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere un backbone de difusión compatible (Wan2.1-T2V-1.3B, LTX-2 o CogVideoX-5B) y el repositorio de código asociado para funcionar.
- La receta de steering no está en este repositorio de Hugging Face, sino en `configs/steering/<backbone>.yaml` del repositorio de GitHub; sin ella los checkpoints no son directamente utilizables.
- Reproducibilidad dependiente de la GPU: los latentes semilla precalculados solo reproducen exactamente sobre el tipo de GPU con el que fueron etiquetados; con otras semillas el ruido se regenera y la reproducibilidad queda restringida a una misma arquitectura de GPU.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamaño del repo es de 0,0 GB según la metadata de Hugging Face, lo que sugiere que los artefactos pueden no estar completamente subidos o que la metadata no refleja su contenido real.
- No se documentan sesgos conocidos, tasas de alucinación, cobertura idiomática ni limitaciones de contexto.
- La licencia MIT permite uso comercial, pero el uso en producción depende también de las licencias de los backbones subyacentes (Wan2.1, LTX-2, CogVideoX), que no se detallan en la información disponible.
- Al ser un artefacto de investigación con fecha de creación en 2026, la madurez y el soporte del código asociado no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/benf22/will-it-render
- Project page: https://benf22.github.io/will-it-render/
- arXiv: https://arxiv.org/abs/2611.40949
- Código: https://github.com/benf22/will-it-render-code
- Dataset (WIR test set): https://huggingface.co/datasets/benf22/wir-testset
