# mradermacher/Klyra-350M-NPC-GGUF

## Resumen

Klyra-350M-NPC-GGUF es la version cuantizada en formato GGUF del modelo Klyra-350M-NPC, un modelo de lenguaje pequeno (SLM) de 354 millones de parametros desarrollado por Polyvor Labs (bajo la cuenta Jahirrrr en Hugging Face) y cuantizado por mradermacher. El modelo esta disenado especificamente para su uso como NPC (personaje no jugador) en videojuegos, con capacidades de roleplay, tool calling y function calling, lo que permite integrar dialogos conversacionales y acciones estructuradas dentro de motores de juego.

La arquitectura subyacente es LFM2 (segun las etiquetas de la model card), un diseno de transformer optimizado para modelos pequenos. Con solo 354 millones de parametros y cuantizaciones que van desde 0,3 GB (Q2_K) hasta 0,8 GB (f16), el modelo esta pensado para ejecutarse en hardware muy limitado, incluidos dispositivos de consumo, lo que lo hace relevante para desarrolladores de juegos que necesitan inferencia local de baja latencia sin depender de APIs en la nube.

El modelo esta orientado exclusivamente al ingles y su licencia no esta especificada en la informacion disponible, lo que constituye una advertencia importante para uso comercial. El repositorio acumula 1.550 descargas, lo que indica un interes moderado en la comunidad de desarrollo de juegos con IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, segun etiquetas de la model card) |
| Parametros totales | 354.483.968 (aproximadamente 354M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (quantizado); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como LFM2, un diseno de transformer desarrollado por Liquid AI y optimizado para modelos de lenguaje pequenos con eficiencia computacional. El modelo tiene 354.483.968 parametros totales, lo que lo situa en la categoria de SLM (small language model). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El modelo esta especializado en tareas de NPC de videojuego, roleplay y tool calling, segun las etiquetas del repositorio. No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada. El proceso de cuantizacion realizado por mradermacher utiliza el formato GGUF de llama.cpp, con cuantizaciones estaticas (Q2_K a Q8_0 y f16) y una version separada con cuantizaciones ponderadas/imatrix (IQ) disponible en otro repositorio.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y dialogos de personajes.
- Tool calling y function calling: el modelo puede emitir llamadas estructuradas a funciones, lo que permite que un NPC ejecute acciones dentro del juego (abrir puertas, dar objetos, iniciar combate, etc.).
- Soporte para agentes y razonamiento multi-paso en el contexto de interacciones de juego.
- Capacidad conversacional multi-turno (etiqueta "conversational").
- Disenado especificamente para el dominio de game NPC, lo que implica respuestas coherentes con personajes y contextos de juego.
- No se documentan capacidades de vision, audio, matematicas avanzadas ni generacion de codigo en la informacion disponible.
- Soporte multilingue limitado al ingles unicamente.

## Casos de uso

- NPC conversacionales en videojuegos: el modelo puede gestionar dialogos multi-turno con jugadores, manteniendo la personalidad del personaje gracias a su entrenamiento especifico en roleplay y su etiqueta game-npc. Su tamano de 350M permite ejecutarlo en el propio dispositivo del jugador sin latencia de red.
- Ejecucion de acciones mediante tool calling: un NPC puede invocar funciones del motor de juego (dar misiones, comerciar, abrir inventarios) gracias al soporte de function calling, integrandose en el bucle de juego como un modulo de decision.
- Prototipado rapido de mecanicas de juego: desarrolladores pueden integrar el modelo en un motor como Godot o Unity mediante llama.cpp para probar sistemas de dialogos dinamicos antes de invertir en modelos mayores.
- Sistemas de misiones generativas: el modelo puede generar descripciones de misiones y respuestas de PNJ en tiempo real, adaptandose al estado del juego mediante el contexto inyectado en el prompt.
- Simulacion de personajes en entornos de bajo recursos: al ocupar entre 0,3 y 0,8 GB en disco y requerir muy poca VRAM, es adecuado para juegos indie, moviles o dispositivos embebidos donde no cabe un modelo de 7B.
- Chatbots de rol y entretenimiento: fuera del ambito estricto de videojuegos, puede usarse en aplicaciones de roleplay conversacional o demos interactivas con requisitos de hardware minimos.
- Evaluacion de pipelines de agentes: por su soporte de function calling y su bajo coste computacional, sirve como modelo de pruebas para validar arquitecturas de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 y 1 GB segun cuantizacion (Q4_K_M ocupa 0,3 GB en disco; f16 ocupa 0,8 GB). Con overhead de contexto y KV cache, cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4060, GTX 1660 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El repositorio indica compatibilidad con endpoints (etiqueta endpoints_compatible). Para el modelo base en formato transformers se puede usar la libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por el tamano (350M) se espera una latencia muy baja en GPU consumer y viable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Klyra-350M-NPC-GGUF | 354M | no disponible | no disponible | GGUF | Especializado en NPC, tool calling, roleplay; solo ingles |
| Qwen2.5-0.5B-Instruct | 494M | 32K | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue con soporte de tool calling |
| SmolLM2-360M-Instruct | 362M | 8K | Apache 2.0 | safetensors, GGUF | Modelo generalista pequeno de Hugging Face, multilingue limitado |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 Community | safetensors, GGUF | Mayor tamano y contexto, soporte de tool calling, multilingue |

Klyra-350M-NPC se diferencia de los modelos generalistas por su especializacion en NPC y roleplay, pero carece de la documentacion de licencia y contexto que si tienen alternativas como Qwen2.5-0.5B o SmolLM2-360M. Para aplicaciones que requieran licencia comercial clara, las alternativas generalistas son mas seguras.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide determinar si el uso comercial esta permitido. Es un riesgo critico para produccion.
- Solo ingles: el modelo no soporta castellano ni otros idiomas, lo que limita su uso en juegos localizados.
- Longitud de contexto no documentada: se desconoce la ventana maxima, lo que dificulta planificar conversaciones multi-turno largas.
- Tamano reducido (354M): es probable que presente limitaciones en razonamiento complejo, coherencia a largo plazo y adherencia a instrucciones detalladas en comparacion con modelos de 1B o superiores.
- Riesgo de alucinacion: como todo SLM, puede generar respuestas incoherentes o inventar acciones no validas en el tool calling, por lo que requiere validacion en el lado del motor de juego.
- Sesgos conocidos: no se documentan, pero al estar entrenado solo en ingles y sin informacion sobre el dataset, no se pueden descartar sesgos de genero, culturales o de contenido.
- Cuantizaciones agresivas (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas, lo que dificulta la evaluacion objetiva.
- El modelo base es de terceros (Jahirrrr/Klyra-350M-NPC) y la cuantizacion la realiza mradermacher; la responsabilidad sobre el entrenamiento y los datos recae en el autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Klyra-350M-NPC-GGUF
- Modelo base: https://huggingface.co/Jahirrrr/Klyra-350M-NPC
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Klyra-350M-NPC-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#Klyra-350M-NPC-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa cuantizadora: https://www.nethype.de/
