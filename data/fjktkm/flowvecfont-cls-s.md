# fjktkm/flowvecfont-cls-s

## Resumen

FVF-CLS/S (FlowVecFont Conditional Latent Small) es un modelo de generacion de glifos vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, publicado por el usuario fjktkm. Genera el contorno vectorial de un caracter a partir de dos condiciones: un identificador de fuente (font ID) y un identificador de caracter (character ID). El modelo emplea flow matching en espacio latente: produce un latente que despues decodifica el FVF-VAE incluido en el propio modelo, convirtiendolo en contornos vectoriales reales, no en imagenes raster.

La relevancia practica es que aborda la generacion de fuentes tipograficas completas de forma escalable, sin necesidad de disenar glifo a glifo, lo que resulta util para pipelines de diseno tipografico, personalizacion de fuentes y automatizacion de activos vectoriales. El modelo tiene 90M parametros (incluyendo el VAE congelado de 14M), un transformer de 12 capas con anchura 384, 6 cabezas y FFN de 1536, entrenado durante 1M de pasos sobre Google Fonts.

El repo ocupa 0.4 GB y la licencia es MIT, lo que facilita su uso comercial. No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones, sino que opera sobre identificadores de fuente y de caracter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, anchura 384, 6 cabezas, FFN 1536; flow matching en espacio latente (FlowVecFont) |
| Parametros totales | 90M (incluye VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de glifos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-CLS/S es un modelo de flow matching en espacio latente condicionado por dos entradas discretas: font ID y character ID. El transformer de 12 capas (anchura 384, 6 cabezas, FFN 1536) aprende un campo de velocidad que transporta ruido hacia un latente de glifo. Ese latente se decodifica con el FVF-VAE (14M parametros, congelado durante el entrenamiento del modelo de flujo), que produce los contornos vectoriales finales. La condicion por identificadores permite generar glifos de fuentes concretas sin pasar por un codificador de estilo en inferencia.

El entrenamiento se realizo durante 1M de pasos sobre el corpus de Google Fonts en el commit `47d54ca1`. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion principal es la combinacion de flow matching latente con una representacion vectorial decodificable, lo que permite generar glifos escalables en lugar de imagenes raster.

## Capacidades

- Generacion de glifos vectoriales condicionada por font ID y character ID.
- Decodificacion de latentes a contornos vectoriales mediante el FVF-VAE incluido.
- Generacion condicional de estilo por identificador de fuente (sin codificador de estilo en inferencia).
- Salida en formato vectorial (outlines), escalable sin perdida de calidad.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingues en el sentido de procesamiento de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Automatizacion de diseno tipografico: generar glifos faltantes de una fuente existente a partir de su font ID, completando juegos de caracteres sin trabajo manual glifo a glifo.
- Personalizacion de fuentes para marca: producir variantes de una tipografia con un estilo dado (font ID) para activos de marca, manteniendo coherencia vectorial.
- Pipelines de activos vectoriales: integrar el modelo en un flujo que genere SVG o contornos para iconografia y tipografia personalizada, aprovechando que la salida es vectorial y escalable.
- Prototipado rapido de tipografias: explorar estilos de fuente generando glifos de prueba antes de invertir en diseno manual, usando el font ID como control de estilo.
- Generacion de conjuntos de caracteres para idiomas con alfabetos extensos: el enfoque condicional por character ID permite cubrir grandes repertorios de glifos de forma sistematica.
- Investigacion en generacion vectorial: servir como linea base reproducible (codigo y checkpoint publicos) para experimentos de flow matching aplicado a graficos vectoriales.
- Evaluacion de modelos de generacion de fuentes: usar los splits de test del repositorio (SFSC) para comparar metodos con metricas CD, L1, SSIM, LPIPS y FID.

## Benchmarks y rendimiento

Resultados de test reportados en el paper (split SFSC):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0194 | 0.0539 | 0.8422 | 0.1135 | 23.11 | 2.12 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 90M parametros (14M de ellos en el VAE) el modelo es pequeno y cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente por tamano; no se especifican requisitos oficiales.
- Cabe en GPU consumer: si, dado el tamano de 90M parametros y un repo de 0.4 GB.
- Opciones de despliegue: el repositorio oficial usa PyTorch Lightning (`uv run flow-cls test`) con el checkpoint `model.ckpt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de generacion de fuentes vectoriales con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena sobre Google Fonts, por lo que su cobertura estara limitada a las fuentes y caracteres presentes en ese corpus.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero pueden generarse glifos mal formados; el paper reporta una tasa de fallo del 2.12 % en el split SFSC.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene ventana de contexto. La cobertura de caracteres depende del character ID disponible en entrenamiento.
- Restricciones de licencia: licencia MIT, permite uso comercial; las fuentes de entrenamiento (Google Fonts) no se redistribuyen en el repo, por lo que el usuario debe gestionar los derechos de las fuentes que utilice.
- Caveats para produccion: el modelo requiere el FVF-VAE para decodificar latentes a contornos; el checkpoint esta en formato PyTorch Lightning y el flujo de uso oficial depende de `uv` y de la CLI de Hugging Face. No se documentan cuantizaciones ni despliegue en servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-s
- Pagina del proyecto: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- FVF-VAE: https://huggingface.co/fjktkm/flowvecfont-vae
- Google Fonts (dataset): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
