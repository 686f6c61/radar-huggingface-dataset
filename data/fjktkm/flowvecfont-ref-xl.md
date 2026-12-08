# fjktkm/flowvecfont-ref-xl

## Resumen

FVF-REF/XL (FlowVecFont Reference XL) es un modelo de generación de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, publicado por el usuario fjktkm en Hugging Face. Resuelve un problema específico del diseño tipográfico: generar los contornos vectoriales de un glifo a partir de referencias de estilo y de carácter, en lugar de rasterizar imágenes o depender de plantillas. El modelo opera en un espacio latente y emplea flow matching, una familia de modelos generativos continuos alternativa a la difusión, para producir latentes que un VAE descodifica en contornos vectoriales.

El modelo tiene 688 millones de parámetros, incluyendo un VAE congelado de 14 millones, y se basa en un transformer de 28 capas, anchura 1152, 16 cabezas de atención y FFN de 4608. La condición de entrada se compone de 4 glifos de referencia del estilo objetivo y 4 glifos de referencia del carácter objetivo. Se entrenó durante 1 millón de pasos sobre Google Fonts y se distribuye con licencia MIT, lo que lo hace directamente utilizable en flujos de producción tipográfica.

Su relevancia radica en que aborda la generación de fuentes vectoriales (no píxeles) con un enfoque latente escalable, un área con pocos modelos abiertos y con aplicaciones directas en diseño de tipografías, sistemas de diseño y localización de fuentes para alfabetos con cobertura limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (28 capas, anchura 1152, 16 cabezas, FFN 4608) con flow matching latente y VAE descodificador |
| Parámetros totales | 688M (incluye VAE congelado de 14M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condición fija de 4+4 glifos de referencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (opera sobre glifos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch (`.ckpt`, Lightning); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de 28 capas y anchura 1152 que implementa flow matching en un espacio latente. La generación parte de una condición doble: 4 glifos de referencia del estilo de la fuente objetivo y 4 glifos de referencia del carácter que se quiere generar. El transformer predice el campo de flujo que transforma ruido en un latente de glifo, y ese latente se descodifica mediante el FVF-VAE (14M de parámetros, congelado durante el entrenamiento del modelo principal) en contornos vectoriales.

El entrenamiento se realizó durante 1 millón de pasos sobre el repositorio de Google Fonts en el commit `47d54ca1ebb14fd864695f1d39dc734f39017c33`. No se especifican en la información disponible el número de tokens ni la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO (poco probables en un modelo generativo de formas vectoriales). La innovación principal es el uso de flow matching latente para producir geometría vectorial directamente, evitando la rasterización intermedia y permitiendo un descodificador VAE ligero y separable.

## Capacidades

- Generación de glifos vectoriales: produce contornos vectoriales de un carácter a partir de referencias de estilo y de carácter.
- Condicionamiento por estilo: 4 glifos de referencia de la fuente objetivo definen el estilo tipográfico.
- Condicionamiento por carácter: 4 glifos de referencia del carácter objetivo guían la forma.
- Descodificación a vectores: los latentes generados se convierten en contornos vectoriales mediante el FVF-VAE.
- Evaluación sobre splits de test: el repositorio incluye utilidades para evaluar la generación sobre los splits SFSC, SFUC, UFSC y UFUC.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el modelo trabaja sobre glifos, no sobre texto; su cobertura depende del conjunto de Google Fonts).
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Extensión de familias tipográficas: dado un conjunto de glifos existentes de una fuente, generar los caracteres que faltan manteniendo el estilo, gracias al condicionamiento por 4 glifos de referencia del estilo.
- Localización de fuentes para alfabetos con cobertura parcial: completar glifos de alfabetos no latinos a partir de referencias de estilo y de carácter, reduciendo el trabajo manual de un diseñador.
- Prototipado rápido en diseño tipográfico: generar variantes de un carácter para explorar direcciones de diseño antes de la producción final de la fuente.
- Sistemas de diseño y branding: generar glifos coherentes con una identidad visual corporativa a partir de un pequeño conjunto de referencias.
- Automatización de pipelines de fuentes: integrar la generación en flujos de CI/CD de fuentes (por ejemplo, validación de cobertura de glifos y generación de los faltantes) mediante el código del repositorio.
- Investigación en generación vectorial: servir como modelo base para experimentos de flow matching aplicado a geometría vectorial, con evaluación estandarizada sobre los splits del paper.
- Generación de glifos para fuentes variables o pesos intermedios: usar referencias de estilo de distintos pesos para producir glifos coherentes dentro de una familia.

## Benchmarks y rendimiento

Resultados de evaluación reportados en el paper y en la model card sobre los splits de test (CD = Chamfer Distance; L1; SSIM; LPIPS; FID; Fail. = porcentaje de fallos):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0232 | 0.0516 | 0.8444 | 0.1123 | 12.72 | 1.71 |
| SFUC | 0.0232 | 0.0526 | 0.8418 | 0.1140 | 13.11 | 1.79 |
| UFSC | 0.0238 | 0.0547 | 0.8384 | 0.1172 | 13.84 | 2.04 |
| UFUC | 0.0235 | 0.0558 | 0.8351 | 0.1186 | 16.28 | 2.11 |

No se proporcionan en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 688M de parámetros en precisión completa (FP32) se necesitan aproximadamente 2,8 GB solo para los pesos; en FP16/BF16, unos 1,4 GB, más el coste de activaciones y del VAE.
- GPU recomendadas: no se especifican. Por tamaño, el modelo es apto para GPU de consumo modernas (por ejemplo, RTX 3090, RTX 4090) y para GPU de datacenter (A100, H100) sin necesidad de paralelismo.
- ¿Cabe en GPU de consumo? Sí, por el tamaño del modelo (688M de parámetros); no se documentan requisitos mínimos exactos.
- Opciones de despliegue: el flujo oficial es el repositorio de código con `uv` y el comando `flow-ref test` sobre el checkpoint de Lightning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo generativo de formas vectoriales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de generación de fuentes vectoriales con los que contrastar parámetros, contexto, rendimiento o licencia. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre Google Fonts, la cobertura y la calidad dependerán de la distribución de fuentes de ese repositorio, con posible sesgo hacia estilos y alfabetos sobrerrepresentados.
- Riesgo de alucinación: en este dominio se traduce en glifos mal formados o topológicamente incorrectos; la model card reporta entre un 1,71 % y un 2,11 % de fallos según el split.
- Limitaciones de contexto o idioma: la condición es fija (4 glifos de estilo y 4 de carácter); no se documenta cobertura multilingüe ni de sistemas de escritura específicos.
- Restricciones de licencia: licencia MIT, que permite uso comercial; no obstante, las fuentes de entrenamiento (Google Fonts) no se redistribuyen con el modelo y cada fuente tiene su propia licencia, lo que debe verificarse al generar derivados.
- Caveats para producción: no se documentan cuantizaciones ni formatos de despliegue ligeros; el uso oficial requiere clonar el repositorio, descargar el checkpoint y ejecutar el pipeline de evaluación, lo que añade dependencias (uv, Hugging Face CLI, submódulos de Git).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-xl
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Código (GitHub): https://github.com/fjktkm/flowvecfont
- Google Fonts (dataset, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
