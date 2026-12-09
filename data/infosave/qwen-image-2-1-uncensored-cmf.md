# infosave/Qwen-Image-2.1-Uncensored-CMF

## Resumen

Qwen-Image-2.1-Uncensored-CMF es un empaquetado en un unico fichero del pipeline de generacion de imagenes Qwen-Image-2.1, publicado por el usuario infosave bajo el formato CMF (Cortiq Model Format) para inferencia local. No es un modelo entrenado desde cero, sino una conversion cuantizada del modelo base Qwen/Qwen-Image-2.1, a su vez derivado de la version sin filtros de seguridad publicada por abenzerps como GGUF. El artefacto integra en un solo contenedor el DiT, los codificadores de texto y vision, el VAE, el tokenizer y la receta de inferencia, con un total de 15.590 millones de parametros y 12,745 GB en disco.

Su relevancia practica reside en el formato: frente a los repositorios multiparte habituales en difusion (pesos separados por componente, configs JSON, tokenizers), aqui todo viaja en un unico fichero verificable por SHA-256 y ejecutable con el runtime Cortiq en CPU, Vulkan, CUDA y Metal. Esto simplifica el despliegue en entornos sin Python ni ecosistema PyTorch, y permite generar imagenes de 1024x1024 en 40 pasos en torno a 29 segundos sobre una RTX 4090 por la ruta Vulkan.

