# manina-ai/Manina-4B-HD-1.1-GGUF

## Resumen

Manina-4B-HD-1.1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Manina-4B-HD-1.1, desarrollado por manina-ai. Se trata de un modelo vision-language de 4.326.350.848 parametros disenado especificamente para GUI grounding y computer use: recibe una captura de pantalla junto con una instruccion en lenguaje natural y devuelve las coordenadas del elemento de interfaz sobre el que hay que actuar, en formato JSON con `bbox_2d` en escala relativa 0-1000.

Su relevancia radica en que resuelve un cuello de botella concreto de los agentes moviles y de escritorio: la localizacion visual fiable de controles en pantallas reales. La version 1.1 elimina la dependencia de una cabeza de lectura espacial externa (`locator.safetensors`) que la version 1.0 no podia exportar a GGUF, permitiendo que las conversiones funcionen con `llama.cpp` estandar sin gramaticas personalizadas. El modelo esta construido sobre una base de la familia Qwen3.5 y se distribuye con un proyector de vision (`mmproj`) que limita automaticamente el presupuesto de tokens visuales a 1.280.

La ficha corresponde al repositorio GGUF, que ocupa 26,5 GB e incluye cuantizaciones desde Q4_K_S hasta F16, ademas de dos variantes de proyector visual. El modelo base en safetensors esta disponible por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basada en Qwen3.5, con proyector multimodal (`mmproj`) y decodificador de grounding |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | manina-research-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura vision-language de tipo transformer: un codificador visual que alimenta un proyector multimodal (`mmproj-F16.gguf` de 641 MB o `mmproj-Q8_0.gguf` de 350 MB) conectado al decodificador de texto y grounding, que en esta version genera directamente las cajas delimitadoras como texto estructurado. El presupuesto de tokens visuales esta limitado a 1.280 dentro del proyector, lo que acota el coste de atencion por imagen. La base declarada es Qwen3.5, y se requiere una compilacion reciente de `llama.cpp` con soporte para `qwen35`.

El entrenamiento se orienta a grounding de interfaz grafica, con evaluacion sobre ScreenSpot-v2 (1.272 elementos que cubren movil, escritorio y web). No se dispone de informacion publica en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La innovacion tecnica mas destacable de la version 1.1 es la eliminacion de la cabeza de lectura espacial externa de la 1.0, que hacia que las conversiones GGUF de terceros puntuaran 0 %; ahora el modelo emite `{"bbox_2d": [x1, y1, x2, y2]}` en coordenadas relativas 0-1000 mediante chat completion multimodal estandar.

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline `image-text-to-text`).
- GUI grounding: localizacion de elementos de interfaz en capturas de pantalla con salida JSON `bbox_2d` en escala 0-1000.
- Computer use y agentes moviles: interpretacion de instrucciones como "abre Ajustes y activa Wi-Fi" para producir acciones sobre pantalla.
- Soporte de grounding en tres dominios: movil (texto e iconos), escritorio y web.
- Salida estructurada con tasa de JSON valido del 100 % en todas las cuantizaciones evaluadas.
- Integracion con clientes compatibles con la API OpenAI de `/v1/chat/completions` mediante `llama-server`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de tool calling generico, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Automatizacion de pruebas de interfaz en movil: el modelo recibe una captura de pantalla y una instruccion y devuelve la caja del control a pulsar, lo que permite construir agentes de QA que validan flujos de aplicacion sin selectores de accesibilidad.
- Agentes de computer use en escritorio: integrado en un bucle de captura-accion, el modelo localiza botones y campos con precision del 93,11 % en el subconjunto de escritorio de ScreenSpot-v2 con Q4_K_M, suficiente para tareas de automatizacion de escritorio.
- Asistentes de accesibilidad: traduccion de ordenes en lenguaje natural a coordenadas de pantalla para usuarios con dificultades motoras, ejecutando el modelo en local con Q4_K_M (2,62 GB) en un portatil.
- Automatizacion de navegacion web: grounding sobre paginas renderizadas (88,56 % en el subconjunto web con Q4_K_M) para agentes que rellenan formularios o pulsan enlaces.
- Despliegue en dispositivos de baja VRAM: la variante Q4_K_S (2,45 GB) junto con `mmproj-Q8_0.gguf` (350 MB) permite ejecutar el modelo en equipos con menos de 4 GB de memoria dedicada, manteniendo mas del 91 % de precision global.
- Prototipado rapido con LM Studio u Ollama: al estar en GGUF, se puede cargar directamente en estas herramientas para evaluar el grounding antes de integrarlo en un pipeline de produccion.
- Control de dispositivos fisicos: el repositorio enlaza un agente ESP32/iPhone que usa el modelo para operar un telefono real, un escenario de robotica de consumo donde la latencia y el tamano del modelo son criticos.

