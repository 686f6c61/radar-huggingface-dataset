# fjktkm/flowvecfont-cls-b

## Resumen

FVF-CLS/B es un modelo de generacion de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka (repositorio `fjktkm/flowvecfont`), presentado en el articulo "FlowVecFont: Scalable Vector Font Generation via Latent Flow Matching" (arXiv:2611.32327). El modelo genera el contorno vectorial de un glifo a partir de dos condiciones discretas: un identificador de fuente (font ID) y un identificador de caracter (character ID). Pertenece a la familia FlowVecFont (FVF) y utiliza un esquema de flow matching en el espacio latente, cuyos latentes son decodificados a contornos vectoriales por el VAE incluido, FVF-VAE.

La arquitectura es un transformer de 12 capas con anchura 768, 12 cabezas de atencion y FFN de 3072, con 230M parametros totales (incluyendo el VAE congelado de 14M). Se entreno durante 1M de pasos sobre el corpus de Google Fonts fijado en el commit `47d54ca1`. El modelo se distribuye con licencia MIT y un repositorio de 0,9 GB.

Su relevancia practica radica en que aborda la generacion de fuentes vectoriales (outlines) de forma escalable mediante flow matching latente, en lugar de enfoques autoregresivos o basados en pixeles, lo que permite evaluar la generacion sobre splits de test con metricas especificas de dominios de fuentes (CD, L1, SSIM, LPIPS, FID y tasa de fallo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas, anchura 768, 12 cabezas, FFN 3072) con flow matching latente y VAE decodificador (FVF-VAE) |
| Parametros totales | 230M (incluye VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de glifos, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-CLS/B es un modelo de flow matching en espacio latente. La generacion se condiciona mediante dos entradas discretas: el identificador de fuente (font ID) y el identificador de caracter (character ID). El transformer de 12 capas y anchura 768 produce latentes que son decodificados a contornos vectoriales por el FVF-VAE, un VAE congelado de 14M parametros que se distribuye por separado (`fjktkm/flowvecfont-vae`). El modelo se entreno durante 1M de pasos.

Los datos de entrenamiento provienen de Google Fonts en el commit `47d54ca1ebb14fd864695f1d39dc734f39017c33`, fijado como submódulo en el repositorio de codigo; las fuentes no se redistribuyen en el repositorio del modelo. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma evidente a un modelo de generacion de glifos). La innovacion tecnica destacable es el uso de flow matching latente para generar contornos vectoriales de forma escalable, con un VAE que traduce latentes a geometria vectorial.

## Capacidades

- Generacion de glifos vectoriales condicionada por font ID y character ID.
- Decodificacion de latentes a contornos vectoriales mediante el VAE incluido (FVF-VAE).
- Evaluacion sobre splits de test con metricas de calidad de fuentes (CD, L1, SSIM, LPIPS, FID y tasa de fallo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue en el sentido de texto; el dominio es la generacion de glifos.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Generacion de glifos para fuentes nuevas: dado un font ID y un character ID, el modelo produce el contorno vectorial del glifo, util para completar conjuntos de caracteres en proyectos de diseno tipografico.
- Prototipado tipografico rapido: permite generar glifos individuales para evaluar estilos antes de producir una fuente completa, gracias a la condicion por font ID.
- Automatizacion de pipelines de diseno: integrable en flujos que necesiten generar variantes de glifos a partir de identificadores de fuente y caracter, decodificando los latentes con FVF-VAE.
- Investigacion en generacion vectorial: sirve como referencia reproducible para comparar metodos de flow matching latente en dominios de graficos vectoriales, con splits y metricas definidos en el repositorio.
- Evaluacion de modelos de fuentes: el checkpoint permite reproducir los resultados del articulo sobre el split SFSC mediante el comando `flow-cls test` del repositorio.
- Extension de coberturas de fuentes: util para generar glifos de caracteres ausentes en una fuente existente identificada por su font ID, siempre que el character ID este dentro del espacio entrenado.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en el articulo (split SFSC):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SFSC | 0.0157 | 0.0431 | 0.8677 | 0.0853 | 11.86 | 1.17 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 230M parametros (incluyendo VAE de 14M) y el repositorio ocupa 0,9 GB, por lo que es viable en GPUs consumer.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer tipo RTX 4090 y superiores, aunque no se especifica.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de parametros, aunque no se documenta.
- Opciones de despliegue: el flujo documentado usa el repositorio `flowvecfont` con `uv` y el CLI de Hugging Face para descargar el checkpoint y ejecutar `flow-cls test`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El modelo pertenece a la categoria de generacion de fuentes vectoriales mediante flow matching latente, pero no se dispone de datos de alternativas para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual de texto; existe riesgo de generar glifos incorrectos o fallidos, reflejado en la tasa de fallo reportada (1,17 % en SFSC).
- Limitaciones de contexto o idioma: no se documenta longitud de contexto; el modelo no es multilingue en sentido textual, sino que opera sobre identificadores de fuente y caracter.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; no obstante, las fuentes de entrenamiento (Google Fonts) no se redistribuyen y pueden tener sus propias licencias.
- Caveats para produccion: el modelo requiere el VAE FVF-VAE para decodificar latentes a contornos vectoriales; el flujo de uso documentado esta orientado a evaluacion en splits de test mas que a un pipeline de produccion; no se documentan cuantizaciones ni formatos de despliegue estandar (GGUF, safetensors).

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-b
- VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Pagina del proyecto: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (datos de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
