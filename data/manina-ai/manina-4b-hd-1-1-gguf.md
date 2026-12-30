# manina-ai/Manina-4B-HD-1.1-GGUF

## Resumen

Manina-4B-HD-1.1-GGUF es la distribucion oficial en formato GGUF del modelo multimodal Manina-4B-HD-1.1 de manina-ai, un modelo vision-language de 4.326.350.848 parametros disenado especificamente para gui-grounding y agentes moviles (computer-use sobre pantallas reales de telefono y escritorio). El modelo resuelve el problema de convertir una captura de pantalla y una instruccion en lenguaje natural en una coordenada o caja delimitadora accionable, devolviendo JSON con formato `{"bbox_2d": [x1, y1, x2, y2]}` en coordenadas relativas 0-1000.

La version 1.1 corrige un fallo critico de la 1.0: aquella decodificaba coordenadas mediante una cabeza espacial externa (`locator.safetensors`) que `llama.cpp` no exporta, por lo que las conversiones GGUF de terceros puntuaban 0 %. La 1.1 genera las cajas de forma nativa mediante chat multimodal estandar de `llama.cpp`, con el presupuesto de tokens visuales limitado a 1.280 dentro del `mmproj`. Segun la model card, con `llama-server` sin gramatica personalizada alcanza un 91,90 % en ScreenSpot-v2 completo (1.272 items) con Q8_0 y un 93,81 % en el subconjunto movil con Q4_K_M.

Su relevancia practica reside en que permite ejecutar un agente de interfaz grafica en local con menos de 3 GB de pesos cuantizados (Q4_K_M: 2,62 GB) mas un proyector visual de 641 MB, compatible con Ollama, LM Studio y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer multimodal (etiqueta `qwen3.5` en la model card); proyector visual `mmproj` con presupuesto de 1.280 tokens visuales |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 (decoder); F16 y Q8_0 para `mmproj` |
| Idiomas soportados | no disponible |
| Licencia | `other` / `manina-research-1.0` |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

Tambien disponible la informacion de pesos: el repo ocupa 26,5 GB en total e incluye los siguientes ficheros:

| Fichero | Tipo | Tamano | Notas |
|---|---|---|---|
| `mmproj-F16.gguf` | Proyector visual | 641 MB | Requerido para entrada de imagen; presupuesto de 1.280 tokens |
| `mmproj-Q8_0.gguf` | Proyector visual | 350 MB | Variante compacta de 8 bits |
| `Manina-4B-HD-1.1-Q4_K_S.gguf` | Decoder texto + grounding | 2,45 GB | Huella minima |
| `Manina-4B-HD-1.1-Q4_K_M.gguf` | Decoder texto + grounding | 2,62 GB | Recomendado por defecto (portatiles, Apple Silicon) |
| `Manina-4B-HD-1.1-Q5_K_M.gguf` | Decoder texto + grounding | 2,96 GB | Cuantizacion 5 bits equilibrada |
| `Manina-4B-HD-1.1-Q6_K.gguf` | Decoder texto + grounding | 3,32 GB | Cuantizacion 6 bits casi sin perdida |
| `Manina-4B-HD-1.1-Q8_0.gguf` | Decoder texto + grounding | 4,29 GB | Recomendado para maxima calidad (8 bits) |
| `Manina-4B-HD-1.1-F16.gguf` | Decoder texto + grounding | 8,07 GB | Referencia completa en FP16 |

## Arquitectura y entrenamiento

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; todos esos datos estan no disponibles. Si se explicita la arquitectura multimodal: un decoder de texto acoplado a un proyector visual separado (`mmproj`), sobre una base etiquetada como `qwen3.5`, con `pipeline_tag` `image-text-to-text`. El proyector visual impone un limite fijo de 1.280 tokens visuales por imagen, lo que acota la carga de atencion en inferencia.

La innovacion tecnica relevante de la version 1.1 es la codificacion nativa del grounding espacial. En lugar de depender de una cabeza de lectura espacial externa opcional, el modelo emite cajas delimitadoras como texto JSON estandar con coordenadas relativas en el rango 0-1000, lo que lo hace directamente consumible por el chat multimodal de `llama.cpp` sin gramaticas ni postprocesado personalizado. El modelo se distribuye tambien con checkpoint de pesos completos en safetensors (`manina-ai/Manina-4B-HD-1.1`) que, segun la model card, expone ademas puntuaciones calibradas de presencia e IoU mediante `manina_hd.py`.

## Capacidades

- Grounding de interfaz grafica: localiza elementos (iconos, texto, botones) en capturas de pantalla y devuelve cajas delimitadoras `bbox_2d` en coordenadas relativas 0-1000.
- Agentes moviles y computer-use: soporta el bucle percibir-captura-localizar-accion propio de agentes que operan telefonos y escritores reales.
- Entrada de imagen y texto conjuntos (pipeline `image-text-to-text`) con generacion de texto asociada.
- Soporte de conversacion multiturno (tag `conversational`) y modo de razonamiento desactivable mediante la etiqueta think (la model card exemple `--think=false` en Ollama).
- Compatibilidad con tool calling/function calling: no documentada en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Vision general, audio y otras modalidades: no disponibles; la aplicacion documentada es el grounding de pantallas.

## Casos de uso

