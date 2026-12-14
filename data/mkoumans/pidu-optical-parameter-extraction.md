# MKoumans/pidu-optical-parameter-extraction

## Resumen

PIDU (Physics-Infused Deep Unfolding) es un conjunto de checkpoints de PyTorch para la extraccion de parametros opticos a partir de espectros infrarrojos de peliculas delgadas. Lo desarrolla un equipo de la Eindhoven University of Technology (Koumans, Stevens, van Sloun, van Mechelen) y se publica bajo licencia MIT en Hugging Face. El modelo resuelve un problema inverso clasico en espectroscopia: recuperar los parametros Drude-Lorentz (permitividad de capa y, por oscilador, `w0`, `wp` y `g`) sin necesidad de inicializacion manual.

La propuesta combina deep unfolding con conocimiento fisico: la red se desenrolla en iteraciones que imitan un algoritmo de optimizacion y en las que se inyecta el metodo de matriz de transferencia (transfer-matrix method) como restriccion fisica. El repositorio incluye tres variantes comparables por caso de uso: una CNN pura, un modelo de deep unfolding sin fisica (DU) y el modelo PIDU con fisica. No es un modelo de lenguaje: no tiene parametros en miles de millones, ni contexto textual, ni capacidades multilingues.

Su relevancia es metodologica mas que de escala: muestra que incorporar el modelo fisico dentro del bucle de inferencia reduce la dependencia de inicializaciones y mejora la extraccion de parametros frente a aproximaciones puramente aprendidas. El tamano del repositorio es de 0,0 GB segun los metadatos, lo que indica checkpoints ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deep unfolding (red desenrollada en iteraciones) con CNN base e inyeccion del metodo de matriz de transferencia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: espectros infrarrojos, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo se basa en deep unfolding: una red neuronal cuyas capas corresponden a iteraciones de un algoritmo de optimizacion, de modo que la inferencia replica un proceso iterativo interpretable. Sobre esa estructura se incorpora el metodo de matriz de transferencia, que modela la respuesta optica de peliculas delgadas multicapa, actuando como restriccion fisica durante el calculo. El repositorio ofrece tres arquitecturas comparables: CNN (linea base puramente aprendida), DU (deep unfolding sin fisica) y PIDU (deep unfolding con fisica).

El entrenamiento se realizo durante 200 epochs por semilla, con 8 semillas entrenadas en total (se publica la semilla 0, trail `t01`). Para el caso de uso 1 se publica el modelo final (epoch 200) entrenado en precision completa; para el caso de uso 2 se publica el mejor checkpoint por perdida de validacion (`-best`). Los registros de entrenamiento por epoch, las exportaciones de test y las ejecuciones de ablacion del perfil de ruido del caso 2 (`t02`, `t03`, `t04`) estan en el dataset `MKoumans/pidu-data`. No se detalla en la informacion disponible el numero de muestras del dataset de entrenamiento ni la composicion exacta de los espectros.

## Capacidades

- Extraccion de parametros Drude-Lorentz a partir de espectros infrarrojos de peliculas delgadas: permitividad de capa y, por oscilador, frecuencia de resonancia (`w0`), frecuencia de plasma (`wp`) y amortiguamiento (`g`).
- Extraccion sin inicializacion manual de parametros (initialisation-free), lo que elimina la dependencia de valores de partida en el ajuste.
- Inferencia en dos casos de uso diferenciados, cada uno con sus checkpoints CNN, DU y PIDU.
- Capacidad de comparacion controlada entre modelo puramente aprendido (CNN), deep unfolding sin fisica (DU) y deep unfolding con fisica (PIDU).
- No dispone de generacion de texto, razonamiento linguistico, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Caracterizacion de recubrimientos opticos en laboratorio: a partir del espectro infrarrojo medido de una pelicula delgada, el modelo devuelve directamente los parametros Drude-Lorentz de la capa, evitando el ajuste iterativo manual con valores iniciales arbitrarios.
- Control de calidad en fabricacion de peliculas delgadas: integrado en un pipeline de metrologia, permite estimar permitividad y parametros de oscilador de cada muestra para detectar desviaciones respecto a la especificacion de proceso.
- Diseno de materiales fotonicos: los parametros extraidos alimentan simulaciones electromagneticas posteriores (por ejemplo, con el propio metodo de matriz de transferencia) para predecir el comportamiento optico de nuevas apilaciones.
- Investigacion en espectroscopia: el modelo sirve como referencia metodologica para comparar deep unfolding con y sin restriccion fisica frente a una CNN pura en el mismo problema inverso.
- Analisis de sensores infrarrojos: extraccion rapida de parametros de capas sensibles a partir de espectros ruidosos, aprovechando que el caso de uso 2 incluye ablaciones de perfil de ruido.
- Reproducibilidad de experimentos: los checkpoints de las 8 semillas, sus perdidas por epoch y las exportaciones de test permiten replicar y auditar los resultados del articulo asociado.
- Prototipado de metodos inversos en fisica: la combinacion de red desenrollada y matriz de transferencia sirve de plantilla para otros problemas inversos con modelo fisico conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de exportaciones de test y registros de entrenamiento en el dataset `MKoumans/pidu-data`, pero no incluye cifras de error ni comparativas numericas entre CNN, DU y PIDU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los checkpoints son ligeros (el repositorio ocupa 0,0 GB segun metadatos), por lo que es plausible ejecutarlos en GPU de consumo, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el modelo esta en PyTorch y no requiere infraestructura de gran escala segun el tamano del repositorio.
- Opciones de despliegue: PyTorch nativo mediante el codigo del repositorio `MKoumans/PIDU` y el script `examples/quickstart.py`; descarga de checkpoints con `pidu-hub download --what models --usecase 1` o `hf download MKoumans/pidu-optical-parameter-extraction --revision paper-v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIDU (este repositorio) | Deep unfolding con fisica (matriz de transferencia) | no disponible | no aplica | MIT | Hugging Face + GitHub |
| DU (mismo repositorio) | Deep unfolding sin fisica | no disponible | no aplica | MIT | Hugging Face + GitHub |
| CNN (mismo repositorio) | CNN pura | no disponible | no aplica | MIT | Hugging Face + GitHub |

No se dispone de informacion sobre otros modelos externos comparables para extraccion de parametros opticos a partir de espectros infrarrojos.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo es aplicable a extraccion de parametros Drude-Lorentz de espectros infrarrojos de peliculas delgadas; no es un modelo de proposito general.
- No se han publicado cifras de benchmarks ni de error de extraccion en la informacion disponible, por lo que no se puede evaluar su precision frente a metodos clasicos de ajuste.
- La model card no documenta sesgos, regimenes de ruido fuera de los estudiados en las ablaciones ni limites de validez del modelo fisico subyacente.
- Solo se publica la semilla 0 en el repositorio de modelos; el resto de semillas y las ablaciones estan en el dataset `MKoumans/pidu-data`, lo que anade un paso de descarga adicional para reproducir resultados completos.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia implicita; el autor no ofrece soporte ni mantenimiento declarado.
- La seccion de citacion del articulo esta marcada como "To be added", de modo que la referencia bibliografica formal no esta disponible en la model card.
- El repositorio de modelos no incluye el codigo de inferencia: es necesario clonar el repositorio GitHub `MKoumans/PIDU` y respetar las rutas de ficheros para que los checkpoints se carguen correctamente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/MKoumans/pidu-optical-parameter-extraction
- Hugging Face (dataset): https://huggingface.co/datasets/MKoumans/pidu-data
- GitHub (codigo): https://github.com/MKoumans/PIDU
