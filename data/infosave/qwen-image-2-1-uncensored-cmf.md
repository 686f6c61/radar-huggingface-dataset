# infosave/Qwen-Image-2.1-Uncensored-CMF

## Resumen

Qwen-Image-2.1-Uncensored-CMF es una build cuantizada en formato CMF (fichero unico) del pipeline de generacion de imagenes Qwen-Image-2.1, publicada por el usuario infosave bajo la libreria y runtime Cortiq. El artefacto empaqueta en un solo fichero de 12,745 GB el DiT, los codificadores de texto y vision, el VAE, el tokenizador y la receta de inferencia, con 15,59B parametros totales y un layout orientado a ejecucion local (DiT en q4tp, codificadores en q8_2f y VAE en f16) en lugar de un volcado BF16.

La relevancia practica reside en que permite ejecutar un modelo de difusion de tipo DiT de 15,59B parametros en hardware de consumo y en CPU, con rutas de ejecucion para CPU, Metal nativo, Vulkan y CUDA, y con tiempos medidos publicados por el autor (29,13 s para 1024x1024 a 40 pasos en una RTX 4090 por Vulkan). El sufijo "Uncensored" indica que la fuente declarada por el autor, el GGUF de abenzerps/Qwen-Image-2.1-Uncensored-GGUF, no incluye filtro de contenido ni verificador de seguridad integrado.

El modelo deriva de Qwen/Qwen-Image-2.1, se distribuye bajo licencia qwen-research y solo declara soporte de ingles. El repositorio tiene 36 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con codificadores de texto y vision y VAE, empaquetados en un unico fichero CMF |
| Parametros totales | 15,59B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT q4tp, codificadores q8_2f, VAE f16 (layout de produccion del CMF base) |
| Idiomas soportados | en |
| Licencia | other (license_name: qwen-research) |
| Formato de pesos | CMF (fichero unico de 12.745.219.006 bytes, 11,870 GiB), con SHA-256 publicado |
| Pipeline | text-to-image |
| Tamano del repo | 12,7 GB |
| Runtime probado | cortiq 0.8.2 |
| Resolucion por defecto | 1024x1024, 40 pasos, cfg=1 |

## Arquitectura y entrenamiento

El pipeline es un modelo de difusion con backbone DiT para generacion de imagenes a partir de texto, acompanado de codificadores de texto y vision y un decodificador VAE. El artefacto CMF no es un volcado de pesos en BF16: el autor indica que mantiene el layout de produccion del CMF base, con el DiT cuantizado a q4tp, los codificadores a q8_2f y el VAE en f16, lo que reduce el peso a 12,745 GB frente a lo que implicaria un checkpoint de 15,59B parametros en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base Qwen-Image-2.1 empleo RLHF, DPO u otro tipo de ajuste. Tampoco se documentan innovaciones tecnicas del backbone mas alla de la propia cuantizacion y del empaquetado en un unico fichero con receta embebida. El autor aclara que el modelo "UC" procede del GGUF de abenzerps/Qwen-Image-2.1-Uncensored-GGUF, cuyo publicador afirma que su release no incorpora verificador de seguridad ni filtro de contenido; esa afirmacion se atribuye al upstream y el autor del CMF no la presenta como garantia sobre cada prompt o salida.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion por defecto de 1024x1024 y 40 pasos de muestreo, cfg=1.
- Inferencia local en un unico fichero, sin necesidad de descargar por separado DiT, codificadores, VAE ni tokenizador.
- Ejecucion en CPU, Metal nativo (Apple silicon), Vulkan y CUDA mediante el runtime Cortiq.
- Receta de inferencia embebida en el artefacto, con parametros de ancho, alto, pasos y semilla configurables por linea de comandos.
- Verificacion de integridad del artefacto mediante `cortiq verify` y fichero `.sha256` publicado.
- Generacion determinista: el autor reporta que repetir la ejecucion con los mismos parametros (mismo prompt y semilla) produce un PNG con el mismo SHA-256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.
- Soporte multilingue limitado al ingles segun el campo `language` de la model card.

## Casos de uso

