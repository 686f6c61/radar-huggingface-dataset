# fjktkm/flowvecfont-cls-s

## Resumen

FVF-CLS/S (FlowVecFont small) es un modelo generativo de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka. Genera el contorno vectorial de un glifo a partir de dos condiciones discretas: un identificador de fuente (font ID) y un identificador de caracter (character ID). El modelo no produce pixeles ni mapas de bits, sino latentes que un decodificador VAE incluido (FVF-VAE) transforma en contornos vectoriales editables, lo que lo hace directamente util para pipelines de diseno tipografico.

La arquitectura combina un transformer de 12 capas (ancho 384, 6 cabezas, FFN de 1536) con un esquema de flow matching latente. El conjunto completo suma 90M parametros, de los cuales 14M corresponden al VAE congelado. Se entreno durante 1M pasos sobre el repositorio de Google Fonts en un commit concreto, y se distribuye bajo licencia MIT con pesos en formato `.ckpt` (checkpoint de PyTorch Lightning).

Su relevancia practica es acotada pero especifica: cubre la generacion de glifos vectoriales condicionada por estilo, una tarea distinta a la generacion de texto o imagen. El modelo es pequeno (0,4 GB de repo) y esta pensado para evaluacion sobre los splits del paper, no como servicio generalista. No es un modelo de lenguaje ni soporta instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 capas, ancho 384, 6 cabezas, FFN 1536) con flow matching latente y VAE decodificador |
| Parametros totales | 90M (incluye 14M del VAE congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (opera sobre glifos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`.ckpt`) |
| Condiciones de entrada | Font ID y character ID |
| Pasos de entrenamiento | 1M |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas y 384 dimensiones de ancho que opera en el espacio latente de un VAE (FVF-VAE, 14M parametros, congelado durante el entrenamiento). En lugar de predecir directamente coordenadas de contorno, aprende un campo de flujo (flow matching) que transporta ruido hacia el latente del glifo objetivo, condicionado por font ID y character ID. El latente resultante se decodifica en contornos vectoriales mediante el VAE. Esta separacion entre generacion latente y decodificacion vectorial es la innovacion central frente a enfoques que rasterizan glifos o predicen puntos de control de forma directa.

El entrenamiento se realizo durante 1M pasos sobre el repositorio de Google Fonts fijado en el commit `47d54ca1`. La model card no detalla la composicion exacta del dataset (numero de fuentes, numero de glifos por fuente, filtros aplicados) ni si hubo etapas de refinamiento posteriores. Los pesos del VAE se distribuyen por separado y se referencian como dependencia congelada.

## Capacidades

- Generacion de glifos vectoriales condicionada por identidad de fuente y de caracter.
- Produccion de contornos vectoriales editables (no rasterizados) mediante decodificacion VAE.
- Modelado de estilo tipografico a partir de un font ID, sin necesidad de ejemplos del glifo concreto.
- Generacion de caracteres no vistos para una fuente dada, dentro del vocabulario cubierto por el entrenamiento.
- Evaluacion cuantitativa sobre splits definidos en el paper (CD, L1, SSIM, LPIPS, FID y tasa de fallo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No procesa lenguaje natural ni instrucciones textuales.
- Capacidades multilingues: no aplicables en el sentido convencional; la cobertura depende de los caracteres presentes en Google Fonts.

## Casos de uso

- Completar conjuntos de glifos faltantes en una fuente: dado un font ID y los character IDs ausentes, el modelo genera contornos coherentes con el estilo existente, reduciendo el trabajo manual de un disenador tipografico.
- Prototipado rapido de familias tipograficas: permite explorar variaciones de estilo generando glifos de prueba antes de comprometerse con el diseno final de la fuente.
- Extension de cobertura de caracteres en fuentes existentes: util para anadir signos, acentos o simbolos a fuentes que solo cubren un subconjunto del repertorio Unicode presente en el corpus de entrenamiento.
- Generacion de assets vectoriales para entornos de diseno: los contornos producidos pueden importarse en herramientas de edicion vectorial (Illustrator, Inkscape, FontForge) tras la decodificacion.
- Investigacion en generacion vectorial: sirve como baseline reproducible para comparar metodos de flow matching aplicados a graficos vectoriales, con splits y metricas publicados.
- Evaluacion de pipelines de decodificacion VAE: al distribuir el VAE por separado, permite aislar el efecto del decodificador frente al generador latente en experimentos controlados.
- Docencia y experimentacion: el tamano reducido (0,4 GB) y la licencia MIT facilitan su uso en entornos academicos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados de generacion en el split SFSC, segun el paper:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0,0194 | 0,0539 | 0,8422 | 0,1135 | 23,11 | 2,12 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de generacion de fuentes vectoriales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano (90M parametros, 0,4 GB de checkpoint) es previsible que quepa en GPUs de consumo, pero no se confirma cifra concreta.
- GPU recomendadas: no especificadas por el autor. Dado el tamano, una GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente, aunque no hay dato oficial.
- Cabe en GPU consumer: probablemente si, sin confirmacion oficial.
- Opciones de despliegue: el flujo documentado usa `uv` y el repositorio de GitHub con el comando `flow-cls test`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de generacion de fuentes vectoriales con los que comparar parametros, contexto, rendimiento o licencia. El paper referencia FlowVecFont como marco propio, pero no se aportan lineas base externas en la model card.

## Limitaciones y advertencias

- El modelo no procesa lenguaje natural: no admite prompts de texto ni instrucciones; solo acepta font ID y character ID.
- La cobertura de caracteres y estilos queda limitada al corpus de Google Fonts en el commit fijado; glifos o fuentes fuera de ese corpus no estan soportados.
- Tasa de fallo del 2,12 % en el split SFSC: una parte de las generaciones no produce un glifo valido, lo que exige validacion en produccion.
- No se documentan sesgos, pero al entrenar sobre Google Fonts puede heredar sesgos de representacion de estilos y escrituras presentes en ese repositorio.
- Riesgo de artefactos en contornos: las metricas LPIPS y FID indican error residual no nulo; la calidad visual del glifo generado debe revisarse antes de uso final.
- La licencia MIT cubre el modelo, pero los datos de entrenamiento (Google Fonts) no se redistribuyen y pueden tener licencias propias por fuente; el uso comercial del modelo no exime de verificar las licencias de las fuentes de referencia.
- No hay informacion sobre cuantizacion ni sobre formatos alternativos a `.ckpt`, lo que limita opciones de despliegue ligero.
- El modelo esta pensado para evaluacion sobre los splits del paper; no se documenta su robustez fuera de ese regimen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-cls-s
- VAE decodificador: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Codigo (GitHub): https://github.com/fjktkm/flowvecfont
- Dataset de entrenamiento (Google Fonts, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
- Documentacion de `uv`: https://docs.astral.sh/uv/
- Documentacion de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
