# Kendong/CANIS

## Resumen

CANIS es un sistema de pesos preentrenados para canonicalizacion de objetos 3D (point clouds y mallas) mediante un puente imagen-semantica y generacion asistida. Lo publica el autor Kendong (Kenkenzaii) y sus pesos se distribuyen en Hugging Face bajo licencia MIT, con un total de aproximadamente 2,5 GB de checkpoints (2,9 GB de repositorio).

El modelo resuelve un problema clasico de vision 3D: determinar la orientacion canonica de un objeto (arriba, frente y ejes principales) y alinearlo de forma consistente. Para ello se apoya en un backbone DINOv2 ViT-L/14 congelado para la parte imagen-semantica, un generador de estructura dispersa y un generador de latentes estructurados heredados de TRELLIS, un selector de vistas propio con cabezas `up` e `informativeness` y un descodificador FCGF como descriptor local 3D.

Es relevante porque combina generacion 3D con correccion de orientacion y publica todos los checkpoints sin registro, algo poco habitual en esta subarea. No es un modelo de lenguaje: es un pipeline de vision 3D, por lo que las filas de contexto, parametros activos o idiomas no aplican de forma convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision 3D: backbone imagen DINOv2 ViT-L/14 (congelado) + VAE de estructura dispersa y flow matching (TRELLIS) + selector de vistas con LoRA y Transformer cross-view + descriptor local FCGF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo 3D, no LLM) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en FP16/FP32 en safetensors |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | MIT (pesos CANIS y pesos de terceros redistribuidos, todos MIT) |
| Formato de pesos | safetensors + ficheros JSON de configuracion |
| Tamano total de pesos | aproximadamente 2,5 GB (repositorio: 2,9 GB) |
| Entradas | nubes de puntos, mallas, vistas renderizadas e imagenes |
| Entradas extra | imagen (DINOv2), nube de puntos/malla (SS VAE), descriptores locales (FCGF) |

## Arquitectura y entrenamiento

CANIS se articula en varias piezas. Por un lado, un backbone DINOv2 ViT-L/14 (`dinov2_vitl14_reg`) congelado que se descarga automaticamente via `torch.hub` y que actua como puente semantico a partir de vistas renderizadas. Por otro, los componentes de TRELLIS: un VAE de estructura dispersa (encoder y decoder `ss_encoder` / `ss_decoder`) y generadores de flow matching de estructura dispersa (`ss_flow`, inicializado desde TRELLIS-OA) y de latentes estructurados (`slat_flow`).

Sobre esa base, el autor anade dos selectores de vistas propios: `view_selector.safetensors` con cabezas `up` e `informativeness` implementadas con LoRA y un Transformer cross-view, y `view_selector_front.safetensors`, un modelo de correccion de frente independiente con una cabeza de 72 bins activada con `--front_correction`. El descriptor local FCGF aporta correspondencias 3D para refinar la alineacion.

