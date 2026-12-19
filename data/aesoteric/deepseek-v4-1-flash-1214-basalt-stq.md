# aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ

## Resumen
DeepSeek-V4.1-Flash-1214-Basalt-STQ es un pack de cuantización de 2,724 bits por peso (bpw) en formato `.basalt` v2 del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario aesoteric. Se trata de una arquitectura Mixture of Experts (MoE) con capacidades de visión y llamada a herramientas en paralelo, empaquetada para inferencia local en GPUs NVIDIA Ampere, Hopper y Blackwell mediante la librería `aesoteric-labs/basalt`.

El pack mantiene los pesos base sin modificar en disco y aplica una edición de proyección de salida en tiempo de ejecución (abliteration) en FP32 exacto mediante el flag `--proj-edit`, lo que permite alternar entre el comportamiento original y el modo sin censura sin doble cuantización. El repositorio ocupa 407 GB e incluye 15.360 expertos enrutados cuantizados con trellis STQ dinámico, una tabla Engram en MXFP8 sin pérdida, el tronco denso en Q8_0 y un borrador especulativo DSpark.

Su relevancia radica en hacer viable el despliegue local de un modelo MoE de gran escala con visión y tool calling en hardware de consumo y estaciones de trabajo, con una licencia MIT permisiva y control granular sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con tronco denso, tabla Engram y proyector de visión |
| Parametros totales | no disponible (15.360 expertos enrutados en 40 capas x 384) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona acceso API de 1M de contexto en aesoteric.ai, no confirmado para el pack local) |
| Tipos de cuantizacion | STQ trellis dinámico a 2,724 bpw (expertos), MXFP8 (Engram), Q8_0 (tronco y DSpark), BF16 (routers, proyector de visión), F32 (normas y gates) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (pack único de 407.031.028.871 bytes) y `abliteration-edit.npz` |
| Libreria | basalt |
| Tamaño del repo | 407,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixture of Experts con 40 capas y 384 expertos por capa (15.360 expertos enrutados en total), complementada con un tronco denso, routers en BF16, normas y gates en F32, y una tabla Engram almacenada en MXFP8 sin pérdida. El pack incluye un proyector de visión en BF16 y un borrador especulativo DSpark en Q8_0 para decodificación especulativa.

La cuantización de los expertos se realizó mediante trellis STQ dinámico (`pair1`) con un promedio de 2,724 bpw: 10.869 expertos a 2,5 bpw, 2.098 a 3,0 bpw y 2.393 a 3,5 bpw. El proceso de repack se hizo con `tools/convert/stq_pack.py` de `aesoteric-labs/basalt` a partir de `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw`, calibrado sobre 906.240 tokens de `6pCorpus-1m` con Hessianos por capa y una biyección de router con `min_cos=0.999990` y `max_bias=0.00e+00`. No se dispone de información sobre el número total de tokens de entrenamiento original ni sobre si hubo RLHF o DPO.

La innovación técnica destacable es la edición de proyección de salida en tiempo de ejecución: el archivo `abliteration-edit.npz` (41.780 bytes) aplica una edición de rango 2 del subespacio de rechazo en FP32 exacto mediante `--proj-edit`, sin mutar el pack en disco ni introducir ruido de doble cuantización.

