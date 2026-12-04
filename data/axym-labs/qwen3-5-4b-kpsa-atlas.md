# Axym-Labs/qwen3.5-4b-kpsa-atlas

## Resumen

KPSA sensitivity atlas para Qwen3.5-4B es un artefacto de interpretabilidad, no un modelo generativo. Lo publica Axym-Labs como complemento del modelo base Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen. El atlas estima, para cualquier token de un texto, cuanto depende la perdida del siguiente token de los pesos de cada una de las 294.912 neuronas MLP del modelo (32 capas x 9.216 neuronas), expresando esa dependencia como una cuota del total.

La innovacion es el metodo KPSA (descrito en el paper arXiv:2610.12737): aproxima la norma al cuadrado del gradiente de las filas `gate_proj` y `up_proj` y de la columna `down_proj` de cada neurona a partir de los estados ocultos finales de un forward pass ordinario, sin necesidad de backward pass. Esto reduce el coste de inspeccionar la sensibilidad por neurona de unos 112 ms y 13 GB de activaciones por token (calculo exacto) a 4 ms y 0,2 GB adicionales sobre el forward pass, para un texto de 512 tokens.

Es relevante para investigadores en interpretabilidad mecanicista y para herramientas de analisis de neuronas como neuron-explorer, que lo consume a traves de su vista `depends`. No sirve para inferencia de texto: el repositorio (0,3 GB) contiene un unico fichero `kpsa_atlas.pt` con tensores de perfiles y prototipos, no pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atlas de sensibilidad sobre transformer denso (modelo base Qwen3.5-4B) |
| Parametros totales | No aplica al atlas; modelo base: 4.000 millones (aproximado, no confirmado en la informacion) |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | No disponible (atlas construido con prefijos de 8 a 256 tokens) |
| Tipos de cuantizacion | No disponible; el atlas se almacena en float16 y float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `kpsa_atlas.pt` (PyTorch, `torch.load`) |

Detalle del contenido de `kpsa_atlas.pt`:

| Clave | Forma y tipo | Descripcion |
|---|---|---|
| `atlas` | [294912, 512] float16 | Perfiles fuente promediados por peso de prototipo |
| `prototypes` | [512, 5120] float32 | Prototipos k-means del embedding de consulta |
| `bandwidth_sq` | escalar | Ancho de banda RBF al cuadrado (0,05² x distancia cuadrada mediana entre consultas) |
| `mean` | [294912] float32 | Perfil medio sobre los contextos fuente |
| `shape` | (32, 9216) | Forma de la rejilla de neuronas |
| `model` | cadena | Identificador del modelo base |
| `contexts` | 30000 | Numero de contextos fuente |
| `bandwidth` | 0,05 | Factor de ancho de banda |

## Arquitectura y entrenamiento

El atlas no entrena un modelo neuronal nuevo: construye una aproximacion por prototipos de la sensibilidad exacta de cada neurona. La consulta para un token es el estado oculto final en ese token (tras la normalizacion final) concatenado con el embedding de entrada del siguiente token; cada mitad se normaliza en L2 y el resultado se divide por raiz de 2. El perfil del token se calcula como `normalize_rows(rbf(query, prototypes)) @ atlas.T`, renormalizado para sumar 1, es decir, una interpolacion RBF sobre 512 prototipos obtenidos por k-means de las consultas.

La construccion se hizo con el script `sweep/kpsa_atlas.py --contexts 30000 --check 500` de neuron-explorer, semilla 0 y pesos en bf16 sobre una unica RTX 5090, en unos 20 minutos. Se calcularon perfiles exactos sobre 30.000 prefijos de documentos de fineweb-edu de 8 a 256 tokens, tomando la perdida en el ultimo token de cada prefijo; cada lote requiere un backward pass. La innovacion clave es que la estimacion en tiempo de inferencia evita ese backward pass.

## Capacidades

- Estimar, para cada token de un texto, la cuota de sensibilidad de las 294.912 neuronas MLP del modelo base respecto a la perdida del siguiente token.
- Aproximar la norma al cuadrado del gradiente de los pesos de cada neurona (`gate_proj`, `up_proj`, `down_proj`) sin backward pass.
- Servir como fuente de datos para la vista `depends` de neuron-explorer y para analisis de atribucion por neurona.
- Calcular perfiles para un texto de 512 tokens en 4 ms con 0,2 GB adicionales sobre el forward pass.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues propias: esas capacidades pertenecen al modelo base Qwen3.5-4B, no al atlas.
- El perfil es sin signo: indica de que neuronas depende la prediccion, no en que direccion mueve la salida un cambio en una neurona.