El entrenamiento completo (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta detallado en la informacion disponible; la model card remite al paper arXiv:2608.07256 y al repositorio de codigo para los detalles metodologicos. La innovacion tecnica principal es el enfoque de canonicalizacion asistida por generacion, es decir, usar el generador 3D para proponer y evaluar orientaciones candidatas en lugar de depender solo de regresion directa sobre la nube de puntos.

## Capacidades

- Canonicalizacion de objetos 3D: estimacion de orientacion canonica (eje arriba y frente) sobre nubes de puntos y mallas.
- Generacion de estructura dispersa y latentes estructurados 3D mediante flow matching (componentes heredados de TRELLIS).
- Seleccion de vistas informativas y correccion de frente con cabezas dedicadas (`up`, `informativeness` y frente de 72 bins).
- Extraccion de descriptores locales 3D con FCGF para correspondencia entre formas.
- Integracion de informacion 2D (imagenes/renderizados) mediante DINOv2 ViT-L/14 como puente semantico.
- Procesamiento de mallas y nubes de puntos como entradas principales.
- No dispone de generacion de texto, razonamiento simbolico, tool calling, capacidades de agente ni soporte multilingue: no es un modelo de lenguaje.

## Casos de uso

- Normalizacion de activos 3D en catalogos de e-commerce: alinear automaticamente modelos escaneados o generados por IA a una orientacion canonica para que todos los productos se muestren de forma consistente en el visor.
- Pipeline de reconstruccion 3D a partir de escaneos: corregir la orientacion de nubes de puntos capturadas con LiDAR o fotogrametria antes de alimentar etapas posteriores de segmentacion o registro.
- Preprocesado para generacion 3D: usar CANIS como paso previo a modelos generativos tipo TRELLIS para que las condiciones de entrada esten alineadas y reducir artefactos de orientacion.
- Datasets de investigacion en vision 3D: canonicalizar conjuntos de mallas heterogeneos (ShapeNet, Objaverse u otros) antes de entrenar o evaluar modelos de clasificacion y recuperacion de formas.
- Recuperacion y comparacion de formas 3D: gracias al descriptor local FCGF y a la alineacion canonica, mejorar el matching entre modelos 3D para busqueda visual o duplicados en bases de activos.
- Renderizado y fotografias de producto: seleccionar vistas informativas y corregir el frente para generar turntables o imagenes de producto con orientacion controlada.
- Automatizacion de control de calidad en impresion 3D o fabricacion: verificar y normalizar la orientacion de piezas antes de preparar el laminado o la comparacion con el diseno CAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos suman aproximadamente 2,5 GB, por lo que en FP16 se requiere al menos 3-4 GB solo para los pesos, mas activaciones del backbone ViT-L/14 y del pipeline generativo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una GPU consumer de 8-12 GB (RTX 3060, RTX 4070) podria ser suficiente para inferencia en FP16, aunque no hay datos confirmados.
- Cabe en GPU consumer: previsiblemente si, pero no hay requisitos oficiales publicados.
- Opciones de despliegue: el repositorio oficial proporciona scripts de inferencia Python; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision 3D). DINOv2 se descarga via `torch.hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CANIS | Canonicalizacion 3D asistida por generacion | no disponible (~2,5 GB de pesos) | no aplica | MIT | Hugging Face, descarga sin registro |
| TRELLIS (Microsoft) | Generacion 3D (VAE + flow matching) | no disponible | no aplica | MIT | GitHub y Hugging Face |
| TRELLIS-OA (Orientation Matters) | Generacion 3D con orientacion | no disponible | no aplica | MIT | GitHub |
| FCGF | Descriptor local 3D | no disponible | no aplica | MIT | GitHub |

CANIS reutiliza componentes de TRELLIS y TRELLIS-OA como pesos congelados, por lo que la comparativa se centra en la tarea: TRELLIS no aborda canonicalizacion como tal, TRELLIS-OA introduce orientacion en generacion y FCGF es solo un descriptor. No hay datos de rendimiento comparado en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al depender de DINOv2, heredaria los sesgos del backbone visual.
- Riesgo de alucinacion: al incluir etapas generativas, puede producir estructuras plausibles pero incorrectas; la canonicalizacion debe validarse en dominios muy distintos a los de entrenamiento.
- Limitaciones de idioma: no aplica; las interacciones son con datos 3D e imagenes.
- Licencia MIT en los pesos CANIS y en los redistribuidos (TRELLIS, TRELLIS-OA, FCGF), por lo que el uso comercial esta permitido, pero conviene revisar las licencias de DINOv2 descargado por `torch.hub`.
- Es necesario descargar DINOv2 ViT-L/14 en el primer uso mediante `torch.hub`, lo que implica acceso a red y espacio adicional en disco.
- El aviso de la model card sobre la disponibilidad publica del codigo y los pesos no exime de verificar checksums con `SHA256SUMS.txt` antes de usar en produccion.
- No hay benchmarks publicados en la informacion disponible, por lo que la evaluacion de calidad debe hacerse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/Kendong/CANIS
- Paper: https://arxiv.org/abs/2608.07256
- Codigo: https://github.com/Kenkenzaii/canis_official
- Pagina del proyecto: https://kenkenzaii.github.io/canis_page/
- TRELLIS: https://github.com/microsoft/TRELLIS
- TRELLIS-OA: https://github.com/YichongLu/Orientation_Matters
- FCGF: https://github.com/chrischoy/FCGF
- DINOv2: https://github.com/facebookresearch/dinov2
