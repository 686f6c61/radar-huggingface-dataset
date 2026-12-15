# geoffsym/bottlecapai_ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt

## Resumen
ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt es un empaquetado en formato Basalt de un modelo derivado de Qwen3.8-Flash-Next, publicado por el usuario geoffsym. El paquete contiene los pesos cuantizados a 3,8 bits por peso (RCO) procedentes de bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF-RCO-3.8bpw, junto con el proyector de vision, el tokenizador y el drafter MTP copiados de jesdga/Qwen3.8-Flash-Next-Basalt. El resultado es un unico fichero de 81,74 GiB (87.771.839.057 bytes) que se ejecuta con el motor Basalt 0.6.0 o superior sobre GPU NVIDIA Blackwell (sm_120).

El modelo es multimodal (image-text-to-text) y de arquitectura MoE segun las etiquetas del repositorio. Su interes practico es que permite servir Qwen3.8-Flash-Next con cuantizacion agresiva y un contexto declarado de hasta 262.144 tokens en hardware de consumo, concretamente una RTX 5060 Ti de 16 GB con 64 GB de RAM DDR4, segun las mediciones del autor. La decodificacion especulativa integrada (drafter MTP) alcanza una tasa de aceptacion del 68,2 % y 46,5 tokens por segundo en decodificacion.

El repositorio no tiene descargas ni likes en el momento de la ficha y no incluye model card tecnica detallada mas alla de instrucciones de compilacion, configuracion de servicio y una tabla de benchmarks. La informacion sobre arquitectura interna, datos de entrenamiento e idiomas no esta disponible en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo y benchmark del autor) |
| Tipos de cuantizacion | 3,8 bits por peso (RCO); KV cache en int8 en la configuracion de ejemplo |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en metadatos) |
| Formato de pesos | Basalt (pack `.basalt`); derivado de GGUF de dos shards |
| Tamano del paquete | 81,74 GiB (87.771.839.057 bytes) |
| SHA-256 | 2b0971dddbd5335aa377a8601aeb0f283ae29372b279244583c27f6d4b90b0bb |
| Motor requerido | Basalt 0.6.0+ (benchmark con 0.7.3.573.gaaec0942c) |
| Hardware objetivo | NVIDIA Blackwell (sm_120) |
| Modalidades | Texto e imagen (image-text-to-text) |

## Arquitectura y entrenamiento
La model card solo indica que se trata de un modelo MoE y que deriva de Qwen/Qwen3.8-Flash-Next a traves de una cuantizacion intermedia en GGUF (3,8 bits por peso, RCO) y un empaquetado posterior en Basalt. El proceso de construccion usa la herramienta `tools/convert/convert.py` de Basalt con la opcion `--sections-from`, que injerta las secciones de proyector de vision, tokenizador y drafter MTP desde jesdga/Qwen3.8-Flash-Next-Basalt. Esto implica que el modelo conserva capacidad de vision y decodificacion especulativa mediante un drafter MTP, aunque no se detalla el numero de capas, dimensiones ni presupuesto de expertos.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Tampoco se documenta ninguna innovacion de atencion o decodificacion mas alla del drafter MTP implicito en el formato Basalt.

## Capacidades
- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: capacidades heredadas de Qwen3.8-Flash-Next, sin detalle cuantificado en la ficha.
- Vision: proyector de vision incluido, con opcion `--vision dynamic` en el servidor Basalt.
- Decodificacion especulativa: drafter MTP integrado con 68,2 % de aceptacion de borradores en el benchmark del autor.
- Contexto largo: hasta 262.144 tokens con KV cache en int8.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de documentos extensos con imagenes: el modelo admite hasta 262.144 tokens de contexto y vision, por lo que puede procesar informes con graficos, capturas o diagramas junto a texto largo en una sola pasada, util para auditoria documental o extraccion de datos de PDF renderizados.
- Asistente de vision en hardware de consumo: con 13,93 GiB de VRAM en el benchmark del autor sobre una RTX 5060 Ti de 16 GB, es viable desplegar un asistente multimodal local para tareas de descripcion de imagenes, OCR asistido o preguntas sobre capturas.
- Generacion asistida en IDE o pipelines de codigo: la decodificacion a 46,5 tokens por segundo con contexto de 256k permite autocompletado y revision de codigo en repositorios grandes, siempre que el entorno disponga de GPU Blackwell.
- Procesamiento batch de imagenes con contexto largo: el prefill de 426,1 tokens por segundo en profundidad de prompt de 2.048 tokens lo hace adecuado para lotes de imagenes con prompts estructurados, como clasificacion o etiquetado masivo.
- Servidor de inferencia local con API compatible: el comando `basalt-inference serve` expone el modelo con alias configurable y reserva de VRAM, lo que permite integrarlo como backend en aplicaciones internas sin depender de la nube.
- Experimentacion con cuantizacion agresiva: el paquete sirve como referencia reproducible (SHA-256 y script de conversion incluidos) para estudiar el impacto de 3,8 bits por peso en calidad y latencia frente a cuantizaciones mayores.

