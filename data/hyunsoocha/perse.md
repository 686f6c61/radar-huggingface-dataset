# HyunsooCha/perse

## Resumen
PERSE (Personalized 3D Generative Avatars from A Single Portrait) es un metodo de generacion de avatares 3D personalizados a partir de un unico retrato, presentado en CVPR 2025 por investigadores del SNU Visual Computing Lab (Hyunsoo Cha, Inhee Lee, Hanbyul Joo). El repositorio de Hugging Face distribuye dos avatares ya entrenados (`person1` y `person2`) y los ficheros de preprocesamiento necesarios para crear nuevos avatares a partir de una foto. No es un modelo de lenguaje: es un sistema basado en gaussian splatting y representaciones parametricas FLAME, con un animador derivado de Stable Diffusion 1.5 de 4,5 GB en `preprocessing/animator.safetensors`.

El problema que resuelve es la creacion de avatares 3D animables y editables (barba, pelo y sombrero) desde una sola imagen, sin necesidad de captura multi-vista. Cada avatar se materializa en ~130.000 gaussianas por persona y un fichero `avatar.pt` de 18 MB, mas estilos editables (5 estilos por atributo) descritos con imagenes de referencia, mascaras y prompts. Es relevante para investigacion en vision por computador, sintesis de avatares y generacion 3D, con licencia academic-research-1.0 que restringe el uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting + FLAME parametric model; animador de preprocesamiento basado en dos redes Stable Diffusion 1.5 con rama normal, guias de pose/profundidad/normal y modulos de movimiento |
| Parametros totales | no disponible (el animador ocupa 4,5 GB en safetensors a precision media; el numero de parametros no se indica) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | academic-research-1.0 (Academic Research License 1.0), solo investigacion academica no comercial; el animador hereda las restricciones de Stable Diffusion 1.5 |
| Formato de pesos | `avatar.pt` (PyTorch, 18 MB por avatar), `preprocessing/animator.safetensors` (4,5 GB, half precision), `motion.json`, `driving_motion.npz` (parametros LivePortrait) |

## Arquitectura y entrenamiento
PERSE combina una representacion explicita de gaussian splatting (unas 130.000 gaussianas por avatar) con el modelo parametrico FLAME 2020 para la malla facial y las expresiones, de modo que el avatar resultante es animable mediante coeficientes de pose y expresion. El pipeline de preprocesamiento emplea dos redes Stable Diffusion 1.5 (con rama normal, guias de pose, profundidad y normales, y modulos de movimiento) que, a partir de un retrato, generan las vistas y mapas necesarios para ajustar el avatar. El fichero `driving_motion.npz` contiene 500 fotogramas de movimiento de cabeza en parametros LivePortrait extraidos de los clips `MVI_1810` y `MVI_1812` del sujeto `subject1` de IMavatar.

No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se empleo RLHF/DPO (no aplica en un modelo generativo 3D/vision). La personalizacion se realiza por persona: un unico comando (`bash scripts/run/make_avatar.sh portrait.jpg`) entrena el avatar a partir de la foto, lo que implica que los dos avatares publicados son genericos y no cubren identidades arbitrarias sin reentrenamiento.

## Capacidades
- Generacion de avatares 3D animables a partir de un retrato individual.
- Edicion de atributos faciales/esteticos: barba, pelo y sombrero (5 estilos por atributo en cada avatar).
- Animacion mediante parametros FLAME (pose, expresion) y parametros LivePortrait (movimiento de cabeza).
- Renderizado mediante gaussian splatting (hasta ~130.000 gaussianas por avatar).
- Generacion de uno de los avatares de ejemplo con Z-Image (portraits sinteticos).
- No dispone de capacidades de lenguaje natural, vision general, tool calling ni agentes.

## Casos de uso
- Investigacion en sintesis de avatares 3D: base reproducible para comparar metodos de avatar generativo desde una sola imagen, usando los dos avatares publicados como referencia fija.
- Generacion de contenido para prototipado de videojuegos o mundos virtuales: crear avatares animables de identidades ficticias con estilos de pelo/barba/sombrero sin captura multi-vista.
- Experimentos academicos de edicion de atributos: estudiar la interpolacion entre estilos de pelo o sombrero y analizar artefactos (el autor advierte de formas irregulares en puntos intermedios).
- Demostraciones y evaluacion cualitativa: emplear el Space de demostracion y los avatares de ejemplo para validar el pipeline de animacion con `motion.json`.
- Fines docentes en vision por computador: mostrar el flujo retrato -> gaussian splatting -> FLAME para clases y talleres.
- Desarrollo de pipelines de animacion facial: integrar los parametros LivePortrait/FLAME en sistemas de captura de movimiento o telepresencia experimental con fines de investigacion.
- No se recomienda para produccion comercial dado que la licencia es solo academica y se requiere permiso escrito para uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el animador de preprocesamiento ocupa 4,5 GB en safetensors a precision media, por lo que se espera que la generacion de nuevos avatares requiera varias GPU (no se concreta).
- El renderizado de los dos avatares publicados (18 MB cada uno, ~130.000 gaussianas) es ligero y previsiblemente cabe en GPU de consumo, pero no se especifica.
- GPU recomendadas: no disponibles en la informacion.
- Opciones de despliegue: codigo de referencia en GitHub (`snuvclab/perse`), script `scripts/run/render/demo.sh`, y un Space de Hugging Face (`HyunsooCha/PERSE`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible (no se ofrecen datos comparativos con metodos como IMavatar, LivePortrait o similares en la informacion proporcionada).

## Limitaciones y advertencias
- Los pesos publicados solo editan barba, pelo y sombrero.
- Cada avatar conoce cinco estilos por atributo; a mitad de camino entre dos peinados o sombreros muy distintos, la forma se ve irregular.
- Los avatares publicados corresponden a dos personas (sinteticas, generadas con Z-Image); una persona nueva requiere su propio entrenamiento.
- Licencia Academic Research License 1.0: uso no comercial. El uso comercial requiere permiso escrito de los autores.
- El animador es derivado de Stable Diffusion 1.5, por lo que se aplican sus restricciones de uso.
- Dependencias con licencias propias: `generic_model.pkl` de FLAME 2020 (flame.is.tue.mpg.de) y `diff-gaussian-rasterization`; es necesario respetar sus terminos.
- Consideraciones eticas: obtener consentimiento antes de alterar o animar imagenes de personas reales y etiquetar contenido generado por IA.
- Riesgo de artefactos visuales en interpolaciones de estilo y de identidad cuando se entrena con una sola foto.

## Enlaces
- Hugging Face: https://huggingface.co/HyunsooCha/perse
- Codigo: https://github.com/snuvclab/perse
- Demo (Space): https://huggingface.co/spaces/HyunsooCha/PERSE
- Dataset de ejemplo: https://huggingface.co/datasets/HyunsooCha/PERSE-Sample
- Project page: https://hyunsoocha.github.io/perse/
- Paper (arXiv): https://arxiv.org/abs/2412.21206
- FLAME 2020: https://flame.is.tue.mpg.de/
- LivePortrait: https://github.com/KwaiVGI/LivePortrait
- IMavatar: https://github.com/zhengyuf/IMavatar
- Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Licencia Stable Diffusion: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- diff-gaussian-rasterization: https://github.com/graphdeco-inria/diff-gaussian-rasterization
