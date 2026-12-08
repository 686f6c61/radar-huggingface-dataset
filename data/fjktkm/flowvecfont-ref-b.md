# fjktkm/flowvecfont-ref-b

## Resumen

FVF-REF/B (FlowVecFont Reference/B) es un modelo de generación de tipografías vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, publicado en el repositorio de Hugging Face del usuario fjktkm. Se trata de un modelo de flow matching latente que genera el contorno vectorial de un glifo (un carácter concreto de una fuente) a partir de referencias de estilo y de carácter, y que se apoya en un VAE independiente (FVF-VAE) para decodificar los latentes en curvas vectoriales.

El modelo resuelve un problema específico del diseño tipográfico: la generación automática de fuentes completas a partir de un conjunto reducido de glifos de referencia. En lugar de rasterizar y vectorizar de forma heurística, FVF-REF/B opera directamente en un espacio latente de contornos vectoriales, lo que permite producir geometrías limpias y editables. Con 144M parámetros (incluyendo un VAE congelado de 14M) y una arquitectura transformer de 12 capas y anchura 768, es un modelo compacto orientado a la investigación y a la experimentación, no a la inferencia conversacional.

Su relevancia actual radica en que aborda la generación de gráficos vectoriales —un dominio menos explorado que la imagen raster— mediante flow matching, una técnica que ha demostrado buenos resultados en generación generativa. El modelo se publica con licencia MIT y va acompañado de un paper en arXiv y un repositorio de código que fija los datos de entrenamiento (Google Fonts) como submódulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas, anchura 768, 12 cabezas, FFN 3072) con flow matching latente; VAE congelado para decodificar a contornos vectoriales |
| Parametros totales | 144M (incluye el VAE congelado de 14M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por 4 glifos de estilo y 4 glifos de carácter de referencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre glifos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`model.ckpt`) |
| Tamano del repositorio | 0,6 GB |
| Pasos de entrenamiento | 1M |
| Condicionamiento de estilo | 4 glifos de referencia de la fuente objetivo |
| Condicionamiento de carácter | 4 glifos de referencia del carácter objetivo |

## Arquitectura y entrenamiento

FVF-REF/B es un modelo de flow matching latente. El transformer recibe como condición 4 glifos de referencia de la fuente objetivo (para capturar el estilo) y 4 glifos de referencia del carácter objetivo (para capturar la identidad del glifo), y genera un latente que el FVF-VAE decodifica en contornos vectoriales. La arquitectura del transformer es de 12 capas con anchura 768, 12 cabezas de atención y FFN de 3072 dimensiones, lo que da un total de 144M parámetros contando el VAE congelado de 14M.

El entrenamiento se realizó durante 1M pasos sobre Google Fonts, fijado en el commit `47d54ca1` del repositorio oficial, que el repositorio de código incluye como submódulo. La model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo generativo de gráficos vectoriales, el objetivo de entrenamiento es la pérdida de flow matching sobre latentes, no un ajuste por preferencias humanas. No se especifica el número de tokens ni el volumen total de glifos de entrenamiento.

## Capacidades

- Generación de glifos vectoriales a partir de referencias de estilo y de carácter.
- Transferencia de estilo tipográfico: dado un conjunto de glifos de una fuente, genera nuevos caracteres con el mismo estilo.
- Generación de caracteres no vistos: condicionado por glifos de referencia del carácter objetivo.
- Salida en formato vectorial (contornos), no raster, gracias al decodificador FVF-VAE.
- Evaluación cuantitativa sobre cuatro splits de test (SFSC, SFUC, UFSC, UFUC) con métricas de distancia de Chamfer, L1, SSIM, LPIPS, FID y tasa de fallo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de texto: es un modelo especializado en geometría vectorial de fuentes.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades multimodales fuera del dominio de glifos.

## Casos de uso

