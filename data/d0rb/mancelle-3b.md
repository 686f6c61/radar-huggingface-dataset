# d0rb/Mancelle-3B

## Resumen

Mancelle-3B es un checkpoint de 3.000 millones de parametros publicado por el desarrollador d0rb, derivado del marco de trabajo nanochat y entrenado con una tecnica de preentrenamiento condicional que permite el control del comportamiento del modelo mediante vectores de "steering" (direccionamiento en el espacio de activaciones). El modelo se presenta como un checkpoint de ajuste supervisado (SFT) en su arquitectura nativa encoder-decoder, en el paso de entrenamiento 1120, con un 20 % de los ejercicios de vinculacion MC ("MC-binding drills") retenidos y una tasa del 50 % de dropout de auto-condicionamiento FP.

El trabajo esta respaldado por el articulo *Steerable by Design: Conditional Pretraining for Robust Control of Language Models* (arXiv:2611.32199), que describe el preentrenamiento condicional como mecanismo para obtener control reproducible del comportamiento en inferencia. La relevancia actual reside en que el modelo demuestra una aproximacion practica al control de modelos pequenos mediante condicionamiento nativo, algo que tradicionalmente requiere tecnicas de intervencion post-hoc como representacion activacion o fine-tuning con adaptadores.

La informacion publicada es limitada: no se detalla la licencia, los idiomas soportados ni el numero de tokens de entrenamiento. El repositorio ocupa 10,4 GB y usa un tokenizador RustBPE propio, lo que implica que la carga debe realizarse con el runtime de investigacion del autor en lugar de con las librerias estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (nativa Mancelle, derivada de nanochat) |
| Parametros totales | 3B (segun el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos nativos; el runtime de investigacion no documenta cuantizaciones en la informacion disponible) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos nativos Mancelle (repo de 10,4 GB; SHA-256 `d401ce09f8ebcb1bb06d78b8169cf0b6a17a0d51137e51eefae781396f5387b9`), tokenizador RustBPE |

## Arquitectura y entrenamiento

Mancelle-3B emplea una arquitectura encoder-decoder nativa construida sobre el marco nanochat. El checkpoint publicado corresponde al paso 1120 de un ajuste supervisado, en el que se han retenido el 20 % de los ejercicios de vinculacion MC y se ha aplicado un dropout de auto-condicionamiento FP del 50 %. El modelo esta disenado para ser "steerable by design": el preentrenamiento condicional integra vectores de control que permiten modular el comportamiento del modelo en tiempo de inferencia sin reentrenar.

El articulo asociado (arXiv:2611.32199) propone el preentrenamiento condicional como metodo para obtener un control robusto sobre el comportamiento del lenguaje. El repositorio incluye un directorio de configuracion y estadisticas de caracteristicas ("feature statistics") para el enrutado de caracteristicas, lo que sugiere que el runtime de investigacion usa estas estadisticas para aplicar los vectores de steering durante la generacion. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo encoder-decoder.
- Control del comportamiento mediante steering condicional: el modelo fue entrenado para responder a vectores de direccionamiento que modulan su salida.
- Ajuste supervisado (SFT) sobre datos de vinculacion MC, orientado a la robustez del control.
- Soporte de funcionamiento nativo con el runtime de RustBPE del repositorio de investigacion.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Tool calling, agentes, vision y audio: no disponibles en la informacion publicada.

## Casos de uso

- Investigacion sobre control de comportamiento en modelos pequenos: el modelo sirve como banco de pruebas para reproducir los experimentos del articulo sobre preentrenamiento condicional y evaluar la robustez del steering con distintas tasas de retencion de drills.
- Generacion de texto condicionada en entornos de investigacion: permite activar o desactivar comportamientos concretos mediante vectores de control, lo que facilita experimentos de estilo, tono o dominio sin reentrenar.
- Evaluacion comparativa de tecnicas de steering: al ser un checkpoint nativo con estadisticas de caracteristicas incluidas, se puede contrastar el steering nativo frente a intervenciones post-hoc.
- Reproduccion de resultados del articulo: los eval releases y los datasets de preentrenamiento permiten reconstruir las condiciones de entrenamiento y verificar los numeros publicados.
- Desarrollo de runtimes alternativos: la arquitectura nativa encoder-decoder y el tokenizador RustBPE son un caso de estudio para implementaciones de inferencia optimizadas.
- Base para fine-tuning experimental: el checkpoint SFT puede servir de punto de partida para adaptaciones especificas en proyectos de investigacion que requieran control fino del comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio de evaluaciones (https://github.com/d0rbu/mancelle/releases/tag/paper-evaluations-v1) se menciona en la model card, pero no se han proporcionado cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion publicada. Para un modelo de 3B en precision completa (fp16/bf16) se requieren aproximadamente 6 GB de VRAM solo para los pesos; no se confirma la precision de los pesos publicados.
- GPU recomendadas: no disponibles en la informacion publicada.
- Cabe en GPU de consumo: no confirmado (dependera de la precision y del runtime; el modelo usa un runtime de investigacion en Rust que no documenta requisitos en la informacion disponible).
- Opciones de despliegue: runtime de investigacion nativo del repositorio (https://github.com/d0rbu/mancelle). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es nativo y no safetensors/GGUF estandar.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mancelle-3B | 3B | No disponible | No disponible | Hugging Face (repo nativo) | Checkpoint SFT con steering condicional nativo; runtime propio |
| nanochat | No disponible | No disponible | No disponible | GitHub | Marco base del que deriva Mancelle |
| Modelos transformer de ~3B convencionales | ~3B | Variable | Variable | Variable | Sin control condicional nativo documentado en la informacion disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa queda limitada a la categoria y el consumo de recursos.

## Limitaciones y advertencias

- La licencia no esta disponible: no se puede confirmar si se permite el uso comercial.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar un rendimiento multilingue.
- El modelo requiere el runtime de investigacion del autor; no es directamente cargable con librerias estandar como transformers, vLLM o llama.cpp en la informacion disponible.
- Los metadatos nativos conservan rutas de entrenamiento originales por trazabilidad, lo que exige redirigir la configuracion del runtime a los activos descargados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo SFT pequeno, el riesgo existe y no esta cuantificado.
- Sesgos: no se han documentado analisis de sesgo en la informacion disponible.
- El checkpoint corresponde al paso 1120 con tecnicas de retencion y dropout especificas; su comportamiento puede diferir del modelo completo de referencia.
- El uso de steering condicional introduce un riesgo de inestabilidad si los vectores de control se aplican fuera del rango de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/d0rb/Mancelle-3B
- Articulo: https://huggingface.co/papers/2611.32199
- Codigo y runtime: https://github.com/d0rbu/mancelle
- Caracteristicas de preentrenamiento: https://huggingface.co/datasets/henryac/Mancelle-Pretraining-Features
- Datos SFT: https://huggingface.co/datasets/d0rb/Mancelle-SFT
- Release original de datos: https://github.com/d0rbu/mancelle/releases/tag/paper-data-v1
- Resultados de evaluacion: https://github.com/d0rbu/mancelle/releases/tag/paper-evaluations-v1
