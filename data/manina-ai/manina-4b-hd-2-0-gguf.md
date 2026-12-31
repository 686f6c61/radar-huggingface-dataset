# manina-ai/Manina-4B-HD-2.0-GGUF

## Resumen

Manina-4B-HD-2.0-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Manina-4B-HD-2.0, desarrollado por manina-ai. Se trata de un modelo vision-language orientado especificamente a *grounding* de interfaz grafica (GUI grounding) y automatizacion de agentes de ordenador y movil: recibe una captura de pantalla y una descripcion textual de un elemento y devuelve la coordenada donde hay que pulsar.

El modelo parte de Qwen/Qwen3.5-4B como base y anade un cabezal espacial nativo unico (sin cabezales espaciales externos), con 4.326.350.848 parametros en total. El repositorio GGUF incluye los decodificadores cuantizados y los proyectores de vision (`mmproj`), disenado para ejecutarse en `llama.cpp`, Ollama y LM Studio con la plantilla de chat configurada con las etiquetas think desactivadas por defecto y hasta 3.584 tokens visuales.

Su relevancia actual radica en que lleva el grounding de pantallas a hardware de consumo: la cuantizacion Q4_K_M ocupa 2,7 GB e informa de un 94,34 % de precision en ScreenSpot-v2 en todos sus items, lo que permite ejecutar agentes de control de GUI en local sobre portatiles sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen/Qwen3.5-4B con cabezal espacial nativo (single-head) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el proyector de vision admite hasta 3.584 tokens visuales |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16; proyector de vision mmproj-F16 y mmproj-Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | manina-research-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (con libreria gguf y compatibilidad con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo es un modelo multimodal de tipo vision-language construido sobre `Qwen/Qwen3.5-4B`. Incuye un codificador de vision cuyos features son proyectados al espacio del modelo de lenguaje mediante `mmproj`, y un cabezal espacial nativo que predice directamente puntos de interaccion (tap/click) a partir de la captura y la instruccion. El proceso de cuantizacion genera, para cada tamano, un decodificador y el proyector de vision separado, siendo `mmproj-F16.gguf` (642 MB) la opcion recomendada y `mmproj-Q8_0.gguf` (350 MB) la alternativa para dispositivos con poca VRAM.

No se dispone de informacion detallada sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas adicionales en la model card del repositorio GGUF. La model card destaca que el modelo funciona con `enable_thinking = false` fijado en la plantilla de chat y que soporta hasta 3.584 tokens visuales a traves de `mmproj`.

## Capacidades

- GUI grounding: localizacion de elementos en capturas de pantalla mediara descripciones textuales (puntos de interaccion).
- Entrada de imagen y texto (pipeline `image-text-to-text`).
- Soporte de agentes de ordenador (*computer-use*) y agentes de movil (*mobile-agent*).
- Evaluado especificamente en ScreenSpot-v2, ScreenSpot-Pro, OSWorld-G y Midscene Grounding Benchmark.
- Modo conversacional.
- Compatibilidad con `llama.cpp`, Ollama y LM Studio, con plantilla de chat que desactiva las etiquetas think por defecto.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de dispositivos moviles: el modelo puede recibir la captura de una pantalla de iPhone o Android y devolver la coordenada donde pulsar para completar acciones como abrir Ajustes o activar Wi-Fi; su evaluacion de 95,21 % en el subconjunto movil de ScreenSpot-v2 lo hace adecuado para este escenario.
- Agentes de escritorio para control de aplicaciones: con 95,51 % en el subconjunto de escritorio de ScreenSpot-v2, puede integrarse en flujos automaticos que identifican botones y campos en ventanas de escritorio.
- Automatizacion de pruebas de interfaz web: el 92,45 % en el subconjunto web de ScreenSpot-v2 permite usarlo para localizar elementos en paginas y disparar clics en pipelines de testing.
- Ejecucion local en portatil para asistentes personales: el archivo Q4_K_M (2,7 GB) se ejecuta en Ollama o LM Studio en portatiles y Apple Silicon, permitiendo un agente de control de GUI sin conexion externa.
- Integracion en CI/CD de pruebas GUI: puede desplegarse con `llama-server` y su endpoint `/v1/chat/completions` para servir peticiones de localizacion en pipelines automaticos.
- Aplicaciones de accesibilidad: el modelo puede traducir descripciones en lenguaje natural a coordenadas de pantalla para asistir a usuarios con dificultades para navegar interfaces.
- Control remoto asistido de telefonos: la model card menciona una CLI de Manina (`npm i -g manina`) que utiliza el modelo para manejar dispositivos iOS y Android desde Mac o Windows.

## Benchmarks y rendimiento

Resultados publicados en la model card para ScreenSpot-v2 (1.272 items, servicio `llama-server` estandar, temperatura 0, mmproj-F16):

| Cuantizacion | Tamano (+ mmproj-F16) | Modo de prompt | Tasa valida | Movil (501) | Escritorio (334) | Web (437) | Total (1.272) |
|---|---:|---|---:|---:|---:|---:|---:|
| Q4_K_M (recomendado portatil) | 2,7 GB | `computer_use` (@2560) | 100,0 % | 95,21 % | 95,51 % | 92,45 % | 94,34 % |
| Q8_0 (recomendado HQ) | 4,3 GB | `computer_use` (@2560) | 100,0 % | 94,41 % | 95,51 % | 91,76 % | 93,79 % |
| F16 | 8,1 GB | JSON `bbox_2d` (@1280) | 99,92 % | 88,02 % | 90,72 % | 83,98 % | 87,34 % |
| Q8_0 | 4,3 GB | JSON `bbox_2d` (@1280) | 99,92 % | 88,02 % | 91,02 % | 83,75 % | 87,34 % |
| Q4_K_M | 2,7 GB | JSON `bbox_2d` (@1280) | 97,80 % | 87,03 % | 90,12 % | 81,01 % | 85,77 % |

En el Midscene Grounding Benchmark v1.19.0 (200 items), `llama-server` con Q8_0 en modo `computer_use` obtiene un 59,0 % global (100 % de llamadas validas; movil 65,0 %, web 53,0 %). La model card senala que el prompt de sistema `computer_use` aporta entre 6,5 y 8,6 puntos porcentuales respecto al prompt JSON auxiliar. Tambien se reporta un 76,60 % en OSWorld-G-Refined para el modelo safetensors base.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 a 3,4 GB para cuantizaciones Q4 y Q6 sumando el proyector `mmproj-Q8_0` (350 MB) o `mmproj-F16` (642 MB); 4,3 GB para Q8_0; 8,1 GB para F16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 o superiores con Q4_K_M, y en Apple Silicon (portatiles) segun la model card.
- GPU recomendadas: no especificadas en la informacion disponible; la model card orienta Q4_K_M a portatiles y Apple Silicon y Q8_0 a entornos de mayor calidad.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (`ollama run hf.co/manina-ai/Manina-4B-HD-2.0-GGUF:Q4_K_M --think=false`), LM Studio.
- Latencia y throughput estimados: no disponibles; la model card menciona una API alojada de baja latencia de Manina AI (Manina-4B-Lite) como alternativa.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no ofrece tablas comparativas frente a otras alternativas de grounding, por lo que no se puede realizar una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato/disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-2.0-GGUF | 4,3B | No disponible (hasta 3.584 tokens visuales) | 94,34 % ScreenSpot-v2 (Q4_K_M) | manina-research-1.0 | GGUF en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han publicado detalles sobre sesgos, datos de entrenamiento ni comportamiento fuera de las tareas de grounding.
- Riesgo de alucinacion de coordenadas cuando la captura contiene elementos ambiguos o de baja resolucion; los modos JSON (`bbox_2d`) reducen precision frente al modo `computer_use`.
- La longitud de contexto en texto no esta disponible; el limite conocido es el de 3.584 tokens visuales en `mmproj`.
- La licencia `manina-research-1.0` (etiquetada como `other`) puede restringir el uso comercial; es necesario consultar el archivo LICENSE del repositorio antes de usarlo en produccion.
- Los idiomas soportados no están documentados, por lo que el rendimiento en instrucciones en castellano no es verificable.
- El modelo esta especializado en grounding de GUI; no esta pensado como un asistente generalista y su calidad fuera de esa tarea no esta evaluada.
- El projector de vision es obligatorio para entrada de imagen; el despliegue sin `mmproj` no permite entrada multimodal.
- Aunque se reporta un 59,0 % en Midscene Grounding Benchmark, el rendimiento global en escenarios reales de agentes complejos puede ser menor que las cifras de ScreenSpot-v2.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/manina-ai/Manina-4B-HD-2.0-GGUF
- Modelo base (safetensors): https://huggingface.co/manina-ai/Manina-4B-HD-2.0
- Licencia: https://huggingface.co/manina-ai/Manina-4B-HD-2.0-GGUF/blob/main/LICENSE
- Demo ZeroGPU: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-2.0-Demo
- API de Manina AI: https://manina.ai/llm?ref=hf&utm_source=hf&utm_medium=model_card&utm_campaign=manina_hd_2_0_gguf&utm_content=top-entry
- Abrir en LM Studio: https://huggingface.co/manina-ai/Manina-4B-HD-2.0-GGUF?local-app=lmstudio
