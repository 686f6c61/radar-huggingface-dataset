# JiayiWuLeo/DuoEdit

## Resumen

DuoEdit es un modelo de edicion local de video desarrollado por investigadores de la University of Maryland (College Park) y Arizona State University. Se presenta como un adaptador LoRA sobre el modelo base Wan2.2-Fun-A14B-Control de Alibaba PAI, y su propuesta central es que la edicion composicional no requiere datos de entrenamiento composicionales: basta con aprender dos operadores primitivos, eliminacion e insercion, a partir de pares de videos sencillos.

El modelo aborda el problema del control fino de sujetos en edicion de video, armonizando los efectos de escena asociados. Al controlar ambos operadores mediante condiciones independientes, estas pueden activarse simultaneamente, de modo que la sustitucion y las ediciones mixtas con multiples sujetos se realizan de forma zero-shot en una sola pasada de inferencia.

Tecnicamente, DuoEdit desacopla la apariencia de la guia espacial y aprende a enrutar cada referencia hacia su trayectoria de caja objetivo mediante identificadores de sujeto compartidos, lo que permite un control espacial preciso por sujeto. El repositorio publicado contiene unicamente los pesos LoRA y las proyecciones de entrada para los dos expertos del modelo base (alto ruido y bajo ruido), con un tamano de 1.0 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusion de video transformer (base Wan2.2-Fun-A14B-Control) con dos expertos (alto ruido y bajo ruido) |
| Parametros totales | No disponible para el adaptador; el modelo base es A14B (14B activos segun su denominacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA rango 64 y pesos de proyeccion de entrada) |

## Arquitectura y entrenamiento

DuoEdit se construye sobre Wan2.2-Fun-A14B-Control, un modelo de difusion de video con arquitectura transformer y dos expertos separados (alto ruido y bajo ruido). El adaptador incluye, para cada experto, adaptadores LoRA de rango 64 aplicados a las proyecciones de query, key y value de la atencion y a las capas feed-forward de todos los bloques del transformer, ademas de pesos de proyeccion de entrada entrenados: la proyeccion patchify (`patch_embedding`), donde se entrenan los pesos para la trayectoria de caja, la mascara de borrado y el video fuente, y la proyeccion de referencia (`ref_conv`), extendida para aceptar tanto el lienzo de apariencia como el lienzo de identidad. El VAE, el codificador de texto y el resto de pesos del transformer son los del modelo base y no se incluyen.

El entrenamiento se basa en la idea de que la edicion composicional emerge de aprender solo dos operadores primitivos (eliminacion e insercion) sobre videos emparejados sencillos, sin necesidad de datos de entrenamiento composicionales. La innovacion clave es el desacoplamiento de la apariencia respecto a la guia espacial y el enrutamiento de cada referencia a su trayectoria de caja mediante identificadores de sujeto compartidos, lo que permite activar ambas condiciones de forma conjunta y realizar sustituciones y ediciones multi-sujeto zero-shot en una sola inferencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Edicion local de video con control espacial preciso por sujeto mediante trayectorias de caja.
- Eliminacion de objetos en video (operador primitivo de removal).
- Insercion de objetos en video (operador primitivo de insertion).
- Sustitucion de objetos de forma zero-shot combinando ambos operadores en una sola pasada de inferencia.
- Ediciones mixtas con multiples sujetos interactuantes de forma zero-shot.
- Uso de referencias de apariencia no alineadas como contexto persistente a lo largo del proceso de difusion.
- Armonizacion de efectos de escena asociados a la edicion local.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Postproduccion audiovisual: eliminar objetos no deseados (cables, microfonos, elementos de atrezzo) de planos rodados, aprovechando el operador de removal y el control espacial por trayectoria de caja para mantener la coherencia temporal.
- Insercion de producto: incorporar un objeto de referencia (por ejemplo, un envase o un cartel) en un plano existente usando el operador de insertion y una referencia de apariencia no alineada, util para publicidad y demostraciones de producto.
- Sustitucion de elementos en escena: reemplazar un objeto por otro combinando removal e insertion en una sola inferencia, adecuado para correcciones de continuidad o cambios creativos en montaje.
- Edicion multi-sujeto: modificar varios sujetos interactuantes a la vez (por ejemplo, cambiar vestuario de dos personas en la misma toma) gracias a los identificadores de sujeto compartidos que enrutan cada referencia a su caja.
- Limpieza de material de archivo: retirar marcas de agua, logotipos o elementos temporales de metraje historico o de stock antes de su reutilizacion.
- Prototipado creativo en VFX: generar variantes rapidas de una escena insertando o eliminando elementos para previsualizar decisiones antes de un trabajo de efectos mas costoso.
- Investigacion en difusion de video: servir como base reproducible (licencia Apache 2.0) para estudiar edicion composicional zero-shot y enrutamiento de referencias por identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica cualitativamente que DuoEdit iguala o supera el estado del arte en eliminacion e insercion, y que produce ediciones composicionales zero-shot mas fiables que modelos unificados de edicion de video y que lineas base de edicion secuencial, pero no se aportan cifras concretas.

## Requisitos de hardware

- El adaptador ocupa 1.0 GB, pero requiere el modelo base Wan2.2-Fun-A14B-Control completo para la inferencia; la VRAM depende fundamentalmente de dicho modelo base, no del adaptador.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo de video de 14B con dos expertos, se espera un requisito elevado, pero no se confirma.
- GPU recomendadas: no disponible de forma explicita; por el tamano del modelo base se anticipan GPU de datacenter (A100, H100) o equivalentes, sin confirmacion oficial.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card remite al repositorio de codigo de GitHub para instrucciones de carga e inferencia; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM de texto, no a difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoEdit | Adaptador sobre base A14B | No disponible | Iguala o supera el estado del arte en removal e insertion (cualitativo) | Apache 2.0 | Hugging Face (adaptador) |
| Wan2.2-Fun-A14B-Control | 14B (denominacion A14B) | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Modelos unificados de edicion de video | No disponible | No disponible | Segun la model card, DuoEdit produce ediciones composicionales zero-shot mas fiables | No disponible | No disponible |

No se dispone de datos numericos ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el VAE, el codificador de texto ni los pesos del transformer del modelo base; es imprescindible descargar y cargar Wan2.2-Fun-A14B-Control para poder usarlo.
- No se documentan sesgos conocidos ni evaluaciones de equidad; al ser un modelo de edicion visual, puede heredar sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de artefactos y de incoherencia temporal en ediciones complejas o con oclusiones, aunque no se cuantifica en la informacion disponible.
- No se especifican limitaciones de idioma ni de longitud de contexto.
- La licencia del adaptador es Apache 2.0, pero el uso comercial esta condicionado por la licencia del modelo base Wan2.2-Fun-A14B-Control, que no se detalla en la informacion disponible.
- El modelo esta orientado exclusivamente a video-to-video; no es un modelo de texto ni soporta tool calling ni agentes.
- El numero de descargas (41) y de likes (1) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/JiayiWuLeo/DuoEdit
- Pagina del proyecto: https://jiayi-wu-leo.github.io/duoedit/
- Paper en arXiv: https://arxiv.org/abs/2611.35509
- Repositorio de codigo: https://github.com/jiayi-wu-umd/DuoEdit
- Modelo base: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
