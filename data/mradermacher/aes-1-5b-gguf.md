# mradermacher/AES-1.5B-GGUF

## Resumen

AES-1.5B-GGUF es la distribucion en formato GGUF del modelo AES-1.5B, un modelo de lenguaje de aproximadamente 1.777 millones de parametros (1,5B) orientado a razonamiento y matematicas, publicado originalmente por jerryjiang-hit y cuantizado por mradermacher. El modelo base esta etiquetado en el Hub como un modelo de reinforcement learning con capacidades de razonamiento, matematicas y conversacion en ingles, y viene acompanado de una referencia a un paper arXiv (2611.11901) en sus metadatos.

La relevancia de esta ficha radica en que el repositorio proporciona cuantizaciones estaticas en GGUF que van desde Q2_K (0,9 GB) hasta f16 (3,7 GB), lo que permite ejecutar un modelo de 1,5B parametros en hardware de consumo, portatiles y entornos con VRAM limitada. El repositorio tiene 3.092 descargas y un total de 16,2 GB, con 12 archivos de cuantizacion distintos.

Conviene senalar que la model card del repositorio cuantizado es una plantilla generica de mradermacher: no incluye informacion sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia, por lo que buena parte de las especificaciones de esta ficha figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; probablemente transformer decoder-only, no confirmado) |
| Parametros totales | 1.777.088.000 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |
| Libreria | transformers (modelo base), llama.cpp/GGUF (cuantizaciones) |
| Tamano del repositorio | 16,2 GB |
| Modelo base | jerryjiang-hit/AES-1.5B |
| Pipeline (Hub) | reinforcement-learning |
| Tags | reasoning, math, reinforcement-learning, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos del Hub indican que es un modelo de 1.777.088.000 parametros, compatible con la libreria `transformers`, y que el pipeline declarado es `reinforcement-learning`. Los tags `reasoning`, `math` y `reinforcement-learning` sugieren que el modelo ha sido entrenado o ajustado mediante tecnicas de aprendizaje por refuerzo orientadas a tareas de razonamiento matematico, pero no se especifica el algoritmo concreto (RLHF, PPO, GRPO, DPO u otro).

La model card del repositorio cuantizado no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica referencia tecnica adicional es el identificador de arXiv `2611.11901`, que apunta a un paper asociado al modelo, pero su contenido no esta incluido en la informacion proporcionada. Tampoco se indica si el modelo emplea etiquetas think para modos de razonamiento extendido, aunque el tag `reasoning` hace plausible su existencia; no puede confirmarse.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Razonamiento y resolucion de problemas matematicos (tags `reasoning` y `math`).
- Ajuste mediante aprendizaje por refuerzo (pipeline `reinforcement-learning`).
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).
- Soporte multilingue limitado al ingles (`language: en`).
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modos especiales: no disponible en la informacion proporcionada.

## Casos de uso