- Automatizacion de tareas de escritorio: integrar el modelo en un agente local que capture la pantalla, invoque el modelo via `llama-server` (API OpenAI compatible) y ejecute el clic en la coordenada devuelta. Es adecuado porque el modelo emite JSON valido con el 100 % de tasa en los tres GGUF evaluados.
- Control de telefonos reales desde PC: la model card documenta explicitamente un flujo en el que el modelo localiza los elementos en el telefono y la CLI `manina` ejecuta el toque; util para pruebas reproducibles de aplicaciones moviles.
- QA de accesibilidad y automatizacion de pruebas de UI: sustituir localizadores fragiles (XPath, ids) por grounding visual, gracias a un 93,81 % en ScreenSpot-v2 movil con Q4_K_M.
- Agentes de soporte remoto asistido: dado un problema del usuario, el agente identifica el control a pulsar en la pantalla compartida; el bajo tamano del Q4_K_M (2,62 GB) permite ejecucion en el mismo portatil.
- Automatizacion de escritorio para procesos internos (formularios, tareas repetitivas en aplicaciones sin API): el modelo localiza campos y botones de forma independiente del software.
- Prototipado e investigacion en grounding: la distribucion GGUF facilita reproducir el baseline de ScreenSpot-v2 en `llama.cpp` con `mmproj-F16` y temperatura greedy.
- Despliegue en edge/LM Studio: `lms get` descarga Q4_K_M directamente en LM Studio y se ejecuta en Apple Silicon o portatiles con GPU integrada.

## Benchmarks y rendimiento

Evaluacion end-to-end con `llama-server` estandar (endpoint `/v1/chat/completions`, `temperature=0`, `mmproj-F16.gguf`) sobre los 1.272 items de ScreenSpot-v2:

| Cuantizacion | Tamano (+ `mmproj-F16`) | Tasa JSON valido | Mobile Text (290) | Mobile Icon (211) | Mobile Total (501) | Desktop (334) | Web (437) | Total (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 | 8,07 GB | 100,00 % | 97,59 % | 89,57 % | 94,21 % (472) | 94,01 % (314) | 88,33 % (386) | 92,14 % (1172) |
| Q8_0 | 4,29 GB | 100,00 % | 97,59 % | 89,10 % | 94,01 % (471) | 93,71 % (313) | 88,10 % (385) | 91,90 % (1169) |
| Q4_K_M | 2,62 GB | 100,00 % | 97,24 % | 89,10 % | 93,81 % (470) | 93,11 % (311) | 88,56 % (387) | 91,82 % (1168) |

La perdida por cuantizar de F16 a Q4_K_M es de 0,32 puntos porcentuales en total, frente a una reduccion de tamano de 8,07 GB a 2,62 GB. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M (2,62 GB) mas `mmproj-F16` (641 MB) se puede ejecutar con holgura en GPU de 8 GB; con Q4_K_M y `mmproj-Q8_0` (350 MB) cabe en GPU de 4-6 GB. Q8_0 + `mmproj-F16` (~4,9 GB) requiere GPU de 8 GB o superior.
- GPU recomendadas: no se especifican en la model card. Por tamano, RTX 3060/4060/4090, Apple Silicon (unified memory) y cualquier GPU con 6-8 GB son suficientes para las cuantizaciones recomendadas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060/4090 y Apple Silicon con Q4_K_M; la model card lo etiqueta explicitamente como recomendado para portatiles y Apple Silicon.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/manina-ai/Manina-4B-HD-1.1-GGUF:Q4_K_M --think=false`), LM Studio (`lms get`). Requiere una build reciente de `llama.cpp` con soporte del tipo `qwen35` (mencio parcial en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencias funcionales de la misma tarea (grounding de interfaz) hay modelos como Qwen2.5-VL-3B/7B, UI-TARS y ShowUI, pero la ficha no dispone de sus cifras de ScreenSpot-v2 ni de sus condiciones de licencia en esta busqueda, por lo que no se ofrecen valores comparativos que pudieran resultar inventados. La principal ventaja verificada de este modelo es ser un GGUF oficial, listo para `llama.cpp`, con tasas de JSON valido del 100 % y grounding nativo en chat multimodal.

## Limitaciones y advertencias

- Licencia `manina-research-1.0` (etiqueta `other` en el Hub): es una licencia propia de investigacion; no hay indicacion en la model card de que permita uso comercial sin autorizacion, por lo que debe revisarse el texto completo antes de produccion.
- Sesgos conocidos: no documentados. El modelo se entrena sobre capturas de pantalla de ScreenSpot-v2 y aplicaciones tipicas; es esperable menor robustez en interfaces atipicas o idiomas no representados.
- Riesgo de alucinacion: es un modelo dedicado a localizar elementos; en items dificiles (iconos moviles, un 89,57 % con F16) puede devolver cajas plausibles pero incorrectas, sin senales calibradas de confianza (las puntuaciones IoU y presencia solo estan en el checkpoint safetensors con `manina_hd.py`).
- Limitaciones de contexto: no documentadas; los tokens visuales se limitan a 1.280 por imagen dentro del `mmproj`.
- Compatibilidad: requiere `llama.cpp` reciente con soporte del tipo de modelo `qwen35`; las conversiones GGUF de terceros de la version 1.0 no funcionaban (0 % por la cabeza externa).
- Para produccion: no hay datos de latencia, throughput ni estabilidad en entornos de alto volumen; la alternativa documentada de API alojada (Manina Lite) se cita con precio de 0,30 USD por 1.000 llamadas segun la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Repositorio safetensors base: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Licencia: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF/blob/main/LICENSE
- Paper: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repo del agente movil (ESP32 / iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- API comercial Manina Lite: https://manina.ai/llm
- Ejecucion en LM Studio: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF?local-app=lmstudio
