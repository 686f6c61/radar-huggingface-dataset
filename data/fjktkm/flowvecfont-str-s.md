# fjktkm/flowvecfont-str-s

## Resumen

FVF-STR/S (FlowVecFont Style Reference, variante pequeña) es un modelo de generación de fuentes vectoriales desarrollado por fjktkm (Takumu Fujioka y Gouhei Tanaka) que sintetiza el contorno vectorial de un glifo a partir de un identificador de carácter y cuatro glifos de referencia que definen el estilo tipográfico. Se basa en flow matching en espacio latente: un transformer genera latentes condicionados por estilo y carácter, y un VAE congelado (FVF-VAE) los decodifica a contornos vectoriales.

El modelo tiene 88 millones de parámetros en total, incluyendo el VAE congelado de 14 millones. El transformer consta de 12 capas, anchura 384, 6 cabezas de atención y FFN de 1536, y se entrenó durante 1 millón de pasos sobre Google Fonts. Es relevante porque aborda la generación de fuentes vectoriales —no imágenes rasterizadas— mediante flow matching latente, una aproximación escalable frente a métodos autoregresivos o basados en difusión píxel a píxel.

La ficha se publica bajo licencia MIT y el repositorio ocupa 0,4 GB. No se dispone de información sobre longitud de contexto, idiomas soportados ni formatos de cuantización en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching en espacio latente (12 capas, anchura 384, 6 cabezas, FFN 1536) + VAE congelado (FVF-VAE) |
| Parámetros totales | 88M (incluye 14M del VAE congelado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (la tarea es generación de glifos, no texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma FlowVecFont: un transformer de 12 capas y anchura 384 procesa la condición de estilo (4 glifos de referencia de la fuente objetivo) y la condición de carácter (Character ID) para predecir un campo de velocidades de flow matching en el espacio latente del VAE. Los latentes generados se decodifican mediante FVF-VAE a contornos vectoriales del glifo. El VAE está congelado durante el entrenamiento del transformer.

El entrenamiento se realizó durante 1 millón de pasos sobre el conjunto de Google Fonts en el commit `47d54ca1`. No se especifica en la información disponible el número de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en este tipo de tarea generativa). La innovación principal es el uso de flow matching latente para generar representaciones vectoriales directamente, en lugar de rasterizar glifos o generar secuencias de comandos de dibujo de forma autoregresiva.

## Capacidades

- Generación de glifos vectoriales condicionada por estilo: produce el contorno vectorial de un carácter a partir de un Character ID y 4 glifos de referencia de la fuente objetivo.
- Transferencia de estilo tipográfico: el estilo se define mediante ejemplos de referencia, no mediante un identificador de fuente fijo.
- Generación en espacio vectorial: los resultados son contornos vectoriales decodificados por FVF-VAE, no imágenes rasterizadas.
- Evaluación sobre splits de test SFSC y UFSC, con métricas de similitud de contornos y perceptuales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Extensión de fuentes tipográficas incompletas: dado un subconjunto de glifos existentes de una fuente, el modelo genera los glifos faltantes manteniendo el estilo a partir de 4 referencias.
- Creación rápida de fuentes a partir de unas pocas muestras: diseñadores pueden definir el estilo con 4 glifos y generar el resto del alfabeto vectorial para revisión posterior.
- Prototipado de familias tipográficas: generación de variantes estilísticas de una fuente existente para explorar direcciones de diseño antes de la producción manual.
- Automatización en pipelines de diseño editorial: generación de glifos para caracteres poco frecuentes o extensiones de alfabeto en proyectos con requisitos de cobertura.
- Investigación en generación de gráficos vectoriales: banco de pruebas reproducible (código, checkpoint y splits SFSC/UFSC) para comparar métodos de flow matching latente frente a alternativas.
- Localización de fuentes para alfabetos adicionales: si se dispone de glifos de referencia del estilo en el alfabeto objetivo, el modelo puede generar caracteres adicionales condicionados por estilo.

## Benchmarks y rendimiento

Resultados de test reportados en el paper (métricas: CD y L1 menores es mejor; SSIM mayor es mejor; LPIPS y FID menores es mejor; Fail. % menor es mejor):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0279 | 0.0688 | 0.8091 | 0.1554 | 35.09 | 3.11 |
| UFSC | 0.0285 | 0.0734 | 0.8000 | 0.1628 | 40.43 | 3.85 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos splits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 88M de parámetros totales (74M del transformer + 14M del VAE), la inferencia en precisión completa cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 1-2 GB, no confirmada en la documentación).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4090, etc.), aunque no está confirmado en la información proporcionada.
- Opciones de despliegue: el flujo documentado usa `uv`, Hugging Face CLI y PyTorch Lightning (`uv run flow-style-ref test --config configs/model/small.yaml --ckpt_path ...`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con datos verificables de parámetros, contexto, rendimiento y licencia. La comparativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre Google Fonts, el modelo hereda la distribución de estilos presente en ese corpus.
- Riesgo de alucinación: en generación de glifos, el equivalente son glifos mal formados o con topología incorrecta; la tasa de fallo reportada es del 3,11 % en SFSC y del 3,85 % en UFSC.
- Limitaciones de contexto o idioma: no se especifica cobertura de alfabetos ni de sistemas de escritura; la condición es un Character ID, por lo que la cobertura depende del conjunto de caracteres definido en el código.
- Restricciones de licencia: MIT, permisiva para uso comercial; las fuentes de entrenamiento (Google Fonts) no se redistribuyen en el repositorio y sus licencias individuales deben respetarse.
- Caveats para producción: el checkpoint es un `.ckpt` de PyTorch Lightning y requiere el repositorio de código y el VAE FVF-VAE para decodificar latentes; no se documentan formatos de exportación alternativos ni cuantizaciones.
- El modelo no es de propósito general: no genera texto, código ni realiza tareas de razonamiento; su uso está restringido a generación de glifos vectoriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-s
- Página del proyecto: https://flowvecfont.fjktkm.com/
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Repositorio GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- VAE FVF-VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Google Fonts (dataset de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