## Benchmarks y rendimiento
El autor publica una unica medicion en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.3.573.gaaec0942c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decodificacion (t/s) | Aceptacion de borrador | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 262.144 | int8 | 2.048 | 426,1 | 46,5 | 68,2 % | 13,93 | 42,67 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 13,93 GiB en el benchmark del autor con contexto de 262.144 tokens y KV en int8; el paquete completo ocupa 81,74 GiB en disco.
- RAM del sistema: 42,67 GiB en el benchmark, por lo que se recomienda un minimo de 64 GB de RAM DDR4.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como la RTX 5060 Ti de 16 GB usada en las mediciones. No hay datos para A100, H100 ni RTX 4090, y el requisito de sm_120 excluye arquitecturas anteriores.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB segun el benchmark, con 13,93 GiB de VRAM y reserva de 1.024 MiB configurada.
- Opciones de despliegue: servidor Basalt (`basalt-inference serve`) con alias, `--max-context 262144`, `--kv int8`, `--vision dynamic` y `--vram-reserve-mib 1024`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: prefill de 426,1 tokens por segundo y decodificacion de 46,5 tokens por segundo con contexto de 262.144 tokens en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt | no disponible (MoE) | 262.144 | 46,5 t/s decodificacion, 426,1 t/s prefill (RTX 5060 Ti 16 GB) | qwen-community-license-1.0 | Basalt (3,8 bpw) |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF-RCO-3.8bpw | no disponible | no disponible | no disponible | qwen-community-license-1.0 | GGUF (3,8 bpw) |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible | no disponible | no disponible | no disponible | Basalt |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | safetensors (presumible, no confirmado) |

La comparativa se limita a los modelos citados en la model card; no hay datos de parametros ni de calidad para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias
- Requisito de hardware muy restrictivo: solo funciona en NVIDIA Blackwell (sm_120) con Basalt 0.6.0 o superior; no es ejecutable en GPUs anteriores ni en motores estandar como llama.cpp o vLLM.
- Cuantizacion agresiva de 3,8 bits por peso: es previsible una perdida de calidad frente al modelo base, aunque no se han publicado evaluaciones que la cuantifiquen.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni evaluaciones de vision, por lo que no se puede verificar el rendimiento real en tareas.
- Idiomas no documentados: la ficha no indica que idiomas soporta el modelo.
- Licencia: qwen-community-license-1.0, etiquetada como "other" en metadatos; conviene revisar los terminos del fichero LICENSE antes de uso comercial, ya que la licencia comunitaria de Qwen suele incluir condiciones y restricciones especificas.
- Riesgo de alucinacion: no hay evaluaciones publicadas que lo midan; como cualquier modelo generativo, requiere validacion en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, sin historial de mantenimiento ni issues.
- Dependencia de secciones copiadas de otro repositorio (vision, tokenizador, drafter MTP): un cambio o retirada en jesdga/Qwen3.8-Flash-Next-Basalt afectaria a la reproducibilidad del empaquetado.
- El benchmark se midio con una unica configuracion y un unico hardware; no hay datos de latencia en otros contextos ni con vision activa de forma intensiva.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/geoffsym/bottlecapai_ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt
- Modelo base GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF-RCO-3.8bpw
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentacion de Qwen3.8 Flash Next en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
