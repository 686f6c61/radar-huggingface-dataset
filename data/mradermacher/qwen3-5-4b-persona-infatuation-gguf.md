# mradermacher/Qwen3.5-4B-Persona-Infatuation-GGUF

## Resumen

Qwen3.5-4B-Persona-Infatuation es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) derivado de la familia Qwen3.5, publicado por el usuario drjoshcsimmons y cuantizado a formato GGUF por mradermacher. Se trata de un ajuste fino orientado a la investigacion en interpretabilidad mecanica, concretamente al estudio de "neuronas de persona" y tecnicas de steering (direccionamiento de activaciones). El modelo esta etiquetado con las categorias persona-neurons, mechanistic-interpretability y steering, lo que indica que su proposito principal es servir como objeto de estudio para analizar como se representan rasgos de personalidad en el espacio latente de un transformer.

El repositorio que nos ocupa no contiene los pesos originales en safetensors, sino una coleccion de cuantizaciones estaticas en formato GGUF generadas por mradermacher, un conocido cuantizador de la comunidad. El modelo base es drjoshcsimmons/Qwen3.5-4B-Persona-Infatuation, del cual no se proporcionan detalles adicionales sobre el proceso de entrenamiento o los datos utilizados. La relevancia actual del modelo radica en su utilidad para investigadores que trabajan en interpretabilidad y control de comportamiento en modelos pequenos, donde las tecnicas de steering y el analisis de neuronas son mas tractables computacionalmente.

El modelo esta disenado para uso conversacional en ingles, segun la etiqueta de idioma de la model card. Su tamano compacto (4,2 mil millones de parametros) lo hace accesible para experimentacion en hardware de consumo, lo que resulta adecuado para el tipo de investigacion al que esta orientado. No obstante, la informacion disponible sobre arquitectura interna, contexto, datos de entrenamiento y licencia es muy limitada, lo que restringe la evaluacion completa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5, un transformer decoder-only, aunque no se proporcionan detalles especificos sobre el numero de capas, dimensiones ocultas, mecanismo de atencion o si incorpora innovaciones como atencion lineal o decodificacion especulativa. El modelo base drjoshcsimmons/Qwen3.5-4B-Persona-Infatuation parece ser un ajuste fino del Qwen3.5-4B estandar, orientado a inducir un comportamiento de "persona" concreto (etiquetado como "Infatuation", es decir, enamoramiento o admiracion) mediante tecnicas de steering o modificacion de neuronas de persona.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas "persona-neurons" y "steering" sugieren que el ajuste se realizo identificando y modificando neuronas especificas asociadas a un rasgo de personalidad, en lugar de un fine-tuning convencional sobre un corpus de conversaciones. Esta aproximacion es caracteristica de la investigacion en interpretabilidad mecanica, donde se busca controlar el comportamiento del modelo mediante la manipulacion directa de activaciones internas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con un sesgo de personalidad inducido hacia la "infatuacion" (enamoramiento o admiracion) segun el nombre del modelo.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base Qwen3.5-4B, aunque no se documentan capacidades especificas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma de la model card.
- Capacidades especiales: el modelo esta disenado como objeto de estudio para interpretabilidad mecanica y steering, no como un asistente de proposito general.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo sirve para analizar como se codifican rasgos de personalidad en las activaciones internas de un transformer de 4,2 mil millones de parametros, permitiendo experimentos reproducibles en hardware asequible.
- Experimentos de steering de activaciones: los investigadores pueden manipular las neuronas de persona identificadas para inducir o suprimir el rasgo de "infatuacion" y medir el efecto en la generacion, usando las cuantizaciones Q4_K_M o Q5_K_M para iterar rapidamente.
- Estudio de sesgos inducidos: al ser un modelo con una personalidad artificialmente inducida, resulta util para estudiar como los ajustes de steering afectan a la coherencia, la veracidad y la seguridad de las respuestas.
- Docencia y divulgacion: su tamano compacto (2,7-3,2 GB en cuantizaciones Q4/Q5) permite ejecutarlo en portatiles con GPU de consumo, lo que facilita demostraciones practicas de tecnicas de interpretabilidad en cursos y talleres.
- Pruebas de pipelines de cuantizacion: las 12 variantes GGUF publicadas permiten evaluar el impacto de la cuantizacion en el comportamiento inducido por steering, comparando fidelidad del rasgo entre Q2_K y Q8_0.
- Desarrollo de herramientas de analisis de activaciones: el modelo puede integrarse en frameworks de interpretabilidad (por ejemplo, TransformerLens o nnsight) para extraer y visualizar activaciones de neuronas concretas durante la inferencia.
- Generacion de dialogos con tono afectivo controlado: en entornos de investigacion sobre modelos conversacionales con matiz emocional, el modelo permite explorar respuestas con un sesgo afectivo concreto y medir su consistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K), 2,7-2,8 GB (Q4_K_S, IQ4_XS, Q4_K_M), 3,1-3,2 GB (Q5_K_S, Q5_K_M), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), sin contar el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor comodidad y velocidad.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4-8 GB de VRAM puede ejecutar las cuantizaciones Q4 y Q5; las variantes Q8_0 y f16 requieren 6-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, aunque el repositorio GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Persona-Infatuation (este) | 4,2 B | no disponible | no disponible | GGUF | Ajuste fino orientado a interpretabilidad y steering |
| Qwen3.5-4B (base) | 4,2 B | no disponible | no disponible | safetensors, GGUF | Modelo generalista del que deriva; sin sesgo de persona inducido |
| Gemma 3 4B | 4 B | no disponible | Gemma license | safetensors, GGUF | Alternativa generalista de tamano similar, sin enfoque de interpretabilidad |
| Llama 3.2 3B | 3,2 B | 128k | Llama 3.2 license | safetensors, GGUF | Alternativa generalista algo menor, con contexto documentado |

La comparacion con alternativas generalistas es limitada porque este modelo no compite en rendimiento general, sino que es una herramienta de investigacion. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con los modelos citados.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo incorpora deliberadamente un sesgo de personalidad ("infatuacion") inducido mediante steering, lo que puede producir respuestas excesivamente afectivas, aduladoras o poco objetivas.
- Riesgo de alucinacion: como cualquier modelo de 4,2 mil millones de parametros, presenta riesgo de alucinacion; el ajuste de persona puede agravar este riesgo al priorizar la coherencia del rasgo sobre la veracidad.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente para ingles y no se documenta la longitud de contexto, por lo que no se recomienda su uso en otros idiomas ni en tareas que requieran ventanas largas sin validacion previa.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir permiso para uso comercial; es necesario contactar con el autor del modelo base para aclarar los terminos.
- Caveat para produccion: el modelo esta orientado a investigacion en interpretabilidad, no a despliegues de produccion; su comportamiento inducido puede ser inestable y no se han publicado evaluaciones de seguridad o robustez.
- Trazabilidad limitada: al ser una cuantizacion de un modelo base con documentacion escasa, no se puede verificar el proceso de entrenamiento ni la composicion de los datos originales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-Persona-Infatuation-GGUF
- Modelo base: https://huggingface.co/drjoshcsimmons/Qwen3.5-4B-Persona-Infatuation
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-Persona-Infatuation-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen3.5-4B-Persona-Infatuation-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
