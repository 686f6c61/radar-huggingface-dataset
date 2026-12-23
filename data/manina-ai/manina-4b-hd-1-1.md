# manina-ai/Manina-4B-HD-1.1

## Resumen

Manina-4B-HD-1.1 es un modelo vision-language de tipo image-text-to-text desarrollado por manina-ai, especializado en grounding visual de interfaz grafica (GUI grounding) para agentes moviles y computer-use. Esta construido como un fine-tune de Qwen/Qwen3.5-4B y cuenta con 4.659.865.088 parametros, con un presupuesto visual de 1.280 tokens (32x32 px por token visual fusionado) y sin recorte multi-turno.

Su relevancia reside en que resuelve el problema de localizar elementos en pantallas (iconos, botones, texto) en una sola pasada: la cabecera de lectura espacial externa (`manina_hd.py` + `locator.safetensors`) decodifica presencia del objetivo, caja delimitadora normalizada, punto de clic y confianza calibrada. Ademas, la version 1.1 corrige la generacion nativa de coordenadas en formato JSON `{"bbox_2d": [x1, y1, x2, y2]}` mediante transformers, vLLM y llama.cpp, lo que permite ejecutar el modelo en GGUF sin perder precision (frente al 0% de acierto de la version 1.0 convertida a GGUF sin su cabecera externa).

Los resultados publicados en ScreenSpot-v2 son 96,41% (483/501) en movil y 94,34% (1200/1.272) en el conjunto global mediante lectura espacial de una pasada, y 94,01% en movil con GGUF `Q8_0` en llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language basada en Qwen/Qwen3.5-4B (pipeline image-text-to-text) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto visual de 1.280 tokens; no se especifica la ventana de texto) |
| Tipos de cuantizacion | GGUF `Q8_0` y `Q4_K_M` (publicados en el repositorio GGUF oficial); otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | manina-research-1.0 (etiquetada como `license: other` en el Hub) |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo vision-language de la familia Qwen3.5, y se presenta como un fine-tune orientado a GUI grounding. La arquitectura subyacente es un transformer multimodal con fusión de tokens visuales: cada token visual fusionado cubre 32x32 px y el presupuesto total es de 1.280 tokens visuales, lo que evita el recorte iterativo (zoom-in) multi-turno. Sobre esa base, manina-ai anade una cabecera de lectura espacial externa (`locator.safetensors`, cargada mediante `manina_hd.py`, unas 139 lineas y sin dependencias mas alla de torch, transformers, safetensors y Pillow) que en una sola pasada emite presencia del objetivo, caja delimitadora normalizada `[x1, y1, x2, y2]`, punto de clic `(x, y)` y confianza calibrada.

En paralelo, la version 1.1 entrena la generacion nativa de coordenadas en texto: el modelo emite JSON `{"bbox_2d": [x1, y1, x2, y2]}` con coordenadas relativas en rango 0-1000 a traves de chat completion estandar, compatible con transformers, vLLM, llama.cpp, LM Studio y Ollama. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO. Existe una referencia a un articulo arXiv (2612.00985) asociado al modelo.

## Capacidades