- **Ejecucion local en portatiles y equipos sin GPU dedicada**: con cuantizaciones Q4_K_M (1,2 GB) o Q3_K_M (1,0 GB), el modelo cabe en memoria RAM de practicamente cualquier equipo moderno y puede ejecutarse con llama.cpp u Ollama, lo que lo hace adecuado para prototipos de razonamiento matematico en local.
- **Asistente de resolucion de problemas matematicos en el aula o en entornos educativos**: el tag `math` y el entrenamiento con RL sugieren que el modelo esta orientado a resolver ejercicios paso a paso; la cuantizacion Q6_K (1,6 GB) ofrece un equilibrio razonable de calidad y tamano para este uso.
- **Componente de generacion en pipelines de evaluacion de modelos**: al ser un modelo pequeno de 1,5B, puede usarse como baseline en experimentos de comparacion de tecnicas de RL para razonamiento, ejecutandose en lotes sobre una unica GPU de consumo.
- **Prototipado rapido de agentes conversacionales en ingles**: el tag `conversational` y la compatibilidad con `endpoints_compatible` permiten desplegarlo tras una API compatible con OpenAI en entornos de desarrollo, aunque no hay informacion confirmada sobre tool calling.
- **Inferencia en el borde (edge) o en contenedores con recursos restringidos**: la version Q2_K (0,9 GB) permite desplegar el modelo en contenedores con menos de 2 GB de RAM, util para demos o pruebas de concepto con presupuesto de memoria muy ajustado.
- **Investigacion sobre cuantizacion y degradacion de calidad**: el repositorio ofrece 12 niveles de cuantizacion desde Q2_K hasta f16, lo que permite estudiar empiricamente la relacion entre bits por peso y calidad de salida en un modelo de razonamiento de 1,5B.
- **Generacion de texto en ingles con baja latencia**: al tratarse de un modelo de 1,5B, la generacion en CPU con Q4_K_S o Q4_K_M (marcadas como "fast, recommended" por el autor de la cuantizacion) ofrece latencias bajas incluso sin aceleracion por GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, GSM8K, HumanEval ni de ninguna otra evaluacion, y el paper referenciado (arXiv:2611.11901) no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: entre 0,9 GB (Q2_K) y 3,7 GB (f16) solo para los pesos; anadir entre 0,5 y 1,5 GB adicionales para el contexto KV cache segun la longitud de contexto (no disponible) y el backend.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; para f16 se recomienda al menos 4-5 GB de VRAM. GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes; el modelo esta claramente sobredimensionado para GPUs de datacenter.
- **Cabe en GPU de consumo**: si, en practicamente cualquier GPU de consumo moderna (GTX 1650 en adelante) e incluso en CPU con 2-4 GB de RAM libre.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, llama-cpp-python, y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) puede cargarse con `transformers`. No hay informacion sobre soporte en vLLM o TGI para la version GGUF.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. El autor de la cuantizacion etiqueta Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality", pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia) del modelo AES-1.5B, por lo que una comparativa cuantitativa con alternativas de la misma categoria (modelos de ~1,5B orientados a razonamiento, como Qwen2.5-1.5B, DeepSeek-R1-Distill-Qwen-1.5B o SmolLM2-1.7B) no puede realizarse con rigor. La tabla siguiente recoge unicamente los datos confirmados en la informacion proporcionada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| AES-1.5B-GGUF | 1,777B | no disponible | no disponible | si (12 cuantizaciones) |
| Alternativas de ~1,5B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no disponible**: no se especifica la licencia del modelo base ni de la cuantizacion, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar el repositorio del modelo base (`jerryjiang-hit/AES-1.5B`) antes de cualquier despliegue en produccion.
- **Solo ingles**: el modelo esta declarado unicamente para ingles (`language: en`), por lo que su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- **Riesgo de alucinacion**: como modelo de 1,5B parametros, la probabilidad de generar contenido incorrecto o inventado es alta, especialmente en tareas de razonamiento complejo; no hay datos de evaluacion que permitan cuantificarlo.
- **Contexto desconocido**: se desconoce la longitud de contexto soportada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- **Cuantizaciones de baja precision**: las versiones Q2_K y Q3_K pueden degradar notablemente la calidad en tareas de razonamiento matematico; el propio autor marca Q3_K_M como "lower quality" y f16 como "overkill".
- **Model card generica**: la informacion del repositorio cuantizado es una plantilla; no hay garantia de que el modelo base haya sido evaluado en condiciones reproducibles.
- **Sin datos de benchmarks**: no es posible verificar afirmaciones sobre capacidades de razonamiento o matematicas sin evaluaciones publicadas.
- **Fecha de creacion futura en metadatos**: el repositorio figura como creado el 2026-12-18, dato que conviene verificar antes de citarlo.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/AES-1.5B-GGUF
- Modelo base: https://huggingface.co/jerryjiang-hit/AES-1.5B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/AES-1.5B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#AES-1.5B-GGUF
- Paper referenciado en metadatos: arXiv:2611.11901 (contenido no disponible en la informacion proporcionada)
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