- Generación de fuentes completas a partir de un subconjunto de glifos: un diseñador aporta 4 glifos de referencia de su fuente y el modelo genera el resto de caracteres con el mismo estilo, acelerando la producción tipográfica.
- Prototipado rápido de tipografías: permite explorar variaciones de estilo de forma iterativa antes de la revisión manual, reduciendo el tiempo de bocetado.
- Extensión de fuentes existentes con caracteres ausentes: dado un conjunto de glifos de una fuente histórica o incompleta, el modelo puede proponer los caracteres que faltan manteniendo coherencia estilística.
- Investigación en generación de gráficos vectoriales: sirve como referencia reproducible (paper, código y pesos) para comparar métodos de flow matching aplicados a geometría vectorial.
- Creación de fuentes para scripts o alfabetos con pocos glifos de referencia: el condicionamiento por carácter permite adaptar el modelo a caracteres específicos con 4 ejemplos.
- Docencia y experimentación en modelos generativos: al ser un modelo compacto (144M) con licencia MIT y código público, es adecuado para cursos y talleres sobre flow matching y VAE.
- Automatización de pipelines de diseño editorial: integrado en un flujo de producción, puede generar variantes de glifos para maquetación y señalética una vez validados los resultados.

## Benchmarks y rendimiento

Resultados de evaluación reportados en el paper sobre los splits de test (CD: distancia de Chamfer, menor es mejor; L1: menor es mejor; SSIM: mayor es mejor; LPIPS: menor es mejor; FID: menor es mejor; Fail.: tasa de fallo, menor es mejor):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0268 | 0.0625 | 0.8219 | 0.1414 | 26.87 | 2.67 |
| SFUC | 0.0264 | 0.0634 | 0.8196 | 0.1428 | 28.22 | 2.66 |
| UFSC | 0.0273 | 0.0661 | 0.8155 | 0.1473 | 32.08 | 3.04 |
| UFUC | 0.0268 | 0.0669 | 0.8128 | 0.1485 | 35.10 | 3.39 |

No se han publicado en la información disponible comparaciones numéricas con otros modelos de generación de fuentes vectoriales; las definiciones de los splits se encuentran en el README del repositorio de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del modelo (144M parámetros, repositorio de 0,6 GB), la inferencia cabe holgadamente en GPUs de consumo, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible. Dado el tamaño, una GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente en principio, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí, aunque no se confirma en la información disponible.
- Opciones de despliegue: el flujo oficial usa `uv` y el CLI de Hugging Face para descargar el checkpoint y ejecutar la evaluación con el repositorio `flowvecfont`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otros generadores de fuentes vectoriales ni con modelos de flow matching aplicados a gráficos vectoriales, por lo que la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FVF-REF/B | 144M (incl. VAE 14M) | No aplica (condicionado por glifos) | MIT | Hugging Face, código en GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en generación de glifos vectoriales; no es un modelo de lenguaje ni admite texto libre.
- No se detallan sesgos conocidos; al entrenarse sobre Google Fonts, podría heredar sesgos de cobertura y estilo de ese corpus (predominio de determinadas familias tipográficas y scripts).
- Riesgo de alucinación geométrica: los contornos generados pueden ser incorrectos o incompletos; la propia model card reporta tasas de fallo de entre el 2,66 % y el 3,39 % según el split.
- Dependencia de la calidad y representatividad de los 4 glifos de referencia de estilo y de carácter; referencias pobres degradarán la salida.
- Limitaciones de idioma y script no documentadas; el rendimiento en alfabetos distintos de los predominantes en Google Fonts no está evaluado.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento (Google Fonts) no se redistribuyen y el usuario debe verificar las licencias de las fuentes de origen.
- El checkpoint se distribuye en formato PyTorch Lightning (`model.ckpt`) y requiere el repositorio de código y sus submódulos para la inferencia; no hay pipeline de Hugging Face ni formato GGUF.
- No hay información sobre cuantización, latencia ni requisitos de hardware oficiales, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-b
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Código (GitHub): https://github.com/fjktkm/flowvecfont
- README del código (definiciones de splits): https://github.com/fjktkm/flowvecfont#dataset
- Google Fonts (commit de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
- Documentación de uv: https://docs.astral.sh/uv/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
