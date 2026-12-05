# amd/Laguna-S-2.1_gpuep_1.0_gpu_128

## Resumen

Laguna-S-2.1_gpuep_1.0_gpu_128 es una version cuantizada y empaquetada del modelo base poolside/Laguna-S-2.1, publicada por AMD para su despliegue optimizado sobre hardware AMD Ryzen AI. El modelo original lo desarrolla Poolside, y esta variante ha sido generada con la herramienta Olive Mobius Builder, transformando los pesos originales a un formato ONNX compatible con onnxruntime-genai. La etiqueta "moe" en los metadatos y la estrategia de cuantizacion por expertos (QMoE) confirman que el modelo base emplea una arquitectura de mezcla de expertos (MoE).

La relevancia de esta publicacion es fundamentalmente de despliegue: no se trata de un modelo nuevo, sino de un artefacto de inferencia optimizado para ejecutarse en la plataforma de PC con IA de AMD. El paquete aplica cuantizacion INT4 con grupo de 128 sobre el decodificador de texto, expertos compartidos y cabeza LM, manteniendo activaciones en FP16. El repositorio ocupa 123,9 GB, lo que refleja el peso de un modelo MoE de gran tamano cuantizado a 4 bits.

La informacion publicada es escasa en cuanto a parametros exactos, longitud de contexto y datos de entrenamiento; la model card se centra casi exclusivamente en la estrategia de cuantizacion y la licencia. Esta ficha recoge lo disponible y marca explicitamente como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun etiquetas del modelo; decodificador de texto unicamente |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con grupo de 128 (RTN) en decodificador, expertos compartidos y cabeza LM; expertos MoE en QMoE INT4 con block size 128; activaciones FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (modelo base); modificaciones de AMD bajo licencia MIT |
| Formato de pesos | ONNX (onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo base Laguna-S-2.1 de Poolside emplea una arquitectura de mezcla de expertos, tal como indican las etiquetas del repositorio y la estrategia de cuantizacion diferenciada por componentes (expertos MoE frente a expertos compartidos). Esta variante de AMD no modifica la arquitectura, sino que transforma los pesos a ONNX y los cuantiza: el decodificador de texto usa cuantizacion RTN con grupo de 128 e INT4, los expertos MoE usan QMoE INT4 con block size 128, los expertos compartidos usan INT4 MatMulNBits y la cabeza LM aplica RTN con grupo de 128, INT4 MatMulNBits simetrico y accuracy_level 4. No hay componentes de vision ni de embedding, por lo que es un decodificador puramente de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La model card de esta variante no documenta innovaciones tecnicas del modelo original mas alla de la propia optimizacion de despliegue. La etiqueta "hip-ep" sugiere soporte de paralelismo de expertos sobre HIP, el stack de computo de AMD, lo que apunta a un diseno orientado a repartir expertos entre GPUs o unidades de computo en hardware AMD.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun la etiqueta de pipeline text-generation.
- Razonamiento y generacion de codigo: el modelo base procede de Poolside, un laboratorio orientado a modelos para ingenieria de software, aunque esta variante no documenta benchmarks especificos.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas; el paquete es exclusivamente de texto.

## Casos de uso

- Inferencia local en PC con Ryzen AI: el paquete ONNX esta disenado para ejecutarse con onnxruntime-genai sobre hardware AMD Ryzen AI, lo que permite desplegar un modelo MoE cuantizado en equipos de sobremesa y portatiles con NPU/GPU integrada de AMD.
- Asistencia de programacion en el puesto de trabajo: dado el origen Poolside del modelo base, puede emplearse para autocompletado y explicacion de codigo en entornos de desarrollo locales, manteniendo los datos en el dispositivo.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno en ingles, aunque la longitud de contexto no esta documentada y debe validarse empiricamente.
- Evaluacion de despliegue en produccion sobre stack AMD: util para equipos que quieran medir el rendimiento real de un MoE INT4 con onnxruntime-genai antes de comprometerse con hardware AMD.
- Generacion de texto por lotes en entornos con restricciones de conectividad: al ser un paquete local, permite procesar texto sin depender de APIs externas.
- Investigacion sobre cuantizacion MoE: la combinacion de QMoE INT4 para expertos y MatMulNBits para componentes compartidos sirve como referencia para estudiar el impacto de la cuantizacion por bloques en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 123,9 GB en INT4, por lo que la inferencia requiere un dispositivo con capacidad de memoria cercana o superior a esa cifra si se carga el modelo completo; el reparto de expertos (hip-ep) puede reducir el requisito por dispositivo.
- GPU recomendadas: hardware AMD con soporte Ryzen AI; no se documentan modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio supera la memoria de las GPU de consumo habituales, aunque el particionado de expertos podria permitir despliegues distribuidos.
- Opciones de despliegue: onnxruntime-genai es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Laguna-S-2.1_gpuep_1.0_gpu_128 (este) | no disponible (MoE) | no disponible | OpenMDW 1.1 / MIT (modificaciones) | ONNX INT4 | Optimizado para Ryzen AI |
| poolside/Laguna-S-2.1 | no disponible (MoE) | no disponible | OpenMDW 1.1 | safetensors (presumible) | Modelo base sin cuantizar |
| Otros MoE cuantizados para PC | no disponible | no disponible | variable | ONNX / GGUF | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles y no se documenta la longitud de contexto, lo que obliga a validarla antes de usos con documentos largos.
- Restricciones de licencia: el modelo base esta bajo OpenMDW 1.1, cuyos terminos deben consultarse en la model card original; las modificaciones de AMD se distribuyen bajo MIT. El uso comercial esta sujeto a la licencia del modelo base.
- Caveats de produccion: la cuantizacion INT4 puede degradar la precision respecto al modelo original; no hay benchmarks publicados que cuantifiquen esa perdida. El paquete esta atado al stack onnxruntime-genai y al hardware AMD Ryzen AI, lo que limita la portabilidad.
- El repositorio no incluye componentes de vision ni de embedding, por lo que no sirve para tareas multimodales ni de recuperacion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/amd/Laguna-S-2.1_gpuep_1.0_gpu_128
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
- Licencia OpenMDW 1.1 (referencia en la model card del modelo base): https://huggingface.co/poolside/Laguna-S-2.1
- onnxruntime-genai: no se proporciona enlace en la informacion disponible
- Olive Mobius Builder: no se proporciona enlace en la informacion disponible
