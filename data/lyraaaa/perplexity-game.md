# lyraaaa/perplexity-game

## Resumen

Perplexity-game es una exportacion ONNX modificada del modelo base Qwen/Qwen3.5-0.8B-Base, publicada por el usuario lyraaaa bajo licencia Apache 2.0. No se trata de un modelo de proposito general, sino de un artefacto de inferencia preparado especificamente para el juego "Perplexed", una aplicacion web que se ejecuta de forma local en el navegador y que evalua texto mediante puntuaciones de perplexidad. El modelo original pertenece a la familia Qwen, desarrollada por Alibaba, y cuenta con aproximadamente 0.8 mil millones de parametros en su variante base, aunque la model card no detalla la arquitectura interna de esa version concreta.

La modificacion principal consiste en una cuantizacion Q4 del modelo original, un grafo adaptado para inferencia en navegador con busqueda de embeddings empaquetada y salidas adicionales: puntuaciones del siguiente token, IDs de token predichos y un clasificador experimental de 12 caracteristicas. Este clasificador, segun advierte el propio autor, puede malinterpretar escritura humana, por lo que no debe tratarse como una herramienta fiable de deteccion o clasificacion.

La relevancia de esta ficha es limitada en el contexto de evaluacion de modelos de IA generativa: se trata de un artefacto de demo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util como referencia de como se puede adaptar un transformer pequeno para ejecucion en el navegador con ONNX Runtime Web, pero no como modelo para tareas de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B-Base), exportada a ONNX con grafo modificado |
| Parametros totales | Aproximadamente 0.8 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (cuantizacion de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0.7 GB) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint base Qwen/Qwen3.5-0.8B-Base, un transformer de aproximadamente 0.8 mil millones de parametros. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio fases de RLHF o DPO; al tratarse de una variante "Base", es probable que no incluyera ajuste por preferencias, pero este dato no esta confirmado en la informacion disponible.

La innovacion tecnica de esta publicacion no reside en el entrenamiento, sino en la adaptacion del grafo para inferencia en navegador: cuantizacion Q4, busqueda de embeddings empaquetada y exposicion de salidas adicionales (puntuaciones del siguiente token, IDs predichos y un clasificador de 12 caracteristicas). Esta orientada a ejecucion local en el navegador mediante ONNX Runtime Web, lo que permite que el juego funcione sin enviar texto a un servidor.

## Capacidades

- Generacion de puntuaciones de perplexidad y del siguiente token sobre texto de entrada.
- Prediccion de IDs de token, util para analisis lexical y visualizacion en la interfaz del juego.
- Clasificador experimental de 12 caracteristicas, con advertencia explicita de que puede malinterpretar escritura humana.
- Inferencia local en navegador mediante ONNX, sin dependencia de servidores externos.
- Capacidad de modelado de lenguaje heredada del modelo base Qwen (generacion de texto), aunque la exportacion esta orientada a scoring y no a generacion abierta.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Juego educativo de deteccion de texto generado: el modelo puntua la perplexidad de fragmentos escritos por el usuario y el juego compara la distribucion con la de textos de referencia, todo en local.
- Demostracion de inferencia ONNX en navegador: sirve como ejemplo practico de como exportar y cuantizar un transformer pequeno para ejecutarlo con ONNX Runtime Web sin backend.
- Analisis lexical interactivo: la exposicion de IDs de token predichos permite construir visualizaciones de como el modelo anticipa la siguiente palabra en un texto dado.
- Prototipado de clasificadores ligeros: el clasificador de 12 caracteristicas puede servir como base experimental para tareas de clasificacion de texto breve, siempre con validacion adicional.
- Educacion sobre modelos de lenguaje: permite a estudiantes observar en tiempo real como un transformer asigna probabilidades a tokens sin necesidad de infraestructura de GPU.
- Evaluacion de la calidad de escritura: la perplexidad puede usarse como senal auxiliar para detectar textos anomalos o generados, aunque con las cautelas del caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional, ya que el modelo esta pensado para ejecutarse en el navegador mediante ONNX Runtime Web (CPU o WebGPU del dispositivo del usuario).
- GPU recomendadas: no disponible; el autor no especifica requisitos de aceleracion.
- Cabe en GPU consumer: si, dado el tamano del repo (0.7 GB) y la cuantizacion Q4, es plausible ejecutarlo en GPUs de gama baja, aunque no hay confirmacion oficial.
- Opciones de despliegue: ONNX Runtime Web (navegador); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| lyraaaa/perplexity-game | ~0.8B | No disponible | Apache 2.0 | ONNX Q4 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B-Base | ~0.8B | No disponible | Apache 2.0 | Safetensors | Hugging Face (modelo base original) |
| Modelos ONNX para navegador de tamano similar | Variable | Variable | Variable | ONNX | Depende del autor |

La comparativa con alternativas comerciales o de mayor tamano no resulta pertinente: este artefacto esta disenado para un juego concreto y no compite en tareas de generacion general. Frente al modelo base Qwen, la diferencia clave es la cuantizacion Q4 y la modificacion del grafo para navegador.

## Limitaciones y advertencias

- El clasificador experimental de 12 caracteristicas puede malinterpretar escritura humana, segun admite el propio autor; no debe usarse para decisiones automatizadas.
- No hay informacion sobre sesgos del modelo base ni sobre como la cuantizacion Q4 afecta a la calidad de las puntuaciones.
- La longitud de contexto no esta documentada, lo que impide planificar su uso con textos largos.
- No se especifican los idiomas soportados; el modelo base Qwen suele tener cobertura multilingue, pero no hay confirmacion para esta exportacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta pensado para un juego y no se ha validado en produccion.
- Cero descargas y cero likes: no hay evidencia de uso real ni de validacion por parte de la comunidad.
- El repo tiene un tamano de 0.7 GB, coherente con la cuantizacion Q4, pero no se detalla el proceso de exportacion ni las herramientas utilizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyraaaa/perplexity-game
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Juego Perplexed: https://lyramakesmusic.github.io/perplexity-game/
