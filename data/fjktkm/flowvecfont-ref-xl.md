# fjktkm/flowvecfont-ref-xl

## Resumen

FVF-REF/XL (FlowVecFont Reference XL) es un modelo de generación de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, publicado bajo el identificador `fjktkm/flowvecfont-ref-xl`. Genera el contorno vectorial de un glifo a partir de glifos de referencia de estilo (la tipografía objetivo) y glifos de referencia del carácter (la letra concreta que se quiere sintetizar). No es un modelo de lenguaje: es un modelo generativo de gráficos vectoriales basado en flow matching latente.

El modelo tiene 688 millones de parámetros, de los cuales 14 millones corresponden a un VAE congelado (FVF-VAE) que decodifica los latentes en contornos vectoriales. El backbone es un transformer de 28 capas, anchura 1152, 16 cabezas de atención y FFN de 4608. Se entrenó durante 1 millón de pasos sobre el conjunto de Google Fonts fijado en el commit `47d54ca1`.

Su relevancia radica en que aborda la generación de fuentes vectoriales (no rasterizadas) mediante flow matching latente, lo que permite producir contornos escalables directamente, sin pasar por imágenes de mapa de bits. El repositorio ocupa 2,8 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow matching latente) con VAE decodificador congelado |
| Parametros totales | 688M (incluye 14M del VAE congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de gráficos vectoriales, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`model.ckpt`) |

Detalles adicionales de arquitectura: transformer de 28 capas, anchura 1152, 16 cabezas, FFN de 4608. Condicionamiento de estilo con 4 glifos de referencia de la fuente objetivo y condicionamiento de carácter con 4 glifos de referencia del carácter objetivo.

## Arquitectura y entrenamiento

FVF-REF/XL es un modelo de flow matching latente: aprende una trayectoria de flujo en el espacio latente que transforma ruido en la representación latente de un glifo, condicionada por glifos de referencia de estilo y de carácter. Los latentes generados se decodifican en contornos vectoriales mediante el FVF-VAE incluido (14M de parámetros, congelado durante el entrenamiento del modelo principal).

El backbone es un transformer de 28 capas con anchura 1152, 16 cabezas de atención y FFN de 4608. Se entrenó durante 1 millón de pasos sobre Google Fonts en el commit `47d54ca1`. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste por preferencias (RLHF/DPO); esos datos no están disponibles.

## Capacidades

- Generación de glifos vectoriales (contornos) a partir de referencias de estilo y de carácter.
- Condicionamiento de estilo mediante 4 glifos de referencia de la fuente objetivo.
- Condicionamiento de carácter mediante 4 glifos de referencia del carácter objetivo.
- Salida en formato vectorial (contornos), escalable sin pérdida de resolución.
- Decodificación de latentes a contornos mediante el VAE incluido (FVF-VAE).
- Evaluación reproducible sobre los splits de test del proyecto (SFSC, SFUC, UFSC, UFUC).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: no es un modelo de lenguaje.

## Casos de uso

- Generación de fuentes personalizadas: a partir de 4 glifos de estilo de una tipografía existente, sintetizar el resto de caracteres del alfabeto manteniendo coherencia de estilo, útil para completar familias tipográficas incompletas.
- Extensión de alfabetos a nuevos conjuntos de caracteres: dado un estilo y glifos de referencia del carácter objetivo, generar glifos de idiomas o símbolos que la fuente original no cubre.
- Prototipado rápido de tipografías: generar borradores vectoriales de una fuente nueva antes de la revisión manual del diseñador, reduciendo el tiempo de creación de glifos.
- Sistemas de diseño y branding: producir variantes de una fuente corporativa para usos concretos (titulares, señalética) a partir de referencias de estilo de la marca.
- Herramientas de edición tipográfica: integrar el modelo en pipelines que completen automáticamente glifos faltantes de una fuente en edición, con salida vectorial editable.
- Investigación en generación de gráficos vectoriales: servir como referencia reproducible (checkpoint, código y splits de evaluación) para comparar métodos de generación de fuentes vectoriales.
- Aplicaciones de impresión y gran formato: al generar contornos vectoriales directamente, los glifos son escalables sin pérdida de calidad, adecuados para rótulos y señalética de gran tamaño.

## Benchmarks y rendimiento

Resultados de evaluación reportados en el paper sobre los splits de test (CD y L1 en menor es mejor; SSIM en mayor es mejor; LPIPS y FID en menor es mejor; Fail. en porcentaje, menor es mejor):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SFSC | 0.0232 | 0.0516 | 0.8444 | 0.1123 | 12.72 | 1.71 |
| SFUC | 0.0232 | 0.0526 | 0.8418 | 0.1140 | 13.11 | 1.79 |
| UFSC | 0.0238 | 0.0547 | 0.8384 | 0.1172 | 13.84 | 2.04 |
| UFUC | 0.0235 | 0.0558 | 0.8351 | 0.1186 | 16.28 | 2.11 |

Las definiciones de los splits están en el README del repositorio de código. No se han publicado en la información disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo tiene 688M de parámetros (incluido el VAE de 14M); el repositorio ocupa 2,8 GB, lo que da una cota inferior orientativa del espacio en disco de los pesos.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no confirmada en la información disponible; por tamaño de parámetros (688M) es plausible en GPUs de consumo con VRAM suficiente, pero no hay datos oficiales.
- Opciones de despliegue: el flujo oficial usa el repositorio de código `flowvecfont` con `uv`, PyTorch Lightning y la CLI de Hugging Face para descargar el checkpoint (`model.ckpt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo pertenece a la categoría de generación de fuentes vectoriales mediante flow matching latente; no se han encontrado en la información disponible alternativas con especificaciones comparables (parámetros, contexto, rendimiento, licencia) para establecer una tabla comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre Google Fonts, la distribución de estilos refleja la composición de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido de texto; sí existe riesgo de generación de glifos incorrectos o deformes, cuantificado en la tasa de fallo (Fail.) del 1,71 % al 2,11 % según el split.
- Limitaciones de contexto o idioma: no se especifican; el modelo condiciona por 4 glifos de estilo y 4 glifos de carácter, y no hay datos sobre cobertura de sistemas de escritura.
- Restricciones de licencia: el modelo se distribuye bajo licencia MIT, lo que permite uso comercial. Los datos de entrenamiento (Google Fonts) no se redistribuyen en el repositorio; conviene revisar las licencias de las fuentes de Google Fonts si se reutilizan salidas en productos comerciales.
- Caveats para producción: el modelo requiere el VAE decodificador (FVF-VAE) para obtener contornos vectoriales; el checkpoint está en formato PyTorch Lightning (`model.ckpt`) y el flujo de ejecución depende del repositorio `flowvecfont` y de `uv`. No hay datos publicados de latencia ni de requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-xl
- VAE decodificador: https://huggingface.co/fjktkm/flowvecfont-vae
- Página del proyecto: https://flowvecfont.fjktkm.com/
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Repositorio de código: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (datos de entrenamiento): https://github.com/google/fonts