## Casos de uso

- Analisis de neuronas en interpretabilidad mecanicista: cargar el atlas en neuron-explorer y visualizar que neuronas MLP contribuyen a la prediccion de cada token de un corpus, sin ejecutar backward passes por token.
- Auditoria de circuitos en Qwen3.5-4B: localizar neuronas de alta sensibilidad en capas concretas para guiar experimentos de ablacion o edicion de pesos, usando los perfiles como filtro previo barato.
- Deteccion de neuronas asociadas a dominios: comparar perfiles medios entre textos de distintos dominios de fineweb-edu para identificar neuronas con sensibilidad diferencial.
- Investigacion de seguridad: identificar neuronas cuya sensibilidad se dispara en entradas anomalas o adversariales como senal de comportamiento inusual del modelo base.
- Docencia y divulgacion: demostrar atribucion por neurona en un modelo de 4.000 millones de parametros con coste de calculo bajo (4 ms por texto de 512 tokens en una GPU consumer).
- Optimizacion de pipelines de analisis: sustituir el calculo exacto de sensibilidad (112 ms y 13 GB por token) por la aproximacion del atlas en estudios a gran escala donde el presupuesto de memoria es limitado.
- Reproducibilidad de experimentos: regenerar el atlas con el script publicado y semilla 0 para verificar resultados sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Atlas KPSA | Perfil medio | Calculo exacto |
|---|---|---|---|
| Cobertura del top-295 exacto (0,1 % de neuronas), 500 contextos held-out | 0,547 | 0,427 | 1,000 (referencia) |
| Tiempo por texto de 512 tokens | 4 ms | No disponible | ~112 ms |
| Memoria adicional sobre el forward pass | 0,2 GB | No disponible | 13 GB de activaciones por token |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; el atlas no es un modelo de tareas.

## Requisitos de hardware

- Inferencia del atlas: 0,2 GB adicionales sobre el forward pass del modelo base para un texto de 512 tokens; el fichero `kpsa_atlas.pt` ocupa 0,3 GB en disco.
- Construccion del atlas: una unica RTX 5090 con pesos en bf16, unos 20 minutos para 30.000 contextos.
- Modelo base Qwen3.5-4B: requiere VRAM proporcional a 4.000 millones de parametros; en bf16 aproximadamente 8 GB, en cuantizaciones de 4 bits del orden de 3 GB (estimacion, no confirmada en la informacion).
- GPU recomendadas: RTX 5090 para reconstruir el atlas; cualquier GPU consumer con al menos 8 GB para ejecutar el modelo base en bf16 junto con el atlas.
- Cabe en GPU consumer: si, tanto el atlas como el modelo base en cuantizacion.
- Despliegue: el atlas se carga con `torch.load` y se usa desde neuron-explorer (`hf download Axym-Labs/qwen3.5-4b-kpsa-atlas kpsa_atlas.pt --local-dir explorer/cache`); para el modelo base, vLLM, llama.cpp, Ollama o TGI segun el formato de pesos disponible, no detallado en la informacion.
- Latencia: 4 ms por texto de 512 tokens para leer todos los perfiles; throughput no publicado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros atlas de sensibilidad ni artefactos de interpretabilidad comparables, ni datos de rendimiento del modelo base frente a alternativas.

## Limitaciones y advertencias

- El perfil es sin signo: no indica la direccion del efecto de una neurona sobre la prediccion, solo la dependencia.
- La aproximacion por prototipos recupera 0,547 del top-295 exacto en contextos held-out; no es una sustitucion exacta del calculo con gradientes.
- El atlas se construyo solo con prefijos de documentos de fineweb-edu de 8 a 256 tokens; su validez fuera de ese dominio y longitud no esta garantizada.
- No es un modelo generativo: no puede usarse para inferencia de texto, codigo ni ninguna tarea de generacion.
- Esta ligado a la version concreta de Qwen/Qwen3.5-4B; cambios en los pesos del modelo base invalidan los perfiles.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el uso del modelo base queda sujeto a su propia licencia, no detallada en la informacion.
- Riesgo de alucinacion y sesgos: no aplica al atlas como tal; dependen del modelo base sobre el que se interpreta.
- No se documentan sesgos, idiomas soportados ni limitaciones de contexto del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Axym-Labs/qwen3.5-4b-kpsa-atlas
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper KPSA: https://arxiv.org/abs/2610.12737
- Herramienta neuron-explorer: https://github.com/lyramakesmusic/neuron-explorer
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
