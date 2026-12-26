# karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-4.5bpw es una cuantizacion del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664 el 20 de diciembre de 2026. Utiliza el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion con codificacion trellis y tasa efectiva de 4,50 bits por peso, orientado a ejecutar el modelo en 24 GiB de VRAM con un contexto de 128k.

El checkpoint ocupa 18,81 GB (20,3 GB de repositorio) y esta etiquetado para GPU NVIDIA de arquitectura Ampere (sm_86, en referencia a la RTX 3090), aunque el formato se declara independiente del hardware: el mismo archivo `fitq` es ejecutable en CUDA sm_80/86/89/90/100/120 y Metal de Apple sin reconversion. La tarea declarada es image-text-to-text, de modo que el modelo base es un modelo de lenguaje multimodal con entrada de imagen y texto.

Su relevancia es operativa: permite desplegar variantes de 30B multimodales en una unica GPU de consumo de 24 GB manteniendo una ventana de 128k, cosa que los pesos originales en precision completa o en formatos de cuantizacion de 5-6 bits no permiten. El repo tiene 188 descargas y ningun "like" en el momento de la consulta, lo que lo situa como una publicacion reciente y poco contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no especificada) |
| Parametros totales | La model card nombra 30B; los metadatos del Hub declaran 2.772.159.744 parametros de pesos completos |
| Parametros activos | No disponible (sin evidencia de que sea MoE) |
| Longitud de contexto | 128k (segun la model card) |
| Tipos de cuantizacion | FITQ 1.0 trellis a 4,50 bpw; KV cache en q8; modo de calidad `fast` |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`); el repo tambien lleva la etiqueta `gguf` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base: la model card solo lo identifica como `meta-models/Muse-Glimmer-1.5-30B`, con pipeline `image-text-to-text`, y no documenta si se trata de un transformer denso, un hibrido con modulo visual independente o de otra topologia. Tampoco se detallan datos de entrenamiento (tokens, composicion del corpus, fases de RLHF o DPO).

El objeto de este repositorio no es el entrenamiento, sino la cuantizacion: una conversion "oportunista" en la FITQ Model Factory a formato FITQ 1.0, con codificacion trellis y una asignacion de bits determinada por tres parametros declarados (presupuesto de 24 GiB de VRAM, contexto de 128k y KV q8). La model card indica que el checkpoint es determinista y neutral respecto al hardware: el mismo archivo `.fitq` funciona en CUDA sm_70+, sm_80+ y Metal sin reconversion especifica. El autor declara una verificacion de integridad superada (`fitq verify PASS`) con SHA-256 publicado en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto a partir de entradas mixtas imagen y texto (pipeline declarado `image-text-to-text`).
- Conversacion multiturno en modalidad conversacional (etiquetas `conversational`).
- Ventana de contexto de 128k, adecuada para documentos extensos y multiples imagenes en una misma conversacion.
- Ejecucion en GPU Ampere de consumo (RTX 3090, 24 GB) gracias a la tasa de 4,50 bpw y KV en q8.
- Compatibilidad declarada con motores de inferencia del ecosistema Xceed: CUDAXceed (hub unificado), AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense y BlackwellXceed-Dense.
- Soporte de tool calling, modo de razonamiento extendido, agentes y capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal de mesa para desarrolladores: cargar el `.fitq` en una RTX 3090 con un motor del ecosistema Xceed y obtener respuestas sobre capturas de interfaz o diagramas de arquitectura manteniendo 128k de contexto para un repositorio completo en la misma sesion.
- Procesamiento de documentacion tecnica con imagenes: extraer y comentar tablas, diagramas y figuras a partir de PDFs convertidos a imagen mas texto, aprovechando que el modelo acepta entradas mixtas.
- Prototipado de aplicaciones VLM en entorno single-GPU: validar prompts de sistema, formatos de entrada y respuestas antes de escalar a una GPU de datacenter A100 o H100, sin cambiar el checkpoint (el formato se declara portable entre arquitecturas).
- Analisis de registros visuales en laboratorio: transcripcion y descripcion de capturas de instrumentos o fotografias de montajes, con la ventana de 128k permitiendo acumular muchas imagenes en una sesion.
- Interfaz conversacional de soporte con adjuntos: atender consultas de usuarios que envian imagenes y texto, manteniendo el historial conversacional largo sin truncar.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint como referencia de calidad FITQ a 4,50 bpw frente a versiones de 4 y 6 bits del mismo modelo base en tareas de imagen-texto.
- Demo local y reproducible: al ser determinista y verificado con SHA-256, sirve como artefacto reproducible en articulos y pruebas de regresion de pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de evaluacion multimodal, ni tampoco mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM objetivo: 24 GiB para el checkpoint de 18,81 GB a 4,50 bpw con KV cache en q8 y contexto de 128k.
- GPU de referencia: NVIDIA GeForce RTX 3090 24 GB (Compute Capability sm_86).
- Compatibilidad declarada: CUDA sm_70 (Volta), sm_80/86 (Ampere), sm_89 (Ada), sm_90 (Hopper), sm_100/120 (Blackwell) y Apple Metal.
- GPU de datacenter: A100, H100, L40S y RTX PRO 6000/RTX 50 estan cubiertas por los forks correspondientes (AmpereXceed, AdaXceed, BlackwellXceed, VoltaXceed).
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GiB; no hay datos para tarjetas de 16 GB o inferiores.
- Opciones de despliegue: motores del ecosistema Xceed (CUDAXceed y sus forks por arquitectura). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, pese a la etiqueta `gguf` del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-4.5bpw (este) | 30B nominales (metadatos: 2.772.159.744) | 128k | FITQ 1.0, 4,50 bpw, 18,81 GB | apache-2.0 | Hugging Face, 188 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B nominales (metadatos: 2.772.159.744) | No disponible | Pesos sin cuantizar; no disponible el detalle | apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-FITQ-128 (variante del mismo autor) | No disponible | No disponible | FITQ-128 trellis | apache-2.0 | Referenciado como herramienta de cuantizacion; version del checkpoint no confirmada |
| Otras cuantizaciones GGUF/4-bit del mismo base | No disponible | No disponible | GGUF 4-bit (hipotetico) | apache-2.0 | No disponible |

No se dispone de datos de modelos comparables de terceros con los que contrastar parametros, contexto ni rendimiento en el material proporcionado.

## Limitaciones y advertencias

- No hay evaluaciones de calidad publicadas: la perdida introducida por la cuantizacion a 4,50 bpw no esta medida; la model card solo indica el modo `--quality fast`, lo que sugiere una conversion priorizando velocidad frente a fidelidad maxima.
- Discrepancia de parametros: la model card y el nombre del repo hablan de 30B, mientras que los metadatos del Hub declaran 2.772.159.744 parametros; conviene verificar la arquitectura real antes de dimensionar.
- La arquitectura, la composicion de entrenamiento y los idiomas soportados no estan documentados, por lo que no se puede garantizar un comportamiento multilingue concreto.
- Riesgo de alucinacion: inherente a los modelos generativos; se agrava en tareas con imagenes sin datos de evaluacion multimodal.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.
- El modelo depende de motores propios del ecosistema Xceed, con repositorios mantenidos por una unica cuenta; el soporte en vLLM, llama.cpp, Ollama o TGI no esta garantizado y la etiqueta `gguf` no implica compatibilidad con llama.cpp.
- Licencia apache-2.0 heredada del upstream: permisiva para uso comercial, pero es necesario revisar el `LICENSE` del repo para confirmar terminos y atribucion.
- Publicacion reciente y sin validacion de la comunidad (0 likes, 188 descargas); la verificacion SHA-256 es del propio autor.
- La citacion de SHA-256 en la model card aparece truncada, lo que dificulta una comprobacion independiente directa.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura:
  - https://github.com/wjsghk7664/AmpereXceed-Dense
  - https://github.com/wjsghk7664/VoltaXceed-Dense
  - https://github.com/wjsghk7664/TuringXceed-Dense
  - https://github.com/wjsghk7664/AdaXceed-Dense
  - https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Herramienta de cuantizacion FITQ: https://github.com/wjsghk7664/fitq-Volta
- Insignia del banner del repo: https://github.com/wjsghk7664/CUDAXceed
