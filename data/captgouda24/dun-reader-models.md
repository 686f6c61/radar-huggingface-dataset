# captgouda24/dun-reader-models

## Resumen

Dun Reader Models es un paquete de dos modelos de vision-lenguaje de pequeno tamano (0,9B y 0,8B parametros) afinados especificamente para transcribir las listas de empresas de *The Mercantile Agency Reference Book* (R. G. Dun & Co., 1864-1924) a partir de escaneos historicos. El proyecto lo mantiene el usuario `captgouda24` y esta disenado para funcionar en pareja: cada modelo lee todos los recortes de una pagina y las dos lecturas se fusionan, aprovechando que sus errores no coinciden en las mismas lineas.

Los dos lectores derivan de modelos base de OCR/VLM: `dun-glm` parte de `zai-org/GLM-OCR` (0,9B, licencia MIT) y `dun-ovis` parte de `ATH-MaaS/OvisOCR3` (0,8B, Apache-2.0, construido sobre Qwen/Qwen3.5-0.8B). La entrada es un recorte de aproximadamente 700x1700 pixeles (un tercio de una columna) con el prompt `Text Recognition:`, y la salida es una linea por entrada impresa con campos separados por `|`, distinguiendo cabeceras de localidad (`T|`) y fichas de empresa (`F|`).

Es relevante porque aborda un problema real de digitalizacion de archivos historicos con modelos ligeros (menos de 1.000 millones de parametros), entrenables en una sola GPU y desplegables en consumo, con una tasa de acierto reportada por encima del 98% en tareas no vistas del siglo XX (1905-1920).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) para OCR; base GLM-OCR (dun-glm) y OvisOCR3 sobre Qwen3.5-0.8B (dun-ovis) |
| Parametros totales | 673.285.632 (suma de ambos lectores; 0,9B para dun-glm y 0,8B para dun-ovis) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Safetensors (bf16) y GGUF (incluye `.mmproj.gguf` para llama.cpp) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT y Apache-2.0 (`mit-and-apache-2.0`, tag `other`) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Ambos lectores son VLMs de pequeno tamano especializados en reconocimiento de texto sobre documentos historicos. Se entrenaron con un **fine-tune completo** (sin adaptadores) desde los pesos publicados de sus modelos base, usando batch size 1 con acumulacion de gradiente en bf16 sobre pares de (imagen del recorte, lineas de texto esperadas).

El proceso tuvo tres versiones. La version 1 se entreno sobre 1.294 recortes con 63.383 lineas de empresas procedentes de 25 tareas de las ediciones de enero de 1905 y enero de 1910 transcritas con Claude Opus, durante tres epocas (unas dos horas por lector en una GPU). La version 2 anadio seis tareas de 1920 etiquetadas tambien con Claude Opus para corregir errores en codigos de rating (~2% erroneos) y fichas de una sola linea de localidades muy pequenas; se entreno tres epocas adicionales desde los pesos v1 con learning rate 1e-5 (unos 15 minutos en una RTX 4090). La version 3 reetiqueto los simbolos de margen de 1920 con un caracter acordado por marca y reentreno ambos lectores desde v1. No hay trato especifico por edicion: un unico par de lectores sirve para todas las ediciones.

## Capacidades

- Reconocimiento optico de texto sobre recortes de columna de directorios historicos impresos.
- Salida estructurada con campos separados por `|`: cabeceras de localidad (nombre, condado, cuadricula de mapa, poblacion, nota bancaria, otra nota) y fichas de empresa (simbolo de margen, nombre, linea de comercio, codigo de capital, codigo de credito, nota).
- Codificacion de los codigos propios del libro: capital (`AA, A+, A, B+, B, C+, C, D+, D, E, F, G, H, J, K, L, M`) y credito (`A1, 1, 1½, 2, 2½, 3, 3½, 4`), con posibilidad de ausencia.
- Fusion de dos lecturas independientes para reducir errores (el punto fuerte del diseno).
- Inferencia conversacional con soporte de `endpoints_compatible`.
- Interpretacion de imagenes a texto (`image-text-to-text`) mediante conversacion multimodal.
- No se documenta soporte de tool calling, agentes ni capacidades de audio.

## Casos de uso

- Digitalizacion masiva de directorios mercantiles historicos: cada lector procesa recortes de columna y el pipeline fusiona salidas para reconstruir fichas de empresa con ~98-99% de precision en nombre, codigo de capital y codigo de credito en ediciones de 1905-1920.
- Creacion de datasets estructurados para investigacion economica e historia empresarial: la salida tabular (con codigos capital y credito) permite construir series historicas de solvencia crediticia por ciudad y sector.
- Procesamiento en Claude o pipelines LLM encadenados: el formato `T|` / `F|` con delimitadores permite pasar la salida a etapas posteriores de normalizacion (asignacion de localidad y estado por reglas, limpieza de nombres).
- Archivística y preservacion digital: inspeccion de colecciones de libros de R. G. Dun (1864-1924) con modelos ligeros ejecutables en GPUs de consumo, sin dependencia de servicios externos.
- Integracion en herramientas de transcripcion asistida para historiadores: el lector puede servir como etapa inicial de un flujo que luego revisa manualmente las lineas marcadas como dudosas.
- Despliegue local en llama.cpp/Ollama para investigadores con una unica GPU: los GGUF publicados (2,1 GB) permiten ejecutar los dos lectores en una workstation.