- Localizacion de elementos de interfaz (GUI grounding) en capturas de pantalla: iconos, botones, texto y controles.
- Salida de caja delimitadora normalizada en JSON `{"bbox_2d": [x1, y1, x2, y2]}` con coordenadas relativas 0-1000.
- Salida de punto de clic `(x, y)` y confianza calibrada mediante la cabecera de lectura espacial de una pasada.
- Soporte de conversacion multi-turno en formato chat (pipeline image-text-to-text).
- Compatibilidad nativa con llama.cpp / GGUF, LM Studio, Ollama y vLLM para generacion de coordenadas.
- Presupuesto visual fijo de 1.280 tokens (32x32 px por token fusionado) sin recorte zoom-in.
- Capacidades de agente movil y computer-use (etiquetas `mobile-agent`, `computer-use`, `gui-grounding`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de telefonos moviles: el modelo recibe una captura de pantalla y una instruccion en lenguaje natural ("abre Ajustes y activa Wi-Fi") y devuelve el punto de clic para que un agente ejecute la accion; su precision del 96,41% en ScreenSpot-v2 movil lo hace adecuado para tareas de control de dispositivo.
- Agentes de computer-use de escritorio: grounding de elementos de interfaz en pantallas de aplicaciones para pipelines de automatizacion RPA, con salida JSON `bbox_2d` consumible directamente por el planificador del agente.
- Integracion en pipelines CI/CD de pruebas de UI: el modelo puede localizar controles en capturas de pantalla de builds para validar que los elementos esperados estan presentes y en la posicion correcta.
- Despliegue en dispositivo o edge con llama.cpp: gracias a los GGUF `Q8_0` y `Q4_K_M` y a la generacion nativa de coordenadas (94,01% en movil con `Q8_0`), puede ejecutarse en entornos sin GPU dedicada o con GPU de consumo.
- Asistencia a accesibilidad: localizacion de controles por descripcion textual para automatizar interacciones en pantallas complejas o poco accesibles.
- Servicio de grounding como API: el autor ofrece una API alojada (Manina Lite, con 640 tokens) con latencia declarada de 100-300 ms por llamada y precio de 0,30 USD por 1.000 llamadas, para agentes que no quieran autoalojar el modelo.
- Evaluacion comparativa de agentes GUI: uso del modelo como componente de referencia en benchmarks ScreenSpot-v2 y experimentos de grounding espacial de una pasada.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScreenSpot-v2 mobile (501) | Lectura espacial de una pasada | 96,41% (483/501) |
| ScreenSpot-v2 mobile (501) | `support_kl`, iconos moviles | 92,42% |
| ScreenSpot-v2 mobile (501) | `support_kl`, texto movil | 99,31% |
| ScreenSpot-v2 mobile (501) | llama.cpp GGUF `Q8_0` | 94,01% (471/501) |
| ScreenSpot-v2 mobile (501) | llama.cpp GGUF `Q4_K_M` | 93,81% |
| ScreenSpot-v2 Overall (1.272) | `support_kl` (por defecto) | 94,34% (1200/1.272) |
| ScreenSpot-v2 Overall (1.272) | `support_kl_iou` | 94,26% (1199/1.272) |
| ScreenSpot-v2 Overall (1.272) | llama.cpp GGUF `Q8_0` | 91,90% (1169/1.272) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.659.865.088 parametros, en bfloat16 el peso ronda los 9,3 GB (el repositorio ocupa 9,4 GB), por lo que se necesita aproximadamente esa cifra mas overhead de activaciones y tokens visuales.
- En cuantizacion GGUF `Q8_0` y `Q4_K_M` el consumo de memoria se reduce respecto a bfloat16, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible; por tamano, cabria en GPU de consumo de gama alta con suficiente VRAM y en GPU de centro de datos (A100, H100) para mayor margen de contexto y lote.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio y Ollama; el autor publica GGUFs pre-cuantizados en `manina-ai/Manina-4B-HD-1.1-GGUF`.
- Latencia y throughput: la API alojada declara 100-300 ms por llamada (captura + instruccion como entrada, ubicacion de toque como salida); no se publican cifras de latencia para autoalojamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.1 | 4.659.865.088 | no disponible (1.280 tokens visuales) | ScreenSpot-v2 movil 96,41%; overall 94,34% | manina-research-1.0 | Hugging Face + GGUF + API |
| Manina-4B-HD-1.0 | no disponible | no disponible | no disponible en la informacion | manina-research-1.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones detalladas de los modelos comparables; la comparativa se limita a la relacion de fine-tune respecto a Qwen/Qwen3.5-4B y a la version anterior 1.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta; en tareas de grounding, una caja delimitadora incorrecta puede provocar clics erroneos en agentes automatizados.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto de texto ni los idiomas soportados; el presupuesto visual esta fijado en 1.280 tokens, lo que puede limitar la resolucion efectiva en pantallas muy densas.
- Restricciones de licencia: la licencia es `manina-research-1.0` (etiquetada como `other` en el Hub); no se detallan en la informacion disponible las condiciones de uso comercial, por lo que debe revisarse el archivo LICENSE antes de usarlo en produccion.
- Caveat de conversion: la version 1.0 convertida a GGUF sin su cabecera de lectura espacial externa presentaba 0% de acierto; la version 1.1 corrige esto, pero conviene usar los GGUFs oficiales o `convert_hf_to_gguf.py` sobre este repositorio.
- La cabecera de lectura espacial (`manina_hd.py` + `locator.safetensors`) es un componente externo al checkpoint de transformers; el despliegue por chat completion estandar no la emplea y obtiene resultados ligeramente inferiores (94,01% frente a 96,41% en movil).
- No se publican datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- GGUFs oficiales: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Version anterior 1.0: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo arXiv: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio de agente movil: https://github.com/onehumanbeing/esp32-iphone-agent
- API alojada y precios: https://manina.ai/llm
- Documentacion de la API: https://manina.ai/llm/docs
- CLI: https://manina.ai/cli
- Precios: https://manina.ai/pricing