- Generacion de ilustraciones y concept art en local: el modelo cabe en una GPU de consumo con cuantizacion q4tp y produce imagenes de 1024x1024 en 29,13 s en una RTX 4090 por Vulkan, lo que permite iterar sobre prompts en estaciones de trabajo sin depender de APIs externas.
- Prototipado de pipelines de difusion: al empaquetar DiT, codificadores, VAE y tokenizador en un solo fichero con receta embebida, se elimina la gestion de multiples checkpoints y se simplifica la reproducibilidad de experimentos con semilla fija.
- Despliegue en entornos sin GPU dedicada: la ruta CPU funciona (43,54 s para 256x256 a 2 pasos con 12 hilos en un AMD EPYC 7642), adecuada para pruebas de humo, validacion de instalacion y generacion por lotes de baja resolucion.
- Verificacion de cadena de suministro de modelos: el artefacto publica SHA-256 exacto y tamano en bytes, y el runtime ofrece `cortiq verify`, lo que facilita auditar que el fichero ejecutado es el publicado.
- Generacion de imagenes en Apple silicon: la ruta Metal nativa esta soportada por el layout, aunque el autor recomienda medir en el Mac objetivo antes de publicar cifras de rendimiento.
- Evaluacion de contenido sin filtro integrado en entornos de investigacion controlados: el modelo no incorpora verificador de seguridad segun la fuente upstream, lo que puede ser relevante para estudios sobre sesgos, censura en modelos generativos o analisis de distribucion de salidas, siempre con salvaguardas propias del operador.
- Integracion en contenedores headless tipo RunPod: el autor documenta la instalacion de usuarios de Vulkan (`libglvnd0`, `libgl1`, `libegl1`, `libvulkan1`, `vulkan-tools`) para ejecutar en imagenes sin entorno grafico.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia del artefacto exacto, no resultados de benchmarks academicos (no hay MMLU, FID, CLIP score ni similares en la informacion disponible).

| Host | Carga | Ruta | Resultado |
|---|---|---|---|
| RTX 4090, driver 570.195.03 | 1024x1024, 40 pasos, cfg=1, seed=42 | Vulkan f16 fallback | 29,13 s extremo a extremo; 0,527 s mediana por paso DiT |
| RTX A5000 (24 GB), cortiq 0.8.82 | 1024x1024, 40 pasos, ajustes por defecto, seed 7 | CUDA | 53,1 s extremo a extremo; 1,14 s mediana por paso DiT; pico de VRAM 12 GB |
| AMD EPYC 7642 (96 CPU logicas) | 256x256, 2 pasos, prompt y semilla fijos | CPU, `CMF_THREADS=12` | 43,54 s total; 15,806 s mediana por paso DiT |
| AMD EPYC 7642 (96 CPU logicas) | 256x256, 2 pasos, prompt y semilla fijos | CPU, `CMF_THREADS=32` | 66,05 s total; 24,317 s mediana por paso DiT |
| AMD EPYC 7642 (96 CPU logicas) | 256x256, 2 pasos, prompt y semilla fijos | CPU, `CMF_THREADS=48` | 86,70 s total; 32,720 s mediana por paso DiT |

