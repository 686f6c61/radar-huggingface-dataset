# beemodels-lab/Z-Image-GSQ-RCO-GGUF

## Resumen

Z-Image-GSQ-RCO-GGUF es una compresión experimental del modelo de difusión texto-a-imagen Z-Image, desarrollado originalmente por Tongyi-MAI (Alibaba). El artefacto lo publica beemodels-lab como una investigación sobre asignación de precisión mixta en modelos de difusión, no como un lanzamiento oficial. El objetivo es determinar si una asignación por capas de 4, 5 y 6 bits permite mantener la calidad del modelo completo con un presupuesto medio de aproximadamente 4,5 bits por peso.

El modelo base cuenta con 6.154.908.736 parámetros y una arquitectura de difusión que se ejecuta con el codificador de texto Qwen3 y el VAE de FLUX. La compresión aplica la técnica RCO (asignación de precisión por capa minimizando el error de reconstrucción) y descarta el ajuste fino GSQ porque, aunque mejoraba la métrica local por capa, degradaba las métricas globales CLIP y LPIPS del modelo de difusión completo. El resultado es un GGUF de 28,3 GB con licencia Apache 2.0.

La relevancia actual reside en que demuestra empíricamente que la asignación de precisión mixta a 4,5 bpw puede mantener la calidad cercana a BF16 en un modelo de difusión, y en que documenta un resultado negativo relevante: las ganancias locales por capa no se transfieren al modelo completo. Es un artefacto de investigación útil para quien quiera reproducir o extender experimentos de cuantización mixta en difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (Z-Image, Tongyi-MAI) |
| Parametros totales | 6.154.908.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con precisión mixta: 188 capas Lineal a 4 bits, 56 a 5 bits y 32 a 6 bits; grupo de 128; media de 4,44089 bpw por capa Lineal (presupuesto de 4,5 bpw) |
| Idiomas soportados | No disponible (el codificador de texto es Qwen3, multilingüe, pero la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (diffusion GGUF); requiere el codificador de texto Qwen3 original y el VAE de FLUX de Z-Image |

## Arquitectura y entrenamiento

El modelo base Z-Image es un modelo de difusión texto-a-imagen de aproximadamente 6.150 millones de parámetros que se ejecuta en dos etapas: un codificador de texto Qwen3 procesa el prompt y un VAE de FLUX decodifica las latentes en imagen. La compresión de beemodels-lab no reentrena el modelo, sino que cuantiza cada capa Lineal a 4, 5 o 6 bits (grupo de 128) mediante RCO, que minimiza el error total de reconstrucción bajo un presupuesto global de 4,5 bpw. La asignación resultante es de 188 capas a 4 bits, 56 a 5 bits y 32 a 6 bits, con 4,44089 bpw de media por capa Lineal.

El autor también probó un ajuste fino GSQ durante 3 épocas. Aunque la métrica local de cada capa válida mejoró, las métricas globales del modelo de difusión (CLIP y LPIPS) empeoraron, por lo que GSQ no se incluye en los pesos publicados. Este es un hallazgo técnico central del artefacto: en este montaje, las ganancias por capa no se transfieren al modelo completo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (pipeline text-to-image).
- Compresión a 4,5 bpw con calidad próxima a BF16 según la model card.
- Ejecución con stable-diffusion.cpp usando el GGUF de difusión junto con el codificador Qwen3 y el VAE de FLUX.
- Capacidades multilingües heredadas del codificador Qwen3 (no detalladas en la model card).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de difusión, no un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en cuantización mixta: sirve para reproducir el experimento RCO a 4,5 bpw y comparar métricas CLIP y LPIPS frente a BF16 en un modelo de difusión de 6,1 mil millones de parámetros.
- Generación de imágenes en hardware con VRAM limitada: el GGUF de 28,3 GB permite ejecutar Z-Image con stable-diffusion.cpp en equipos donde BF16 no cabe, manteniendo calidad cercana según el autor.
- Pruebas de despliegue en CPU o GPU de gama media: stable-diffusion.cpp soporta ejecución en CPU, lo que facilita prototipos sin GPU dedicada.
- Evaluación de pipelines de cuantización: útil para medir si una asignación de precisión por capa basada en error de reconstrucción se traduce en calidad perceptual global.
- Docencia y divulgación: ejemplo documentado de resultado negativo (GSQ no transfiere al modelo completo) para explicar la diferencia entre métricas locales y globales.
- Base para experimentos de compresión posteriores: punto de partida para probar otras asignaciones de bits, grupos distintos de 128 u otras técnicas de ajuste fino.

## Benchmarks y rendimiento

La model card menciona métricas CLIP y LPIPS (presentadas en `assets/metrics.svg`) y afirma que la calidad del modelo completo se mantiene cerca de BF16, pero no incluye los valores numéricos en el texto. No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 28,3 GB, por lo que la inferencia requiere aproximadamente esa cifra de memoria si se carga completo; con offloading parcial puede reducirse.
- GPU recomendadas: no disponible en la model card; por tamaño, encaja en GPU con 32 GB o más (A100 40 GB, H100, RTX A6000) sin offloading.
- GPU de consumo: no cabe completa en tarjetas de 24 GB (RTX 4090, 3090) sin offloading o ejecución parcial en CPU.
- Opciones de despliegue: stable-diffusion.cpp es el runtime indicado por el autor; requiere además el codificador de texto Qwen3 original y el VAE de FLUX de Z-Image.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Z-Image-GSQ-RCO-GGUF (este) | 6.154.908.736 | GGUF mixto 4,5 bpw | Apache 2.0 | Compresión experimental, calidad cercana a BF16 según el autor |
| Tongyi-MAI/Z-Image (base) | 6.154.908.736 | Pesos originales (BF16) | Apache 2.0 | Modelo oficial sin comprimir; referencia de calidad |
| Otras cuantizaciones GGUF de Z-Image | No disponible | GGUF | No disponible | No se dispone de datos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información disponible.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un lanzamiento oficial; el autor lo califica explícitamente como experimental.
- El ajuste fino GSQ se descartó porque degradaba CLIP y LPIPS del modelo completo, aunque mejorara métricas locales.
- La afirmación de calidad cercana a BF16 procede del propio autor y no está respaldada por cifras numéricas en el texto de la model card.
- Requiere componentes adicionales (codificador Qwen3 y VAE de FLUX) que no están incluidos en el repo.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base Z-Image; no se detallan sesgos específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una compresión experimental conviene validar la calidad en el caso de uso concreto antes de producción.
- No hay información sobre idiomas soportados ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/beemodels-lab/Z-Image-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- stable-diffusion.cpp: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
