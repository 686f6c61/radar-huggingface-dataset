# dxy214/UnboundRun

## Resumen

UnboundRun es un modelo del mundo (world model) guiado por motor para parkour en primera persona, desarrollado por el usuario dxy214 en el repositorio de Hugging Face que nos ocupa y asociado al laboratorio YeyingLab. Se trata de un renderizador causal de dos pasos que genera video RGB a partir de una secuencia de observaciones de geometria en blanco (whitebox) y una unica imagen RGB de estilo, lo que permite condicionar la sintesis visual con la estructura 3D del entorno.

El modelo se construye como un fine-tune del modelo base Wan-AI/Wan2.2-TI2V-5B, un modelo de difusion de texto/imagen a video de 5.000 millones de parametros, y se distribuye como un unico archivo de pesos safetensors (`stage3/dit_step500.safetensors`) bajo licencia Apache 2.0. Su relevancia actual radica en que propone un enfoque de renderizado neural causal y eficiente (dos pasos de denoising por bloque de cuatro fotogramas) para aplicaciones de simulacion interactiva y generacion de video condicionada por geometria.

El repositorio tiene aproximadamente 10 GB de tamano y acumula 1.311 descargas, con la ultima actualizacion en diciembre de 2026. La informacion publica disponible no detalla el numero exacto de parametros del checkpoint final ni la longitud de contexto, por lo que aquellos datos no cubiertos por la model card se indican como no disponibles mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (DiT, Diffusion Transformer) causal de dos pasos para renderizado video-a-video, derivado de Wan-AI/Wan2.2-TI2V-5B |
| Parametros totales | No disponible (modelo base de 5.000 millones de parametros; el tamano del checkpoint final no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo procesa imagenes y geometria, no texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint unico `stage3/dit_step500.safetensors`); requiere `Wan2.2_VAE.pth` y `shared/text_table.pt` |

## Arquitectura y entrenamiento

UnboundRun se basa en Wan-AI/Wan2.2-TI2V-5B, un modelo de difusion con arquitectura tipo DiT (Diffusion Transformer) que en este caso se emplea como renderizador causal de video. El pipeline funciona en modo video-to-video: recibe una imagen RGB de estilo unica junto con un flujo de observaciones de geometria en blanco (whitebox), y genera video RGB en bloques de cuatro fotogramas aplicando dos pasos de denoising con una confirmacion (commit) limpia de la memoria KV entre bloques. Este esquema causal permitiria mantener coherencia temporal a lo largo de la secuencia sin recalcular todo el historial.

El modelo se describe como un "engine-guided world model": la geometria 3D procede de un motor de simulacion (engine) y guia el proceso de sintesis. El codigo de memoria guiada por visibilidad 3D reside en el repositorio de codigo fuente y utiliza opcionalmente la geometria del motor que se proporcione en la entrada. Los datos de entrenamiento y validacion emparejados se publican en el dataset YeyingLab/UnboundRun-data. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o fotogramas de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco probable en un modelo de difusion, pero no confirmado).

## Capacidades

- Generacion de video RGB condicionada por geometria (whitebox) en primera persona, orientada a escenas de parkour.
- Renderizado causal en bloques de cuatro fotogramas con dos pasos de denoising y confirmacion limpia de memoria KV.
- Condicionamiento por estilo mediante una unica imagen RGB de referencia.
- Condicionamiento por prompt de escena fijo a traves de una tabla de embeddings precomputada (`shared/text_table.pt`).
- Memoria guiada por visibilidad 3D, usando de forma opcional la geometria del motor.
- Integracion con el VAE causal oficial de Wan2.2 (`Wan2.2_VAE.pth`).
- No dispone, segun la informacion disponible, de tool calling, soporte de agentes, capacidades multilingues de texto libre, vision generica ni audio.

## Casos de uso

- Simulacion interactiva de parkour en primera persona: el modelo renderiza el entorno a partir de la geometria whitebox generada por el motor de fisica, permitiendo prototipos de videojuegos o demos jugables sin necesidad de arte manual.
- Generacion de datos sinteticos para entrenamiento de agentes: produce video RGB realista emparejado con la geometria subyacente para entrenar politicas de navegacion o modelos de percepcion.
- Prototipado rapido de niveles y recorridos: a partir de un trazado geometrico y una imagen de estilo, se obtiene una previsualizacion visual del recorrido para evaluar diseno antes de produccion.
- Investigacion en world models: sirve como referencia reproducible (codigo, pesos, dataset y paper) para experimentos sobre renderizado neural condicionado por geometria y memoria causal.
- Edicion o re-estilizado de video existente: al aceptar una imagen de estilo unica, permite aplicar una apariencia visual coherente a un flujo de video controlado por geometria.
- Evaluacion de motores 3D: el renderizador puede emplearse para comparar la calidad de la geometria generada por distintos motores o builds, ya que la salida depende directamente de la entrada whitebox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 10 GB, lo que marca el orden de magnitud de los pesos mas el VAE asociado; la VRAM necesaria para inferencia no se especifica de forma explicita.
- Al derivar de Wan2.2-TI2V-5B (5.000 millones de parametros), se requiere una GPU con capacidad suficiente para carga y ejecucion del checkpoint mas el VAE; no se detalla el minimo exacto.
- No se indica compatibilidad con GPU de consumo concreta (por ejemplo RTX 4090) en la informacion disponible.
- Opciones de despliegue: el modelo usa la libreria `diffusion-single-file` y el repositorio de codigo fuente (github.com/YeyingLab/UnboundRun) para las instrucciones de inferencia. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Se indica un esquema de dos pasos de denoising por bloque de cuatro fotogramas, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnboundRun (dxy214) | Base de 5.000 millones (checkpoint no detallado) | No disponible | No disponible | Apache 2.0 | Hugging Face, codigo y dataset publicos |
| Wan-AI/Wan2.2-TI2V-5B | 5.000 millones | No disponible | No disponible | No disponible en la informacion | Modelo base oficial en Hugging Face |
| Otros world models de renderizado condicionado por geometria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base por falta de datos publicados en la informacion proporcionada; no se han identificado cifras de benchmark ni alternativas directas con datos verificables.

## Limitaciones y advertencias

- El modelo esta especializado en escenas de parkour en primera persona; su generalizacion a otros dominios no esta documentada.
- Riesgo de alucinacion visual: al ser un modelo de difusion generativo, puede producir contenido no fiel a la geometria whitebox de entrada.
- La fidelidad de la salida depende de la calidad de la geometria proporcionada por el motor; entradas erroneas o incompletas degradaran el resultado.
- Requiere descargar el VAE oficial de Wan2.2 desde el repositorio de Wan (se indica verificacion de SHA-256), lo que anade una dependencia externa para el despliegue.
- La licencia del checkpoint final es Apache 2.0 segun las etiquetas; conviene revisar el archivo `LICENSE` del repositorio para confirmar las condiciones y las de los componentes derivados del modelo base.
- No se dispone de informacion sobre sesgos, idiomas ni longitud de contexto, por lo que no es posible asumir su comportamiento en produccion mas alla del caso de uso documentado.
- El pipeline es video-to-video con una imagen de estilo y un prompt de escena fijo; no es un modelo de texto a video generalista.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/dxy214/UnboundRun
- Paper (arXiv): https://arxiv.org/abs/2612.02942
- Codigo fuente e instrucciones de inferencia: https://github.com/YeyingLab/UnboundRun
- Pagina del proyecto y demos: https://yeyinglab.github.io/UnboundRun/
- Dataset de entrenamiento y validacion: https://huggingface.co/datasets/YeyingLab/UnboundRun-data
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
