# halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF es una cuantizacion GGUF publicada por el usuario halfbit a partir de un modelo derivado de la familia Qwen4, concretamente una variante MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El modelo original ha sido sometido a un proceso de "abliteration" (eliminacion de los mecanismos de rechazo aprendidos por alineamiento) y posteriormente fusionado mediante LoRA con el adaptador omp-v3 de wolfiesch, orientado a tareas de agente de codigo. Sobre esa mezcla se aplican las tecnicas de cuantizacion GSQ y RCO, que dan nombre al repositorio.

El interes de esta ficha radica en que combina tres transformaciones encadenadas sobre un modelo base: abliteration, merge de LoRA y cuantizacion agresiva con metodos no estandar. El resultado es un artefacto de 16,1 GB en formato GGUF, pensado para inferencia local con llama.cpp y derivados, con licencia Apache 2.0 pero con acceso restringido (gated) en Hugging Face. No se dispone de informacion publica sobre los detalles del dataset de entrenamiento, la longitud de contexto efectiva ni los idiomas soportados mas alla de lo que se deduce del modelo base.

La relevancia de este lanzamiento es limitada y muy nicho: se trata de un artefacto comunitario con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util unicamente para quienes ya trabajan con la familia Qwen4 MoE en local y quieren una variante sin filtros de rechazo para tareas de generacion de codigo en pipelines de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen4 |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con metodos GSQ y RCO (variantes no estandar; no se especifican bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 16,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen4 en su variante MoE de 35B totales con 3B activos, lo que implica un enrutador que selecciona un subconjunto de expertos por token para mantener el coste computacional de inferencia proximo al de un modelo denso de 3B. Sobre esa arquitectura se han aplicado, en cadena, tres procesos documentados solo parcialmente en los tags del repositorio: primero una abliteration que elimina las direcciones de activacion asociadas al rechazo; despues una fusion LoRA con el adaptador omp-v3 de wolfiesch, orientado a tareas de agente de codigo; y finalmente una cuantizacion GGUF mediante los metodos GSQ y RCO, referenciados con dos identificadores arXiv (2604.18556 y 2605.00649) que no se han podido verificar en la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica destacable, en la medida en que puede atribuirse a este artefacto, es la aplicacion combinada de GSQ y RCO sobre un modelo ya modificado por abliteration y merge LoRA, lo que sugiere una busqueda de cuantizaciones de baja precision que preserven el comportamiento del adaptador de codigo. Cualquier detalle adicional sobre estas tecnicas debe consultarse en los papers referenciados, no disponibles aqui.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable con llama.cpp y compatible con Ollama y otros runners GGUF.
- Razonamiento y generacion de codigo, potenciados por el adaptador omp-v3 fusionado, orientado a tareas de agente de programacion.
- Comportamiento sin filtros de rechazo gracias a la abliteration, lo que permite responder a peticiones que el modelo base rechazaria.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; depende de las capacidades del Qwen4 base.
- Razonamiento multi-paso y uso como agente: inferido del tag coding-agent, no verificado con benchmarks.
- Capacidades multilingues: no disponibles; no se documentan los idiomas cubiertos.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es unicamente text-generation.

## Casos de uso

- Generacion de codigo en local sin censura: el modelo puede completar funciones, refactorizar y explicar codigo sin los rechazos tipicos del modelo alineado, util en entornos de desarrollo donde se trabaja con codigo sensible o de seguridad ofensiva.
- Agente de codigo en pipelines de CI/CD: el adaptador omp-v3 esta disenado para tareas de agente, por lo que puede integrarse en flujos que generan parches, revisan diffs o resuelven issues de forma automatizada.
- Asistente de programacion en estaciones de trabajo sin GPU de datacenter: con 16,1 GB en GGUF y 3B activos por token, es viable en GPUs de consumo con suficiente VRAM, lo que permite desplegarlo en portatiles o equipos de escritorio.
- Experimentacion en investigacion sobre alineamiento: la variante abliterated sirve para estudiar como la eliminacion de direcciones de rechazo afecta a la calidad del codigo generado y a la coherencia en tareas largas.
- Generacion de pruebas unitarias y documentacion tecnica: el modelo puede producir tests y docstrings a partir de firmas de funciones, aprovechando su orientacion a codigo.
- Prototipado de agentes multi-herramienta: combinado con un orquestador que exponga herramientas via function calling, puede encadenar pasos de busqueda, edicion y verificacion en tareas de refactorizacion.
- Fine-tuning posterior sobre dominios especificos: al estar en Apache 2.0 y en formato GGUF, puede servir como base para destilacion o para experimentos de cuantizacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones del adaptador omp-v3, y no se han encontrado comparaciones con el modelo base sin abliterar.

## Requisitos de hardware

- VRAM estimada: al menos 16-18 GB para cargar el archivo GGUF de 16,1 GB completo en memoria; con offload parcial a RAM puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 Super (16 GB, al limite), A100 40 GB, H100 80 GB para despliegues con contexto largo o batch.
- GPU de consumo: cabe en RTX 4090 y, con cuantizaciones mas agresivas no incluidas en este repo, en GPUs de 12-16 GB; en 8 GB requeriria offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runner compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion a safetensors.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos, se espera un throughput notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Gated |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | no disponible |
| wolfiesch/Qwen4-35B-A3B-omp-v3-lora (adaptador) | LoRA sobre 35B-A3B | no disponible | no disponible | LoRA | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino, sesgado o inseguro sin las salvaguardas del modelo original; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion en tareas de codigo y razonamiento, agravado por la cuantizacion GSQ/RCO y por la fusion LoRA, sin benchmarks que cuantifiquen la degradacion.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva tras la cuantizacion, lo que impide garantizar comportamiento en contextos largos.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar su uso en entornos automatizados.
- Aunque la licencia declarada es Apache 2.0, las condiciones de los modelos base y del adaptador LoRA no se detallan; conviene verificar la compatibilidad antes de uso comercial.
- Artefacto comunitario sin descargas ni validacion externa: no hay garantia de que el merge y la cuantizacion se hayan realizado correctamente.
- No hay soporte confirmado de tool calling ni de agentes multi-paso; el tag coding-agent es una etiqueta del autor, no una capacidad verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Modelo base (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Adaptador LoRA omp-v3: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Paper GSQ (referenciado en tags): https://arxiv.org/abs/2604.18556
- Paper RCO (referenciado en tags): https://arxiv.org/abs/2605.00649
