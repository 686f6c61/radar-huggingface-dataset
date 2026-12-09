# manina-ai/Manina-4B-HD-1.1-GGUF

## Resumen

Manina-4B-HD-1.1-GGUF es la distribucion oficial en formato GGUF del modelo multimodal Manina-4B-HD-1.1, desarrollado por manina-ai. Se trata de un modelo vision-language de 4.326 millones de parametros especializado en GUI grounding: dada una captura de pantalla y una instruccion en lenguaje natural, devuelve las coordenadas del elemento de interfaz solicitado en forma de bounding box JSON con escala relativa 0-1000. La version 1.1 corrige el defecto de la 1.0, que decodificaba coordenadas mediante una cabeza espacial externa (`locator.safetensors`) que `convert_hf_to_gguf.py` no exportaba, provocando que las conversiones GGUF de terceros puntuaran 0 % en ScreenSpot-v2.

El modelo esta pensado para agentes moviles y computer-use: automatizacion de telefonos, escritorio y navegador mediante clics inferidos a partir de capturas. La distribucion GGUF incluye el proyector visual `mmproj` (F16 de 641 MB o Q8_0 de 350 MB) con un presupuesto de 1.280 tokens visuales fijado internamente, y funciona con `llama-server`, LM Studio y Ollama usando el pipeline estandar de chat multimodal de `llama.cpp`.

