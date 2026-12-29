# laputazz/R-Splatting

## Resumen

R-Splatting es un modelo de reconstruccion 3D especificamente disenado para escenas subacuaticas, desarrollado por el autor laputazz y asociado al paper "R-Splatting: From Restoration to Reconstruction: Rethinking 3D Gaussian Splatting for Underwater Scenes" (arXiv:2509.17789). El modelo combina restauracion de imagen subacuatica con reconstruccion 3D mediante 3D Gaussian Splatting (3DGS), resolviendo el problema de degradacion severa que sufren las imagenes submarinas por dispersion y absorcion de la luz en el medio acuatico.

El repositorio publicado contiene checkpoints en formato Compact Prefix Storage (CPS RGB8 con ordenacion Morton 3D) y tablas de apariencia multimodo basadas en View-Shared Neural Field (VSNF). Los pesos estan orientados a la inferencia en navegador mediante un visor WebGL2 interactivo, lo que permite visualizar y explorar las escenas reconstruidas sin infraestructura de servidor GPU.

Es relevante ahora porque propone un enfoque unificado de restauracion y reconstruccion que evita el pipeline clasico de restaurar primero y reconstruir despues, y porque los checkpoints estan optimizados para almacenamiento compacto y renderizado en cliente. El repositorio ocupa 0,4 GB e incluye escenas de los conjuntos SeaThru-NeRF (curacao, panama, iui3_redsea, japanese_gardens) y BlueCoral3D 360 grados (bluecoral_s1 a bluecoral_s4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting con View-Shared Neural Field (VSNF) para apariencia multimodo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en CPS RGB8) |
| Idiomas soportados | no disponible |
| Licencia | inria-3dgs-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Compact Prefix Storage (CPS RGB8, ordenacion Morton 3D) |

## Arquitectura y entrenamiento

R-Splatting se construye sobre 3D Gaussian Splatting, representando la escena mediante primitivas gaussianas 3D optimizadas para sintesis de vistas novedosas. La innovacion principal es la incorporacion de un View-Shared Neural Field (VSNF) que modela la apariencia compartida entre vistas y compensa el efecto del medio acuatico, de modo que la restauracion de color y la reconstruccion geometrica se abordan de forma conjunta en lugar de en dos etapas separadas. Los checkpoints almacenan prefijos compactos en formato CPS RGB8 con ordenacion Morton 3D, lo que reduce el tamano del repositorio (0,4 GB) y facilita la carga en el visor WebGL2.

Los datos de entrenamiento corresponden a las escenas de SeaThru-NeRF y BlueCoral3D 360 grados incluidas en el repositorio de datasets `laputazz/R-Splatting-Datasets`. No se dispone en la informacion proporcionada de detalles sobre el numero de iteraciones, composicion exacta del dataset, funciones de perdida ni si se emplearon metodos de alineacion o regularizacion adicionales. Tampoco consta informacion sobre procesos de RLHF o DPO, que no aplican a este tipo de modelos.

## Capacidades

- Reconstruccion 3D de escenas subacuaticas a partir de imagenes, con sintesis de vistas novedosas.
- Restauracion de imagen subacuatica integrada en el proceso de reconstruccion (correccion de atenuacion y dispersion del medio acuatico).
- Renderizado en tiempo real en navegador mediante WebGL2 gracias a los checkpoints compactos CPS.
- Soporte de escenas 360 grados (conjunto BlueCoral3D) y de escenas de referencia (SeaThru-NeRF).
- Visualizacion interactiva en el WebGL2 3D Studio del proyecto.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Reconstruccion de arrecifes de coral para monitorizacion ambiental: a partir de capturas submarinas, el modelo genera una representacion 3D navegable que permite medir cobertura y estructura del arrecife a lo largo del tiempo, compensando la perdida de color y contraste tipica del agua.
- Arqueologia subacuatica: documentacion de pecios y restos sumergidos mediante reconstruccion 3D restaurada, util para catalogar piezas y planificar intervenciones sin depender de la calidad degradada de las fotos originales.
- Inspeccion de infraestructura submarina: evaluacion de tuberias, pilares y cascos mediante modelos 3D que corrigen el velo acuatico y permiten detectar corrosion o danos con mayor fidelidad visual.
- Visualizacion educativa en navegador: los checkpoints CPS y el visor WebGL2 permiten publicar escenas submarinas interactivas en una web sin servidor GPU, adecuado para museos, universidades y divulgacion cientifica.
- Generacion de activos 3D para simulacion y videojuegos: reconstruccion de entornos marinos reales para su uso en motores de renderizado o simuladores de buceo.
- Investigacion en sintesis de vistas novedosas: banco de pruebas reproducible con escenas de SeaThru-NeRF y BlueCoral3D para comparar metodos de 3DGS en medios participating media.
- Monitorizacion de ecosistemas costeros: comparacion de reconstrucciones sucesivas para detectar cambios en el fondo marino y en la salud de praderas de posidonia o corales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 0,4 GB, lo que sugiere requisitos moderados para la carga de checkpoints CPS.
- GPU recomendadas: no disponible. El renderizado principal documentado se realiza en WebGL2 sobre el navegador del cliente, por lo que la carga grafica recae en la GPU del usuario final.
- Compatibilidad con GPU de consumo: el visor WebGL2 esta disenado para ejecutarse en navegadores estandar, lo que apunta a compatibilidad con GPU de consumo integradas o dedicadas; no se especifican modelos concretos.
- Opciones de despliegue: visor WebGL2 3D Studio (cliente); para entrenamiento o inferencia fuera del visor no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R-Splatting | 3DGS + VSNF para escenas subacuaticas | no disponible | no disponible | inria-3dgs-research | Hugging Face (laputazz/R-Splatting) |
| 3D Gaussian Splatting original (INRIA) | 3DGS generalista | no disponible | no disponible | inria-3dgs-research | GitHub INRIA |
| SeaThru-NeRF | NeRF con correccion de medio acuatico | no disponible | no disponible | no disponible | Proyecto academico |
| Mip-NeRF 360 | NeRF generalista | no disponible | no disponible | no disponible | GitHub Google Research |

No se dispone de datos cuantitativos de rendimiento para establecer comparaciones numericas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `inria-3dgs-research` es de caracter investigativo; es necesario revisar los terminos exactos en el repositorio de GitHub antes de cualquier uso comercial.
- El modelo esta especializado en escenas subacuaticas; su aplicacion a dominios terrestres o aereos no esta validada en la informacion disponible.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion proporcionada, por lo que el rendimiento real frente a alternativas no puede verificarse.
- La calidad de la reconstruccion dependera de la cobertura de vistas y de las condiciones de captura (turbidez, iluminacion, profundidad), factores no cuantificados en la model card.
- Los checkpoints estan orientados al visor WebGL2; no se documenta un pipeline de entrenamiento o inferencia fuera de ese entorno.
- Riesgo de artefactos en zonas con poca cobertura de vistas o con fuerte dispersion, comportamiento habitual en 3DGS y no evaluado especificamente aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/laputazz/R-Splatting
- Paper (arXiv): https://arxiv.org/abs/2509.17789
- Paper en Hugging Face: https://huggingface.co/papers/2509.17789
- Visor WebGL2 3D Studio: https://edhuang1.github.io/R-Splatting/viewer/
- Pagina del proyecto: https://edhuang1.github.io/R-Splatting/
- Repositorio GitHub: https://github.com/edhuang1/R-Splatting
- Datasets (BlueCoral3D y SeaThru-NeRF): https://huggingface.co/datasets/laputazz/R-Splatting-Datasets
