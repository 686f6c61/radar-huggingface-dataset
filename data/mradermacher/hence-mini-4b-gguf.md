# mradermacher/hence-mini-4b-GGUF

## Resumen

hence-mini-4b es un modelo de lenguaje de aproximadamente 4.326 millones de parametros (4,3B) desarrollado por ColineApp y publicado bajo licencia Apache 2.0. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher a partir del modelo base original, orientada a su uso en entornos de inferencia local y despliegue con llama.cpp y herramientas compatibles. El modelo esta especializado en tareas de autocompletado de codigo, completado de lineas y edicion de siguiente paso (next-edit), asi como en relleno en el medio (fill-in-the-middle), lo que lo hace adecuado para integrarse en asistentes de programacion tipo IDE.

La relevancia de este modelo reside en su tamano compacto combinado con una especializacion clara en tareas de asistencia a la programacion, lo que permite ejecutarlo en hardware de consumo con cuantizaciones de 4 bits que ocupan entre 2,7 y 2,9 GB. Al estar licenciado bajo Apache 2.0, puede utilizarse en entornos comerciales sin restricciones adicionales, algo poco habitual en modelos especializados en codigo.

Esta ficha se centra en la version GGUF publicada por mradermacher, que incluye un conjunto de cuantizaciones estaticas que van desde Q2_K hasta f16, ademas de un componente multimodal (mmproj) que sugiere capacidades de procesamiento de imagenes en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, segun tags de transformers) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ColineApp/hence-mini-4b en la informacion proporcionada. Los tags indican que se trata de un modelo compatible con la libreria transformers y que el repositorio GGUF incluye un componente multimodal (mmproj), lo que sugiere que el modelo base incorpora capacidades de vision. El tamano de 4,3B parametros y la presencia de cuantizaciones de hasta 2,1 GB (Q2_K) confirman que se trata de un modelo compacto disenado para inferencia eficiente.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La especializacion del modelo en tareas de autocompletado, next-edit y fill-in-the-middle sugiere un entrenamiento orientado a tareas de codigo y edicion, pero no se detallan los metodos concretos empleados por ColineApp.

## Capacidades

- Autocompletado de codigo en linea (code completion), orientado a su integracion en editores e IDEs.
- Edicion de siguiente paso (next-edit), que permite sugerir modificaciones sobre codigo existente.
- Relleno en el medio (fill-in-the-middle), util para completar fragmentos de codigo entre un prefijo y un sufijo dados.
- Procesamiento multimodal: la presencia de archivos mmproj en el repositorio GGUF indica soporte de entrada de imagenes en el modelo base.
- Generacion de texto conversacional (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue como servicio.
- Soporte para MLX (tag mlx), lo que permite su uso en hardware Apple Silicon.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Autocompletado en IDE: el modelo puede integrarse en editores como VS Code o Neovim mediante servidores de lenguaje para sugerir lineas y bloques de codigo mientras el desarrollador escribe, aprovechando su especializacion en code completion y su baja latencia en cuantizaciones Q4.
- Edicion asistida de codigo: la capacidad next-edit permite sugerir modificaciones coherentes sobre codigo existente, util en herramientas de refactorizacion automatica o asistentes de revision de codigo.
- Relleno de plantillas y scaffolding: la funcionalidad fill-in-the-middle permite completar fragmentos de codigo entre un contexto inicial y final, adecuado para generar tests, configuraciones o fragmentos de boilerplate.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M de 2,9 GB, el modelo puede ejecutarse en GPUs de consumo como RTX 3060 o superiores, permitiendo asistentes de codigo sin conexion y sin enviar codigo a servicios externos.
- Integracion en pipelines de CI/CD: mediante su compatibilidad con endpoints, puede desplegarse como servicio interno para tareas de generacion de codigo, documentacion o revision automatizada en flujos de integracion continua.
- Prototipado rapido en Apple Silicon: el soporte MLX permite ejecutar el modelo en Macs con chip M1/M2/M3 para experimentacion y desarrollo local de asistentes de programacion.
- Analisis de capturas de pantalla y diagramas: el componente multimodal (mmproj) permite procesar imagenes, lo que habilita casos como interpretar diagramas de arquitectura o capturas de errores para generar codigo o explicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K), 2,7-2,9 GB (Q4_K_S / Q4_K_M), 3,3 GB (Q5_K_M), 3,7 GB (Q6_K), 4,7 GB (Q8_0) y 8,8 GB (f16). El componente mmproj anade 0,5-0,8 GB si se usa la funcionalidad multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090; en el ambito profesional, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y Q5; las cuantizaciones Q2 y Q3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de endpoints. El modelo base (safetensors) puede desplegarse con vLLM o TGI si se dispone de la version sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hence-mini-4b (este) | 4,3B | no disponible | Apache 2.0 | GGUF, safetensors, MLX |
| Modelos de codigo de ~3-7B (genericos) | 3-7B | no disponible | variable | variable |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos concretos de la misma categoria, ya que no se han publicado benchmarks ni especificaciones detalladas del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- No se dispone de informacion sobre sesgos conocidos del modelo base; como todo modelo de lenguaje, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de generacion de codigo donde puede producir APIs o funciones inexistentes.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, se recomienda verificar las condiciones del modelo base original (ColineApp/hence-mini-4b) y de los datos de entrenamiento.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la calidad de las completaciones; se recomienda Q4_K_M o superior para uso en produccion.
- No se han publicado resultados de benchmarks que permitan validar su rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hence-mini-4b-GGUF
- Modelo base: https://huggingface.co/ColineApp/hence-mini-4b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#hence-mini-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
