# karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-FITQ-16G-32k es un checkpoint cuantizado del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664. Utiliza el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion orientado a portabilidad entre hardware que comprime un modelo de 30.000 millones de parametros hasta 13,86 GB con una tasa efectiva de 2,93 bits por peso, manteniendo una ventana de contexto de 32.000 tokens y un presupuesto objetivo de 16 GiB de VRAM.

El modelo esta disenado para ejecutarse en GPUs de gama profesional con 16 GB de memoria, como la NVIDIA RTX A4000 (arquitectura sm_86), y segun la model card el mismo archivo `.fitq` es valido sin reconversion en CUDA sm_70 a sm_120 y Apple Metal. El pipeline declarado es image-text-to-text, lo que indica que el modelo base combina comprension de imagen y texto, aunque la model card no detalla las capacidades concretas del modelo original.

La relevancia de esta ficha es limitada: el repositorio tiene 6 descargas y 0 likes, el modelo base no aparece documentado en la informacion disponible y el formato FITQ es una tecnologia poco extendida. Se trata de un artefacto experimental de cuantizacion, no de un modelo ampliamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 2,93 bpw efectivos; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | .fitq (formato propietario FITQ 1.0) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: la model card del checkpoint cuantizado no describe si se trata de un transformer denso, un MoE, un modelo hibrido o una arquitectura con atencion lineal. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada es el propio esquema de cuantizacion FITQ 1.0: una cuantizacion trellis que alcanza 2,93 bits por peso con un archivo de 13,86 GB, verificada mediante `fitq verify` con hash SHA-256. Segun la model card, el formato es determinista y neutral respecto al hardware: el mismo archivo funciona en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, asi como en Apple Metal, sin reconversion por arquitectura. La asignacion de cuantizacion depende unicamente del presupuesto de VRAM (16 GiB), el contexto (32k) y el tipo de KV cache (q8). La conversion se realizo en una plataforma EPYC2 con 3x Tesla V100 (sm_70) usando un fork publico de FITQ para Volta.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), aunque no se detalla que tareas visuales concretas soporta.
- Ventana de contexto de 32.000 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo de razonamiento extendido, vision detallada, audio: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar dialogos multi-turno con imagenes adjuntas en una GPU de 16 GB, lo que permite desplegar un asistente visual sin depender de APIs externas.
- Analisis de documentos con imagenes en entornos con requisitos de privacidad: al ejecutarse en una RTX A4000 o similar, los datos no salen del equipo, algo relevante en sectores regulados.
- Prototipado de aplicaciones image-text-to-text: util para desarrolladores que quieran evaluar un modelo de 30B en formato cuantizado antes de invertir en hardware de mayor VRAM.
- Generacion de descripciones y respuestas sobre capturas o diagramas: con 32k de contexto se pueden incluir varias imagenes y texto de referencia en una misma peticion.
- Investigacion sobre cuantizacion trellis: el checkpoint sirve como caso de estudio reproducible para medir la degradacion de calidad de FITQ 1.0 a 2,93 bpw frente al modelo base en fp16/bf16.
- Despliegue en estaciones de trabajo con GPU profesional de 16 GB: el formato hardware-neutral permite mover el mismo archivo entre maquinas con Ampere, Ada, Hopper o Apple Metal sin reconvertir.
- Evaluacion comparativa de formatos de cuantizacion: permite contrastar FITQ frente a GGUF o AWQ en el mismo modelo base, siempre que existan conversiones equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GiB, segun el presupuesto objetivo declarado en la model card (archivo de 13,86 GB a 2,93 bpw, KV cache en q8, contexto 32k).
- GPU de referencia: NVIDIA RTX A4000 16 GB (sm_86), citada explicitamente como hardware de validacion.
- GPUs compatibles segun la model card: CUDA sm_70 (V100), sm_80 (A100), sm_86 (RTX 30 / A4000), sm_89 (RTX 40), sm_90 (H100), sm_100 y sm_120 (Blackwell / RTX 50), y Apple Metal.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM (por ejemplo RTX 4080, RTX 4090, RTX 5080); en tarjetas de 12 GB o menos no entra con el presupuesto declarado.
- Opciones de despliegue: el checkpoint usa la libreria `fitq`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La model card menciona runtimes CUDA y Apple Metal del ecosistema FITQ.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-16G-32k | 30B (base) | 32k | .fitq (2,93 bpw) | apache-2.0 | Hugging Face, 6 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | apache-2.0 | Hugging Face (referenciado) |
| Alternativas de 30B cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no cuantificado; al tratarse de una cuantizacion agresiva a 2,93 bpw es esperable cierta degradacion respecto al modelo original, pero no se aportan metricas.
- Idiomas soportados no declarados: no se puede garantizar un buen rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero heredada del modelo base; conviene verificar el archivo LICENSE del repositorio.
- El formato `.fitq` es propietario y requiere la libreria `fitq`; no hay soporte documentado en los ecosistemas habituales (llama.cpp, vLLM, Ollama, TGI), lo que limita su integracion en produccion.
- El repositorio tiene muy poca traccion (6 descargas, 0 likes) y el modelo base no esta documentado en la informacion disponible; la fiabilidad del artefacto no esta respaldada por una comunidad amplia.
- La cuantizacion se optimizo para 16 GiB de VRAM con contexto de 32k y KV q8; otros presupuestos de memoria o contextos mayores pueden no funcionar correctamente.
- No se detallan las capacidades visuales concretas pese al pipeline `image-text-to-text`.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-16G-32k
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
