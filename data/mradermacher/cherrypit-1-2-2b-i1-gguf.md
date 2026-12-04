# mradermacher/CherryPit-1.2-2B-i1-GGUF

## Resumen

CherryPit-1.2-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo CherryPit-1.2-2B, publicado por el usuario mradermacher. El modelo original, desarrollado por DRUPEs, es un modelo de lenguaje pequeno de aproximadamente 2.500 millones de parametros (2.516.756.480 exactos segun los pesos en safetensors) orientado a tareas de codigo, desarrollo web, matematicas, razonamiento y tool calling, con enfasis en su uso en dispositivos locales (on-device). Esta ficha se centra en la version cuantizada que facilita su despliegue en hardware de consumo.

El repositorio ofrece un conjunto amplio de cuantizaciones con tecnicas de imatrix (importancia matricial) y static quants, abarcando desde IQ1_S hasta Q6_K, con tamanos que van de 0,8 GB a 2,2 GB. Esto permite ejecutar el modelo en equipos con recursos limitados, desde portatiles hasta GPUs de consumo, manteniendo un equilibrio razonable entre calidad y velocidad. La licencia Apache 2.0 facilita su uso comercial sin restricciones significativas.

La relevancia actual de este modelo radica en la tendencia hacia modelos pequenos especializados que pueden ejecutarse localmente sin depender de servicios en la nube, ofreciendo privacidad, baja latencia y coste cero por inferencia. Su orientacion a codigo y tool calling lo posiciona como candidato para asistentes de desarrollo integrados en el editor o pipelines automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en MiniCPM, segun tags; detalles exactos no disponibles) |
| Parametros totales | 2.516.756.480 (~2,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de los tags que lo asocian a MiniCPM y a un proceso de merge (fusion de modelos). Se trata, por tanto, de un transformer de aproximadamente 2,5 mil millones de parametros, probablemente derivado de la familia MiniCPM, aunque no se especifican el numero de capas, dimensiones ocultas ni mecanismos de atencion concretos.

Respecto al entrenamiento, no se han publicado en la informacion proporcionada datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los tags indican especializacion en codigo, desarrollo web, matematicas, razonamiento y tool calling, lo que sugiere un ajuste fino orientado a estas capacidades, pero se carece de detalles verificables. El proceso de cuantizacion realizado por mradermacher emplea imatrix (matriz de importancia) para mejorar la calidad de las cuantizaciones de baja precision, y ofrece tambien static quants en un repositorio separado.

## Capacidades

- Generacion de texto y razonamiento general, con enfasis en tareas de codigo y desarrollo web.
- Resolucion de problemas matematicos y razonamiento paso a paso.
- Soporte de tool calling / function calling, segun los tags del modelo.
- Capacidades de agente y razonamiento multi-paso (segun tags, sin detalles adicionales).
- Especializacion en codigo y programacion web.
- Orientado a ejecucion en dispositivo (on-device) por su tamano reducido.
- Idiomas: ingles (unico idioma declarado en la model card).
- No se dispone de informacion sobre modos especiales como thinking mode, vision o audio.

## Casos de uso

- Asistente de codigo en el editor: el modelo puede generar y completar fragmentos de codigo en ingles con una latencia baja al ejecutarse localmente en una GPU de consumo, lo que permite integracion en plugins de IDE sin enviar codigo a la nube.
- Automatizacion de tareas de desarrollo web: generacion de HTML, CSS y JavaScript para prototipos rapidos, aprovechando su especializacion en web-development y su bajo requisito de hardware.
- Tool calling en agentes locales: integracion en pipelines de automatizacion donde el modelo decide que funcion invocar (APIs, scripts) gracias a su soporte de function calling, ejecutandose en el mismo equipo que el orquestador.
- Resolucion de problemas matematicos en entornos educativos: el modelo puede explicar pasos intermedios y resolver ejercicios, desplegado en portatiles sin conexion a internet.
- Prototipado rapido en entornos con recursos limitados: gracias a las cuantizaciones de 0,8-1,7 GB, puede ejecutarse en Raspberry Pi o mini-PCs para tareas de generacion de texto y codigo en local.
- Filtrado y clasificacion de codigo en CI/CD: uso del modelo para revisar fragmentos de codigo o generar sugerencias en pipelines automatizados, con coste de inferencia nulo al ser local.
- Educacion y experimentacion: investigacion sobre modelos pequenos y tecnicas de cuantizacion, comparando la calidad entre distintos niveles de cuantizacion (IQ vs Q) en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (IQ2) y 2,5 GB (Q6_K) aproximadamente, considerando el tamano del archivo mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor velocidad y contextos largos.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna (GTX 1650 4GB en adelante) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 2,5B, se espera un throughput alto en GPU de consumo, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CherryPit-1.2-2B (este) | ~2,5B | No disponible | Apache 2.0 | GGUF / safetensors | Especializado en codigo, web, math, tool calling |
| Qwen2.5-Coder-1.5B | 1,5B | 32K (tipico) | Apache 2.0 | GGUF / safetensors | Enfocado a codigo, muy popular |
| MiniCPM-2B | ~2,4B | No disponible | Apache 2.0 (segun version) | GGUF / safetensors | Base probable del modelo; uso general |
| Phi-2 | 2,7B | 2K | MIT | GGUF / safetensors | Razonamiento y codigo, sin tool calling nativo |

Nota: los datos de contexto y rendimiento de los modelos comparados pueden variar segun la version; se indican de forma orientativa y no se han verificado en la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo entrenado principalmente en ingles puede presentar sesgos culturales y linguisticos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo o hechos incorrectos, especialmente en cuantizaciones muy bajas (IQ1, IQ2) donde la calidad se degrada notablemente.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; no se especifica la longitud de contexto, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original (DRUPEs/CherryPit-1.2-2B) por si hubiera condiciones adicionales no reflejadas.
- Caveat para produccion: las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) pueden producir resultados poco fiables; para produccion se recomienda Q4_K_M o superior. Ademas, la falta de benchmarks publicados impide evaluar su rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/mradermacher/CherryPit-1.2-2B-i1-GGUF
- Modelo base original: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Static quants: https://huggingface.co/mradermacher/CherryPit-1.2-2B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#CherryPit-1.2-2B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
