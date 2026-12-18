# andleb/et

## Resumen

Energy-Tweedie es un repositorio de checkpoints en PyTorch que acompanan al articulo "Energy-Tweedie: Score meets Score, Energy meets Energy", obra de Andrej Leban (University of Michigan) aceptado en NeurIPS 2026. No es un modelo de lenguaje, sino un conjunto de modelos generativos y estimadores de score asociados a un marco teorico que generaliza la formula de Tweedie a distribuciones de ruido de tipo Gibbs. El repositorio incluye pesos y configuraciones para experimentos sobre el conjunto sintetico Eight-Gaussians y sobre MNIST.

El marco propuesto deriva una identidad distribucional valida para ruidos Gibbs, con aplicaciones como la obtencion de muestras posteriores a partir del score, la estimacion de parametros de ruido desconocidos a partir de datos corruptos y una perspectiva basada en score para metodos de difusion "distributionales" recientes. Los checkpoints publicados cubren modelos posteriores de cinco parametros, modelos de score directo de Hyvarinen y modelos ET-DSM, ademas de variantes entrenadas con una perdida path-induced sobre trayectorias conjuntas y reversas.

El repositorio ocupa 1.4 GB, tiene 43 descargas y 1 like en el momento de la consulta, y se distribuye bajo licencia BSD 3-Clause. Su relevancia es fundamentalmente de investigacion: sirve para reproducir los resultados del articulo y para experimentar con estimacion de score, denoising y muestreo tipo difusion en problemas de baja dimension.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales en PyTorch para estimacion de score y modelos posteriores (no se especifica la topologia concreta en la informacion disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en precision nativa de PyTorch, `final.pt`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch (`.pt`) con configuraciones `config.yaml` / `config.json` |

## Arquitectura y entrenamiento

Energy-Tweedie no es un transformer ni un modelo de lenguaje: es un marco teorico y una coleccion de modelos entrenados para estimar scores y distribuciones posteriores bajo ruido Gibbs. La contribucion central del articulo es elevar la formula de Tweedie a una identidad distribucional valida para distribuciones de ruido Gibbs, lo que permite derivar un estimador de score a partir de muestras posteriores, recuperar parametros de ruido desconocidos y reinterpretar metodos de difusion distributionales desde la optica del score.

Los checkpoints se organizan en cuatro bloques: `score_and_diffusion/` (modelos gaussianos isotropicos, generalizados-gaussianos isotropicos y posteriores de cinco parametros para estimacion de score, extrapolacion de Richardson y muestreo tipo difusion sobre Eight-Gaussians), `score_comparison/` (ET-DSM frente a modelos de score directo de Hyvarinen), `parameter_estimation/` (recuperacion de parametros de ruido) y `mnist/` (posterior de cinco parametros sobre MNIST y variantes entrenadas con la perdida path-induced sobre trayectorias conjunta y reversa). Cada checkpoint incluye su `config.yaml` o `config.json` asociado y un `config.json` raiz que indexa todos ellos.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; se trata de experimentos sobre datos sinteticos (Eight-Gaussians) y MNIST, no de un modelo preentrenado a gran escala.

## Capacidades

- Estimacion de score para distribuciones con ruido Gibbs.
- Muestreo tipo difusion sobre datos sinteticos (Eight-Gaussians) y sobre MNIST.
- Recuperacion de parametros de ruido desconocidos a partir de datos corruptos.
- Extrapolacion de Richardson sobre campos de score.
- Comparacion de estimadores de score (ET-DSM frente a score directo de Hyvarinen).
- Entrenamiento con perdida path-induced sobre trayectorias conjuntas y reversas.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar los checkpoints con las configuraciones guardadas y ejecutar los notebooks de reproduccion del repositorio para validar las cifras del articulo sobre Eight-Gaussians y MNIST.
- Investigacion en estimacion de score: usar los modelos ET-DSM y de Hyvarinen para comparar estimadores en un entorno controlado y de baja dimension antes de escalar a problemas reales.
- Recuperacion de parametros de ruido: aplicar los modelos de `parameter_estimation/` para estimar parametros de ruido desconocidos a partir de observaciones corruptas, util en calibracion de sensores o en problemas inversos.
- Muestreo generativo en problemas sinteticos: emplear el sampler Energy-Tweedie con condicionamiento por parametro de ruido para generar muestras de Eight-Gaussians y MNIST y estudiar el efecto de distintas trayectorias.
- Estudio de metodos de difusion distributionales: utilizar el marco teorico y los checkpoints para contrastar la perspectiva basada en score frente a formulaciones de difusion recientes.
- Docencia y formacion: servir como material reproducible para cursos de estadistica computacional, score matching y modelos generativos, dado que los experimentos son de baja dimension y los scripts de entrenamiento estan incluidos.
- Prototipado de pipelines de denoising: integrar los modelos como bloque de estimacion de score en experimentos propios de eliminacion de ruido antes de sustituirlos por redes mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1.4 GB y los modelos individuales son de baja dimension (experimentos sobre Eight-Gaussians y MNIST), por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al tratarse de modelos pequenos, cualquier GPU con soporte CUDA es suficiente y la ejecucion en CPU es viable (el ejemplo de carga de la model card usa `device="cpu"`).
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) y `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni cifras de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal: no debe evaluarse con criterios de MMLU, HumanEval o similares.
- Los experimentos se limitan a Eight-Gaussians y MNIST; no hay evidencia en la informacion disponible de escalado a datos de alta dimension o a aplicaciones de produccion.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma porque no aplican a este tipo de modelo.
- La licencia BSD 3-Clause permite uso comercial con atribucion, pero el repositorio incluye atribuciones a terceros en `third_party_licenses/THIRD_PARTY_LICENSES.md` que conviene revisar antes de reutilizar codigo.
- El articulo esta asociado a NeurIPS 2026 y el identificador arXiv es 2512.23818; conviene verificar la version final de la publicacion antes de citar resultados.
- Los checkpoints se cargan con `weights_only=True`; no se garantiza compatibilidad con versiones futuras de PyTorch sin revisar las dependencias del repositorio de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/andleb/et
- Checkpoints en el Hub: https://huggingface.co/andleb/et/tree/main
- Configuracion raiz: https://huggingface.co/andleb/et/blob/main/config.json
- Articulo (arXiv): https://arxiv.org/abs/2512.23818
- Codigo: https://github.com/andleb/et
- Modelos en el repositorio de codigo: https://github.com/andleb/et/tree/main/models
- Release MNIST (cinco parametros): https://github.com/andleb/et/releases/tag/MNIST_model
- Release MNIST (path-induced): https://github.com/andleb/et/releases/tag/MNIST_model_induced
- Pagina del proyecto: https://andleb.netlify.app/publication/et/
- Notebook de reproduccion MNIST: https://github.com/andleb/et/blob/main/exp/reproduce_diffusion_mnist.ipynb
- Script de muestreo MNIST: https://github.com/andleb/et/blob/main/exp/sample_diffusion_mnist.py
- Licencia: https://github.com/andleb/et/blob/main/LICENSE
- Atribuciones a terceros: https://github.com/andleb/et/blob/main/third_party_licenses/THIRD_PARTY_LICENSES.md
