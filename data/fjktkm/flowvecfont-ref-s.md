# fjktkm/flowvecfont-ref-s

## Resumen

FVF-REF/S (FlowVecFont Reference Small) es un modelo de generacion de glifos vectoriales mediante flow matching latente, desarrollado por Takumu Fujioka y Gouhei Tanaka y publicado bajo el identificador `fjktkm/flowvecfont-ref-s` en Hugging Face. Dado un conjunto de glifos de referencia de estilo (4 glifos de la fuente objetivo) y glifos de referencia del caracter objetivo (4 glifos del caracter), el modelo genera un latente que, decodificado por el VAE incluido (FVF-VAE), produce contornos vectoriales en formato de fuente. Resuelve el problema de generar fuentes vectoriales nuevas a partir de pocas referencias, una tarea relevante para diseno tipografico automatizado y pipelines de creacion de fuentes.

El modelo tiene 47 millones de parametros en total, incluyendo un VAE congelado de 14 millones, y emplea un transformer de 12 capas con anchura 384, 6 cabezas de atencion y FFN de 1536. Se entreno durante 1 millon de pasos sobre Google Fonts (commit `47d54ca1`). Su licencia es MIT y el repositorio ocupa 0,2 GB, lo que lo hace ligero para despliegue en entornos de investigacion. La relevancia actual radica en que propone un enfoque de flow matching latente para generacion de fuentes vectoriales escalable, con resultados publicados en el paper arXiv 2611.32327.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas, anchura 384, 6 cabezas, FFN 1536) con flow matching latente y VAE decodificador congelado (FVF-VAE) |
| Parametros totales | 47M (incluye VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre glifos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-REF/S es un modelo de flow matching en espacio latente. El pipeline consta de dos componentes: un transformer de 12 capas (anchura 384, 6 cabezas, FFN 1536) que modela el flujo latente condicionado por 4 glifos de referencia de estilo y 4 glifos de referencia del caracter, y un VAE congelado de 14M de parametros (FVF-VAE) que decodifica los latentes en contornos vectoriales. El modelo completo suma 47M de parametros.

El entrenamiento se realizo durante 1 millon de pasos sobre el conjunto Google Fonts en el commit `47d54ca1`, que el repositorio de codigo fija como submodulo. Las fuentes no se redistribuyen en el repositorio de Hugging Face. No se dispone de informacion sobre la composicion detallada del dataset, el numero de tokens ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables directamente a generacion de glifos). La innovacion destacable es el uso de flow matching latente para generacion de fuentes vectoriales, condicionado simultaneamente por estilo y por caracter.

## Capacidades

- Generacion de glifos vectoriales a partir de referencias de estilo y de caracter.
- Condicionamiento por estilo: 4 glifos de referencia de la fuente objetivo.
- Condicionamiento por caracter: 4 glifos de referencia del caracter objetivo.
- Decodificacion de latentes a contornos vectoriales mediante el VAE incluido (FVF-VAE).
- Generacion de fuentes vectoriales (vector font generation).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues en el sentido de procesamiento de lenguaje natural.

## Casos de uso

- Generacion automatica de fuentes a partir de pocas referencias: dado un conjunto de 4 glifos de estilo y 4 glifos de un caracter, el modelo produce el glifo vectorial del caracter en el estilo objetivo, util para prototipado tipografico rapido.
- Extension de fuentes existentes: completar glifos faltantes de una fuente a partir de los glifos ya disponibles como referencias de estilo, reduciendo el trabajo manual de diseno.
- Investigacion en generacion de graficos vectoriales: el modelo sirve como baseline reproducible para experimentos de flow matching latente aplicado a fuentes, con splits de evaluacion definidos (SFSC, SFUC, UFSC, UFUC).
- Pipelines de creacion de fuentes personalizadas: integrado en el repositorio `flowvecfont`, permite evaluar y generar glifos en lotes sobre conjuntos de prueba.
- Experimentos de condicionamiento por estilo: al separar la condicion de estilo (4 glifos) de la de caracter (4 glifos), permite estudiar la transferencia de estilo entre fuentes.
- Evaluacion comparativa de metodos de generacion de fuentes: sus metricas publicadas (CD, L1, SSIM, LPIPS, FID y tasa de fallo) permiten comparar frente a otros enfoques de generacion vectorial.

## Benchmarks y rendimiento

Resultados de evaluacion en generacion de prueba reportados en el paper:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0292 | 0.0697 | 0.8091 | 0.1611 | 37.03 | 3.80 |
| SFUC | 0.0286 | 0.0708 | 0.8065 | 0.1627 | 38.98 | 3.66 |
| UFSC | 0.0294 | 0.0728 | 0.8042 | 0.1663 | 43.63 | 4.32 |
| UFUC | 0.0286 | 0.0739 | 0.8010 | 0.1678 | 48.22 | 4.19 |

Las definiciones de los splits se encuentran en el README del repositorio de codigo. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 47M de parametros totales (incluyendo VAE de 14M), el modelo es muy ligero y cabe en GPU consumer.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (47M de parametros, repo de 0,2 GB).
- Opciones de despliegue: el flujo documentado usa `uv` y la CLI de Hugging Face con el repositorio `flowvecfont` (`uv run flow-ref test`), con checkpoint Lightning (`model.ckpt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de generacion de fuentes vectoriales mediante flow matching latente, pero no se han incluido alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FVF-REF/S | 47M (incl. VAE 14M) | no disponible | Ver tabla de benchmarks | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; el entrenamiento sobre Google Fonts puede heredar sesgos de la distribucion de fuentes de ese conjunto.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero existe una tasa de fallo de generacion reportada entre el 3,66 % y el 4,32 % segun el split.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni idiomas; opera sobre glifos vectoriales. No se especifica longitud de contexto.
- Restricciones de licencia: licencia MIT, que permite uso comercial; no obstante, las fuentes de entrenamiento (Google Fonts) no se redistribuyen y pueden tener sus propias licencias.
- Caveats para produccion: el checkpoint se distribuye en formato Lightning (`model.ckpt`) y el flujo de evaluacion depende del repositorio `flowvecfont` y de submódulos; no se documentan formatos de cuantizacion ni opciones de despliegue en servidor. Las metricas de fallo indican que aproximadamente 1 de cada 25 glifos generados puede fallar, lo que exige validacion en pipelines de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-ref-s
- Project page: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- FVF-VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Google Fonts (dataset, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
