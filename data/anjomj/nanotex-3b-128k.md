# anjomj/NanoTeX-3B-128k

## Resumen

NanoTeX-3B-128k es un modelo de lenguaje especializado en LaTeX, escritura cientifica, demostraciones matematicas, TikZ/PGFPlots, Beamer y BibTeX, desarrollado por el usuario independiente anjomj. Se construye a partir de `Qwen/Qwen2.5-Coder-3B-Instruct` mediante tecnicas de "Weight-Space Programming" (WSP), sin retropropagacion ni fine-tuning en GPU, y se distribuye junto con un stack de inferencia verificado orientado a ejecucion 100% local en CPU de portatiles de consumo, sin necesidad de GPU ni APIs en la nube.

El modelo anade una ventana de contexto efectiva de 131.072 tokens mediante YaRN NTK-by-Parts RoPE y una estrategia de compresion KV denominada PyramidKV en tres niveles, ademas de un indexador de espacios de trabajo multi-fichero para proyectos LaTeX. La modificacion de pesos es quirurgica: afecta a 67.633.152 de 3.085.938.688 parametros (2,1917%), concretamente a las proyecciones `mlp.down_proj` de las capas 25, 26 y 27.

Su relevancia actual radica en la combinacion de tres factores poco habituales en modelos de este tamano: contexto largo real (128K), despliegue en CPU con cuantizacion INT4 ONNX (2,80 GB de pesos) y un enfoque de especializacion que preserva la perplejidad del modelo base (delta de +0,066%). Esta pensado para investigadores y desarrolladores que redactan documentacion cientifica en entornos offline o con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con RoPE extendido mediante YaRN NTK-by-Parts y compresion KV PyramidKV en 3 niveles |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | FP16 (safetensors) e INT4 weight-only mixta (ONNX); precision 8-bit preservada en `L0`/`L1` `gate_proj` y en todos los `mlp.down_proj` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | qwen-research (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_pyramid.onnx` con `model.onnx.data` compartido) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 (transformer decoder-only con atencion causal y RoPE) del checkpoint `Qwen2.5-Coder-3B-Instruct`. No se ha realizado entrenamiento supervisado ni RLHF/DPO adicional: la especializacion se logra mediante Weight-Space Programming con la receta `L1_mit_antiloop`, una intervencion contrastiva dirigida sobre las proyecciones `mlp.down_proj` de las capas 25 a 27. Esta edicion representa el 2,1917% de los parametros y su objetivo declarado es eliminar bucles degenerados de repeticion en la generacion de LaTeX, manteniendo intactas las cabezas de atencion y la perplejidad general del modelo base (de 3,4923 a 3,4946 en FP32, un incremento del 0,066%).

Sobre esa base se aplican varias capas de ingenieria: exportacion a ONNX INT4 mixta (2,80 GB) con preservacion de precision en proyecciones sensibles; mutacion estructural a un grafo "piramide" que comparte almacenamiento de pesos sin duplicacion; extension de contexto a 131.072 tokens mediante YaRN NTK-by-Parts con prefill troceado en bloques de 512 tokens; y una politica PyramidKV con presupuestos KV independientes por tramo (capas 0-11: 2048; capas 12-23: 1280; capas 24-35: 768), que conserva attention sinks y definiciones estructurales de LaTeX (`\newcommand`, `\label`, `\bibitem`). Se anade ademas un indexador de espacios de trabajo multi-fichero para referencias cruzadas (`\label`, `\ref`, `\eqref`, `\cite`, `\input`, `\include`) y un guardia anti-bucle de 16 gramos con auto-reparacion quirurgica limitada a dos rondas.

## Capacidades

- Generacion y edicion de LaTeX: documentos completos, clases, paquetes, entornos y correccion de errores de compilacion.
- Escritura cientifica y academica: articulos, secciones, abstracts y bibliografia en formato BibTeX.
- Demostraciones matematicas y notacion formal.
- Generacion de figuras y graficos con TikZ y PGFPlots.
- Creacion de presentaciones con la clase Beamer.
- Gestion de proyectos LaTeX multi-fichero con referencias cruzadas entre archivos.
- Contexto largo de hasta 128K tokens para procesar repositorios completos o documentos extensos.
- Inferencia 100% offline en CPU, con servidor HTTP compatible con la API de OpenAI y CLI incluidos.
- Capacidades de codigo heredadas del modelo base Qwen2.5-Coder (no verificadas de forma independiente en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo "thinking" explicito: no disponible.

## Casos de uso

- Redaccion de articulos cientificos en LaTeX: el modelo puede generar secciones completas con estructura academica, ecuaciones y referencias cruzadas, aprovechando el contexto de 128K para mantener coherencia en documentos largos.
- Correccion de errores de compilacion: dado un log de error y el fragmento relevante, el modelo propone la correccion del codigo LaTeX; el guardia anti-bucle reduce el riesgo de salidas repetitivas en este escenario iterativo.
- Generacion de figuras TikZ y PGFPlots: traduccion de descripciones en lenguaje natural a codigo de dibujo vectorial, util para autores que no dominan la sintaxis de estos paquetes.
- Gestion de bibliografia BibTeX: creacion y normalizacion de entradas, resolucion de `\cite` huerfanos y consistencia de claves, apoyandose en el indexador de espacios de trabajo multi-fichero.
- Preparacion de presentaciones Beamer: conversion de contenido de un articulo a diapositivas con estructura y estilo coherentes.
- Despliegue en entornos air-gapped: investigadores en instalaciones sin acceso a internet pueden ejecutar el modelo en un portatil con CPU gracias a los pesos INT4 ONNX (2,80 GB) y al servidor local compatible con OpenAI.
- Asistencia integrada en editores tipo Overleaf local: el modelo puede operar como backend de autocompletado y generacion dentro de un flujo de edicion offline, con contexto suficiente para indexar el proyecto completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Resultado | Referencia |
|---|---|---|
| Precision LaTeX en held-out | 93,8% | +31,3 pp sobre el base sin tocar (62,5%) |
| Precision LaTeX global | 87,5% | +27,5 pp sobre el base (60,0%); PureLLM 85,0% |
| Proyectos multi-fichero y tablas | 100,0% | Suites Dev, Held-Out Test y Unseen Hard |
| Tasa de bucles de repeticion | 0,0% | Reducida a cero en PureLLM y FullStack |
| Recuperacion en workspace de 24K | 100,0% | KV cache pico de 60,0 MB; 1.712,8 MB de RAM libre minima |
| Compresion KV a 24K | 11,30x | KV cache de 57,0 MB con PyramidKV + YaRN |
| Preservacion de perplejidad del base | +0,066% | 3,4923 -> 3,4946 en FP32 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo principal (inferencia en CPU); en GPU, los pesos INT4 de 2,80 GB caben holgadamente en cualquier GPU con 4 GB o mas.
- Pesos FP16 (safetensors): aproximadamente 6,2 GB, ejecutables en GPU de 8 GB o en CPU con RAM suficiente.
- GPU recomendadas: el autor menciona una demo en GPU T4 (Google Colab); no se especifican otras GPU.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas usando los pesos INT4 ONNX.
- Despliegue: ONNX Runtime en CPU, servidor HTTP compatible con OpenAI y CLI incluidos en el repositorio; tambien `transformers` con los safetensors. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- RAM minima observada: 1.712,8 MB libres en el escenario de recuperacion a 24K tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Despliegue en CPU |
|---|---|---|---|---|---|
| NanoTeX-3B-128k | 3,09 B | 131.072 | LaTeX y escritura cientifica | qwen-research | Si (INT4 ONNX, 2,80 GB) |
| Qwen2.5-Coder-3B-Instruct | 3,09 B | 32.768 (nominal del base) | Codigo general | qwen-research | Si, pero sin optimizacion especifica |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 (nominal del base) | Proposito general | qwen-research | Si |
| Modelos LaTeX especializados de mayor tamano | no disponible | no disponible | LaTeX | variable | Depende del modelo |

La comparativa se limita a los datos disponibles; no se han encontrado en la informacion proporcionada modelos directamente comparables en la interseccion de tamano, contexto y especializacion LaTeX.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- La licencia `qwen-research` impone restricciones: es necesario revisar el fichero `LICENSE` antes de cualquier uso comercial, ya que no es una licencia permisiva tipo Apache 2.0.
- Riesgo de alucinacion en referencias bibliograficas, comandos LaTeX inexistentes y paquetes mal invocados; el guardia anti-bucle mitiga repeticiones, no errores factuales.
- La especializacion se limita a tres capas (`mlp.down_proj` de 25-27); el conocimiento general y de codigo fuera del dominio LaTeX es el del modelo base sin mejoras.
- El contexto de 128K depende de la compresion PyramidKV, que descarta informacion KV en tramos bajos y medios; la recuperacion exacta de detalles muy alejados del foco de atencion no esta garantizada.
- El ecosistema de despliegue es limitado: no hay soporte documentado para vLLM, llama.cpp u Ollama, lo que complica la integracion en infraestructuras existentes.
- Proyecto de un autor individual con 855 descargas y 1 like en el momento de la consulta; madurez y mantenimiento a largo plazo no garantizados.
- La fecha de creacion del repositorio (2026-11-28) debe tratarse con cautela a efectos de trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anjomj/NanoTeX-3B-128k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Demo en Google Colab: https://colab.research.google.com/#fileId=https://huggingface.co/anjomj/NanoTeX-3B-128k/resolve/main/NanoTeX_3B_128k_Colab_Demo.ipynb
- Informe de edicion de pesos: https://huggingface.co/anjomj/NanoTeX-3B-128k/blob/main/wsp/wsp_edit_report.json
- Licencia: https://huggingface.co/anjomj/NanoTeX-3B-128k/blob/main/LICENSE
- Aviso de modificacion: https://huggingface.co/anjomj/NanoTeX-3B-128k/blob/main/NOTICE
