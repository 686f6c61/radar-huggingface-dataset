# mradermacher/Liquid-Fusion-VL-2B-GGUF

## Resumen

Liquid-Fusion-VL-2B es un modelo de lenguaje y vision (VLM) de aproximadamente 1.730 millones de parametros, publicado por el usuario adriandj3 y distribuido en formato GGUF por mradermacher. Se trata de una fusion de modelos (model merge) construida sobre la familia Liquid LFM3, orientada a tareas multimodales de imagen-texto, tool calling y uso como agente de interfaz grafica (GUI agent, computer use). El repositorio que nos ocupa contiene unicamente las cuantizaciones estaticas en GGUF para su uso con llama.cpp, no los pesos originales.

El modelo destaca por su enfoque en el despliegue en dispositivo (on-device) y en el borde (edge): con menos de 2.000 millones de parametros y cuantizaciones que van desde 0,9 GB hasta 1,9 GB, es viable en hardware de consumo modesto. Incorpora capacidades multimodales (image-text-to-text), soporte de function calling y tecnicas de destilacion (on-policy distillation y knowledge distillation) segun las etiquetas de la model card.

Su relevancia actual reside en la combinacion de tamano reducido, licencia LFM 1.0, soporte de 16 idiomas (incluido el espanol) y capacidad de grounding visual para agentes de escritorio, lo que lo posiciona como una opcion practica para prototipos de automatizacion de GUI y asistentes locales sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Liquid LFM3, fusion de modelos; detalles de capas y atencion no disponibles |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyeccion multimodal en mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (Other, con enlace a LICENSE) |
| Formato de pesos | GGUF (safetensors en el modelo base adriandj3/Liquid-Fusion-VL-2B) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un vision-language model de la familia Liquid LFM3, construido mediante model merge a partir de componentes de dicha familia. Las etiquetas de la model card indican el uso de on-policy distillation y knowledge distillation en su construccion, asi como un pipeline image-text-to-text que combina un codificador visual con un modelo de lenguaje. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El repositorio de mradermacher es una conversion a GGUF del modelo base, realizada con convert_type hf y quantize_version 2, e incluye el fichero mmproj necesario para procesar imagenes en llama.cpp. Se ofrecen tambien cuantizaciones ponderadas con imatrix en el repositorio hermano Liquid-Fusion-VL-2B-i1-GGUF. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y razonamiento (etiqueta reasoning en la model card).
- Comprension de imagenes y respuesta texto a partir de imagen (image-text-to-text) mediante el fichero mmproj.
- Tool calling y function calling para integracion en pipelines con herramientas externas.
- Comportamiento como agente, incluido multi-step reasoning segun las etiquetas agent.
- Agente de interfaz grafica y computer use: grounding visual de elementos de pantalla (gui-grounding, screenspot).
- Soporte multilingue en 16 idiomas, incluido el espanol.
- Orientado a despliegue on-device y edge por su tamano reducido.
- No se documentan capacidades de audio ni modo thinking explicito mas alla de la etiqueta reasoning.

## Casos de uso

- Agente de escritorio automatizado: el modelo puede localizar elementos de interfaz (botones, campos, menus) a partir de capturas de pantalla gracias a sus capacidades de GUI grounding y screenspot, y emitir acciones mediante tool calling para automatizar flujos repetitivos en aplicaciones de escritorio.
- Asistente local de accesibilidad: al ejecutarse en hardware de consumo con cuantizaciones Q4, puede describir el contenido de la pantalla y guiar a usuarios con discapacidad visual mediante respuestas de voz integradas en un front-end externo.
- Automatizacion de pruebas de interfaz: integrado en pipelines de QA, el modelo puede interpretar capturas de la aplicacion bajo prueba, identificar elementos y generar pasos de interaccion, reduciendo el mantenimiento de selectores fragiles.
- Atencion al cliente multimodal: permite recibir capturas de pantalla o imagenes enviadas por el usuario y responder en su idioma (16 idiomas soportados), con contexto suficiente para conversaciones multi-turno segun el limite de contexto del modelo base.
- Extraccion de datos de documentos e imagenes: en entornos de borde, puede procesar facturas, tickets o formularios escaneados y devolver campos estructurados mediante function calling, sin enviar datos a la nube.
- Prototipado rapido de agentes con herramientas: su soporte de function calling y su tamano lo hacen adecuado para iterar sobre disenos de agentes en local con llama.cpp u Ollama antes de escalar a modelos mayores.
- Asistente de soporte tecnico en dispositivo: desplegado en equipos con GPU integrada, puede diagnosticar errores a partir de capturas y registros, y proponer acciones concretas mediante llamadas a herramientas del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (Q2_K) y 1,9 GB (Q8_0) para los pesos del modelo, mas 0,3-0,5 GB del fichero mmproj si se usa la entrada visual; el f16 completo ocupa 3,6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4; para Q8_0 se recomienda 6 GB o mas. En entornos profesionales, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con transformers y, potencialmente, con vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia en GPU consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Liquid-Fusion-VL-2B (este) | 1,73 B | no disponible | lfm1.0 | GGUF y safetensors | VLM con GUI grounding y tool calling |
| Alternativas de 2B con vision | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |
| Alternativas de 2B solo texto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Al ser un modelo de 1,73 B de parametros, su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano; riesgo elevado de alucinacion en tareas de conocimiento abierto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto no esta especificada, lo que dificulta planificar conversaciones largas o documentos extensos.
- El rendimiento multilingue, aunque declara 16 idiomas, no esta cuantificado; el espanol figura entre los idiomas soportados pero sin datos de calidad.
- La licencia LFM 1.0 (Other) puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de desplegarlo en produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la fidelidad; para uso en produccion se recomienda Q4_K_M o superior.
- El repositorio contiene solo GGUF; para usar transformers, vLLM o TGI es necesario acudir al modelo base adriandj3/Liquid-Fusion-VL-2B.
- La entrada visual requiere cargar el fichero mmproj junto con los pesos, lo que anade complejidad al despliegue en llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liquid-Fusion-VL-2B-GGUF
- Modelo base: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Liquid-Fusion-VL-2B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Liquid-Fusion-VL-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
