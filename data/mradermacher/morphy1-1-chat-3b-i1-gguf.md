# mradermacher/Morphy1.1-Chat-3B-i1-GGUF

## Resumen

Morphy1.1-Chat-3B-i1-GGUF es una redistribucion en formato GGUF del modelo Morphy1.1-Chat-3B, publicado por el usuario mradermacher en Hugging Face. El modelo original lo desarrolla moolvylabs y este repositorio se limita a ofrecer cuantizaciones de tipo imatrix/weighted generadas con llama.cpp, orientadas a la ejecucion local en CPU y GPU de consumo. No se trata, por tanto, de un modelo nuevo, sino de un empaquetado optimizado para inferencia eficiente.

La informacion disponible sobre el modelo base es muy escasa. La model card del repositorio no incluye descripcion del modelo, arquitectura, datos de entrenamiento, licencia ni idiomas soportados; unicamente lista el conjunto de cuantizaciones generadas (desde IQ1_S hasta Q6_K, pasando por Q4_K_M, Q5_K_M, etc.). El unico dato cuantitativo real es el recuento de parametros en safetensors, que asciende a 1.680.588, una cifra que no concuerda con el sufijo "3B" del nombre y que probablemente corresponde a un tensor concreto o a un conteo parcial, no al total del modelo.

Por todo ello, esta ficha debe leerse como una descripcion del artefacto de cuantizacion y de sus opciones de despliegue, no como una evaluacion tecnica del modelo subyacente. Cualquier dato sobre capacidades, benchmarks o entrenamiento debe considerarse no disponible hasta que el autor original publique documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.680.588 (segun safetensors; incoherente con el sufijo "3B" del nombre) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp; el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Morphy1.1-Chat-3B. La model card del repositorio GGUF no describe si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante, ni tampoco aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: se han generado cuantizaciones de tipo weighted/imatrix con llama.cpp, lo que implica el uso de una matriz de importancia (imatrix) calculada sobre un corpus de calibracion para mejorar la calidad de los formatos de baja precision (especialmente los de la familia IQ). El repositorio incluye tanto cuantizaciones K-quant clasicas como cuantizaciones IQ, y omite el componente mmproj (skip_mmproj), lo que sugiere que no se ha empaquetado un proyector multimodal en estas versiones.

## Capacidades

- Generacion de texto conversacional: el sufijo "Chat" del nombre indica que el modelo base esta ajustado para dialogo multi-turno, aunque no se detallan las caracteristicas concretas del ajuste.
- Razonamiento y codigo: no disponible; no hay documentacion que confirme capacidades especificas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la ausencia de mmproj en el repositorio descarta el soporte multimodal en estas cuantizaciones.

## Casos de uso

- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM o en CPU con llama.cpp, lo que facilita pruebas de prototipos sin infraestructura dedicada.
- Experimentacion con cuantizaciones de baja precision: la disponibilidad de formatos IQ1_S, IQ2_XXS e IQ3_XXS permite estudiar la degradacion de calidad frente al modelo original en entornos con memoria muy limitada.
- Chatbot de escritorio offline: integrable en aplicaciones tipo Ollama o LM Studio para asistentes conversacionales que no requieran conexion a Internet ni enviar datos a terceros.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de imatrix frente a K-quants clasicos sobre un mismo modelo base.
- Fine-tuning ligero o adaptadores sobre el modelo base: el repositorio original en safetensors (moolvylabs/Morphy1.1-Chat-3B) sirve como punto de partida, mientras que estas cuantizaciones permiten validar rapidamente el comportamiento tras el ajuste.
- Generacion de texto en pipelines de CI/CD o scripts: al ser un GGUF ejecutable con llama.cpp, puede embeberse en herramientas de linea de comandos para tareas de resumen o transformacion de texto sin dependencias de servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se conoce el numero real de parametros del modelo base. Para un modelo denso de ~3B, las cuantizaciones Q4_K_M ocuparian aproximadamente 1,8-2,2 GB y las Q6_K en torno a 2,5-3 GB; las IQ1/IQ2 quedarian por debajo de 1,5 GB. Estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: para un modelo de ~3B, una RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) son suficientes con margen amplio; tambien cabria en GPUs de 8 GB usando Q4_K_M o inferiores.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs con 6-8 GB o mas, aunque la cifra exacta depende del modelo base real.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. vLLM y TGI no son las opciones naturales para este formato, aunque vLLM soporta GGUF de forma experimental.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de forma fiable porque no se dispone de informacion sobre el modelo base (arquitectura, tamano real, contexto, licencia ni rendimiento). Cualquier comparacion seria especulativa.

## Limitaciones y advertencias

- Falta total de documentacion: la model card no describe el modelo base, su licencia ni sus condiciones de uso, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el repositorio original moolvylabs/Morphy1.1-Chat-3B antes de cualquier despliegue.
- Incoherencia en el recuento de parametros: el dato de safetensors (1.680.588) no cuadra con el sufijo "3B" del nombre, por lo que no debe tomarse como el tamano real del modelo.
- Riesgo de alucinacion: desconocido, pero inherente a cualquier modelo de lenguaje; sin benchmarks ni evaluaciones publicadas no es posible cuantificarlo.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS): pueden degradar notablemente la calidad y la coherencia del modelo; no se recomiendan para uso en produccion.
- Sin soporte multimodal: el repositorio omite el componente mmproj, por lo que estas cuantizaciones no incluyen vision ni audio aunque el modelo base los tuviera.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Morphy1.1-Chat-3B-i1-GGUF
- Modelo base: https://huggingface.co/moolvylabs/Morphy1.1-Chat-3B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
