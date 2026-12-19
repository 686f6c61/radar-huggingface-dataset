# lhmd/TriSplat

## Resumen
TriSplat es un modelo de reconstruccion 3D feed-forward desarrollado por un equipo de Zhejiang University, ETH Zurich, Microsoft y Monash University (repositorio bajo el autor lhmd). A partir de unas pocas imagenes dispersas y sin poses conocidas, predice directamente mallas triangulares orientadas, poses de camara, mapas de puntos densos y atributos de apariencia en un unico pase hacia delante. Su propuesta diferencial es que la salida es una malla de triangulos "lista para simulacion", a diferencia de los pipelines basados en Gaussian splatting, que necesitan una extraccion de malla posterior.

El modelo se entrena sobre RealEstate10K y DL3DV, y se evalua su generalizacion zero-shot en ScanNet con checkpoints entrenados en RE10K. La relevancia actual radica en que elimina el paso intermedio de conversion a malla, lo que simplifica la integracion en herramientas de graficos y simulacion (Blender, Isaac Sim, Unity, PyBullet). El repositorio de pesos ocupa 9,6 GB e incluye dos checkpoints: `re10k_trisplat.ckpt` y `dl3dv_trisplat.ckpt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward de reconstruccion 3D con rasterizador de triangulos diferenciable (triangle splatting); no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; entrada de vistas dispersas, numero de vistas no especificado) |
| Tipos de cuantizacion | no disponible (checkpoints en precision completa; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision 3D, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.ckpt` (PyTorch); pesos de inicializacion en `.safetensors` (Pi3) y `.ckpt` (OmniData DPT normal) |

## Arquitectura y entrenamiento
TriSplat es una red feed-forward que, dada una entrada de vistas dispersas, predice mapas de puntos locales densos, atributos de triangulos, poses de camara e intrinsicas opcionales. La geometria del mapa de puntos ancla la orientacion de los triangulos mediante normales geometricas, un refinador de normales aprendido y un bootstrap de normales monoculares. Un rasterizador de triangulos diferenciable renderiza RGB, profundidad y normales. La exportacion a malla solo requiere filtrado de opacidad, correccion de winding y fusion de vertices duplicados.

El entrenamiento se realiza sobre RealEstate10K y DL3DV (datasets empaquetados en formato `.torch`), con scripts de entrenamiento que soportan multiples GPU y Hydra para configuracion. No se detalla en la informacion disponible el numero de tokens, el esquema de optimizacion (RLHF/DPO no aplica a este dominio) ni innovaciones como decodificacion especulativa. Se emplean pesos de inicializacion de Pi3 y OmniData DPT normal v2.

## Capacidades
- Reconstruccion 3D feed-forward a partir de vistas dispersas sin poses.
- Prediccion de poses de camara e intrinsicas opcionales.
- Prediccion de mapas de puntos densos y atributos de apariencia.
- Prediccion directa de primitivas triangulares orientadas (triangle splatting).
- Renderizado diferenciable de RGB, profundidad y normales.
- Exportacion directa a mallas triangulares en formato PLY y OFF, incluyendo variante `_post` con limpieza de componentes conectados.
- Generalizacion zero-shot a dominios no vistos (evaluado en ScanNet con modelo entrenado en RE10K).
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso
- Reconstruccion de escenas interiores para simulacion robotica: el modelo genera mallas `_post.ply` que pueden importarse directamente en Isaac Sim o PyBullet para entrenar politicas de navegacion o manipulacion sin postprocesado manual.
- Prototipado rapido en Blender: a partir de unas pocas fotos de un objeto o escena, se obtiene una malla coloreada por vertices que se abre directamente en Blender para edicion o render.
- Novel-view synthesis en produccion: el rasterizador diferenciable permite renderizar vistas nuevas con RGB, profundidad y normales, util para generacion de datos sinteticos de entrenamiento.
- Digitalizacion de inmuebles: con checkpoints entrenados en RealEstate10K, se reconstruyen viviendas a partir de recorridos fotograficos dispersos, aprovechando el dominio de entrenamiento.
- Reconstruccion de escenas a gran escala: el checkpoint DL3DV esta orientado a escenas diversas y de mayor complejidad, adecuado para entornos exteriores o no residenciales.
- Evaluacion zero-shot en nuevos dominios: el modelo RE10K generaliza a ScanNet, lo que permite usarlo como baseline en datasets de interiores sin reentrenamiento.
- Generacion de activos para Unity: la malla `_post.ply` con color por vertice se importa en Unity para prototipos de videojuegos o experiencias interactivas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints `re10k_trisplat.ckpt` y `dl3dv_trisplat.ckpt` forman parte de un repositorio de 9,6 GB, lo que sugiere requisitos de GPU con memoria dedicada considerable.
- GPU recomendadas: no disponible; los scripts de entrenamiento usan `--gpus 0,1,2,3,4,5,6,7`, lo que indica soporte multi-GPU para entrenamiento.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: entorno Python 3.10 con PyTorch 2.1.2 (CUDA 11.8), extensiones CUDA compiladas con `scripts/env/rebuild_extensions.sh`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| TriSplat | Feed-forward 3D, triangle splatting | Malla triangular directa + poses + point maps | MIT | Hugging Face (lhmd/TriSplat) |
| Pipelines Gaussian splatting (p. ej. 3DGS) | Optimizacion por escena | Gaussianas; requiere extraccion de malla posterior | Varía | Multiples repositorios |
| Pi3 | Feed-forward 3D | Mapas de puntos y poses | no disponible | Pesos en yyfz233/Pi3 (usados como inicializacion) |
| OmniData DPT normal | Estimacion monocular de normales | Normales | no disponible | Zenodo (usado como bootstrap) |

No se dispone de comparativas cuantitativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias
- No se documentan sesgos conocidos; al ser un modelo de vision 3D, puede heredar sesgos de los datasets de entrenamiento (RealEstate10K, DL3DV), predominantemente escenas residenciales y de interiores.
- Riesgo de artefactos geometricos: la malla directa puede contener componentes desconectados, vertices no referenciados y triangulos degenerados; se recomienda usar la variante `_post` con limpieza de componentes conectados.
- Limitaciones de contexto o idioma: no aplica idioma; el numero maximo de vistas de entrada no se especifica en la informacion disponible.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; verificar las licencias de los pesos de inicializacion (Pi3, OmniData DPT) que se descargan por separado.
- Caveat para produccion: requiere compilacion de extensiones CUDA y dependencias especificas (PyTorch 2.1.2, CUDA 11.8); no se documentan cuantizaciones ni optimizaciones de inferencia.
- El modelo no es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes.

## Enlaces
- Hugging Face: https://huggingface.co/lhmd/TriSplat
- Paper (arXiv): https://arxiv.org/abs/2605.26115
- Project page: https://lhmd.top/trisplat
- Codigo (GitHub): https://github.com/ziplab/TriSplat
- Pesos de inicializacion Pi3: https://huggingface.co/yyfz233/Pi3/resolve/main/model.safetensors
- Pesos de inicializacion OmniData DPT normal: https://zenodo.org/records/10447888/files/omnidata_dpt_normal_v2.ckpt
