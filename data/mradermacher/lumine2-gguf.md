# mradermacher/Lumine2-GGUF

## Resumen

Lumine2 es un modelo multimodal de tipo agente generalista disenado para operar en entornos interactivos en tiempo real mediante teclado y raton. Lo desarrolla LumineResearch y esta orientado a tareas de game-agent y automatizacion de interfaces graficas, es decir, percibir la pantalla, razonar sobre el estado del juego o de la aplicacion y emitir acciones de entrada. El modelo base cuenta con aproximadamente 9.197 millones de parametros (9,2 B) segun los pesos en safetensors publicados, y se distribuye bajo licencia Apache 2.0.

La version aqui descrita es la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en entornos con llama.cpp y herramientas compatibles, incluyendo el suplemento multimodal `mmproj` necesario para el procesamiento de imagenes. El modelo soporta ingles y chino, y esta etiquetado como compatible con endpoints conversacionales.

Su relevancia actual radica en la creciente demanda de agentes capaces de interactuar con interfaces reales (juegos, aplicaciones de escritorio, flujos de trabajo GUI) en lugar de limitarse a texto. La disponibilidad de cuantizaciones GGUF desde 4,1 GB (Q2_K) hasta 18,5 GB (f16) facilita el despliegue en hardware de consumo, aunque la informacion publica sobre arquitectura interna, contexto y datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con soporte de entrada visual via mmproj) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Las etiquetas indican que es un modelo multimodal con capacidad de procesar entradas visuales (el paquete incluye un `mmproj`, proyeccion multimodal tipica de modelos vision-lenguaje en el ecosistema GGUF) y que esta especializado como agente generalista con control de teclado y raton. El modelo base es `LumineResearch/Lumine2`, y el dataset de entrenamiento referenciado es `LumineResearch/Lumine2-data`.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion alternativos. La informacion disponible se limita a las etiquetas del repositorio y a los metadatos de cuantizacion.

## Capacidades

- Procesamiento multimodal: acepta entradas visuales (capturas de pantalla) ademas de texto, segun la presencia del suplemento `mmproj`.
- Control de teclado y raton: emision de acciones de entrada para interactuar con juegos y aplicaciones de escritorio.
- Agente generalista: orientado a tareas multi-paso en entornos interactivos.
- Operacion en tiempo real: etiquetado como `real-time`, pensado para bucles de percepcion-accion con baja latencia.
- Conversacion: compatible con endpoints conversacionales.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Automatizacion de pruebas de videojuegos: el modelo puede observar la pantalla y emitir acciones de teclado y raton para recorrer menus, reproducir bugs o validar flujos de UI de forma automatizada, reduciendo la necesidad de scripts fragiles.
- Agentes de juego autonomos: integrado en un bucle de captura de pantalla y envio de entradas, permite que un agente juegue o asista en juegos compatibles con control de teclado y raton.
- Automatizacion de tareas de escritorio (RPA): sustituye o complementa scripts de automatizacion al interpretar visualmente la interfaz y decidir la siguiente accion, util en aplicaciones sin API.
- Asistente de accesibilidad: ayuda a usuarios con dificultades motoras traduciendo instrucciones en lenguaje natural a secuencias de entrada concretas sobre la interfaz.
- Generacion de trayectorias para entrenamiento de agentes: puede usarse para producir datos de interaccion (observacion-accion) que alimenten el entrenamiento de otros agentes.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_M (5,9 GB) y Q4_K_S (5,6 GB), es viable ejecutarlo en GPUs de consumo para prototipado de agentes sin depender de la nube.
- Investigacion en agentes multimodales: sirve como base para experimentar con politicas de accion, recompensas y evaluacion en entornos interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB (Q2_K), 5,6-5,9 GB (Q4_K_S / Q4_K_M), 6,6-6,8 GB (Q5_K_S / Q5_K_M), 7,7 GB (Q6_K), 9,9 GB (Q8_0) y 18,5 GB (f16). A estas cifras hay que sumar el suplemento multimodal (0,7 GB en Q8_0 o 1,0 GB en f16) y el espacio para el contexto KV.
- GPU recomendadas: para f16 o Q8_0, GPUs con 16-24 GB (RTX 4090, A100 40 GB); para cuantizaciones Q4-Q5, GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q6_K en GPUs de 8 GB o mas; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y otros entornos compatibles con GGUF. El modelo base puede servirse con transformers; no se confirma soporte de vLLM o TGI para esta version cuantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento que permitan una comparativa rigurosa con modelos de la misma categoria. A continuacion se comparan caracteristicas objetivas conocidas.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Lumine2 (este) | 9,2 B | no disponible | Apache 2.0 | Agente multimodal juego/GUI (en, zh) |
| Modelos VLM genericos de ~7-9 B | ~7-9 B | variable | variable | Vision-lenguaje general, sin control de entrada |
| Agentes GUI especializados | no disponible | no disponible | variable | Automatizacion de interfaces |

No se dispone de resultados de benchmarks para Lumine2 que permitan comparar calidad frente a alternativas concretas.

## Limitaciones y advertencias

- Informacion tecnica muy limitada: no se publican contexto maximo, arquitectura detallada ni regimen de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- Idiomas restringidos a ingles y chino; el castellano no esta soportado de forma declarada.
- Riesgo de alucinacion y de acciones erroneas en entornos interactivos: un agente que emite entradas de teclado y raton puede provocar efectos no deseados si no se supervisa.
- La cuantizacion Q2_K y Q3_K_S degradan la calidad; se recomienda Q4_K_M o superior para uso practico.
- El paquete `mmproj` es imprescindible para el procesamiento visual; sin el, el modelo pierde su capacidad multimodal.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `LumineResearch/Lumine2` y del dataset.
- No se confirma soporte de tool calling ni de modo de razonamiento extendido.
- Fecha de creacion del repositorio (2026-12-03) y bajo numero de descargas (635) y likes (1) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Dataset de entrenamiento: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Lumine2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Lumine2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
