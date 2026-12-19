# fjktkm/flowvecfont-str-b

## Resumen

FVF-STR/B es un modelo de generacion de fuentes vectoriales desarrollado por fjktkm (Takumu Fujioka y Gouhei Tanaka) dentro del proyecto FlowVecFont. Se trata de un modelo de flow matching en espacio latente que, dada una identificacion de caracter y cuatro glifos de referencia de una fuente objetivo, genera el contorno vectorial del glifo solicitado en el estilo de esas referencias. Los latentes generados se decodifican a contornos vectoriales mediante el FVF-VAE incluido.

El modelo cuenta con 227 millones de parametros (incluyendo un VAE congelado de 14 millones) y emplea un transformer de 12 capas con anchura 768, 12 cabezas de atencion y FFN de 3072. Se entreno durante 1 millon de pasos sobre Google Fonts fijado en el commit 47d54ca1. Su relevancia radica en que aborda la generacion de fuentes vectoriales de forma escalable mediante flow matching latente, un enfoque alternativo a los modelos autoregresivos o de difusion clasicos para tipografia.

La ficha se basa en la informacion publicada en la model card de Hugging Face y en los enlaces del proyecto; no se dispone de datos adicionales sobre composicion del dataset, regimen de entrenamiento o requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, anchura 768, 12 cabezas, FFN 3072, con flow matching en espacio latente |
| Parametros totales | 227M (incluye VAE congelado de 14M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre identificaciones de caracter, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-STR/B es un modelo de flow matching en espacio latente. La generacion parte de dos condiciones: una identificacion de caracter y cuatro glifos de referencia de la fuente objetivo que definen el estilo. El transformer, de 12 capas con anchura 768, 12 cabezas de atencion y FFN de 3072, produce latentes que posteriormente se decodifican a contornos vectoriales mediante el FVF-VAE (14M de parametros, congelado durante el entrenamiento del modelo principal y disponible como checkpoint separado en `fjktkm/flowvecfont-vae`).

El entrenamiento se realizo durante 1 millon de pasos sobre el repositorio de Google Fonts fijado en el commit `47d54ca1`. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El proyecto se apoya en el ecosistema TorchFont para la manipulacion de fuentes.

## Capacidades

- Generacion de glifos vectoriales en el estilo de una fuente de referencia a partir de cuatro glifos de ejemplo.
- Condicionamiento por identificacion de caracter, lo que permite solicitar glifos concretos de forma controlada.
- Generacion de contornos vectoriales (no rasterizados) mediante decodificacion con el FVF-VAE.
- Evaluacion sobre splits de test definidos en el repositorio de codigo (SFSC y UFSC).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues en el sentido habitual; el modelo opera sobre identificaciones de caracter.

## Casos de uso

- Completado de fuentes incompletas: dado un conjunto de glifos existentes de una fuente, el modelo puede generar los glifos faltantes en el mismo estilo, util para fuentes en desarrollo o con cobertura parcial.
- Creacion de fuentes a partir de pocas referencias: con solo cuatro glifos de referencia, el modelo puede generar el resto del alfabeto en el estilo indicado, reduciendo el trabajo manual de diseno tipografico.
- Prototipado tipografico rapido: disenadores pueden explorar variaciones de estilo proporcionando cuatro glifos de muestra y generando glifos concretos para evaluar la coherencia visual antes de invertir en el diseno completo.
- Localizacion de fuentes a nuevos alfabetos o conjuntos de caracteres: el modelo puede generar glifos para caracteres no presentes en la fuente original manteniendo el estilo de las referencias.
- Generacion de datasets sinteticos de fuentes vectoriales: util para investigacion en tipografia computacional, entrenamiento de modelos de reconocimiento de fuentes o aumentacion de datos en pipelines de vision.
- Evaluacion reproducible de metodos de generacion de fuentes: el modelo incluye scripts y splits de test (SFSC, UFSC) que permiten reproducir las metricas publicadas (CD, L1, SSIM, LPIPS, FID, tasa de fallo) como linea base en investigacion.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (generacion en splits de test):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fail. (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0267 | 0.0661 | 0.8140 | 0.1448 | 28.20 | 1.89 |
| UFSC | 0.0277 | 0.0714 | 0.8031 | 0.1546 | 32.48 | 2.20 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de generacion de fuentes vectoriales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 227M de parametros, una estimacion razonable en precision completa seria del orden de 1-2 GB, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: el flujo documentado utiliza `uv` y el CLI de Hugging Face para descargar el checkpoint y ejecutar el script `flow-style-ref` del repositorio `fjktkm/flowvecfont`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de generacion de fuentes vectoriales con flow matching latente ni de datos comparativos frente a alternativas. La model card no incluye comparativa con otros metodos.

## Limitaciones y advertencias

- El modelo genera glifos condicionados por identificacion de caracter y cuatro glifos de referencia; no es un modelo de lenguaje ni de proposito general.
- La tasa de fallo reportada en los splits de test es del 1,89 % (SFSC) y del 2,20 % (UFSC), lo que indica que una pequena proporcion de generaciones no supera los criterios de evaluacion.
- Los datos de entrenamiento (Google Fonts en el commit 47d54ca1) no se redistribuyen con el modelo; los usuarios deben obtenerlos por su cuenta si desean reproducir el entrenamiento.
- No se documentan sesgos conocidos, riesgos de alucinacion en el sentido de modelos de lenguaje, ni limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial, pero debe verificarse el cumplimiento de las licencias de las fuentes de Google Fonts utilizadas en el entrenamiento si se emplea el modelo para generar fuentes derivadas.
- No se dispone de informacion sobre requisitos de hardware, cuantizacion ni despliegue en produccion, por lo que cualquier uso en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-b
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Pagina del proyecto: https://flowvecfont.fjktkm.com/
- arXiv: https://arxiv.org/abs/2611.32327
- GitHub: https://github.com/fjktkm/flowvecfont
- TorchFont: https://github.com/torchfont/torchfont
- Google Fonts (dataset): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
