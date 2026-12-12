# manina-ai/Manina-4B-HD-1.1-GGUF

## Resumen
Manina-4B-HD-1.1-GGUF es la distribucion oficial de cuantizaciones GGUF del modelo multimodal Manina-4B-HD-1.1, desarrollado por manina-ai. Se trata de un modelo vision-lenguaje de 4.326.350.848 parametros (~4,3B) especializado en GUI grounding y automatizacion de agentes moviles (computer-use). Su proposito es recibir una captura de pantalla junto con una instruccion en lenguaje natural y devolver la coordenada o caja delimitadora del elemento de la interfaz sobre el que hay que actuar.

La version 1.1 corrige el principal defecto de la 1.0: mientras que esta ultima decodificaba coordenadas mediante una cabeza externa (`locator.safetensors`) que `convert_hf_to_gguf.py` no exportaba, la 1.1 genera de forma nativa el objeto `{"bbox_2d": [x1, y1, x2, y2]}` en coordenadas relativas 0-1000 a traves de la chat completion multimodal estandar de `llama.cpp`, con un presupuesto de 1.280 tokens visuales inyectado en el proyector `mmproj`.

El modelo esta pensado para ejecutarse en local sobre `llama.cpp`, LM Studio u Ollama, con cuantizaciones que van de 2,45 GB (Q4_K_S) a 8,07 GB (F16), lo que lo hace viable en portatiles y Apple Silicon. La relevancia actual radica en que ofrece un grounding de precision (94,01% en ScreenSpot-v2 mobile con Q8_0) sin depender de API externas, aunque su licencia `manina-research-1.0` condiciona el uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer multimodal (base Qwen3.5 segun tags), con proyector visual `mmproj` y decodificador de grounding |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible (ejemplo de despliegue con `-c 4096`; presupuesto visual de 1.280 tokens en `mmproj`) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16; proyector visual en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | manina-research-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (modelo base en safetensors: manina-ai/Manina-4B-HD-1.1) |

## Arquitectura y entrenamiento
El modelo es un vision-language de tipo image-text-to-text construido sobre una base etiquetada como Qwen3.5, con un proyector visual (`mmproj`) que limita automaticamente la entrada de imagen a 1.280 tokens visuales. La salida de grounding se emite como JSON con la clave `bbox_2d` y cuatro valores en escala relativa 0-1000, lo que permite integrarlo con cualquier cliente compatible con OpenAI sin gramaticas personalizadas. La distribucion GGUF incluye por separado el proyector visual (`mmproj-F16.gguf` de 641 MB o `mmproj-Q8_0.gguf` de 350 MB) y el decodificador de texto y grounding.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card unicamente referencia el paper arXiv:2612.00985 y menciona que la version 1.1 elimina la dependencia de la cabeza espacial externa de la 1.0, pasando a una generacion nativa de coordenadas dentro del flujo estandar de chat multimodal de `llama.cpp`.

## Capacidades
- GUI grounding: localizacion de elementos de interfaz sobre capturas de pantalla, devolviendo cajas `bbox_2d` en escala 0-1000.
- Agentes moviles y computer-use: interpretacion de instrucciones en lenguaje natural para decidir donde pulsar en Android o iOS.
- Salida JSON estructurada con tasa de validez del 100% en las cuantizaciones evaluadas (F16, Q8_0, Q4_K_M).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de conversacion multi-turno.
- Integracion con API compatible con OpenAI (`/v1/chat/completions`) a traves de `llama-server`.
- Compatibilidad declarada con `llama.cpp`, Ollama y LM Studio.
- Capacidades de tool calling, agentes multi-paso y multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras modalidades: no disponibles.

## Casos de uso
- Automatizacion de pruebas de interfaz movil: el modelo recibe una captura de pantalla y una instruccion ("abrir Ajustes y activar Wi-Fi") y devuelve la caja del elemento a pulsar, integrándose en frameworks de test end-to-end de apps Android e iOS.
- Agentes de accesibilidad: un asistente que traduce ordenes habladas o escritas en acciones concretas sobre la pantalla del dispositivo, usando el grounding para localizar botones e iconos con 94,01% de acierto en ScreenSpot-v2 mobile (Q8_0).
- RPA sobre aplicaciones sin API: automatizacion de flujos en aplicaciones de escritorio o web donde no existe interfaz programatica, apoyandose en el grounding de elementos visuales (88,10% en el split web con Q8_0).
- Asistente de soporte remoto: dado un screenshot enviado por un usuario, el modelo identifica el control relevante para guiarle paso a paso en la resolucion de un problema.
- Automatizacion de tareas en portatiles: con la cuantizacion Q4_K_M (2,62 GB) el modelo cabe en equipos con GPU consumer o Apple Silicon, permitiendo ejecutar agentes locales sin enviar capturas a la nube.
- Generacion de datasets de grounding: uso del modelo para etiquetar automaticamente capturas de pantalla con cajas delimitadoras, aprovechando la salida JSON nativa y la tasa de validez del 100%.
- Prototipado de agentes computer-use en investigacion: despliegue con `llama-server` y cliente OpenAI para experimentar con politicas de actuacion sobre GUI sin coste de API.