Su relevancia actual radica en que ofrece grounding de alta precision (hasta 94,21 % en el subconjunto movil de ScreenSpot-v2 con F16) en un paquete de 2,62 GB (Q4_K_M) que cabe en portatiles y Apple Silicon, con licencia de investigacion propia que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base Qwen3.5, segun tags) con proyector visual `mmproj` y decodificador de grounding integrado |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de `llama-server` usan `-c 4096`) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16; proyector visual en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | manina-research-1.0 (license: other) |
| Formato de pesos | GGUF (safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 (indicado en los tags) y anade un proyector visual que comprime la imagen a un maximo de 1.280 tokens visuales, integrado en el fichero `mmproj`. La innovacion clave de la version 1.1 es que el decodificador genera directamente la estructura `{"bbox_2d": [x1, y1, x2, y2]}` en coordenadas relativas 0-1000 mediante el chat multimodal estandar de `llama.cpp`, sin depender de cabezas de lectura espacial externas. Esto elimina la necesidad de gramaticas personalizadas: la evaluacion reportada se hizo con `llama-server` en modo greedy (`temperature=0`) y sin gramatica custom, obteniendo un 100 % de tasa de JSON valido en las tres cuantizaciones evaluadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el articulo arXiv:2612.00985 como referencia tecnica del modelo base, pero no detalla el proceso de entrenamiento en el texto proporcionado. La variante con `manina_hd.py` sobre el repo safetensors ofrece lectura espacial en una sola pasada con puntuaciones de confianza calibradas de presencia e IoU, capacidad que no se traslada al GGUF.

## Capacidades

- GUI grounding: localiza elementos de interfaz en capturas de pantalla y devuelve bounding boxes en JSON con coordenadas relativas 0-1000.
- Agentes moviles: identificacion de botones, iconos y campos de texto en pantallas de telefono (evaluado en el subconjunto movil de ScreenSpot-v2).
- Computer-use en escritorio y web: grounding sobre capturas de escritorio y paginas web.
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` con proyector visual integrado.
- Salida estructurada: genera JSON valido de forma consistente (100 % de tasa reportada) sin gramaticas forzadas.
- Integracion con API compatible OpenAI mediante `llama-server` (`/v1/chat/completions`).
- Compatibilidad con LM Studio y Ollama, ademas de la CLI `llama-mtmd-cli`.
- No se documentan capacidades de tool calling, razonamiento multi-paso generico, audio ni modo thinking; el foco es el grounding visual.

## Casos de uso

- Automatizacion de telefonos: un agente captura la pantalla, pide al modelo la bounding box del boton objetivo y ejecuta el toque en las coordenadas calculadas; el ejemplo del repo `esp32-iphone-agent` demuestra su uso sobre hardware real.
- Testing de aplicaciones moviles: generar toques automatizados sobre builds de CI para pruebas de regresion de UI, usando Q4_K_M (2,62 GB) en runners con GPU modesta.
- RPA de escritorio: sustituir selectores fragiles por grounding visual en flujos de oficina (formularios, menus, dialogos) que cambian de posicion entre versiones.
- Navegacion web asistida: localizar enlaces, botones de envio o campos de busqueda en capturas de paginas para agentes de navegador.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a coordenadas de clic para usuarios con dificultades motoras.
- Prototipado en portatil: con Q4_K_M o Q4_K_S y `mmproj-Q8_0` (350 MB) se puede desplegar en Apple Silicon o portatiles con poca VRAM para iterar prompts de grounding sin infraestructura dedicada.
- Evaluacion comparativa de agentes: usar las tasas reportadas por cuantizacion (F16, Q8_0, Q4_K_M) para medir la perdida de precision al comprimir en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados verificados en ScreenSpot-v2 (1.272 items) con `llama-server` estandar, `temperature=0` y `mmproj-F16`:

| Cuantizacion | Tamano (+ mmproj F16) | JSON valido | Movil texto (290) | Movil icono (211) | Movil total (501) | Escritorio (334) | Web (437) | Total (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 | 8,07 GB | 100,00 % | 97,59 % | 89,57 % | 94,21 % (472) | 94,01 % (314) | 88,33 % (386) | 92,14 % (1172) |
| Q8_0 | 4,29 GB | 100,00 % | 97,59 % | 89,10 % | 94,01 % (471) | 93,71 % (313) | 88,10 % (385) | 91,90 % (1169) |
| Q4_K_M | 2,62 GB | 100,00 % | 97,24 % | 89,10 % | 93,81 % (470) | 93,11 % (311) | 88,56 % (387) | 91,82 % (1168) |

La degradacion de F16 a Q4_K_M es de apenas 0,32 puntos porcentuales en el total, lo que indica que la cuantizacion de 4 bits es practicamente equivalente para esta tarea. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB con Q4_K_M + `mmproj-F16` (2,62 + 0,64 GB) y unos 5 GB con Q8_0 + `mmproj-F16`; la variante Q4_K_S + `mmproj-Q8_0` baja a unos 2,8 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para Q4_K_M; A100/H100 no son necesarias dado el tamano, pero aceleran el throughput en despliegues concurrentes.
- Cabe en GPU consumer: si, en RTX 3060/4060 en adelante; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: `llama-server` (API compatible OpenAI), `llama-mtmd-cli`, LM Studio y Ollama; requiere una build reciente de `llama.cpp` con soporte `qwen35`.
- Latencia y throughput: no disponibles en la informacion proporcionada; los ejemplos recomiendan `max_tokens=32` y `temperature=0` para minimizar la generacion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de grounding (parametros, contexto, benchmarks) para una comparacion cuantitativa fiable. Como referencia cualitativa, el propio autor senala que las conversiones GGUF de terceros de la version 1.0 puntuaban 0 % en ScreenSpot-v2 frente al 92,14 % de esta 1.1, lo que ilustra la dependencia del pipeline de conversion. Comparativa con alternativas externas: no disponible.

## Limitaciones y advertencias

- Licencia manina-research-1.0: restricciones para uso comercial; existe una API comercial aparte (Manina Lite, 640 tokens) para ese fin. Revisar el fichero LICENSE antes de desplegar en produccion.
- El modelo esta especializado en grounding de UI; no es un asistente general y no se documentan capacidades de razonamiento, codigo o matematicas.
- Los benchmarks reportados son de ScreenSpot-v2, un conjunto acotado; el rendimiento en interfaces fuera de distribucion (apps nativas raras, temas oscuros inusuales, resoluciones extremas) puede degradarse.
- La tasa de acierto en iconos moviles (89-90 %) es notablemente inferior a la de texto (97-98 %), por lo que los flujos con iconos ambiguos requieren verificacion.
- El contexto de inferencia en los ejemplos es de 4.096 tokens; no se documenta la ventana maxima real del modelo base.
- Riesgo de alucinacion de coordenadas: el modelo siempre devuelve un JSON valido, pero la caja puede no corresponder al elemento si este no existe en la captura; conviene validar con IoU o con la cabeza de confianza del repo safetensors.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento con instrucciones en castellano sin evaluacion previa.
- La build de `llama.cpp` debe soportar `qwen35`; versiones antiguas pueden fallar al cargar el modelo o el proyector.

## Enlaces

- Repositorio GGUF: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Repo base safetensors: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Articulo: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Agente movil ESP32/iPhone: https://github.com/onehumanbeing/esp32-iphone-agent
- API comercial Manina Lite: https://manina.ai/llm
- Licencia: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF/blob/main/LICENSE
