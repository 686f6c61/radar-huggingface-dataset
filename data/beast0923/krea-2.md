# beast0923/krea-2

## Resumen

`beast0923/krea-2` es un repositorio de pesos en formato *single-file* de los modelos de generación de imágenes Krea 2, publicados por el usuario `beast0923` y derivados mediante *finetune* del modelo base `krea/Krea-2-Turbo`. El repositorio está etiquetado con la librería `diffusion-single-file`, lo que indica que los pesos están empaquetados como archivos únicos autónomos, pensados para cargarse directamente en el motor de inferencia WanGP (Wan2GP) de DeepBeepMeep sin necesidad de descargar la estructura modular completa.

El modelo resuelve el problema de ejecutar modelos de difusión de generación de imagen (familia Krea 2) en hardware con recursos limitados. Según la documentación del proyecto WanGP, el motor está diseñado para funcionar con requisitos de VRAM bajos (hasta 6 GB en determinados modelos) y con soporte para GPU antiguas (RTX 10XX, 20XX). En este repositorio en concreto no se publica model card técnica propia, ni pipeline, ni idiomas, ni licencia.

Su relevancia práctica es acotada pero clara: es un artefacto de empaquetado para inferencia local de imagen, con 93,7 GB en el repositorio, orientado a usuarios que despliegan el ecosistema WanGP. No es un modelo de lenguaje con ventana de contexto ni un modelo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (familia Krea 2), empaquetado como archivo unico de inferencia; detalles de arquitectura no disponibles |
| Parametros totales | No disponible (el repo ocupa 93,7 GB, pero no se publica el numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible (el formato single-file apunta a variantes preempaquetadas; no se documenta que cuantizaciones contiene) |
| Idiomas soportados | No disponibles (entrada en lenguaje natural para el prompt; el autor no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | Single-file (libreria `diffusion-single-file`), orientado a WanGP / Wan2GP |

## Arquitectura y entrenamiento

Los metadatos declaran `base_model: krea/Krea-2-Turbo`, con tipo de relacion `finetune`. Se trata, por tanto, de una derivacion de un modelo de difusion para generacion de imagenes con variante Turbo. El autor no publica arquitectura (transformer de difusion, UNet, backbone latente), resolucion de entrenamiento, numero de pasos de muestreo, ni composicion del dataset.

Tampoco se documenta metodologia de entrenamiento: no hay informacion sobre tokens o imagenes vistas, uso de RLHF/DPO (concepto que ademas no aplica de forma estandar a difusion de imagenes), decodificacion especulativa, atencion lineal ni tecnicas de aceleracion. La unica informacion tecnica disponible es la del proyecto contenedor (WanGP), que describe soporte para una familia heterogenea de modelos generativos (Wan y derivados, Hunyuan Video, Flux 1 y 2, Qwen, Z-Image, LTX Video), con gestion automatica de la descarga del modelo adaptada a la arquitectura del equipo, soporte de LoRAs y cola de trabajos.

## Capacidades

- Generacion de imagenes: la finalidad del modelo es producir imagenes a partir de prompts, presumiblemente de texto a imagen y, dado el ecosistema WanGP, potencialmente con soporte de edicion guiada por mascara.
- Condicionamiento por prompt largo: no disponible; no se publica longitud maxima de prompt.
- Soporte de LoRAs: heredado del motor WanGP, que permite aplicar LoRAs para personalizar el modelo.
- Herramientas del entorno: editor de mascara, potenciador de prompt, generacion temporal y espacial, cola de trabajos, todo ello en la interfaz web de WanGP.
- Tool calling / function calling: no disponible (no aplica a un generador de imagenes en este formato).
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no documentado.
- Capacidades de video y audio: no documentadas; el modelo es de imagen y el soporte de video pertenece a otros modelos del mismo motor.

## Casos de uso

- Generacion local de imagenes en GPU de consumo: el modelo se distribuye en formato single-file precisamente para cargarse con WanGP, que segun su documentacion funciona con hasta 6 GB de VRAM en determinados modelos, lo que permite generar imagenes en equipos economicos.
- Prototipado de arte y assets en equipos antiguos: el motor destaca soporte para GPU RTX 10XX y 20XX, por lo que este repositorio resulta adecuado para talleres de desarrollo con hardware heredado.
- Personalizacion con LoRAs: artistas y estudios pueden aplicar LoRAs sobre la base Krea-2-Turbo para estilos concretos, aprovechando el soporte de LoRAs del entorno.
- Integracion en un pipeline interno de generacion por lotes: la cola de trabajos de WanGP permite lanzar una lista de generaciones y recoger los resultados mas tarde, util para produccion de variantes masivas (por ejemplo, variaciones de una imagen de producto).
- Edicion de imagenes con mascara: el editor de mascara integrado permite inpainting o edicion local sobre una imagen existente sin cambiar el resto del encuadre.
- Carga y evaluacion rapida de una variante finetune: investigadores que comparan derivaciones de Krea-2-Turbo pueden usar este repositorio para cargar los pesos en una sola descarga y comparar resultados frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para este repositorio en concreto. El entorno WanGP documenta que algunos modelos de su catalogo funcionan con tan solo 6 GB de VRAM; el tamaño real depende del archivo single-file que se cargue (el repositorio completo suma 93,7 GB, por lo que conviene descargar unicamente la variante necesaria).
- GPU recomendadas: el proyecto matriz respalda explicitamente GPU RTX 10XX y 20XX (generacion Turing o anterior) y se presenta como rapido en GPU recientes; no hay datos especificos para este finetune.
- GPU de consumo: con reservas. El soporte documentado de 6 GB de VRAM en modelos del catalogo WanGP hace viable el despliegue en tarjetas consumer de gama media, pero no se garantiza para esta derivacion concreta.
- Opciones de despliegue: WanGP / Wan2GP (repositorio github.com/deepbeepmeep/Wan2GP), con interfaz web integrada, descarga automatica del modelo adaptada a la arquitectura del equipo y soporte de LoRAs. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a generacion de imagenes en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| beast0923/krea-2 | No disponible | No aplica | No disponible | Repo HF (0 descargas) | Finetune empaquetado en single-file para WanGP |
| krea/Krea-2-Turbo (base) | No disponible | No aplica | No disponible en la informacion | Modelo base referenciado | Requiere el repositorio original para extraer arquitectura y licencia |
| Flux 1 / Flux 2 | No disponible en la informacion | No aplica | No disponible en la informacion | Soportado por WanGP | Alternativas del mismo motor; pesos y requisitos no documentados aqui |
| Z-Image | No disponible | No aplica | No disponible en la informacion | Soportado por WanGP | Alternativa del catalogo WanGP; sin datos comparativos publicados |

## Limitaciones y advertencias

- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede producir detalles incoherentes, anatomia incorrecta o texto ilegible en imagenes; no hay evaluaciones publicadas en esta ficha.
- Licencia no declarada: el repositorio no indica licencia. Antes de cualquier uso comercial hay que comprobar la licencia de `krea/Krea-2-Turbo` en el repositorio original; sin ese dato, el uso comercial no esta autorizado de forma presumible.
- Artefacto de empaquetado: el repositorio suena a redistribucion de pesos (single-file para WanGP) mas que a un modelo original; conviene verificar trazabilidad y procedencia respecto al modelo base.
- Ausencia de model card tecnica: no hay informacion de resolucion nativa, numero de pasos recomendados, CFG guidance, prompts soportados ni idiomas, lo que dificulta reproducir resultados.
- Tamano elevado: 93,7 GB de repositorio; es probable que contenga varias variantes en un mismo paquete y que sea necesario descargar de forma selectiva.
- Se senala el repositorio como base de datos社会主义建设: 0 descargas y 0 likes; es un artefacto recien creado (2026-12-29) sin validacion de la comunidad.
- Dependencia exclusiva del ecosistema WanGP para un uso practico segun la documentacion del autor.
- El prompt en lenguaje natural para estos modelos suele estar optimizado en ingles; no hay evidencia de rendimiento equivalente en castellano, aunque tampoco se documenta lo contrario.
- No hay soporte de tool calling ni de agentes: no usar en pipelines de razonamiento multi-paso, solo como generador de imagenes.

## Enlaces

- Repositorio del modelo: https://huggingface.co/beast0923/krea-2
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Motor WanGP / Wan2GP: https://github.com/deepbeepmeep/Wan2GP
- Discord del proyecto WanGP: https://discord.gg/g7efUW9jGV
- Twitter/X del autor del motor: https://x.com/deepbeepmeep