## Capacidades
- Generación de texto y razonamiento en un modelo MoE de gran escala.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión en BF16.
- Llamada a herramientas en paralelo (parallel tool calling) mediante la plantilla de chat incluida.
- Decodificación especulativa con el borrador DSpark para reducir latencia.
- Modo sin censura opcional activable en tiempo de ejecución mediante `--proj-edit` con `abliteration-edit.npz`.
- Compatibilidad con archivos de edición `.safetensors` alternativos, como `edit.safetensors` de `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente multimodal local: el modelo acepta entradas de imagen y texto, por lo que puede emplearse para describir capturas, extraer información de documentos escaneados o responder preguntas sobre imágenes sin depender de servicios en la nube.
- Agentes con llamada a herramientas en paralelo: la plantilla de chat incluida soporta parallel tool calling, lo que permite orquestar varias llamadas a APIs o funciones en un solo turno en flujos de automatización.
- Inferencia local en estaciones de trabajo con GPU Ampere, Hopper o Blackwell: el pack está compilado específicamente para `sm_86`, `sm_90a`, `sm_100a` y `sm_120`, lo que cubre desde RTX 3090 y RTX A6000 hasta H200, B200 y RTX 5090.
- Servicio con decodificación especulativa: el borrador DSpark en Q8_0 acelera la generación en entornos de baja concurrencia donde la latencia por token es crítica.
- Despliegue con control de contenido: el flag `--proj-edit` permite alternar entre el modelo original y el modo sin censura sin reinstalar pesos, útil en entornos de investigación que comparan ambos comportamientos.
- Evaluación de cuantizaciones STQ: el pack sirve como referencia para estudiar el impacto de 2,724 bpw en un MoE de 15.360 expertos frente a cuantizaciones más agresivas o más conservadoras.
- Prototipado de pipelines de visión y lenguaje: al cargar el proyector de visión junto con el tronco, se pueden construir aplicaciones de image-text-to-text sobre el mismo runtime `basalt`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el pack completo ocupa 379,08 GiB en disco; la tabla Engram (188,83 GiB) se transmite desde NVMe mediante `--ple-io direct` por defecto, por lo que la VRAM necesaria depende de si se mantiene en disco o se carga en memoria.
- GPU recomendadas: NVIDIA Ampere (RTX A6000, RTX 3090, `sm_86`), Hopper (H200, `sm_90a`), Blackwell (B200, `sm_100a`; RTX PRO 6000 y RTX 5090, `sm_120`).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 5090, siempre que se use el streaming de Engram desde NVMe y se ajuste la configuración de memoria.
- Opciones de despliegue: `aesoteric-labs/basalt` (commit `6b11f3d` o posterior), con binarios `bin/basalt` y `bin/basalt-vision`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se menciona decodificación especulativa con DSpark, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Basalt-STQ (este) | MoE, 15.360 expertos | no disponible | 2,724 bpw STQ + MXFP8 + Q8_0 | MIT | Hugging Face, 23.278 descargas |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | MoE | no disponible | 2,7 bpw STQ | no disponible | Hugging Face (modelo base del pack) |
| mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt | MoE | no disponible | 2,5 bpw STQ | no disponible | Hugging Face (fuente de Engram y tronco) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | MoE | no disponible | pesos originales | no disponible | Hugging Face (modelo base original) |

## Limitaciones y advertencias
- El modo sin censura (`--proj-edit`) elimina el subespacio de rechazo en tiempo de ejecución; su uso en producción requiere revisar las implicaciones legales y de política de contenido.
- El pack está diseñado exclusivamente para el runtime `aesoteric-labs/basalt`; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- La tabla Engram se transmite desde NVMe por defecto, lo que introduce dependencia de la velocidad del almacenamiento y puede afectar la latencia.
- La cuantización a 2,724 bpw implica pérdida de precisión frente a los pesos originales; no se han publicado benchmarks que cuantifiquen esa degradación.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- El repositorio ocupa 407 GB y requiere hardware profesional o de gama alta; no es viable en equipos con menos de 24 GB de VRAM sin streaming agresivo.
- La licencia MIT del pack no necesariamente cubre los derechos de los pesos base originales de DeepSeek; conviene verificar la licencia del modelo base antes de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ
- Repositorio del runtime: https://github.com/aesoteric-labs/basalt
- Pull request de `--proj-edit`: https://github.com/aesoteric-labs/basalt/pull/12
- Pull request de soporte Ampere: https://github.com/aesoteric-labs/basalt/pull/11
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base de cuantización: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Fuente de Engram y tronco: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt
- Edición de abliteration: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Edición alternativa en safetensors: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Servicio API del autor: https://aesoteric.ai