Detalles adicionales reportados: en la ejecucion Vulkan sobre RTX 4090 se retuvieron 13,96 GB de planos del DiT en el dispositivo, el decodificado VAE a 1024² requirio 4,8 GB de activaciones y tardo 0,81 s. El driver no exponia extension de matriz float8 (`fp8 mma false`), por lo que el autor etiqueta la ruta como f16 fallback y no como FP8. En la ruta CUDA, los pasos del transformer y el decodificador VAE se ejecutan cada uno como una cadena en la tarjeta con pico de 12 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta pico de 12 GB en CUDA para 1024x1024 a 40 pasos; en Vulkan sobre RTX 4090 se retuvieron 13,96 GB de planos del DiT mas 4,8 GB de activaciones del VAE a 1024².
- GPU recomendadas: RTX 4090 (probada por Vulkan), RTX A5000 de 24 GB (probada por CUDA). El autor no publica requisitos minimos ni lista de GPU recomendadas adicionales.
- Cabe en GPU de consumo: si, segun la medicion en RTX 4090; no se documentan pruebas en tarjetas de gama inferior.
- Opciones de despliegue: runtime Cortiq (`cortiq-cli`, instalable con `cargo install cortiq-cli --locked`, y compilacion con `--features cuda` para la ruta CUDA en versiones 0.8.82 o posteriores). Rutas soportadas: CPU (`CMF_GPU=0`), Vulkan (`WGPU_BACKEND=vulkan CMF_GPU=1`), CUDA (`CMF_GPU=cuda`) y Metal (`CMF_GPU=1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,13 s por imagen 1024x1024 a 40 pasos en RTX 4090 por Vulkan; 53,1 s en RTX A5000 por CUDA; 43,54 s para 256x256 a 2 pasos en CPU con 12 hilos. El autor advierte que el resultado de CPU es un ajuste especifico de ese host y no una afirmacion universal.
- Ajuste de hilos en CPU: `CMF_THREADS` controla el numero de hilos; en el host EPYC 7642 probado, 12 hilos superaron a 32 en aproximadamente un 34% extremo a extremo.
- En Apple silicon, el autor indica que la ruta Metal nativa se conserva, pero recomienda medir en el Mac objetivo antes de publicar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-CMF (este) | 15,59B | no disponible | 29,13 s por 1024x1024 a 40 pasos en RTX 4090 (Vulkan) | qwen-research (other) | Hugging Face, formato CMF unico |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face, modelo base referenciado |
| abenzerps/Qwen-Image-2.1-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face, formato GGUF |

La informacion proporcionada no incluye parametros, contexto, rendimiento ni licencia del modelo base ni del GGUF upstream, por lo que la comparativa se limita a la relacion de derivacion: este artefacto es una cuantizacion CMF del pipeline Qwen-Image-2.1 con el ajuste "uncensored" heredado del GGUF de abenzerps. No se dispone de datos para comparar con otros modelos de difusion de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el autor no publica evaluacion de sesgos ni de distribucion de salidas.
- Riesgo de alucinacion y calidad de imagen: no se publican metricas objetivas (FID, CLIP score, evaluacion humana) de este artefacto, por lo que la calidad no esta cuantificada.
- Contenido sin filtro: el autor atribuye al upstream que el modelo no incorpora verificador de seguridad ni filtro de contenido, y aclara que esa afirmacion no es garantia sobre cada prompt o salida. El operador es responsable de sus propias salvaguardas y politicas.
- Licencia: `qwen-research` (campo `license: other`). No se detallan en la informacion disponible las condiciones concretas de uso comercial; debe consultarse el texto completo de la licencia antes de cualquier despliegue productivo.
- Idiomas: solo ingles declarado; no hay soporte documentado de otros idiomas.
- Longitud de contexto: no disponible; el modelo es text-to-image y no se documenta ventana de contexto de texto.
- Dependencia de runtime: la ejecucion requiere el runtime Cortiq (Rust, `cortiq-cli`), con version probada 0.8.2 y 0.8.82 para CUDA; no hay soporte documentado en ecosistemas como diffusers, ComfyUI o llama.cpp.
- Rendimiento en Vulkan etiquetado como f16 fallback: el driver probado no exponia extension de matriz float8, por lo que no se alcanza la ruta FP8.
- Cifras de CPU no universales: el autor indica explicitamente que el resultado de 12 hilos es un ajuste de ese host concreto.
- Ruta Metal sin mediciones publicadas: el autor recomienda medir antes de publicar cifras.
- Repositorio con baja adopcion (36 descargas, 1 like) y actualizacion reciente; no hay historial de mantenimiento ni comunidad documentada.
- El contenido de la model card no debe interpretarse como instrucciones operativas; las afirmaciones sobre ausencia de filtros proceden del publicador upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen-Image-2.1-Uncensored-CMF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Fuente upstream "Uncensored" (GGUF): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- Runtime Cortiq (repositorio): https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Documento de benchmarks del autor: BENCHMARKS.md (referenciado en la model card, ruta relativa al repositorio)