El modelo esta etiquetado como "uncensored" (UC): el publicador del GGUF de origen declara que su release no incorpora comprobador de seguridad ni filtro de contenido. Esa ausencia de filtros es una declaracion atribuida al upstream, no una garantia sobre las salidas de este artefacto CMF concreto, y traslada al operador toda la responsabilidad sobre salvaguardas, politicas y cumplimiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion con transformer DiT, codificadores de texto y vision, y VAE (base Qwen-Image-2.1) |
| Parametros totales | 15.590 millones (15,59B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp en el DiT, q8_2f en los codificadores, f16 en el VAE; ruta Vulkan con fallback f16 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (etiqueta `license: other`, `license_name: qwen-research`) |
| Formato de pesos | CMF (fichero unico `qwen-image-2.1-uncensored.cmf`, 12.745.219.006 bytes / 11,870 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un pipeline de difusion texto-a-imagen de la familia Qwen-Image-2.1, compuesto por un transformer DiT como generador principal, codificadores de texto y vision para la condicion de entrada, y un decodificador VAE que convierte el latente en pixeles. El artefacto CMF conserva el layout de produccion del base validado: DiT en q4tp, codificadores en q8_2f y VAE en f16. No se trata de un volcado BF16 en bruto, sino de una distribucion orientada a ejecucion con presupuesto de memoria contenido.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La model card unicamente documenta el proceso de conversion: el DiT de origen es `qwen-image-2.1-UC-BF16.gguf` (SHA-256 `f151c683a8aed4b310777017ebbbe3f2180f1180f7867115171adb7d50b0762a`), ensamblado sobre una base CMF validada (SHA-256 `b94309e4ed716c7a224c3dc88d583d3095d6e34edd76a76c01b04b9123a40bce`) con la integracion del conversor en el commit `34d33dc8db5a085210794992940f67f3ec5accf4`. La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado y el runtime: fichero unico con receta embebida, verificacion criptografica y rutas de ejecucion nativas por backend.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en ingles, con resolucion por defecto de 1024x1024 y 40 pasos de muestreo.
- Control de parametros de inferencia: ancho, alto, numero de pasos, semilla y escala de guiado (cfg), con cfg=1 en los ejemplos publicados.
- Ejecucion local en CPU, GPU NVIDIA via Vulkan, GPU NVIDIA via CUDA y Apple Silicon via Metal, sin dependencia de PyTorch ni de Python.
- Verificacion de integridad del artefacto mediante SHA-256 y comando `cortiq verify`.
- Generacion determinista: la repeticion de una ejecucion con la misma semilla produjo un PNG con SHA-256 identico.
- Ausencia declarada de filtro de contenido en el modelo upstream (atribuido a abenzerps/Qwen-Image-2.1-Uncensored-GGUF), lo que amplia el rango de prompts aceptados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modalidades de audio o video: es exclusivamente un generador de imagenes.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: el modelo permite iterar sobre conceptos visuales a 1024x1024 en 40 pasos con semillas fijas, de modo que un equipo de diseno puede reproducir exactamente una imagen aprobada y ajustar solo el prompt.
- Despliegue en estaciones de trabajo sin GPU dedicada: la ruta CPU con `CMF_GPU=0` y ajuste de `CMF_THREADS` hace viable generar imagenes en equipos de altas prestaciones sin tarjeta grafica, util para entornos de desarrollo o servidores de CI.
- Integracion en pipelines nativos sin Python: al ser un unico fichero ejecutable por el runtime Cortiq, encaja en flujos de build en Rust o en contenedores minimos donde instalar el stack de difusion completo seria inviable.
- Generacion de arte conceptual sin restricciones de filtro: para estudios que necesitan explorar tematicas que los filtros automaticos suelen bloquear, el modelo upstream declara no incluir comprobador de seguridad, lo que reduce interrupciones en flujos creativos supervisados.
- Procesamiento por lotes en infraestructura cloud: la ruta CUDA medida sobre RTX A5000 (53,1 s por imagen de 1024x1024 con 40 pasos y 12 GB de VRAM pico) permite dimensionar costes por imagen en instancias de gama media.
- Verificacion de cadena de suministro de modelos: el SHA-256 publicado y el comando de comprobacion permiten auditar que el artefacto desplegado coincide con el publicado, algo relevante en entornos regulados o con requisitos de trazabilidad.
- Evaluacion comparativa de backends: sirve como banco de pruebas reproducible para medir diferencias de rendimiento entre Vulkan, CUDA, Metal y CPU sobre el mismo modelo y la misma receta.

## Benchmarks y rendimiento

| Host | Carga | Ruta | Resultado |
|---|---|---|---|
| RTX 4090, driver 570.195.03 | 1024x1024, 40 pasos, cfg=1, seed=42 | Vulkan, fallback f16 | 29,13 s extremo a extremo; 0,527 s por paso DiT (mediana) |
| RTX A5000 (24 GB), cortiq 0.8.82 | 1024x1024, 40 pasos, ajustes por defecto, seed 7 | CUDA | 53,1 s extremo a extremo; 1,14 s por paso DiT (mediana) |
| AMD EPYC 7642 (96 CPU logicas) | 256x256, 2 pasos, seed fija | CPU, `CMF_THREADS=48` | 86,70 s total; 32,720 s por paso DiT |
| AMD EPYC 7642 | 256x256, 2 pasos, seed fija | CPU, `CMF_THREADS=32` | 66,05 s total; 24,317 s por paso DiT |
| AMD EPYC 7642 | 256x256, 2 pasos, seed fija | CPU, `CMF_THREADS=12` | 43,54 s total; 15,806 s por paso DiT |

Detalles medidos en la ruta Vulkan: 13,96 GB de planos del DiT residentes en el dispositivo, 4,8 GB de activaciones en la decodificacion VAE a 1024x1024 y 0,81 s de tiempo de decodificacion. El driver no exponia extension de matrices float8 (`fp8 mma false`), por lo que la ruta se etiqueta honestamente como fallback f16 y no como FP8. En CUDA el pico de VRAM fue de 12 GB. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: 12,745 GB para el fichero CMF, mas el fichero de checksum.
- VRAM estimada: 12 GB de pico en la ruta CUDA medida sobre RTX A5000; 13,96 GB de planos del DiT mas 4,8 GB de activaciones VAE en la ruta Vulkan a 1024x1024.
- GPU recomendadas: RTX 4090 (probada en Vulkan), RTX A5000 24 GB (probada en CUDA), RTX A6000 o superiores para margen adicional; H100 y A100 no aparecen en las pruebas publicadas.
- GPU de consumo: cabe en tarjetas con 16 GB o mas de VRAM para 1024x1024; con menos memoria sera necesario reducir resolucion o recurrir a la ruta CPU.
- CPU: viable con `CMF_GPU=0`; en EPYC 7642 el mejor resultado se obtuvo con 12 hilos, un 34% mas rapido que con 32 hilos en la misma carga.
- Apple Silicon: la ruta Metal nativa esta retenida por el layout, pero la model card no publica cifras de rendimiento y recomienda medir en el Mac objetivo antes de dar numeros.
- Opciones de despliegue: exclusivamente el runtime Cortiq (`cargo install cortiq-cli --locked`, version probada 0.8.2; CUDA requiere 0.8.82 o posterior con `--features cuda`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 29,13 s por imagen 1024x1024 en RTX 4090 Vulkan y 53,1 s en RTX A5000 CUDA; en CPU, 43,54 s para una imagen 256x256 de solo 2 pasos, lo que anticipa tiempos muy superiores a resolucion completa.
- Dependencias en contenedores headless: `libglvnd0`, `libgl1`, `libegl1`, `libvulkan1` y `vulkan-tools` para la ruta Vulkan, con `XDG_RUNTIME_DIR` configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-CMF (este) | 15,59B | 1024x1024 por defecto | CMF unico, 12,7 GB | qwen-research | Runtime Cortiq, CPU/Vulkan/CUDA/Metal, sin filtro declarado |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | safetensors / BF16 | qwen-research | Modelo original con filtros; requiere stack Python |
| abenzerps/Qwen-Image-2.1-Uncensored-GGUF | no disponible | no disponible | GGUF | no disponible | Fuente directa del DiT convertido; sin comprobador de seguridad declarado |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de imagen con alternativas de la misma categoria; la comparacion disponible se limita a formato, licencia y ruta de ejecucion.

## Limitaciones y advertencias

- Ausencia declarada de filtro de contenido en el upstream: el operador asume toda la responsabilidad sobre salvaguardas, politicas de uso y cumplimiento legal de las imagenes generadas.
- La declaracion "uncensored" es una afirmacion atribuida al publicador del GGUF de origen, no una garantia sobre cada prompt o salida de este artefacto CMF.
- Licencia qwen-research: no es una licencia de uso comercial general; es imprescindible revisar sus terminos antes de cualquier despliegue productivo o comercial.
- Idioma limitado al ingles: los prompts en castellano pueden degradar la fidelidad de la generacion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir anatomias incorrectas, texto ilegible en la imagen, artefactos en manos y rostros, o desviaciones del prompt.
- Dependencia total del runtime Cortiq: sin soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integracion con ecosistemas existentes.
- Sin cifras de calidad publicadas: no hay FID, CLIP score ni evaluaciones humanas que permitan estimar la fidelidad frente al modelo base.
- Rendimiento en CPU muy limitado: los 43,54 s medidos corresponden a 256x256 con solo 2 pasos; a 1024x1024 y 40 pasos los tiempos seran previsiblemente muy superiores.
- Ruta Metal sin cifras verificadas: la model card recomienda medir en el hardware objetivo antes de publicar numeros.
- Repositorio con adopcion muy baja (30 descargas, 1 like) y creado recientemente: no hay evidencia comunitaria de robustez en produccion.
- El fallback f16 en Vulkan implica que no se aprovecha aceleracion FP8 aunque el hardware la soporte, con el coste de rendimiento correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen-Image-2.1-Uncensored-CMF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Fuente del DiT sin filtros (GGUF): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- Runtime Cortiq: https://github.com/infosave2007/cmf
- Protocolo de benchmarks: https://huggingface.co/infosave/Qwen-Image-2.1-Uncensored-CMF/blob/main/BENCHMARKS.md
