# mradermacher/Deixis-0.8B-Games-GGUF

## Resumen

Deixis-0.8B-Games es un modelo vision-language compacto especializado en gui-grounding y screen-grounding: localizar elementos de interfaz (botones, iconos, controles) en capturas de pantalla y devolver sus coordenadas o cajas delimitadoras. Lo desarrolla eschatialabs y esta construido sobre la familia Qwen3.5, con 752.393.024 parametros totales (aproximadamente 0,8 mil millones) y licencia Apache 2.0. La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que permite ejecutar el modelo en CPU y GPU de consumo.

Su relevancia actual reside en que la grounding de pantalla es el componente critico de los agentes de computer-use, la automatizacion RPA y el testing de interfaces: un modelo de menos de mil millones de parametros que devuelve cajas precisas y sabe rechazar peticiones fuera de alcance puede desplegarse en el borde (on-device, edge) sin depender de APIs externas. El modelo esta afinado especificamente para entornos de juego, lo que lo orienta a agentes que interactuan con UIs de videojuegos.

La ficha tecnica disponible es escasa: la model card del repositorio GGUF es fundamentalmente una guia de cuantizaciones y no incluye detalles de arquitectura, datos de entrenamiento ni resultados de benchmarks. Los datos que siguen se limitan a lo que consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5 (detalle de capas no disponible) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es un vision-language de tipo transformer construido sobre la familia Qwen3.5, segun la etiqueta declarada en el repositorio. Combina un codificador visual con un decodificador de lenguaje de aproximadamente 0,8 mil millones de parametros, y su tarea principal es el pointing: dada una instruccion en lenguaje natural y una captura de pantalla, producir la caja delimitadora del elemento correspondiente. Incorpora ademas una capacidad de refusal (rechazo) para peticiones que no puede resolver o que quedan fuera de su dominio.

El ajuste esta orientado a entornos de juego (tag games, game-agent) y se ha entrenado con el dataset eschatialabs/DeixisBench, segun los metadatos del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa u otras). La model card del repositorio GGUF no aporta estos datos.

## Capacidades

- Grounding de interfaz grafica: localizacion de elementos en capturas de pantalla mediante cajas delimitadoras (gui-grounding, screen-grounding, bounding-box).
- Pointing sobre imagenes: devolucion de coordenadas de un objetivo descrito en lenguaje natural.
- Rechazo controlado: capacidad de declinar peticiones fuera de alcance o no resolubles (tag refusal).
- Comprension visual de pantallas de juego: orientado a UIs de videojuegos y controles de juego.
- Multilingue en seis idiomas: ingles, turco, aleman, japones, coreano y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta pensado como componente de grounding dentro de un agente, no como planificador.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Agentes de computer-use: el modelo actua como modulo de grounding que traduce una instruccion ("pulsa el boton de ajustes") en coordenadas sobre la captura de pantalla, alimentando el bucle de accion del agente.
- Agentes de juego: en un pipeline de game-agent, localiza HUD, menus e iconos del inventario para que un agente de nivel superior decida la siguiente accion.
- Automatizacion RPA: sustituye selectores fragiles basados en DOM o coordenadas fijas por grounding visual, mas robusto ante cambios de layout.
- Testing de interfaces (UI testing): verifica que los elementos esperados aparecen en la pantalla y en la posicion correcta durante pruebas automatizadas end-to-end.
- Agentes de navegador web: localiza enlaces, campos y botones en capturas de paginas para tareas de navegacion automatizada.
- Accesibilidad: asiste a usuarios con discapacidad visual describiendo o localizando controles concretos en la pantalla.
- Despliegue en el borde: con cuantizaciones de 0,5 a 0,9 GB, puede ejecutarse en dispositivos con recursos limitados (edge, on-device) sin conexion a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El dataset DeixisBench figura como conjunto de entrenamiento/evaluacion, pero no se incluyen metricas numericas en la model card consultada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con cuantizaciones Q2_K a Q5_K_M; unos 0,9 GB con Q8_0 y 1,6 GB con f16; sumar 0,2-0,3 GB del proyector multimodal mmproj.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU. Para lotes grandes o baja latencia, GPU de datacenter (A100, H100) no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, integradas con suficiente memoria compartida) e incluso en moviles y SBCs con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI requeririan los pesos en safetensors del modelo base. El repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de grounding, por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- La model card del repositorio GGUF no documenta arquitectura detallada, contexto, datos de entrenamiento ni evaluacion; la informacion tecnica es muy limitada.
- El modelo esta especializado en grounding de pantallas de juego; su rendimiento en UIs de escritorio o web genericas no esta documentado y puede degradarse.
- Riesgo de alucinacion de coordenadas: al ser un modelo pequeno, puede devolver cajas plausibles pero incorrectas; conviene validar con umbrales de confianza.
- La capacidad de refusal puede producir falsos rechazos en elementos validos poco representados.
- Cobertura linguistica limitada a seis idiomas; el castellano no figura entre los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base eschatialabs/Deixis-0.8B-Games.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la precision del grounding; para produccion se recomienda Q4_K_M o superior.
- No se han publicado resultados de benchmarks que permitan estimar el rendimiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Deixis-0.8B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Deixis-0.8B-Games-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
