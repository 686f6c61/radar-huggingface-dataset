# dgrauet/direct3d-v3-mlx

## Resumen

Direct3D-V3 es un modelo de generacion de formas 3D (3D shape generation) desarrollado originalmente por wushuang98 y publicado en Hugging Face bajo el identificador `wushuang98/Direct3D-V3`. Esta ficha describe la conversion a formato MLX realizada por el usuario dgrauet bajo el identificador `dgrauet/direct3d-v3-mlx`, pensada para su ejecucion en hardware de Apple Silicon (chips M1, M2, M3, M4 y posteriores) mediante el framework MLX de Apple.

El modelo no es un modelo de lenguaje: se trata de un sistema de generacion de geometria 3D que combina un codificador de imagenes DINOv3 (`facebook/dinov3-vith16plus-pretrain-lvd1689m`, con acceso restringido) con una pila de transformadores de formas (shape transformers) que producen representaciones 3D a distintas resoluciones (512, 1024 y 1536). El repositorio incluye tres ficheros de pesos safetensors de 2,32 GB cada uno, correspondientes a cada nivel de resolucion, lo que da un total de aproximadamente 7,5 GB en el repositorio.

La relevancia de esta publicacion es doble: por un lado, pone a disposicion de la comunidad de Apple Silicon una conversion del modelo original a MLX, permitiendo inferencia local en Mac; por otro, la propia model card advierte de que esta build 1.0 no ha sido validada aun con el port de MLX (la validacion se hizo sobre la build 1.1), por lo que debe considerarse una version preliminar. La licencia es MIT, lo que facilita su uso comercial y su integracion en proyectos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagenes DINOv3 (ViT-H/16+) mas transformadores de formas (shape transformers) a tres resoluciones |
| Parametros totales | no disponible (el repositorio ocupa 7,5 GB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | float16 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible (modelo de vision y geometria 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura de Direct3D-V3 combina dos componentes. El primero es un codificador de imagenes DINOv3 en su variante ViT-H/16+ (`facebook/dinov3-vith16plus-pretrain-lvd1689m`), que extrae caracteristicas visuales de la imagen de entrada. Este codificador es un modelo con acceso restringido (gated) en Hugging Face y no se incluye en el repositorio de la conversion MLX, sino que debe descargarse por separado. El segundo componente es una pila de transformadores de formas que, a partir de las caracteristicas visuales, genera representaciones 3D. El repositorio incluye tres variantes de estos transformadores, correspondientes a resoluciones de 512, 1024 y 1536, cada una con su propio fichero de pesos (2,32 GB) y su fichero de configuracion.

La conversion a MLX se realizo con la herramienta mlx-forge, desarrollada por el mismo autor de la conversion. Los pesos se almacenan en float16, que es el tipo de dato por defecto para inferencia de esta release upstream. La model card indica explicitamente que esta build 1.0 no ha sido ejecutada aun a traves del port de MLX (la validacion se realizo sobre la build 1.1), aunque los tensores fueron verificados contra la fuente en FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de formas 3D a partir de imagenes de entrada, con soporte para tres niveles de resolucion (512, 1024 y 1536).
- Extraccion de caracteristicas visuales mediante el codificador DINOv3 ViT-H/16+ (descargado por separado).
- Inferencia local en hardware de Apple Silicon gracias al formato MLX.
- Integracion con el repositorio de codigo Direct3D-V3-mlx para su uso en pipelines de generacion 3D.
- No se documentan capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, agentes ni procesamiento de audio.
- No se documentan capacidades multilingues (el modelo no procesa lenguaje natural como entrada principal).
- No se documenta un modo de razonamiento extendido (thinking mode) ni etiquetas think.

## Casos de uso

- Prototipado de assets 3D en estudios de videojuegos: el modelo permite generar formas 3D a partir de imagenes de referencia en una estacion de trabajo Mac con Apple Silicon, agilizando la iteracion sobre bocetos antes de pasar a modelado manual.
- Diseno de producto y arquitectura: a partir de fotografias o renders de referencia, el modelo puede producir geometrias 3D base que sirvan como punto de partida para revisiones con herramientas CAD.
- Investigacion en vision por computador: el codificador DINOv3 y los transformadores de formas permiten experimentar con pipelines de reconstruccion y generacion 3D en entornos academicos sin depender de GPUs NVIDIA.
- Educacion y docencia: al ejecutarse localmente en un Mac, facilita demostraciones de generacion 3D en aulas sin necesidad de infraestructura en la nube.
- Desarrollo de herramientas creativas para artistas digitales: integracion en plugins o scripts que generen mallas 3D preliminares a partir de imagenes de referencia.
- Evaluacion comparativa de modelos 3D: la disponibilidad en formato MLX permite comparar el rendimiento de Direct3D-V3 frente a otras alternativas en hardware Apple, midiendo latencia y calidad geometrica.
- Pruebas de concepto en entornos con requisitos de privacidad: al ejecutarse en local, las imagenes de entrada no abandonan el equipo del usuario, lo que resulta adecuado para proyectos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 7,5 GB en float16; cada variante de resolucion pesa 2,32 GB, por lo que la inferencia con una sola resolucion requiere al menos unos 3-4 GB de memoria unificada, mas el codificador DINOv3 descargado aparte.
- GPU recomendadas: al ser un formato MLX, esta pensado para chips de Apple (series M1, M2, M3 y M4). No se documenta soporte para GPUs NVIDIA (A100, H100) ni AMD en este repositorio.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (se recomienda 16 GB o mas para trabajar con comodidad con el codificador y los pesos simultaneamente).
- Opciones de despliegue: MLX (framework nativo de Apple) a traves del repositorio Direct3D-V3-mlx. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dgrauet/direct3d-v3-mlx | no disponible (7,5 GB en float16) | no aplica | no disponible | MIT | Hugging Face (MLX) |
| wushuang98/Direct3D-V3 (original) | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| dgrauet/direct3d-v3-1.1-mlx | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face (MLX) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de generacion 3D en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La build 1.0 no ha sido validada aun con el port de MLX; la validacion se realizo sobre la build 1.1, por lo que pueden aparecer discrepancias o errores en la inferencia.
- El codificador DINOv3 (`facebook/dinov3-vith16plus-pretrain-lvd1689m`) es un modelo con acceso restringido y debe descargarse por separado, lo que anade un paso adicional de configuracion y posibles restricciones de uso.
- Solo se publican pesos en float16; no hay variantes cuantizadas a 8 o 4 bits, lo que limita el ahorro de memoria.
- El modelo no procesa lenguaje natural, por lo que no es adecuado para tareas de texto, codigo o razonamiento linguistico.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un modelo generativo de geometria 3D, las formas producidas pueden no corresponderse fielmente con la imagen de entrada.
- La licencia MIT permite uso comercial, pero el modelo base original y el codificador DINOv3 pueden tener condiciones adicionales que deben verificarse antes de su explotacion comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente probado por la comunidad.
- No se dispone de informacion sobre el rendimiento real ni sobre la calidad geometrica de las formas generadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dgrauet/direct3d-v3-mlx
- Modelo base original: https://huggingface.co/wushuang98/Direct3D-V3
- Codigo upstream: https://github.com/DreamTechAI/Direct3D-V3
- Repositorio de inferencia MLX: https://github.com/dgrauet/Direct3D-V3-mlx
- Herramienta de conversion: https://github.com/dgrauet/mlx-forge
- Build 1.1 en MLX: https://huggingface.co/dgrauet/direct3d-v3-1.1-mlx
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
