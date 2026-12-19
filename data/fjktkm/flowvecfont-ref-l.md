# fjktkm/flowvecfont-ref-l

## Resumen

FVF-REF/L (FlowVecFont Reference Large) es un modelo de generacion de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, publicado por el usuario fjktkm. Genera el contorno vectorial (glifo) de un caracter a partir de glifos de referencia: cuatro glifos del estilo de la fuente objetivo y cuatro glifos del caracter objetivo. El modelo emplea flow matching en el espacio latente y decodifica los latentes resultantes mediante el VAE incluido, FVF-VAE.

La arquitectura es un transformer de 24 capas con anchura 1024, 16 cabezas de atencion y FFN de 4096, con 471M parametros totales (incluyendo el VAE congelado de 14M). Se entreno durante 1M de pasos sobre Google Fonts (commit 47d54ca1). Es relevante para tareas de diseno tipografico automatizado y generacion de fuentes vectoriales, un nicho donde la mayoria de los modelos generativos trabajan con imagenes raster en lugar de contornos vectoriales editables.

El modelo se distribuye bajo licencia MIT en un repositorio de 1.9 GB y se evalua sobre cuatro splits de test (SFSC, SFUC, UFSC, UFUC) con metricas de distancia de contorno, SSIM, LPIPS, FID y tasa de fallo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (24 capas, anchura 1024, 16 cabezas, FFN 4096) con flow matching en espacio latente y VAE decodificador |
| Parametros totales | 471M (incluye VAE congelado de 14M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre glifos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-REF/L es un modelo de flow matching latente. El transformer procesa como condicionamiento cuatro glifos de referencia del estilo de la fuente objetivo y cuatro glifos de referencia del caracter objetivo, y genera un latente que el VAE FVF-VAE (14M parametros, congelado) decodifica a contornos vectoriales. El transformer tiene 24 capas, anchura 1024, 16 cabezas de atencion y FFN de 4096, sumando 471M parametros en total.

El entrenamiento se realizo durante 1M de pasos sobre el conjunto de Google Fonts fijado en el commit 47d54ca1. No se proporcionan datos sobre el numero de tokens, la composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la generacion directa en espacio vectorial mediante flow matching latente, lo que permite producir contornos editables en lugar de imagenes raster.

## Capacidades

- Generacion de glifos vectoriales a partir de referencias de estilo y de caracter.
- Condicionamiento de estilo mediante cuatro glifos de la fuente objetivo.
- Condicionamiento de caracter mediante cuatro glifos del caracter objetivo.
- Decodificacion de latentes a contornos vectoriales con el VAE incluido (FVF-VAE).
- Generacion de fuentes vectoriales editables, no raster.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.
- No se documenta modo thinking, vision general ni audio.

## Casos de uso

- Generacion de glifos para fuentes nuevas: dado un conjunto de cuatro glifos de referencia de un estilo de fuente, el modelo genera el contorno vectorial de un caracter objetivo usando cuatro glifos de referencia de ese caracter. Es adecuado porque trabaja directamente en espacio vectorial y produce contornos editables.
- Extension de fuentes existentes a nuevos caracteres: para una fuente con cobertura parcial, se usan glifos existentes como referencias de estilo y de caracter para completar el conjunto de glifos. El condicionamiento dual (estilo y caracter) permite mantener coherencia estilistica.
- Prototipado tipografico rapido: disenadores pueden generar candidatos de glifos a partir de unas pocas referencias antes de refinar manualmente en herramientas de edicion vectorial.
- Generacion de variantes de estilo: cambiando los cuatro glifos de referencia de estilo se pueden explorar variaciones estilisticas de un mismo caracter sin reentrenar el modelo.
- Automatizacion de pipelines de fuentes: el modelo se puede integrar en scripts de generacion y evaluacion sobre splits de test mediante el repositorio de codigo `flowvecfont`.
- Investigacion en generacion vectorial: sirve como referencia reproducible (licencia MIT, checkpoint y codigo publicos) para comparar metodos de generacion de fuentes vectoriales con flow matching.

## Benchmarks y rendimiento

Resultados de test reportados en el paper:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0238 | 0.0529 | 0.8416 | 0.1166 | 14.80 | 1.94 |
| SFUC | 0.0236 | 0.0536 | 0.8394 | 0.1178 | 15.34 | 2.07 |
| UFSC | 0.0244 | 0.0560 | 0.8353 | 0.1216 | 16.59 | 2.34 |
| UFUC | 0.0240 | 0.0572 | 0.8319 | 0.1233 | 18.86 | 2.28 |

Las definiciones de los splits se documentan en el README del repositorio de codigo. No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 471M parametros, el checkpoint en precision completa ocuparia aproximadamente 1.9 GB en pesos (coherente con el tamano del repo), pero no se documenta el consumo real de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa el repositorio `flowvecfont` con `uv` y el CLI de Hugging Face, cargando el checkpoint `model.ckpt` con configuracion `configs/model/large.yaml`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo pertenece a la categoria de generacion de fuentes vectoriales mediante flow matching latente, pero no se incluyen alternativas con parametros, contexto, rendimiento ni licencia para comparar.

## Limitaciones y advertencias

- El modelo genera glifos vectoriales, no texto; no tiene capacidades de lenguaje natural, razonamiento ni codigo.
- No se documentan sesgos conocidos.
- Riesgo de alucinacion en el sentido de glifos mal formados: la tasa de fallo reportada en test oscila entre el 1,94 % y el 2,34 % segun el split.
- La generacion depende de cuatro glifos de referencia de estilo y cuatro de caracter; la calidad puede degradarse con referencias pobres o atipicas.
- El entrenamiento se realizo sobre Google Fonts, por lo que la cobertura estilistica esta limitada a la distribucion de ese conjunto.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de las fuentes de entrenamiento (Google Fonts) si se redistribuyen glifos generados.
- Los pesos se distribuyen como checkpoint Lightning (`model.ckpt`), no como safetensors ni GGUF; no se documentan opciones de cuantizacion.
- No se documenta longitud de contexto ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-l
- VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Project page: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (dataset): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