## Benchmarks y rendimiento

Resultados verificados de ScreenSpot-v2 (1.272 elementos) con `llama-server` estandar, temperatura 0 y `mmproj-F16.gguf`:

| Cuantizacion | Tamano (+ mmproj-F16) | JSON valido | Movil texto (290) | Movil icono (211) | Movil total (501) | Escritorio (334) | Web (437) | Global (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 | 8,07 GB | 100,00 % | 97,59 % | 89,57 % | 94,21 % (472) | 94,01 % (314) | 88,33 % (386) | 92,14 % (1.172) |
| Q8_0 | 4,29 GB | 100,00 % | 97,59 % | 89,10 % | 94,01 % (471) | 93,71 % (313) | 88,10 % (385) | 91,90 % (1.169) |
| Q4_K_M | 2,62 GB | 100,00 % | 97,24 % | 89,10 % | 93,81 % (470) | 93,11 % (311) | 88,56 % (387) | 91,82 % (1.168) |

La perdida de precision al pasar de F16 a Q4_K_M es de 0,32 puntos porcentuales en el global, lo que hace de Q4_K_M la opcion recomendada por defecto. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparativas directas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB con Q4_K_S + mmproj-Q8_0, 3,0 GB con Q4_K_M + mmproj-F16, 4,9 GB con Q8_0 + mmproj-F16 y 8,7 GB con F16 + mmproj-F16 (suma de pesos mas margen para KV cache con `-c 4096`).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060 12 GB, RTX 4090 o A100/H100 para F16 sin restricciones. En Apple Silicon, Q4_K_M es la opcion recomendada para portatiles.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas (GTX 1650 4 GB, RTX 3050, RTX 4060, etc.) usando Q4_K_M o Q4_K_S.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj` y `-ngl 99`), LM Studio, Ollama. Requiere una compilacion reciente de `llama.cpp` con soporte para `qwen35`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona 100-300 ms por llamada para la API alojada Manina-4B-Lite, que no corresponde a esta variante GGUF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa se limita a la propia familia:

| Modelo | Parametros | Formato | Grounding ScreenSpot-v2 | Licencia |
|---|---|---:|---|---|
| Manina-4B-HD-1.1-GGUF (Q4_K_M) | 4,33 B | GGUF | 91,82 % global | manina-research-1.0 |
| Manina-4B-HD-1.1-GGUF (Q8_0) | 4,33 B | GGUF | 91,90 % global | manina-research-1.0 |
| Manina-4B-HD-1.1 (safetensors) | 4,33 B | safetensors | no disponible en esta ficha | manina-research-1.0 |
| Manina-4B-HD-1.0 (conversiones GGUF de terceros) | 4,33 B | GGUF | 0 % (cabeza `locator` no exportada) | no disponible |

Alternativas de terceros para GUI grounding (por ejemplo, modelos especializados en computer use de otros autores) no aparecen en la informacion proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Licencia `manina-research-1.0`: es una licencia de investigacion, no una licencia permisiva estandar; hay que revisar el archivo LICENSE antes de cualquier uso comercial. El propio autor ofrece una API comercial separada (Manina-4B-Lite), lo que sugiere restricciones en el uso comercial del modelo abierto.
- Riesgo de alucinacion de coordenadas: el modelo puede devolver cajas validas en formato JSON pero mal localizadas en interfaces no representadas en el entrenamiento; el subconjunto de iconos moviles es el mas debil (89,10 % con Q8_0).
- La salida es JSON valido el 100 % de las veces en la evaluacion, pero eso no garantiza que el elemento senalado sea el correcto; en produccion conviene validar con una comprobacion posterior o con la cabeza de lectura espacial del modelo safetensors.
- Requiere una compilacion reciente de `llama.cpp` con soporte `qwen35`; versiones antiguas no cargaran el modelo.
- El presupuesto de tokens visuales esta fijado en 1.280 dentro del `mmproj`, lo que limita la resolucion efectiva en pantallas muy densas.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto maxima; el ejemplo de despliegue usa 4.096 tokens de contexto, que puede ser insuficiente para conversaciones multi-turno largas.
- La model card incluye contenido promocional de la API alojada del autor; no debe confundirse con especificaciones tecnicas del modelo GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Modelo base (safetensors): https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Paper (arXiv 2612.00985): https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Agente movil en GitHub: https://github.com/onehumanbeing/esp32-iphone-agent
- API alojada y precios: https://manina.ai/llm
- CLI: https://manina.ai/cli
- Documentacion de la API: https://manina.ai/llm/docs
- Precios: https://manina.ai/pricing
