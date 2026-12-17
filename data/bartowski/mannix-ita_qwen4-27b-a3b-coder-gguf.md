# bartowski/ManniX-ITA_Qwen4-27B-A3B-Coder-GGUF

## Resumen

ManniX-ITA_Qwen4-27B-A3B-Coder-GGUF es la coleccion de cuantizaciones en formato GGUF, generada por bartowski, del modelo Qwen4-27B-A3B-Coder publicado por ManniX-ITA. Se trata de un modelo vision-language de tipo chat derivado de Qwen4-35B-A3B al que se le han eliminado (podado) una cuarta parte de sus expertos enrutados, con el objetivo de especializarlo en uso de herramientas de forma agentica y generacion de codigo sin perder la comprension de imagenes. Mantiene los modos de chat con y sin razonamiento del modelo base.

El modelo es de arquitectura MoE (Mixture of Experts) con 49B parametros en el checkpoint fuente (27B-A3B en la nomenclatura del modelo base), y esta pensado para despliegues locales o en servidores propios mediante llama.cpp y herramientas compatibles con GGUF. La relevancia de esta publicacion radica en que ofrece cuantizaciones imatrix listas para consumir, incluida la opcion de decodificacion especulativa mediante MTP (Multi-Token Prediction), lo que reduce la huella de memoria y acelera la inferencia en hardware de consumo.

La licencia es Apache 2.0, lo que facilita el uso comercial, y los idiomas declarados son ingles y chino. No obstante, la informacion disponible sobre datos de entrenamiento, contexto y benchmarks es muy limitada, por lo que conviene tratar las cifras no confirmadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, con poda de un cuarto de expertos enrutados |
| Parametros totales | 49B en checkpoint fuente; 48.116.926.336 parametros segun metadatos del Hub |
| Parametros activos | No disponible (nomenclatura A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, IQ4_NL, Q4_0, IQ4_XS, Q3_K_L, IQ3_M, Q3_K_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, release b13311 para la cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4. La variante publicada por ManniX-ITA aplica una poda de expertos (expert pruning) que elimina aproximadamente un cuarto de los expertos enrutados, dando lugar a un checkpoint de 49B parametros. Se conserva la capacidad de comprension de imagenes (pipeline image-text-to-text) y los modos de chat con razonamiento y sin razonamiento del modelo original.

La cuantizacion GGUF ha sido realizada por bartowski con llama.cpp (release b13311) usando imatrix, lo que mejora la calidad de las cuantizaciones de baja precision. El modelo soporta decodificacion especulativa mediante MTP (Multi-Token Prediction), una tecnica que permite predecir varios tokens por paso y acelerar la generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con modo thinking y modo non-thinking (etiquetas think del modelo base).
- Generacion y asistencia de codigo, con enfasis en coding agentico.
- Uso de herramientas y function calling, orientado a flujos agenticos.
- Comprension de imagenes (vision-language) mediante el archivo mmproj correspondiente.
- Razonamiento multi-paso para tareas de agente.
- Decodificacion especulativa (MTP) para acelerar la inferencia.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede generar y completar codigo en ingles y chino, y su enfasis en coding agentico lo hace adecuado para integrarse en extensiones de editor que requieren sugerencias contextuales y llamadas a herramientas.
- Agente de automatizacion de tareas de desarrollo: gracias al soporte de tool calling y razonamiento multi-paso, puede encadenar acciones como ejecutar pruebas, leer archivos o consultar APIs dentro de un pipeline de CI/CD.
- Atencion al cliente tecnica multilingue: con soporte de ingles y chino y modo conversacional, puede gestionar consultas tecnicas multi-turno; la longitud de contexto no esta confirmada, por lo que conviene validarla antes de desplegar.
- Analisis de capturas y diagramas: al ser un modelo image-text-to-text, puede interpretar imagenes de interfaz, diagramas de arquitectura o capturas de errores para ayudar en tareas de soporte y documentacion.
- Generacion de documentacion tecnica: puede redactar documentacion a partir de codigo y comentarios, aprovechando su entrenamiento orientado a coding.
- Prototipado local en estaciones de trabajo: las cuantizaciones Q4_K_M (31,38 GB) e IQ4_XS (27,39 GB) permiten ejecutar el modelo en equipos con 32-48 GB de RAM/VRAM, facilitando pruebas sin depender de la nube.
- Revision de codigo asistida: el modo thinking permite razonar sobre fragmentos de codigo y detectar problemas antes de proponer cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: bf16 ~96,28 GB; Q8_0 ~51,52 GB; Q6_K ~46,48 GB; Q5_K_M ~36,01 GB; Q4_K_M ~31,38 GB; IQ4_XS ~27,39 GB; Q3_K_M ~25,60 GB.
- GPU recomendadas: no disponible de forma explicita; por tamano, las cuantizaciones Q4 y Q5 encajan en GPUs de 32-48 GB (por ejemplo, A6000, A100 40GB) y las Q3 en GPUs de 24 GB con margen ajustado.
- Cabe en GPU de consumo: las cuantizaciones Q4_K_S (30,87 GB) e inferiores pueden ejecutarse en configuraciones con 32 GB de VRAM o en GPUs de 24 GB con offload parcial a RAM del sistema; no se garantiza en 24 GB sin offload.
- Opciones de despliegue: llama.cpp (release b13311 o superior), Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible; el soporte de MTP puede mejorar el throughput, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ManniX-ITA_Qwen4-27B-A3B-Coder-GGUF | 49B (checkpoint fuente) | No disponible | Apache 2.0 | GGUF | Vision-language, MoE podado, coding agentico |
| Qwen4-35B-A3B (modelo base) | ~35B | No disponible | No disponible | No disponible | Modelo original sin poda de expertos |
| ManniX-ITA/Qwen4-27B-A3B-Coder | 49B | No disponible | Apache 2.0 | No disponible | Checkpoint fuente sin cuantizar |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La poda de un cuarto de los expertos puede degradar capacidades respecto al modelo base Qwen4-35B-A3B; no hay benchmarks publicados que cuantifiquen la perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta disponible, lo que dificulta planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar la licencia del modelo original antes de uso comercial.
- El modelo esta etiquetado como derivado de IA generada en su descripcion; la calidad de la poda y del ajuste no esta documentada.
- El tamano del repositorio (829,4 GB) refleja multiples cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/bartowski/ManniX-ITA_Qwen4-27B-A3B-Coder-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13311: https://github.com/ggml-org/llama.cpp/releases/tag/b13311
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
