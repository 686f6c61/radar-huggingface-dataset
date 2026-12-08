# fjktkm/flowvecfont-ref-s

## Resumen

FVF-REF/S es un modelo de generación de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka (fjktkm), presentado en el artículo arXiv 2611.32327 bajo el título "FlowVecFont: Scalable Vector Font Generation via Latent Flow Matching". El modelo aborda la tarea de generar el contorno vectorial de un glifo a partir de referencias de estilo y de carácter, es decir, dado un conjunto de glifos de una fuente objetivo y ejemplos del carácter que se quiere sintetizar, produce el trazado vectorial correspondiente. No es un modelo de lenguaje: es un modelo generativo específico de dominio para tipografía vectorial.

Técnicamente se trata de un modelo de flow matching latente construido sobre un transformer de 12 capas con anchura 384, 6 cabezas de atención y FFN de 1536 dimensiones. Los latentes generados se decodifican a contornos vectoriales mediante el FVF-VAE asociado. El modelo completo declara 47M de parámetros, incluyendo el VAE congelado de 14M. El repositorio ocupa 0,2 GB y se distribuye con licencia MIT.

Su relevancia radica en que propone un enfoque escalable para la generación de fuentes vectoriales mediante flow matching latente, una alternativa a los métodos basados en difusión o en redes generativas adversariales en el espacio de contornos. Es una variante "small" (S) de la familia FlowVecFont, orientada a la evaluación sobre los splits del conjunto de datos descrito en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow matching latente) con VAE de decodificación a contornos vectoriales |
| Parametros totales | 47M (incluye VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionado por 4 glifos de estilo y 4 de carácter) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; genera contornos vectoriales, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-REF/S es un modelo de flow matching en espacio latente. La entrada se compone de dos condicionamientos: cuatro glifos de referencia de la fuente objetivo (condición de estilo) y cuatro glifos de referencia del carácter objetivo (condición de carácter). El transformer, de 12 capas, anchura 384, 6 cabezas y FFN de 1536, transforma ruido en un latente que el FVF-VAE decodifica a un contorno vectorial. El VAE está congelado durante el entrenamiento del modelo de flow matching.

El entrenamiento se realizó durante 1M de pasos sobre la colección de Google Fonts fijada en el commit `47d54ca1`. Los datos de fuentes no se redistribuyen en el repositorio. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO (no aplicables en este dominio). La innovación principal es el uso de flow matching latente para generar contornos vectoriales de forma escalable, en lugar de operar directamente sobre coordenadas de curvas.

## Capacidades

- Generación de glifos vectoriales a partir de referencias de estilo (4 glifos de la fuente) y de carácter (4 glifos del carácter).
- Producción de contornos vectoriales, no de mapas de bits, lo que permite escalado sin pérdida.
- Condicionamiento de estilo de fuente, lo que permite transferir la estética tipográfica a nuevos caracteres.
- Condicionamiento de carácter, que permite sintetizar glifos concretos no vistos en la fuente de referencia.
- Evaluación cuantitativa sobre cuatro splits (SFSC, SFUC, UFSC, UFUC) con métricas CD, L1, SSIM, LPIPS, FID y tasa de fallo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extensión de fuentes tipográficas: dado un conjunto de glifos existentes de una fuente, generar los caracteres que faltan para completar el repertorio, usando cuatro glifos de estilo y cuatro del carácter objetivo como referencias.
- Creación de variantes de una fuente: a partir de una fuente base, generar glifos con el mismo estilo para nuevos alfabetos o símbolos, manteniendo coherencia visual mediante el condicionamiento de estilo.
- Prototipado rápido de tipografías: los diseñadores pueden aportar un puñado de glifos de referencia y obtener contornos vectoriales editables para iterar sobre el diseño antes de refinar manualmente.
- Localización de fuentes: generar glifos para idiomas o conjuntos de caracteres no cubiertos por la fuente original, siempre que se disponga de referencias de estilo y de carácter adecuadas.
- Automatización en pipelines de diseño gráfico: integrar la generación de glifos vectoriales en flujos de producción que necesiten completar fuentes de forma programática, dado que la salida son contornos vectoriales directamente utilizables.
- Investigación en generación de gráficos vectoriales: servir como línea base reproducible (código y pesos públicos bajo MIT) para comparar métodos de flow matching frente a difusión o GAN en el dominio de fuentes vectoriales.
- Evaluación comparativa de modelos de generación de fuentes: los splits y métricas publicados permiten reproducir y comparar resultados con otros métodos sobre el mismo conjunto de datos.

## Benchmarks y rendimiento

Resultados de generación en los splits de test reportados en el paper:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0292 | 0.0697 | 0.8091 | 0.1611 | 37.03 | 3.80 |
| SFUC | 0.0286 | 0.0708 | 0.8065 | 0.1627 | 38.98 | 3.66 |
| UFSC | 0.0294 | 0.0728 | 0.8042 | 0.1663 | 43.63 | 4.32 |
| UFUC | 0.0286 | 0.0739 | 0.8010 | 0.1678 | 48.22 | 4.19 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos splits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 47M de parámetros totales (14M de ellos en el VAE congelado), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con suficiente memoria para el checkpoint y el VAE; una RTX 3060 o superior es más que suficiente por tamaño de parámetros, aunque no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, por el reducido número de parámetros (47M).
- Opciones de despliegue: el repositorio oficial usa PyTorch Lightning con `uv` y el CLI de Hugging Face para descargar el checkpoint; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este dominio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto, rendimiento o licencia de modelos alternativos de generación de fuentes vectoriales comparables. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FVF-REF/S | 47M (incl. VAE 14M) | no aplica | ver tabla de benchmarks | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio específico: no es un modelo de lenguaje y no realiza tareas de texto, razonamiento, código ni visión.
- Dependencia del VAE: la calidad del contorno depende del FVF-VAE asociado, que debe descargarse por separado.
- Condicionamiento limitado: requiere exactamente cuatro glifos de estilo y cuatro de carácter; el rendimiento fuera de ese régimen no está documentado.
- Tasa de fallo no nula: entre el 3,66 % y el 4,32 % de los glifos generados fallan según los splits reportados.
- Sesgos de datos: entrenado sobre Google Fonts en un commit concreto; la cobertura de estilos, alfabetos y caracteres está limitada a esa colección.
- Riesgo de artefactos: las métricas LPIPS y FID indican cierta distancia respecto a los originales; los contornos generados pueden requerir revisión manual antes de uso en producción.
- Licencia MIT para el modelo, pero las fuentes de entrenamiento no se redistribuyen y su uso puede estar sujeto a las licencias de cada fuente de Google Fonts.
- No se documentan requisitos de hardware, latencia ni cuantizaciones; la información de despliegue es mínima.
- Fecha de creación del repositorio posterior a la fecha actual de referencia; verificar disponibilidad y mantenimiento del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-s
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Código (GitHub): https://github.com/fjktkm/flowvecfont
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Google Fonts (commit de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
- Documentación de `uv`: https://docs.astral.sh/uv/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
