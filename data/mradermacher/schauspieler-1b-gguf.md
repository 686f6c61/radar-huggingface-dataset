# mradermacher/Schauspieler-1B-GGUF

## Resumen

Schauspieler-1B-GGUF es la version cuantizada en formato GGUF del modelo Schauspieler-1B, desarrollado originalmente por hamzah0asadullah y cuantizado por mradermacher. Se trata de un modelo de lenguaje pequeno (SLM) especializado en roleplay y conversacion de personajes, afinado a partir del dataset Gryphe/Sonnet3.5-Charcard-Roleplay. Su proposito es ofrecer generacion de dialogo inmersivo y consistente con fichas de personaje en entornos con recursos limitados.

El modelo cuenta con 752.393.024 parametros reales (etiquetado comercialmente como "1B") y esta disenado para inferencia local eficiente. Al estar distribuido en multiples cuantizaciones GGUF, puede ejecutarse desde dispositivos de gama baja hasta estaciones de trabajo, lo que lo hace accesible para prototipado rapido de aplicaciones conversacionales y juegos de rol textuales.

Su relevancia actual radica en la demanda de modelos pequenos y especializados que puedan desplegarse en local sin depender de APIs externas, manteniendo un enfoque concreto en una tarea (roleplay) en lugar de competir en capacidades generales. La licencia Apache 2.0 facilita su adopcion tanto en proyectos personales como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer. El modelo base Schauspieler-1B fue afinado sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, un corpus orientado a fichas de personaje y conversaciones de rol. No se especifican en la documentacion el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui descrita es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada por mradermacher. No se han publicado cuantizaciones con imatrix o ponderadas por el mismo autor en el momento de la ficha, segun indica la propia model card.

## Capacidades

- Generacion de texto conversacional orientada a roleplay e interpretacion de personajes.
- Mantenimiento de fichas de personaje (charcards) para consistencia de personalidad y estilo.
- Dialogo multi-turno en ingles.
- Modelo pequeno (menos de 800M de parametros reales) apto para inferencia en local.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Cobertura multilingue limitada al ingles segun la model card.

## Casos de uso

- Prototipado de chatbots de rol en local: el modelo puede gestionar conversaciones de personaje en ingles con una huella de memoria minima (0,5-0,9 GB segun cuantizacion), ideal para pruebas rapidas en portatiles.
- Videojuegos narrativos y aventuras conversacionales: permite generar dialogos de PNJ (personajes no jugables) en tiempo real en hardware consumer, sin latencia de red.
- Simulacion de entrevistas o entrenamiento de habilidades sociales: se puede definir un personaje concreto mediante una ficha y mantener interacciones coherentes en ingles.
- Educacion y practica de idiomas: util como interlocutor de rol controlado para practicar conversacion en ingles con un personaje definido.
- Investigacion sobre alineacion de personajes: sirve como caso de estudio de un SLM afinado especificamente en roleplay para analizar sesgos y coherencia de personalidad.
- Despliegue en dispositivos embebidos o edge: con cuantizaciones Q2_K o Q4_K_S (0,5-0,6 GB) puede ejecutarse en Raspberry Pi o mini-PC mediante llama.cpp.
- Generacion de contenido creativo asistida: borradores de escenas dialogadas o guiones con un tono de personaje fijado por la charcard.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB con Q2_K/Q4_K_S, 0,7-0,9 GB con Q5/Q6/Q8_0 y 1,6 GB con f16 (los tamanos de fichero se aproximan al consumo de memoria, con overhead adicional del runtime).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer e incluso en placas integradas y dispositivos de bajos recursos.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schauspieler-1B-GGUF | 752M | no disponible | Roleplay (ingles) | Apache 2.0 | GGUF en HF |
| Modelos SLM de roleplay comparables | no disponible | no disponible | Roleplay | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos directamente comparables, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Especializado en roleplay: puede mostrar un rendimiento limitado en tareas generales de razonamiento, codigo o matematicas.
- Riesgo de alucinacion y de deriva de personaje en conversaciones largas, especialmente con cuantizaciones agresivas (Q2_K, Q3_K_S).
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia; el autor recomienda Q4_K_S, Q4_K_M y Q8_0.
- No se documentan mecanismos de seguridad, moderacion ni filtros de contenido; en produccion conviene anadir capas de control.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado para confirmar compatibilidad.
- No hay informacion publica sobre sesgos especificos, longitud de contexto efectiva ni evaluaciones de robustez.

## Enlaces

- [Hugging Face: mradermacher/Schauspieler-1B-GGUF](https://huggingface.co/mradermacher/Schauspieler-1B-GGUF)
- [Modelo base: hamzah0asadullah/Schauspieler-1B](https://huggingface.co/hamzah0asadullah/Schauspieler-1B)
- [Dataset: Gryphe/Sonnet3.5-Charcard-Roleplay](https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay)
- [Pagina de overview de cuantizaciones](https://hf.tst.eu/model#Schauspieler-1B-GGUF)
- [Solicitudes de cuantizacion de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Guia de uso de GGUF (README de TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Analisis de tipos de cuantizacion de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
