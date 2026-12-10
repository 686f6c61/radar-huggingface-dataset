# mradermacher/Tholos-2B-GGUF

## Resumen

Tholos-2B-GGUF es la version cuantizada en formato GGUF del modelo Tholos-2B, desarrollado originalmente por eschatialabs y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje pequeno (SLM) de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) disenado especificamente para su uso como agente de IA local y en dispositivos, con enfasis en tool calling, function calling y generacion de salida estructurada. La licencia Apache 2.0 y su reducido tamano lo hacen especialmente atractivo para despliegues on-device.

El modelo esta etiquetado como "small-language-model", "local-llm", "on-device", "ai-agent", "agents", "tool-use", "structured-output" y "function-calling", lo que indica que su entrenamiento se ha orientado a tareas de orquestacion de herramientas y agentes mas que a generacion de texto generalista. El dataset de entrenamiento declarado es mertkayacs/tholos-trajectories, lo que sugiere un ajuste fino sobre trayectorias de agente.

La relevancia actual de este modelo radica en la creciente demanda de LLMs pequenos que puedan ejecutarse en hardware de consumo o en el borde (edge) manteniendo capacidades de razonamiento multi-paso y llamada a funciones, un nicho tradicionalmente dominado por modelos mucho mas grandes. La disponibilidad de cuantizaciones desde Q2_K hasta f16 permite ajustar el equilibrio entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base eschatialabs/Tholos-2B; no se detalla en la informacion) |
| Parametros totales | 2.516.756.480 (aprox. 2,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones ocultas, mecanismo de atencion). El modelo base es eschatialabs/Tholos-2B, y esta version es una conversion estatica a GGUF realizada con herramientas de cuantizacion (se menciona unsloth entre las etiquetas). El autor de la cuantizacion indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

El entrenamiento declarado se basa en el dataset mertkayacs/tholos-trajectories, lo que apunta a un ajuste fino orientado a trayectorias de agente (agent trajectories), es decir, secuencias de observacion-accion para tool use y function calling. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, segun las etiquetas del modelo.
- Generacion de salida estructurada (structured-output), adecuada para JSON y formatos parseables.
- Orientado a agentes de IA y razonamiento multi-paso (ai-agent, agents).
- Disenado para despliegue local y on-device (local-llm, on-device).
- Compatible con endpoints (endpoints_compatible segun tags).
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes locales en el borde: el modelo puede ejecutarse en dispositivos con recursos limitados (gracias a cuantizaciones de 1,1-2,8 GB) para orquestar tareas de agente sin depender de la nube, ideal para asistentes personales en portatiles o mini-PC.
- Function calling en pipelines de automatizacion: su entrenamiento orientado a trayectorias de agente permite integrarlo en flujos donde el modelo decide que herramienta invocar (APIs, bases de datos, scripts) y genera los argumentos en formato estructurado.
- Generacion de salida estructurada para integracion con sistemas: util para producir JSON validado en tareas de extraccion de datos o rellenado de formularios, donde la salida debe ser parseable por codigo posterior.
- Prototipado rapido de agentes: al ser un modelo pequeno y con licencia Apache 2.0, sirve para iterar en el diseno de sistemas multi-agente en entornos de desarrollo sin coste de API.
- Asistentes de escritorio offline: integrable en aplicaciones de escritorio que requieren privacidad total (sin envio de datos a servidores externos) para tareas de automatizacion y consulta.
- Educacion e investigacion en agentes: su tamano manejable permite estudiar el comportamiento de tool calling y razonamiento multi-paso en hardware asequible, sirviendo como banco de pruebas para tecnicas de prompting y evaluacion de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,1 GB; Q4_K_M ~1,7 GB; Q8_0 ~2,8 GB; f16 ~5,1 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4; una RTX 3060/4060 o superior es suficiente para Q8_0. Para f16 se recomienda 8 GB o mas (RTX 3070/4060 Ti en adelante). En entornos de servidor, A100/H100 no son necesarias por el reducido tamano, pero permitirian alto throughput por GPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4-8 GB de VRAM, e incluso en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI (segun compatibilidad), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (2,5B) se espera una latencia baja en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tholos-2B-GGUF | ~2,5B | no disponible | Apache 2.0 | GGUF | Orientado a agentes/tool use |
| Qwen2.5-3B-Instruct | ~3B | 32K (segun version) | Apache 2.0 | safetensors/GGUF | Modelo generalista con buen tool calling |
| Llama-3.2-3B-Instruct | ~3B | 128K | Llama 3.2 Community | safetensors/GGUF | Generalista, requiere aceptacion de licencia |
| Phi-3.5-mini-instruct | ~3,8B | 128K | MIT | safetensors/GGUF | Generalista con buen razonamiento |

Nota: los datos de los modelos comparativos son de conocimiento general y no proceden de la informacion proporcionada; se incluyen solo como referencia de categoria. No se dispone de benchmarks del modelo Tholos-2B para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues, por lo que su uso en castellano no esta garantizado.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de agente no esta validado de forma independiente.
- Riesgo de alucinacion inherente a modelos de este tamano; en tareas de tool calling puede generar argumentos invalidos o invocar herramientas incorrectas.
- La longitud de contexto no esta documentada, lo que limita la planificacion de conversaciones multi-turno largas.
- El autor de la cuantizacion advierte que no hay cuantizaciones ponderadas/imatrix disponibles, lo que puede afectar a la calidad relativa de las cuantizaciones bajas (Q2_K, Q3).
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la licencia y condiciones del modelo base eschatialabs/Tholos-2B antes de produccion.
- Modelo con muy pocas descargas (104) y likes (2), lo que sugiere escasa validacion por parte de la comunidad.
- No se documentan sesgos conocidos en la informacion disponible, pero al entrenarse principalmente en ingles puede reflejar sesgos del dataset de trayectorias.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Tholos-2B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Tholos-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/mertkayacs/tholos-trajectories
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tholos-2B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
