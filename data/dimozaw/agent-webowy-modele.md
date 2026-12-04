# dimozaw/agent-webowy-modele

## Resumen

El repositorio `dimozaw/agent-webowy-modele` no contiene un unico modelo, sino un conjunto de artefactos (adaptadores LoRA fusionados, pesos cuantizados y un encoder afinado) que forman el sistema de un agente web capaz de ejecutar instrucciones en lenguaje natural sobre paginas HTML5: rellenar formularios y publicar mensajes. Lo desarrolla el usuario de Hugging Face `dimozaw` y esta construido sobre la familia Qwen2.5 (Qwen2.5-3B-Instruct y Qwen2.5-1.5B-Instruct) junto con el encoder multilingue `intfloat/multilingual-e5-small`.

El sistema se divide en dos componentes con roles distintos: un "descomponedor" de instrucciones (un modelo Qwen2.5 con LoRA, distribuido en GGUF Q4_K_M para llama.cpp) que traduce la orden del usuario a pasos estructurados, y un "ranker" de elementos de pagina (el encoder e5-small tras entrenamiento contrastivo, exportado a ONNX int8) que puntua que elementos del DOM son relevantes para cada paso. Ademas se incluyen modelos de referencia sin afinar para las comparaciones de la memoria tecnica.

Su relevancia es acotada pero clara: es un ejemplo completo y reproducible de un pipeline de agente web de bajo coste (modelos de 1,5B y 3B parametros, cuantizados a 4 bits, con encoder de 118 MB) orientado a investigacion. La licencia del componente principal es Qwen Research, lo que restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) para el descomponedor; encoder tipo BERT (multilingual-e5-small) para el ranker |
| Parametros totales | 1.543.714.304 (pesos safetensors del repo); el descomponedor principal deriva de Qwen2.5-3B-Instruct |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (llama.cpp) para los modelos de lenguaje; ONNX int8 para el ranker |
| Idiomas soportados | pl, en |
| Licencia | qwen-research (descomponedor 3B, solo investigacion); Apache-2.0 (derivados de 1.5B); MIT (ranker e5-small) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El componente de lenguaje es un Qwen2.5-Instruct (3B en la version final, 1.5B en las variantes de referencia) afinado mediante LoRA para la tarea de descomposicion de instrucciones en pasos ejecutables sobre paginas web. Los pesos resultantes se fusionan y se cuantizan a GGUF Q4_K_M para su ejecucion con llama.cpp. El ranker parte de `intfloat/multilingual-e5-small`, un encoder multilingue, y se somete a entrenamiento contrastivo para aprender a puntuar elementos de pagina respecto a un paso dado; se exporta a ONNX int8 para inferencia ligera y se acompana de umbrales de aceptacion en `agent.json`.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO mas alla del ajuste supervisado implicito en el uso de modelos Instruct y LoRA. El autor indica que el codigo del agente, la descripcion del entrenamiento y los resultados de las mediciones estan en un repositorio de codigo separado (carpeta `models/`, descripcion en `models/MODELE.md`), no incluido en la model card.

## Capacidades

- Descomposicion de instrucciones en lenguaje natural (polaco o ingles) en pasos estructurados para ejecutar sobre paginas web.
- Relleno de formularios HTML5 a partir de ordenes en lenguaje natural.
- Publicacion de mensajes en sitios web.
- Puntuacion de relevancia de elementos del DOM mediante el ranker contrastivo (seleccion de campos y controles).
- Procesamiento bilingue polaco-ingles.
- Ejecucion local y de bajo coste: modelos cuantizados a 4 bits y encoder ONNX int8.
- No se documentan en la informacion disponible capacidades de tool calling generico, razonamiento multi-paso abierto, vision ni audio.

## Casos de uso

- Automatizacion de formularios web: el descomponedor traduce una orden como "rellena el formulario de contacto con estos datos" en pasos y el ranker identifica cada campo del DOM; adecuado por la separacion entre planificacion (LLM) y seleccion de elementos (encoder ligero).
- Publicacion asistida de contenido: el agente localiza el area de redaccion y el boton de envio mediante el ranker y ejecuta la publicacion siguiendo los pasos del descomponedor.
- Investigacion en agentes web: los modelos de referencia sin afinar (ranker zero-shot y Qwen2.5-1.5B base) permiten reproducir las comparaciones de la memoria tecnica en entornos controlados.
- Despliegue en entornos con recursos limitados: el descomponedor Q4_K_M de 1,93 GB y el ranker de 118 MB caben en equipos de gama consumer, lo que facilita pruebas locales sin GPU dedicada.
- Pipelines de extraccion y envio de datos en portales internos: el caracter bilingue pl/en cubre interfaces en ambos idiomas.
- Prototipado de asistentes de navegacion para usuarios polacos: el soporte nativo del polaco en el descomponedor y en el encoder e5-small reduce la necesidad de traduccion intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las mediciones del repositorio de codigo separado, que no se incluye aqui.

## Requisitos de hardware

- Descomponedor 3B en GGUF Q4_K_M: aproximadamente 1,93 GB de pesos; inferencia viable en CPU con llama.cpp y en GPU consumer con 4-6 GB de VRAM libre.
- Descomponedor 1.5B en GGUF Q4_K_M: pesos por debajo de 1 GB; ejecutable en CPU y en GPU de gama baja.
- Ranker e5-small ONNX int8: 118 MB; inferencia en CPU sin GPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para el descomponedor de 3B en Q4.
- Opciones de despliegue: llama.cpp para los GGUF, ONNX Runtime para el ranker; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decomposer-v5-3b (este repo) | 3B (Qwen2.5-3B-Instruct + LoRA) | no disponible | Descomposicion de instrucciones para agente web | Qwen Research (no comercial) | Hugging Face, GGUF |
| decomposer-1.5b (este repo) | 1,5B (Qwen2.5-1.5B-Instruct + LoRA) | no disponible | Igual, version reducida | Apache-2.0 | Hugging Face, GGUF |
| qwen2.5-1.5b-base (referencia) | 1,5B | no disponible | Modelo base sin afinar | Apache-2.0 | Hugging Face, GGUF |
| ranker-e5-small-ft (este repo) | e5-small | no disponible | Ranking de elementos de pagina | MIT | Hugging Face, ONNX |

La comparativa con alternativas externas de agentes web no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Qwen Research del descomponedor principal restringe el uso a fines de investigacion y evaluacion; no es apta para produccion comercial sin autorizacion.
- El alcance funcional es estrecho: formularios HTML5 y publicacion de mensajes; no es un agente web general.
- Solo se declaran polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- No se publican benchmarks ni metricas de calidad en la model card, por lo que el rendimiento real no puede verificarse a partir de la informacion disponible.
- Riesgo de alucinacion en la descomposicion de instrucciones y de seleccion incorrecta de elementos por el ranker; los umbrales de `agent.json` deben calibrarse por entorno.
- El repositorio mezcla artefactos con licencias distintas (Qwen Research, Apache-2.0, MIT); es necesario verificar la licencia de cada fichero antes de reutilizarlo.
- El codigo del agente y la documentacion de entrenamiento estan en un repositorio separado no incluido en la model card, lo que limita la reproducibilidad directa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dimozaw/agent-webowy-modele
- Licencia Qwen Research: https://huggingface.co/dimozaw/agent-webowy-modele/blob/main/LICENSE-QWEN-RESEARCH
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Encoder base multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
