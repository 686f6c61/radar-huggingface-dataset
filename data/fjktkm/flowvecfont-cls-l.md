# fjktkm/flowvecfont-cls-l

## Resumen

FVF-CLS/L (FlowVecFont CLS Large) es un modelo de generación de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, publicado en el repositorio de Hugging Face del usuario fjktkm. El modelo genera el contorno vectorial de un glifo a partir de dos condiciones discretas: un identificador de fuente (font ID) y un identificador de carácter (character ID). Los latentes generados se decodifican a contornos vectoriales mediante el VAE incluido, FVF-VAE, también publicado por el mismo autor.

La arquitectura se basa en flow matching latente sobre un transformer de 24 capas con anchura 1024, 16 cabezas de atención y FFN de 4096, sumando 586 millones de parámetros en total, incluyendo el VAE congelado de 14 millones. El modelo se entrenó durante 1 millón de pasos sobre el conjunto de Google Fonts (commit 47d54ca1).

Su relevancia radica en abordar la generación de fuentes vectoriales escalables como alternativa a los pipelines tradicionales de diseño tipográfico, permitiendo sintetizar glifos nuevos para fuentes existentes sin intervención manual. El modelo se distribuye bajo licencia MIT y el artículo asociado está disponible en arXiv (2611.32327).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching latente (24 capas, anchura 1024, 16 cabezas, FFN 4096) más VAE congelado (FVF-VAE) |
| Parametros totales | 586M (incluye el VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre identificadores de fuente y carácter, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch (model.ckpt) |
| Condicionamiento | font ID y character ID |
| Pasos de entrenamiento | 1M |
| Tamano del repositorio | 2.3 GB |

## Arquitectura y entrenamiento

El modelo emplea flow matching en el espacio latente de un VAE de fuentes vectoriales (FVF-VAE, 14M de parámetros, congelado durante el entrenamiento). La red generativa es un transformer de 24 capas con anchura 1024, 16 cabezas de atención y FFN de 4096, condicionado por un font ID y un character ID. La salida son latentes que el VAE decodifica a contornos vectoriales del glifo.

El entrenamiento se realizó durante 1 millón de pasos sobre el conjunto de Google Fonts fijado en el commit 47d54ca1, que el repositorio de código incluye como submódulo. Las fuentes no se redistribuyen con el modelo. No se especifican en la información disponible detalles sobre composición exacta del dataset, uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de glifos vectoriales a partir de un identificador de fuente y un identificador de carácter.
- Producción de contornos vectoriales (outlines) mediante decodificación con FVF-VAE.
- Condicionamiento por estilo de fuente (font ID) y por carácter (character ID).
- Generación de glifos para fuentes existentes del conjunto de entrenamiento.
- Evaluación sobre splits de test definidos en el repositorio de código (SFSC).
- No se documentan capacidades de tool calling, agentes, multilingüismo textual, visión, audio ni modo de razonamiento.

## Casos de uso

- Extensión de fuentes existentes: generar glifos faltantes para una fuente dada usando su font ID y el character ID del nuevo carácter, útil para completar coberturas de alfabetos o símbolos.
- Prototipado tipográfico: explorar rápidamente variantes de glifos para una fuente antes de la producción manual en herramientas de diseño vectorial.
- Generación de conjuntos de glifos para localizaciones: sintetizar caracteres de alfabetos adicionales manteniendo el estilo de la fuente original.
- Investigación en generación vectorial: servir como baseline reproducible para experimentos de flow matching aplicado a gráficos vectoriales, con código y pesos públicos.
- Automatización de pipelines de fuentes: integrar la generación de glifos en flujos de CI para validar cobertura de caracteres de una fuente antes de su publicación.
- Docencia y experimentación: usar el modelo y su VAE asociado para estudiar representaciones latentes de contornos vectoriales y modelos generativos condicionados por identificadores discretos.

## Benchmarks y rendimiento

Resultados reportados en el artículo sobre el split SFSC:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0136 | 0.0358 | 0.8863 | 0.0685 | 6.51 | 0.74 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 586M de parámetros en precisión completa se estima en torno a 2,5-3 GB solo para pesos, más memoria del VAE y de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer con al menos 8 GB de VRAM debería ser suficiente para inferencia en fp16.
- Cabe en GPU consumer: previsiblemente sí, aunque no se documenta oficialmente.
- Opciones de despliegue: el flujo oficial usa `uv` y el comando `flow-cls test` del repositorio de código con el checkpoint `model.ckpt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de generación de fuentes vectoriales ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo está condicionado por font ID y character ID, por lo que solo puede generar glifos de fuentes y caracteres presentes en el conjunto de entrenamiento (Google Fonts en el commit indicado).
- No se documentan capacidades de generalización a fuentes o caracteres fuera del vocabulario de entrenamiento.
- No se especifican sesgos conocidos ni evaluación de sesgos en la información disponible.
- El repositorio incluye 2.3 GB de pesos en formato de checkpoint de PyTorch; no se ofrecen versiones cuantizadas.
- La licencia MIT permite uso comercial, pero las fuentes de entrenamiento (Google Fonts) no se redistribuyen y están sujetas a sus propias licencias.
- El modelo no procesa texto ni lenguaje natural; no debe evaluarse como modelo de lenguaje.
- No se documentan limitaciones de contexto, idioma ni latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-l
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Artículo arXiv: https://arxiv.org/abs/2611.32327
- Repositorio de código: https://github.com/fjktkm/flowvecfont
- Dataset de entrenamiento (Google Fonts, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
