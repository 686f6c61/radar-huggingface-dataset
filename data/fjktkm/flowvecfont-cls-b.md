# fjktkm/flowvecfont-cls-b

## Resumen

FVF-CLS/B (FlowVecFont class-conditional base) es un modelo de generación de tipografías vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka. Genera el contorno vectorial de un glifo a partir de dos condiciones discretas: un identificador de fuente (font ID) y un identificador de carácter (character ID). No produce texto ni imágenes rasterizadas: su salida es un conjunto de latentes que un VAE descodifica en contornos vectoriales, lo que lo sitúa en el nicho de la generación de fuentes para diseño y edición tipográfica programática.

El modelo emplea flow matching latente sobre un transformer de 12 capas y anchura 768, con 230M parámetros totales (incluyendo un VAE congelado de 14M). Se entrenó durante 1M de pasos sobre el repositorio de Google Fonts en un commit fijado, y se distribuye con licencia MIT junto con el código de entrenamiento e inferencia en GitHub.

Su relevancia es acotada pero clara: cubre la generación condicionada por identidad de fuente y carácter, una tarea donde la mayoría de aproximaciones trabajan con pocos estilos o requieren ajuste por fuente. Aquí el estilo se condiciona mediante un ID, lo que permite escalar a catálogos amplios de fuentes sin reentrenamiento por estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas, anchura 768, 12 cabezas, FFN 3072) con flow matching latente y VAE descodificador |
| Parametros totales | 230M (incluye VAE congelado de 14M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre glifos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (model.ckpt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

FVF-CLS/B es un modelo de flow matching en espacio latente. Un VAE previamente entrenado (FVF-VAE, 14M parámetros, congelado durante el entrenamiento de este modelo) codifica contornos vectoriales de glifos en latentes; el transformer aprende un campo de velocidad de flow matching condicionado por el ID de fuente y el ID de carácter para muestrear latentes nuevos, que el VAE descodifica de vuelta a contornos vectoriales. El transformer tiene 12 capas, anchura 768, 12 cabezas de atención y FFN de 3072.

El entrenamiento se realizó durante 1M de pasos sobre el repositorio de Google Fonts en el commit `47d54ca1`. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de ajuste fino con preferencias; únicamente indica la fuente de datos y que las fuentes no se redistribuyen con el modelo. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de glifos vectoriales condicionada por font ID y character ID.
- Producción de contornos vectoriales (no rasterizados) mediante descodificación con FVF-VAE.
- Generalización a estilos de fuente presentes en el entrenamiento a través de su identificador.
- Evaluación sobre splits de test definidos en el repositorio de código.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido textual: opera sobre caracteres identificados por ID.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Generación de glifos faltantes en una fuente: dado el font ID de una tipografía y el character ID de un símbolo ausente, el modelo produce un contorno coherente con el estilo, útil para completar coberturas de glifos en proyectos de diseño.
- Prototipado rápido de alfabetos: un diseñador puede muestrear caracteres de una fuente de referencia para explorar variantes antes de dibujar los definitivos.
- Aumento de datasets tipográficos: generar glifos sintéticos condicionados por estilo para ampliar corpus de entrenamiento de otros modelos de visión o de reconocimiento de fuentes.
- Herramientas de edición vectorial asistida: integrar la generación de contornos en editores SVG o flujos de trabajo con fuentes variables, aprovechando que la salida es vectorial y no rasterizada.
- Investigación en generación vectorial: servir de baseline reproducible (código y pesos abiertos con licencia MIT) para comparar métodos de flow matching aplicados a gráficos vectoriales.
- Evaluación de modelos de fuentes: usar los splits de test del repositorio para medir métricas de reconstrucción y realismo (CD, L1, SSIM, LPIPS, FID) en nuevos métodos.

## Benchmarks y rendimiento

Resultados reportados en el paper para el split SFSC:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0157 | 0.0431 | 0.8677 | 0.0853 | 11.86 | 1.17 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de texto, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 230M parámetros y pesos en FP32 el checkpoint ronda los 0,9 GB, por lo que la inferencia debería caber holgadamente en GPUs de consumo, aunque no se confirma oficialmente.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM libre debería ser suficiente.
- Cabe en GPU de consumo: probablemente sí, aunque el dato no está confirmado.
- Opciones de despliegue: el repositorio oficial usa `uv` y el CLI `flow-cls` con checkpoints de PyTorch Lightning; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de generación de fuentes vectoriales con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo genera glifos condicionados por IDs vistos en entrenamiento; no se documenta su comportamiento ante font IDs o character IDs fuera de la distribución.
- La salida depende del VAE FVF-VAE: sin él no se pueden obtener contornos vectoriales.
- No procesa texto ni lenguaje natural; no es un modelo de chat ni de generación de texto.
- No se documentan sesgos específicos, pero al entrenarse solo con Google Fonts el estilo generado queda limitado a la distribución de ese corpus.
- Riesgo de alucinación en el sentido de glifos malformados: la métrica de fallos reportada es del 1,17 % en SFSC, lo que implica que una fracción pequeña de generaciones no es válida.
- Licencia MIT para el modelo, pero las fuentes de entrenamiento no se redistribuyen y su uso puede estar sujeto a las licencias de cada fuente de Google Fonts.
- No hay información sobre cuantizaciones ni sobre formatos de despliegue en producción más allá del checkpoint de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-b
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Código: https://github.com/fjktkm/flowvecfont
- Dataset de entrenamiento (Google Fonts, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
