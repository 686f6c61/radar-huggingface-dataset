# fjktkm/flowvecfont-str-l

## Resumen

FVF-STR/L (FlowVecFont Style-Reference, variante Large) es un modelo de generacion de glifos vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka. Dado un identificador de caracter y cuatro glifos de referencia de una fuente objetivo, el modelo genera el contorno vectorial del caracter solicitado en el estilo de esas referencias. Se enmarca en la linea de investigacion de generacion de fuentes vectoriales, un problema historicamente abordado con arquitecturas especificas por caracter o con modelos de imagen rasterizada que requieren vectorizacion posterior.

El modelo emplea flow matching latente: un transformer de 24 capas y anchura 1024 predice un campo de flujo en el espacio latente, y un VAE (FVF-VAE) decodifica ese latente en contornos vectoriales. La condicion de estilo se aporta mediante cuatro glifos de referencia, y la condicion de caracter mediante su ID. El conjunto suma 582M parametros, incluido el VAE congelado de 14M.

Es relevante por su enfoque puramente vectorial (sin pasar por pixeles) y por su escalabilidad: se entrena sobre el corpus completo de Google Fonts y se evalua con metricas de distancia de contorno, similitud estructural y FID sobre los splits SFSC y UFSC. La licencia MIT y la publicacion del codigo y los pesos facilitan su reproduccion y su uso en pipelines de diseno tipografico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow matching latente) + VAE decodificador |
| Parametros totales | 582M (incluye VAE congelado de 14M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (generacion de glifos, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (.ckpt) |
| Capas del transformer | 24 |
| Anchura | 1024 |
| Cabezas de atencion | 16 |
| Dimension FFN | 4096 |
| Condicion de estilo | 4 glifos de referencia |
| Condicion de caracter | ID de caracter |
| Pasos de entrenamiento | 1M |

## Arquitectura y entrenamiento

El modelo es un transformer de 24 capas, anchura 1024, 16 cabezas de atencion y FFN de 4096 dimensiones, entrenado con flow matching en un espacio latente. La entrada combina una condicion de estilo (cuatro glifos de referencia de la fuente objetivo) con una condicion de caracter (el ID del caracter a generar). El transformer predice el flujo que transforma ruido en un latente correspondiente al glifo; ese latente se decodifica mediante el FVF-VAE (14M parametros, congelado durante el entrenamiento del modelo de flujo) en contornos vectoriales.

El entrenamiento se realizo durante 1M pasos sobre Google Fonts en el commit `47d54ca1`. No se especifica en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente. La innovacion principal es la generacion directa de geometria vectorial mediante flow matching latente, evitando la generacion rasterizada y la vectorizacion posterior, y condicionando el estilo con un numero reducido de glifos de referencia, lo que permite adaptarse a fuentes nuevas con pocas muestras.

## Capacidades

- Generacion de glifos vectoriales en el estilo de una fuente de referencia a partir de cuatro glifos de ejemplo.
- Condicionamiento por ID de caracter, lo que permite solicitar caracteres concretos de un repertorio.
- Salida en formato vectorial (contornos), apta para integracion directa en flujos de diseno tipografico.
- Transferencia de estilo entre fuentes: dado un conjunto pequeno de glifos de una fuente nueva, genera el resto de caracteres con ese estilo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de capacidades multimodales de vision general, audio ni thinking mode.
- Multilingue en el sentido de que puede generar glifos de distintos sistemas de escritura presentes en Google Fonts, si bien no se documenta el repertorio exacto cubierto.

## Casos de uso

- Extension de fuentes incompletas: dado un conjunto de cuatro glifos de una fuente con cobertura parcial, generar los caracteres faltantes con estilo coherente, reduciendo el trabajo manual de un disenador tipografico.
- Prototipado rapido de tipografias: generar un borrador completo de una fuente a partir de unos pocos glifos de referencia para evaluar el estilo antes de la produccion final.
- Localizacion de fuentes: generar glifos para alfabetos o conjuntos de caracteres adicionales manteniendo el estilo de la fuente original, util para ampliar la cobertura linguistica de una tipografia existente.
- Creacion de variantes estilisticas: usar distintos conjuntos de cuatro glifos de referencia para producir variantes de una misma fuente (por ejemplo, pesos o estilos alternativos) sin reentrenar el modelo.
- Generacion de assets vectoriales para interfaces: producir glifos sueltos en formato vectorial para su uso en iconografia o rotulacion dentro de pipelines de diseno automatizado.
- Investigacion en generacion vectorial: servir como linea base reproducible (codigo y pesos publicados bajo MIT) para comparar metodos de flow matching aplicados a geometria vectorial.
- Automatizacion de pruebas de fuentes: generar glifos de prueba para validar pipelines de renderizado, hinting o metricas tipograficas antes de disponer de la fuente final.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en el paper sobre los splits SFSC y UFSC:

| Split | CD (distancia de Chamfer) | L1 | SSIM | LPIPS | FID | Fallos (%) |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0209 | 0.0479 | 0.8528 | 0.1016 | 11.53 | 1.43 |
| UFSC | 0.0217 | 0.0511 | 0.8458 | 0.1066 | 11.68 | 1.89 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de generacion de fuentes vectoriales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 582M parametros en precision completa (fp32) el modelo ronda los 2,3 GB de pesos, por lo que en fp16 cabria en GPUs consumer con 8 GB o mas, aunque no se confirma en la documentacion.
- GPU recomendadas: no especificadas; por tamano, una RTX 4090 o una A100 serian suficientes, pero no hay datos oficiales de latencia o throughput.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint (2,3 GB), aunque no se documenta.
- Opciones de despliegue: el repositorio oficial usa PyTorch Lightning y `uv` para ejecutar la evaluacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de generacion de fuentes vectoriales con los que establecer una comparativa de parametros, contexto o rendimiento. Se indica "no disponible".

## Limitaciones y advertencias

- Modelo especializado en generacion de glifos: no es un modelo de lenguaje ni un modelo multimodal general.
- Depende de cuatro glifos de referencia de calidad; referencias pobres o atipicas pueden degradar el estilo generado.
- Tasa de fallos reportada del 1,43 % (SFSC) y 1,89 % (UFSC): existe un porcentaje no despreciable de generaciones defectuosas que requiere filtrado o regeneracion.
- Entrenado sobre Google Fonts, por lo que su cobertura y sesgos reflejan la distribucion de ese corpus (predominio de determinados sistemas de escritura y estilos).
- No se documentan sesgos especificos ni el repertorio exacto de caracteres cubiertos.
- Licencia MIT permite uso comercial, pero el dataset de entrenamiento (Google Fonts) no se redistribuye y las fuentes tienen sus propias licencias; conviene revisar la procedencia de los glifos generados en contextos comerciales.
- Pesos en formato `.ckpt` de PyTorch Lightning, no en safetensors ni GGUF; requiere el codigo oficial para su uso.
- No hay datos publicados sobre cuantizacion ni sobre rendimiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-l
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Codigo (GitHub): https://github.com/fjktkm/flowvecfont
- Dataset de entrenamiento (Google Fonts, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