## Benchmarks y rendimiento

Los datos facilitados por el autor (12 de diciembre de 2026) miden el porcentaje de filas donde coinciden nombre de empresa, codigo de capital y codigo de credito, con ambos lectores fusionados y sobre tareas no entrenadas:

| Tarea no vista | Version 3 | Simbolos de margen |
|---|---|---|
| Enero 1920, dos tareas | 98,2% y 98,6% | 99,3% y 99,5% |
| Enero 1913, dos tareas | 99,0% y 98,1% | No disponible |
| Enero 1910, una tarea | 98,0% | No disponible |
| Enero 1905, una tarea | 98,9% | No disponible |

Comprobacion posterior sobre 657 filas del pipeline (12 de diciembre de 2026): codigo de capital erroneo en 0,3%, codigo de credito en 0,5%, comercio en 0,9% y nombre de empresa en 1,6%.

Para libros anteriores a 1900 (nunca usados en entrenamiento), sobre 4.332 filas de 200 paginas en diez libros de 1877 a 1899: codigo de capital erroneo en 3 filas, codigo de credito en 3, comercio en 6 y nombre de empresa en 9.

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los safetensors en bf16 de dun-glm (2,2 GB, 0,9B) y dun-ovis (1,7 GB, 0,8B) requieren aproximadamente 2-3 GB de VRAM cada uno; los GGUF de 2,1 GB en total pueden ejecutarse con cuantizaciones mas bajas.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para un lector; se puede ejecutar los dos en serie en una RTX 4090 (el autor reporta entrenamiento full fine-tune de 15 minutos por lector en una RTX 4090 arrendada). A100/H100 no son necesarias.
- Caben en GPU de consumo (RTX 3060/4060 con 8 GB o superior) si se procesan los lectores secuencialmente.
- Opciones de despliegue: llama.cpp (se publican `.gguf` y `.mmproj.gguf`), y por el formato safetensors, integraciones compatibles con transformers; soporte de `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Estado |
|---|---|---|---|---|---|
| captgouda24/dun-reader-models | 0,9B + 0,8B | No disponible | 98-99% filas correctas en pruebas propias (1905-1920) | MIT + Apache-2.0 | Publicado 2026-12-12 |
| zai-org/GLM-OCR | 0,9B | No disponible | No disponible | MIT | Modelo base de dun-glm |
| ATH-MaaS/OvisOCR3 | 0,8B | No disponible | No disponible | Apache-2.0 | Modelo base de dun-ovis |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | No disponible | No disponible | Base subyacente de OvisOCR3 |

## Limitaciones y advertencias

- Cabeceras de localidad inventadas: en recortes que cortan una cabecera de ciudad a todo lo ancho, el lector Ovis tiende a generar una linea `T|` con nombre, condado, cuadricula y poblacion inventados (ejemplo citado: `T|SILICON VALLEY|San Francisco|4 H|238910||`). El pipeline con reglas detecta estos casos, pero un lector aislado no.
- Bucles: el lector GLM puede repetir una linea o un campo hasta su limite de tokens, especialmente en paginas que no son listas de empresas (mapas, tablas).
- Paginas no pertenecientes a listas de empresas (directorios bancarios, mapas estatales, leyes de cobranza): mayoritariamente no generan lineas, pero pueden aparecer algunas lineas sueltas erroneas.
- Parada temprana: en recortes largos, los lectores a veces se detienen en una linea en blanco o en una cabecera que cruza la pagina, dejando el resto sin leer.
- No deciden a que localidad pertenece cada empresa mas alla de las cabeceras visibles ni ven el encabezado de pagina; la asignacion de ciudad y estado se hace por reglas posteriores.
- Solo ingles y solo el dominio concreto de los directorios R. G. Dun; no es un OCR generalista.
- Las transcripciones de referencia usadas como ground truth (Claude o colaboradores) no son perfectas, por lo que las cifras reportadas son estimaciones.
- Licencias mixtas: MIT para dun-glm, Apache-2.0 para dun-ovis; verificar el cumplimiento de ambas si se reutilizan modelos por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/captgouda24/dun-reader-models
- Dataset asociado: https://huggingface.co/datasets/captgouda24/r-g-dun
- Modelo base GLM-OCR: https://huggingface.co/zai-org/GLM-OCR
- Modelo base OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3
- Modelo base de OvisOCR3 (Qwen3.5-0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B
