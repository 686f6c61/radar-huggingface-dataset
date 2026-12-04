# mradermacher/OpenFrogNano-4B-GGUF

## Resumen

OpenFrogNano-4B-GGUF es la version cuantizada en formato GGUF del modelo OpenFrogNano-4B, desarrollado originalmente por el usuario Tiiny y cuantizado por mradermacher. Se trata de un modelo orientado a tareas de agente de codigo (coding agent) y resolucion de issues de software, entrenado mediante tecnicas de aprendizaje por refuerzo (DPPO y GRPO) sobre una base arquitectonica etiquetada como qwen3_5. El modelo esta pensado para escenarios de tipo SWE-agent, donde un agente autonomo debe interpretar instrucciones, navegar repositorios de codigo y proponer parches.

La relevancia de esta ficha radica en que el modelo combina un tamano reducido con un enfoque especializado en agentes de codigo, lo que lo hace atractivo para despliegues con recursos limitados. Sin embargo, existe una discrepancia importante entre el nombre del modelo (que sugiere 4B parametros) y el recuento real de parametros en safetensors (333,5 millones), un dato que el usuario debe tener en cuenta.

Esta publicacion concreta es una coleccion de cuantizaciones estaticas en GGUF generadas por mradermacher, lo que permite ejecutar el modelo en herramientas compatibles con llama.cpp y similares, sin necesidad de GPU de altas prestaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tags del autor); transformer con entrenamiento por RL (DPPO/GRPO) |
| Parametros totales | 333.514.240 (segun safetensors); el nombre comercial indica 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (esta publicacion); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Tiiny/OpenFrogNano-4B se presenta con la etiqueta de arquitectura qwen3_5, lo que sugiere una base derivada de la familia Qwen 3.5. El entrenamiento se realizo mediante tecnicas de aprendizaje por refuerzo, concretamente DPPO (probablemente una variante de PPO distribuido) y GRPO (Group Relative Policy Optimization), tecnicas habituales para alinear modelos en tareas de razonamiento y agentes. Los tags indican un enfoque claro hacia SWE-agent y coding-agent, es decir, agentes que resuelven tareas de ingenieria de software de forma autonoma.

La publicacion de mradermacher no aporta detalles adicionales sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO mas alla de las etiquetas. La cuantizacion se realizo con un convert_type hf y un output_tensor_quantised de 1, generando cuantizaciones estaticas (no ponderadas ni imatrix, segun indica el autor). Se incluyen ficheros mmproj, lo que sugiere que el modelo base podria tener capacidades multimodales, aunque no se detalla su alcance.

## Capacidades

- Generacion de codigo y resolucion de tareas de ingenieria de software (SWE-agent).
- Razonamiento multi-paso orientado a agentes autonomos.
- Entrenamiento especifico mediante RL (DPPO/GRPO) para mejorar el comportamiento agentico.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales: la presencia de ficheros mmproj sugiere soporte de vision, aunque no se detalla.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo, entrenado como SWE-agent, puede recibir la descripcion de un bug y navegar por el codigo para proponer un parche, integrándose en flujos de triaje de incidencias.
- Asistente de revision de codigo en CI/CD: al estar cuantizado en GGUF, puede desplegarse en runners con recursos modestos para pre-revisar pull requests y detectar errores comunes.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede proponer casos de prueba, aprovechando su entrenamiento orientado a codigo.
- Agente de refactorizacion local: ejecutable en estaciones de trabajo con llama.cpp u Ollama, permite refactorizar funciones sin enviar codigo a servicios externos, lo que ayuda a cumplir requisitos de privacidad.
- Automatizacion de tareas de mantenimiento de repositorios: actualizacion de dependencias, correccion de avisos de linters y generacion de documentacion tecnica.
- Prototipado rapido de agentes de codigo: al ser un modelo pequeno y con licencia Apache 2.0, es adecuado para experimentar con pipelines de agentes antes de escalar a modelos mayores.
- Educacion y demostraciones: su tamano reducido permite ejecutarlo en portatiles para ensenar conceptos de agentes de codigo y RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de cuantizaciones de un modelo de ~333M parametros, las versiones Q4_K_M y Q5_K_M ocupan del orden de 0,2-0,3 GB, y la f16 alrededor de 0,7 GB (estimacion a partir del recuento de parametros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles; por el tamano, se espera baja latencia en hardware consumer, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrogNano-4B (este) | 333,5M (real) / 4B (nominal) | no disponible | Agente de codigo (RL) | Apache 2.0 | GGUF en HF |
| Qwen2.5-Coder-0.5B | 0,5B | 32K | Codigo general | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-Coder-1.5B | 1,5B | 32K | Codigo general | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-1.3B | 1,3B | 16K | Codigo general | DeepSeek License | safetensors |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de esta ficha para confrontar con las alternativas.

## Limitaciones y advertencias

- Discrepancia entre el nombre (4B) y el recuento real de parametros (333,5M): verificar antes de asumir capacidades de un modelo de 4B.
- Idiomas: solo se declara ingles, por lo que el rendimiento en castellano puede ser deficiente.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede inventar APIs o funciones inexistentes.
- Contexto: no se especifica la longitud de contexto, lo que limita la planificacion para tareas con repositorios grandes.
- Sesgos: no documentados por el autor; al entrenarse con datos de codigo, puede reflejar sesgos de estilo y practicas de los repositorios de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento.
- Cuantizaciones estaticas sin imatrix: el autor advierte que las cuantizaciones ponderadas no estan disponibles, lo que puede afectar a la calidad en cuantizaciones agresivas (Q2_K, Q3_K_S).
- Soporte multimodal incierto: la presencia de mmproj sugiere vision, pero no se documenta su alcance ni calidad.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/mradermacher/OpenFrogNano-4B-GGUF
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OpenFrogNano-4B-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
