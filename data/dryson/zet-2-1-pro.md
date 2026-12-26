# dryson/zet-2.1-pro

## Resumen

zet-2.1-pro es un modelo de lenguaje especializado en programacion 3D y Three.js, desarrollado por el usuario dryson y publicado en Hugging Face. Se construye mediante destilacion de conocimiento y expansion de capacidad a partir de Qwen3.5-4B, anadiendo un modulo destilado de aproximadamente 0,80B parametros que se fusiona en los pesos del modelo base para dar lugar a un checkpoint independiente de unos 4,54B parametros totales (~5B segun el autor).

El modelo se distribuye como un checkpoint ya fusionado en formato safetensors (shards), listo para cargar directamente con la libreria transformers sin necesidad de adaptadores ni cableado adicional. Su especializacion principal es la generacion de codigo 3D: Three.js, archivos GLB, activos de juego low-poly y escenas HTML 3D autocontenidas, una vertical concreta de escasa cobertura en modelos generalistas.

Es relevante porque combina una base de codigo solida con herencia de atencion hibrida lineal/completa y ventana de contexto de hasta 262.000 tokens, lo que permite trabajar con ficheros de escena y proyectos Three.js extensos. El autor declara licencia Apache-2.0 en la model card, aunque los metadatos del Hub no indican licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B con atencion hibrida lineal/completa; modulo destilado de ~0,80B fusionado en los pesos |
| Parametros totales | 4.539.265.536 (~4,54B; el autor indica ~5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K tokens |
| Tipos de cuantizacion | No disponible (checkpoint en bf16; no se listan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponible (los metadatos del Hub no especifican idiomas) |
| Licencia | Apache-2.0 segun la model card; no indicada en los metadatos del Hub; siguen aplicando las licencias del modelo base y del dataset |
| Formato de pesos | Safetensors (shards), checkpoint bf16 fusionado de ~9,08 GB; tamano total del repo 21,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, una arquitectura transformer con atencion hibrida (combinacion de atencion lineal y atencion completa) y ventana de contexto de hasta 262.000 tokens. Sobre esa base se anade un modulo destilado de aproximadamente 0,80B parametros, que se fusiona en los pesos del modelo para producir un unico checkpoint standalone de ~4,54B parametros. Al estar completamente fusionado, no requiere cargar adaptadores LoRA ni pesos auxiliares en tiempo de inferencia.

El entrenamiento emplea destilacion de conocimiento frente a un profesor congelado, con una perdida de divergencia KL (temperatura T=2, peso 0,5) combinada con entropia cruzada sobre un corpus de programacion 3D. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica que modelo actua como profesor.

## Capacidades

- Generacion de codigo especializado en Three.js, escenas 3D en HTML autocontenidas, activos GLB y modelos de juego low-poly.
- Generacion de texto general y conversacion, heredada de la base Qwen3.5-4B.
- Contexto largo de hasta 262K tokens para manejar proyectos con varios ficheros, escenas extensas y dependencias entre modulos.
- Razonamiento y resolucion de problemas de codigo, con pipeline declarado de text-generation.
- Capacidad multimodal de entrada image-text-to-text declarada en los tags del Hub (herencia de la familia Qwen3.5), aunque la model card no la detalla.
- Compatibilidad con endpoints y con la interfaz estandar de transformers (AutoModelForCausalLM, AutoTokenizer).
- Tool calling / function calling y comportamiento de agente: no confirmado en la informacion disponible.

## Casos de uso

- Generacion de escenas Three.js completas: el modelo puede producir ficheros HTML o modulos JavaScript con geometria, materiales, camaras, luces y animaciones listos para ejecutarse en navegador, aprovechando su entrenamiento especifico en esta libreria.
- Creacion de activos GLB y modelos low-poly: util para pipelines de videojuego o web donde se necesitan prototipos rapidos de mallas y estructuras glTF/GLB descritas por codigo.
- Prototipado de visualizaciones 3D interactivas: escenas de producto, configuradores y demostraciones tecnicas que se integran en paginas web sin dependencia de frameworks adicionales.
- Migracion y refactorizacion de proyectos 3D heredados: la ventana de 262K tokens permite cargar varios modulos de una aplicacion Three.js y pedir reorganizaciones, cambios de API o actualizaciones de version de la libreria.
- Asistente de codigo en editors y asistentes tipo copiloto: integrable via transformers o endpoints compatibles para autocompletar funciones de geometria, shaders y utilidades de escena.
- Educacion y documentacion tecnica: explicar conceptos de Three.js, generar ejemplos comentados y ejercicios graduados, con la ventaja de estar afinado sobre el dominio.
- Generacion automatica de pruebas o demos para librerias 3D: crear escenarios minimos reproducibles a partir de descripciones textuales para depurar bugs de render o de carga de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9,1 GB en bf16 para los pesos (checkpoint de ~9,08 GB), mas memoria para KV cache. Con contexto de 262K tokens la KV cache puede consumir decenas de GB adicionales segun el batch y la configuracion de atencion.
- GPU recomendadas: H100, A100 40/80 GB para contexto largo y despliegue en produccion; L40S o A6000 para cargas medias.
- GPU de consumo: un modelo de ~4,5B cabe en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti) en bf16 con contexto moderado; cuantizado a 8 bits o 4 bits cabria en 8-12 GB, aunque no se distribuyen variantes GGUF oficiales.
- Opciones de despliegue: transformers (soporte nativo declarado), ademas de servidores compatibles con Qwen3.5 como vLLM o TGI si se confirma el soporte del modelo; para cuantizacion, llama.cpp u Ollama requieren convertir los pesos, no disponibles en la informacion.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zet-2.1-pro | ~4,54B | Hasta 262K | Programacion 3D / Three.js | Apache-2.0 (model card) | safetensors en HF |
| Qwen3.5-4B | ~4B | Hasta 262K | Base generalista de codigo | Licencia Qwen (dependiente de la base) | safetensors en HF |
| Otros modelos 3D especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con modelos especializados en 3D no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una destilacion de una base de 4B + 0,80B; el rendimiento fuera del dominio 3D puede degradarse respecto a la base Qwen3.5-4B, ya que el entrenamiento se concentra en un corpus de codigo 3D.
- Licencia Apache-2.0 segun la model card, pero siguen aplicandose las licencias del modelo base (Qwen3.5-4B) y del dataset de destilacion; los metadatos del Hub no indican licencia, por lo que conviene verificar el fichero de licencia antes de uso comercial.
- No se han publicado benchmarks ni evaluaciones independientes: no hay evidencia reproducible de la calidad frente a modelos similares.
- Riesgo de alucinacion de APIs y sintaxis de Three.js, especialmente en versiones recientes de la libreria, al no existir validacion ejecutiva de las escenas generadas.
- Sesgos conocidos: no disponibles en la informacion.
- Idiomas: no especificados; la model card esta en ingles y no declara idiomas soportados.
- Capacidad de vision heredada del pipeline image-text-to-text no detallada; no debe asumirse su funcionamiento.
- El checkpoint está en bf16 (~9 GB) sin variantes cuantizadas oficiales publicadas, lo que dificulta la ejecucion en equipos de consumo con poca VRAM.
- La fecha de publicacion es reciente (diciembre de 2026) y el modelo acumula pocas descargas; el soporte y mantenimiento no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-2.1-pro
- Modelo base Qwen3.5-4B: no disponible en la informacion proporcionada
- Paper, blog o repositorio técnico: no disponibles en la informacion proporcionada
