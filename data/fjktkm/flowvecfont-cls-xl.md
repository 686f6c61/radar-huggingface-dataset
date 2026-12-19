# fjktkm/flowvecfont-cls-xl

## Resumen

FlowVecFont-cls-xl (FVF-CLS/XL) es un modelo de generación de fuentes vectoriales desarrollado por fjktkm (Takumu Fujioka y Gouhei Tanaka) que genera el contorno vectorial de un glifo a partir de un identificador de fuente y un identificador de carácter. Utiliza flow matching latente sobre un transformer de 28 capas y decodifica los latentes generados a contornos vectoriales mediante el VAE incluido (FVF-VAE). El problema que resuelve es la síntesis de fuentes vectoriales escalables sin necesidad de rasterizar ni reconstruir manualmente cada glifo, algo relevante para pipelines de diseño tipográfico automatizado.

El modelo cuenta con 817M parámetros, incluyendo el VAE congelado de 14M, y se entrenó durante 1M de pasos sobre Google Fonts. Su relevancia actual radica en que propone un enfoque de flow matching latente para gráficos vectoriales, una alternativa a los modelos de difusión habituales en generación de imágenes raster, y publica métricas de evaluación sobre el split SFSC junto con código reproducible.

La información disponible es limitada: la model card no detalla el contexto, los idiomas ni el formato de pesos, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 28 capas, ancho 1152, 16 cabezas, FFN 4608; flow matching latente con VAE congelado (FVF-VAE) |
| Parametros totales | 817M (incluye VAE congelado de 14M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-CLS/XL es un modelo de flow matching latente. El transformer, de 28 capas con ancho 1152, 16 cabezas de atención y FFN de 4608, recibe como condiciones un identificador de fuente (font ID) y un identificador de carácter (character ID) y genera latentes que el FVF-VAE decodifica en contornos vectoriales. El VAE está congelado durante el entrenamiento del modelo de flow matching.

El entrenamiento se realizó durante 1M de pasos sobre el conjunto de Google Fonts en el commit `47d54ca1`. No se dispone de información sobre el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO, que en cualquier caso no son habituales en este tipo de modelo generativo de gráficos vectoriales. La innovación técnica destacable es el uso de flow matching en el espacio latente para generar gráficos vectoriales, en lugar de difusión sobre píxeles.

## Capacidades

- Generación de glifos vectoriales condicionada por font ID y character ID.
- Decodificación de latentes a contornos vectoriales mediante el FVF-VAE incluido.
- Generación de fuentes vectoriales escalables (sin rasterización intermedia).
- Evaluación reproducible sobre el split SFSC mediante el código oficial.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación automática de glifos faltantes en una familia tipográfica: dado un font ID y un character ID, el modelo produce el contorno vectorial del carácter, útil para completar juegos de caracteres incompletos sin intervención manual.
- Prototipado rápido de fuentes: diseñadores pueden generar variantes de glifos a partir de una fuente de referencia y revisar los contornos vectoriales antes de refinar el diseño final.
- Pipelines de diseño gráfico automatizado: integración en herramientas que necesitan generar texto en estilos tipográficos concretos a partir de identificadores de fuente, con salida vectorial escalable.
- Investigación en generación de gráficos vectoriales: el modelo sirve como baseline reproducible para comparar enfoques de flow matching latente frente a difusión u otros métodos.
- Evaluación de modelos de fuentes: el split SFSC y las métricas CD, L1, SSIM, LPIPS, FID y tasa de fallo permiten comparar sistemáticamente modelos de generación de glifos.
- Creación de datasets sintéticos de fuentes vectoriales: el modelo puede generar glifos etiquetados por font ID y character ID para entrenar o evaluar otros modelos de tipografía.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split SFSC:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0131 | 0.0347 | 0.8894 | 0.0657 | 5.86 | 0.55 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3.3 GB, lo que da una idea del espacio en disco necesario para el checkpoint.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 817M parámetros en precisión completa se situaría en torno a 3-4 GB solo para pesos, pero no se confirma el tipo de precisión usado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros sería plausible en GPUs con 8 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: el flujo oficial usa `uv`, el CLI de Hugging Face y el repositorio `flowvecfont` con `flow-cls test`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de generación de fuentes vectoriales ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinación: no evaluado en la información disponible; la tasa de fallo reportada en SFSC es del 0,55 %.
- Limitaciones de contexto o idioma: no disponibles; el modelo opera con identificadores de fuente y carácter, no con texto libre.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero los datos de entrenamiento (Google Fonts) no se redistribuyen y cada fuente tiene su propia licencia que debe verificarse por separado.
- El modelo depende del FVF-VAE para decodificar latentes a contornos vectoriales; sin él no produce salida utilizable.
- La evaluación se limita al split SFSC; no hay datos de generalización a fuentes fuera del conjunto de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no hay evidencia de uso en producción por parte de la comunidad.
- El checkpoint está en formato Lightning (`model.ckpt`), no en safetensors ni GGUF, lo que limita su integración directa con herramientas de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-xl
- VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Página del proyecto: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (dataset): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
