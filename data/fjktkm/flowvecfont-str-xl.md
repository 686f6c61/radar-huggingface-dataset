# fjktkm/flowvecfont-str-xl

## Resumen

FVF-STR/XL (FlowVecFont Style Reference XL) es un modelo de generacion de fuentes vectoriales desarrollado por fjktkm (Takumu Fujioka y Gouhei Tanaka) que sintetiza el contorno vectorial de un glifo en el estilo de una fuente de referencia, condicionado por un identificador de caracter. Resuelve un problema especifico del diseno tipografico: generar glifos coherentes estilisticamente sin disenar cada caracter manualmente, trabajando directamente en el espacio vectorial de contornos en lugar de en mapas de bits.

El modelo emplea flow matching latente sobre una arquitectura transformer de 28 capas con anchura 1152, 16 cabezas de atencion y FFN de 4608, con un total de 813M parametros (incluyendo un VAE congelado de 14M, FVF-VAE, que decodifica los latentes en contornos vectoriales). Se entrena durante 1M de pasos sobre Google Fonts y se condiciona con 4 glifos de referencia de la fuente objetivo mas el Character ID.

Es relevante porque aborda la generacion de fuentes vectoriales con una formulacion generativa escalable (flow matching) en vez de enfoques autoregresivos o GAN, y publica metricas de evaluacion cuantitativas (CD, L1, SSIM, LPIPS, FID y tasa de fallo) sobre dos splits de test, SFSC y UFSC. El repositorio ocupa 3,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (28 capas, anchura 1152, 16 cabezas, FFN 4608) con flow matching latente y VAE decodificador congelado (FVF-VAE, 14M) |
| Parametros totales | 813M (incluyendo el VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre identificadores de caracter y glifos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch (model.ckpt, formato Lightning) |

## Arquitectura y entrenamiento

FVF-STR/XL es un modelo de flow matching latente. Dado un Character ID y cuatro glifos de referencia de la fuente objetivo como condicionamiento de estilo, genera un latente que el FVF-VAE incluido decodifica en contornos vectoriales. El backbone es un transformer de 28 capas, anchura 1152, 16 cabezas de atencion y FFN de 4608, con 813M de parametros totales contando el VAE congelado de 14M.

El entrenamiento se realizo durante 1M de pasos sobre el conjunto Google Fonts en el commit `47d54ca1`. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La innovacion principal es la aplicacion de flow matching en el espacio latente de representaciones vectoriales de glifos, lo que permite generar contornos directamente en lugar de rasterizar y vectorizar.

## Capacidades

- Generacion de glifos vectoriales condicionada por estilo: sintetiza el contorno de un caracter a partir de cuatro glifos de referencia de la fuente objetivo.
- Condicionamiento por Character ID: el caracter a generar se especifica mediante su identificador.
- Decodificacion a contornos vectoriales mediante el VAE incluido (FVF-VAE).
- Generacion en espacio vectorial, no en mapas de bits, lo que evita pasos de vectorizacion posteriores.
- Evaluacion cuantitativa publicada sobre los splits SFSC y UFSC.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo thinking, audio ni multilingue; el modelo esta especializado exclusivamente en generacion de fuentes vectoriales.

## Casos de uso

- Creacion de fuentes personalizadas a partir de un conjunto minimo de glifos: con cuatro glifos de referencia de una fuente disenada a mano, el modelo puede generar el resto del juego de caracteres manteniendo coherencia de estilo, lo que reduce el trabajo manual de diseno tipografico.
- Extension de fuentes existentes a nuevos alfabetos o juegos de caracteres: dado un Character ID y glifos de referencia de una fuente ya existente, se generan los glifos faltantes con el mismo estilo, util en proyectos de localizacion tipografica.
- Prototipado rapido de familias tipograficas: un disenador puede definir el estilo con pocos glifos y explorar variantes del resto del alfabeto antes de refinar manualmente, acelerando la iteracion en estudios de diseno.
- Generacion de glifos para fuentes de nicho o corporativas: empresas que necesitan fuentes propias con cobertura amplia pueden generar glifos base y revisarlos, en lugar de encargar el diseno completo desde cero.
- Investigacion en generacion de graficos vectoriales: el modelo sirve como linea base reproducible (codigo, checkpoint y splits publicados) para comparar metodos de flow matching aplicados a contornos vectoriales.
- Automatizacion en pipelines de produccion tipografica: integrado en un flujo que reciba Character IDs y glifos de referencia, puede generar candidatos de glifos que luego pasan por revision humana antes de exportarse a formato de fuente.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (generacion en los splits de test):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0204 | 0.0469 | 0.8557 | 0.0991 | 10.62 | 1.18 |
| UFSC | 0.0212 | 0.0502 | 0.8480 | 0.1036 | 10.72 | 1.50 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- El repositorio ocupa 3,3 GB, lo que da una referencia del espacio en disco necesario para el checkpoint.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 813M de parametros, la inferencia en precision completa requiere del orden de varios GB de VRAM, pero no se especifica la precision ni el consumo exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa el repositorio de codigo `flowvecfont` con `uv` y el CLI de Hugging Face para descargar el checkpoint (`model.ckpt`) y ejecutar la evaluacion con `flow-style-ref test`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el propio autor publica el VAE asociado (`fjktkm/flowvecfont-vae`), que es un componente del pipeline y no una alternativa equivalente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FVF-STR/XL | 813M (incl. VAE 14M) | no disponible | CD 0.0204 / SSIM 0.8557 en SFSC | MIT | Hugging Face + GitHub |
| Alternativas de generacion de fuentes vectoriales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: solo genera glifos vectoriales; no es un modelo de lenguaje ni de vision general.
- La evaluacion reporta una tasa de fallo del 1,18 % en SFSC y del 1,50 % en UFSC, por lo que una fraccion pequena de generaciones no supera los criterios de calidad.
- El condicionamiento de estilo depende de cuatro glifos de referencia; la calidad puede degradarse con referencias pobres o inconsistentes, aunque no se documenta el impacto exacto.
- Los datos de entrenamiento son Google Fonts en un commit concreto; el sesgo hacia los estilos presentes en ese conjunto no esta cuantificado.
- La licencia del modelo es MIT, pero las fuentes de entrenamiento no se redistribuyen en el repositorio; el uso comercial de glifos generados debe considerar las licencias de las fuentes de referencia empleadas.
- No se documentan cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue en produccion.
- No se especifican idiomas soportados ni cobertura de sistemas de escritura; el modelo trabaja con Character IDs y no con texto.
- La fecha de creacion del repositorio (2026-12-08) y el arXiv asociado (2611.32327) son posteriores a la informacion habitual disponible; conviene verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-xl
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Pagina del proyecto: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (datos de entrenamiento): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
