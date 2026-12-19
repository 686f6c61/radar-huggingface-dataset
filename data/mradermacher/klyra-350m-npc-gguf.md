# mradermacher/Klyra-350M-NPC-GGUF

## Resumen

Klyra-350M-NPC-GGUF es la version cuantizada en formato GGUF del modelo Klyra-350M-NPC, un modelo de lenguaje pequeno (SLM) de 354.483.968 parametros desarrollado originalmente por Jahirrrr y convertido a GGUF por mradermacher. El modelo esta disenado especificamente para su uso como NPC (personaje no jugable) en videojuegos, con capacidades orientadas a roleplay, generacion de dialogo conversacional y soporte de tool calling y function calling.

La arquitectura subyacente se etiqueta como LFM2 (familia de modelos de lenguaje de Liquid AI, segun la etiqueta "lfm2" de la model card) y el modelo esta asociado a "polyvor-labs". Su reducido tamano (350M parametros) lo hace adecuado para inferencia en entornos con recursos limitados, como CPUs, GPUs de gama baja o incluso dispositivos integrados en motores de juego. El modelo esta entrenado exclusivamente en ingles.

La relevancia de esta ficha radica en que las cuantizaciones GGUF permiten ejecutar el modelo con llama.cpp y derivados (Ollama, LM Studio, etc.) en hardware muy modesto, lo que resulta practico para integrar NPCs con IA generativa en videojuegos sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (segun etiqueta de la model card; detalles internos no disponibles) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas del modelo base) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas como RLHF o DPO. La unica referencia arquitectonica es la etiqueta "lfm2", que sugiere que el modelo base Jahirrrr/Klyra-350M-NPC se construyo sobre la familia LFM2 de Liquid AI, aunque no se confirma en la documentacion disponible.

Las etiquetas del repositorio indican que el modelo esta orientado a game-npc, tool-calling, function-calling y roleplay, lo que sugiere que el entrenamiento incluyo datos conversacionales y ejemplos de llamadas a funciones. No hay informacion disponible sobre la composicion del dataset, el numero de tokens de entrenamiento ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional orientada a dialogos de personajes no jugables (NPC).
- Roleplay y mantencion de personajes en conversaciones multi-turno.
- Soporte de tool calling y function calling, segun las etiquetas del repositorio.
- Capacidades de razonamiento multi-paso orientadas a agentes (inferidas de las etiquetas, sin documentacion detallada).
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Dialogo de NPC en videojuegos: el modelo puede generar respuestas contextuales para personajes no jugables en tiempo real, ejecutandose localmente en el cliente o en un servidor de juego gracias a su tamano reducido (0,3-0,5 GB en cuantizaciones Q4-Q8).
- Integracion en motores de juego con llama.cpp: al estar en formato GGUF, puede embeberse en motores como Godot, Unity o Unreal mediante bindings de llama.cpp, permitiendo NPCs con IA generativa sin conexion a internet.
- Sistemas de roleplay conversacional: adecuado para chatbots de rol con personajes persistentes, donde el bajo coste de inferencia permite mantener muchas instancias simultaneas.
- Prototipado rapido de agentes con tool calling: las etiquetas indican soporte de function calling, lo que permite experimentar con agentes ligeros en entornos de desarrollo con recursos limitados.
- Educacion y demostraciones de SLMs: util como ejemplo didactico de modelo pequeno cuantizado para ensenar conceptos de cuantizacion GGUF e inferencia local.
- Despliegue en dispositivos de borde: su tamano permite ejecutarlo en Raspberry Pi, moviles o CPUs sin GPU dedicada, habilitando asistentes conversacionales offline.
- Generacion de dialogos para mods y contenido comunitario: permite a modders anadir NPCs conversacionales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K, Q3_K) y 0,8 GB (f16), segun la tabla de cuantizaciones proporcionada por mradermacher.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GPUs con 2 GB o mas de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.). Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos, e incluso en CPUs y dispositivos de borde.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El repositorio tambien indica compatibilidad con transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, modelos de tamano similar en el ecosistema de SLMs incluyen Qwen2.5-0.5B, SmolLM2-360M o Gemma-2-270M, pero no se dispone de datos de rendimiento de Klyra-350M-NPC para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Klyra-350M-NPC-GGUF | 354M | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado en ingles, es probable que presente sesgos propios de los datos anglosajones.
- Riesgo de alucinacion: inherente a los SLMs de 350M parametros; la capacidad de razonamiento y fidelidad factual sera limitada.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; no se documenta la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar si permite uso comercial. Es imprescindible verificar la licencia del modelo base (Jahirrrr/Klyra-350M-NPC) antes de usarlo en produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo muy reciente y sin validacion comunitaria. No hay benchmarks publicados. Las cuantizaciones IQ y ponderadas (imatrix) no estan disponibles segun la model card. El modelo esta pensado para NPCs y roleplay, no para tareas de proposito general como codigo o matematicas avanzadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Klyra-350M-NPC-GGUF
- Modelo base: https://huggingface.co/Jahirrrr/Klyra-350M-NPC
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Klyra-350M-NPC-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