## Benchmarks y rendimiento
Resultados verificados en ScreenSpot-v2 (1.272 items) con `llama-server` estandar, `temperature=0` y `mmproj-F16.gguf`:

| Cuantizacion | Tamano (+ mmproj-F16) | JSON valido | Mobile Text (290) | Mobile Icon (211) | Mobile Total (501) | Desktop (334) | Web (437) | Total (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 | 8,07 GB | 100,00% | 97,59% | 89,57% | 94,21% (472) | 94,01% (314) | 88,33% (386) | 92,14% (1172) |
| Q8_0 | 4,29 GB | 100,00% | 97,59% | 89,10% | 94,01% (471) | 93,71% (313) | 88,10% (385) | 91,90% (1169) |
| Q4_K_M | 2,62 GB | 100,00% | 97,24% | 89,10% | 93,81% (470) | 93,11% (311) | 88,56% (387) | 91,82% (1168) |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3 GB con Q4_K_S (2,45 GB) + `mmproj-Q8_0` (350 MB); alrededor de 3,3 GB con Q4_K_M (2,62 GB) + `mmproj-F16` (641 MB); cerca de 5 GB con Q8_0 (4,29 GB) + `mmproj-F16`; en torno a 8,8 GB con F16 (8,07 GB) + `mmproj-F16`.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para Q4_K_M; RTX 3060/4060, RTX 4090, A100 o H100 para las variantes de mayor precision. La model card menciona explicitamente portatiles y Apple Silicon como destino de la Q4_K_M.
- Cabe en GPU consumer: si, con las cuantizaciones Q4 y Q5 en tarjetas de 6-8 GB; Q8_0 requiere 8 GB o mas.
- Opciones de despliegue: `llama.cpp` (`llama-server` con API compatible con OpenAI), Ollama y LM Studio. Requiere una build reciente de `llama.cpp` con soporte para `qwen35`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia de categoria, los modelos de GUI grounding de tamano similar (4B) suelen publicarse contra ScreenSpot-v2; sin embargo, no se aportan cifras de terceros que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | ScreenSpot-v2 mobile | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.1 (Q8_0) | ~4,3B | no disponible | 94,01% | manina-research-1.0 | GGUF en HF, API Lite de pago |
| Alternativas de grounding 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia `manina-research-1.0`: es una licencia de investigacion; el uso comercial requiere revisar el archivo LICENSE y, segun la model card, se ofrece una API comercial (Manina-4B-Lite) como alternativa. No se garantiza permiso de uso comercial del modelo abierto.
- La version 1.0 de este modelo producia 0% de acierto en conversiones GGUF de terceros por la cabeza espacial externa; es imprescindible usar los GGUF oficiales de la 1.1.
- La salida se limita al formato `bbox_2d` en escala 0-1000; no se documentan otras tareas de vision (descripcion de imagen, OCR, VQA) en la informacion disponible.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo de grounding, los errores se manifiestan como coordenadas incorrectas sobre la interfaz.
- Requiere una build reciente de `llama.cpp` con soporte `qwen35`; versiones antiguas pueden no cargar el modelo.
- El contexto de despliegue de referencia es 4096 tokens con un presupuesto visual de 1.280 tokens; capturas de muy alta resolucion o conversaciones largas pueden exceder ese margen.
- La model card incluye promocion de la API de pago del autor; conviene evaluar si el despliegue local cubre las necesidades antes de adoptar el servicio externo.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Modelo base (safetensors): https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Paper: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio de agente movil (ESP32 / iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- CLI de Manina: https://manina.ai/cli
- Documentacion de la API: https://manina.ai/llm/docs
- Precios de la API: https://manina.ai/pricing
- API Lite: https://manina.ai/llm
