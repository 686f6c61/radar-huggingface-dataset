# fjktkm/flowvecfont-str-xl

## Resumen

FlowVecFont-STR/XL (FVF-STR/XL) es un modelo generativo de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka. Su tarea no es generar texto, sino generar el contorno vectorial (outline) de un glifo concreto en el estilo de una fuente de referencia: recibe un identificador de caracter y cuatro glifos de muestra de la fuente objetivo, y produce el glifo correspondiente en ese mismo estilo. Es, por tanto, un modelo de generacion de graficos vectoriales, no un modelo de lenguaje.

Arquitectonicamente es un transformer de 28 capas, anchura 1152, 16 cabezas y FFN de 4608, entrenado con flow matching en el espacio latente. Los latentes generados se decodifican a contornos vectoriales mediante un VAE congelado (FVF-VAE) de 14M de parametros incluido en el computo total de 813M. El modelo se entreno durante 1M de pasos sobre Google Fonts.

Su relevancia radica en que aborda la generacion de fuentes vectoriales (no raster) de forma escalable mediante flow matching latente, un enfoque poco comun en esta tarea frente a los habituales GAN o autoencoders condicionados. La licencia MIT y la publicacion de codigo y paper facilitan su reproduccion y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (28 capas, anchura 1152, 16 cabezas, FFN 4608) con flow matching latente y VAE decodificador congelado |
| Parametros totales | 813M (incluye el VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de 4 glifos de referencia + ID de caracter) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: genera glifos, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

FVF-STR/XL es un modelo de flow matching en espacio latente. La condicion de estilo se aporta mediante cuatro glifos de referencia de la fuente objetivo y la condicion de caracter mediante un identificador de caracter. El transformer procesa estas condiciones y genera un latente que el FVF-VAE decodifica a contornos vectoriales. El modelo se entreno durante 1M de pasos. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de que se uso Google Fonts en el commit `47d54ca1`. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo generativo de imagenes/vectores y no de lenguaje.

La innovacion principal es el uso de flow matching latente para generar graficos vectoriales directamente (outlines), en lugar de rasterizar y vectorizar en un paso posterior. El repositorio incluye el VAE decodificador como componente separado, lo que permite reutilizarlo o sustituirlo.

## Capacidades

- Generacion de glifos vectoriales en el estilo de una fuente de referencia a partir de cuatro glifos de muestra.
- Generacion condicionada por identificador de caracter.
- Salida en formato de contornos vectoriales (outlines), no raster.
- Soporte de evaluacion sobre splits de test definidos en el repositorio (SFSC y UFSC).
- No dispone de tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de texto: su unidad es el glifo.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Creacion de fuentes a partir de pocas muestras: dado un diseno con solo cuatro glifos de referencia, el modelo puede generar el resto del repertorio en el mismo estilo, util para disenadores que prototipan tipografias.
- Extension de fuentes existentes: completar conjuntos de glifos que cubran caracteres adicionales manteniendo la coherencia estilistica de la fuente original.
- Prototipado rapido de tipografias: generar variantes de un alfabeto en distintos estilos para evaluacion visual antes de la produccion manual de los contornos definitivos.
- Localizacion de fuentes a nuevos juegos de caracteres: generar glifos para alfabetos o simbolos adicionales a partir de un subconjunto ya disenado.
- Generacion de iconografia vectorial coherente: reutilizar el mecanismo de estilo para producir conjuntos de formas vectoriales con una estetica comun.
- Investigacion en generacion de graficos vectoriales: servir como baseline reproducible (codigo y pesos MIT) para comparar metodos de flow matching frente a GAN o autoencoders en font generation.
- Automatizacion en pipelines de diseno tipografico: integrar la generacion de outlines en flujos de trabajo que posteriormente editen o refinen los contornos.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en el paper sobre los splits SFSC y UFSC:

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0204 | 0.0469 | 0.8557 | 0.0991 | 10.62 | 1.18 |
| UFSC | 0.0212 | 0.0502 | 0.8480 | 0.1036 | 10.72 | 1.50 |

No se han publicado en la informacion disponible comparaciones numericas con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 813M de parametros, la inferencia en precision completa (fp32) rondaria los 3,3 GB de pesos, y en fp16/bf16 en torno a 1,7 GB, mas el coste del decodificador VAE y de los latentes.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, una GPU consumer con 8-16 GB de VRAM deberia ser suficiente.
- Cabe en GPU consumer: previsiblemente si, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el repositorio oficial usa `uv` y PyTorch Lightning con el comando `flow-style-ref test`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables con datos verificables (parametros, contexto, rendimiento, licencia). Se indica por tanto: no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling; usarlo como tal no es posible.
- Depende del FVF-VAE incluido para decodificar latentes a contornos; sustituirlo exige reentrenamiento o adaptacion.
- La calidad depende de los cuatro glifos de referencia; estilos muy alejados de los vistos en entrenamiento (Google Fonts) pueden degradarse.
- Tasa de fallos reportada del 1,18 % (SFSC) y 1,50 % (UFSC): existe un porcentaje no despreciable de generaciones defectuosas que conviene filtrar en produccion.
- Sesgo de dominio: entrenado exclusivamente sobre Google Fonts, lo que puede limitar la generalizacion a estilos no representados en ese corpus.
- Riesgo de alucinacion estructural: el modelo puede producir contornos topologicamente invalidos o con auto-intersecciones; requiere validacion geometrica posterior.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento (Google Fonts) no se redistribuyen y cada fuente tiene su propia licencia; verificar los terminos de las fuentes de referencia usadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo, poca validacion externa.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-xl
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Codigo (GitHub): https://github.com/fjktkm/flowvecfont
- Dataset de entrenamiento (Google Fonts, commit fijado): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
- Documentacion de `uv`: https://docs.astral.sh/uv/
- Documentacion de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
