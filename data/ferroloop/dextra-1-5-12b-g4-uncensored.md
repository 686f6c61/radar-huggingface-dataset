# FerroLoop/Dextra-1.5-12B-G4-Uncensored

## Resumen

Dextra-1.5-12B-G4-Uncensored es un modelo de vision-lenguaje (VLM) de 12.000 millones de parametros desarrollado por FerroLoop, afinado sobre la familia Gemma 4 de Google (en concreto sobre google/gemma-4-12B-it y su variante abliterada trohrbaugh/gemma-4-12b-it-heretic). El modelo esta especializado en grounding de interfaces graficas, uso de ordenador (computer-use) y trayectorias de cursor, con un mecanismo de "foveal zoom" para lectura precisa de pantallas. Se distribuye bajo licencia Apache 2.0 y con acceso restringido (gated) en Hugging Face.

La propuesta de valor de Dextra-1.5 es operar como agente visual puro: recibe imagenes y texto y produce acciones sobre interfaces, lo que lo hace adecuado para tareas de automatizacion de escritorio, testing de UI y orquestacion de agentes que interactuan con aplicaciones reales. La version 1.5 es una iteracion de refinamiento sobre Dextra-1-12B-G4-Uncensored, con el mismo backbone de 11.959.730.224 parametros y un repositorio de 24,0 GB en safetensors.

El modelo ha recibido un proceso de "abliteracion" (eliminacion de direcciones de rechazo) y se etiqueta como uncensored, lo que reduce las negativas del modelo base pero tambien introduce riesgos de produccion que conviene evaluar. Los idiomas declarados en la tarjeta se limitan al ingles (en). Su relevancia actual reside en el nicho de VLMs capaces de grounding preciso de coordenadas y ejecucion de trayectorias multi-paso sobre GUIs, un area con pocos modelos abiertos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (vision-language, transformer; detalles internos no disponibles) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `gemma4_unified`, que en la informacion disponible corresponde a la familia multimodal de Gemma 4, un transformer vision-lenguaje con pipeline `image-text-to-text`. El backbone procede de google/gemma-4-12B-it y pasa por una variante abliterada (trohrbaugh/gemma-4-12b-it-heretic) antes de llegar a FerroLoop/Dextra-1-12B-G4-Uncensored; Dextra-1.5 se presenta como un finetune de ese intermediario. No se publican detalles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre la naturaleza del ajuste de "abliteracion".

Las innovaciones tecnicas destacadas en las etiquetas de la tarjeta son el `gui-grounding`, el `computer-use`, el `cursor-trajectory` y el `foveal-zoom` (que sugeriria un mecanismo de recorte o zoom atencional sobre regiones de la imagen de forma correspondiente al campo visual, aunque no se documenta su implementacion concreta). Tampoco se detallan datos sobre decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multimodal (entrada imagen + texto, salida texto).
- Vision-lenguaje: comprension de capturas de pantalla y elementos de interfaz.
- GUI grounding: localizacion de elementos y regiones de una interfaz.
- Computer use y automatizacion de acciones de agente visual.
- Trayectorias de cursor (`cursor-trajectory`): prediccion de movimientos del raton asociados a tareas.
- Foveal zoom: procesamiento detallado de subregiones de la imagen.
- Uso conversacional multi-turno.
- Modo "uncensored"/abliterated (eliminacion de rechazos del modelo base).
- No se confirma soporte de tool calling, function calling, agentes multi-paso explicitos, thinking mode, ni idiomas distintos del ingles.

## Casos de uso

- Automatizacion de pruebas de UI: dado un conjunto de capturas de pantalla, Dextra-1.5 localiza los elementos y produce trayectorias de cursor para verificar flujos de la aplicacion, reduciendo el mantenimiento manual de selectores fragiles.
- Agentes de escritorio (computer use): el modelo puede actuar como cerebro visual de un bucle percibir-actuar-planificar sobre aplicaciones de escritorio, con las imagenes como unica fuente de estado.
- Rellenado de formularios web con capturas: identifica campos, etiquetas y botones para automatizar procesos de soporte o administracion que actualmente se realizan a mano.
- Asistente de accesibilidad: interpreta interfaces graficas y guia al usuario con instrucciones textuales sobre donde pulsar o que control activar.
- Extraccion estructurada de informacion de dashboards: dada una imagen de panel de control, el modelo traduce elementos visuales a texto accionable para pipelines de monitorizacion.
- Prototipado de agentes de RPA modernos: integrado en frameworks de automatizacion robotica de procesos para sustituir scripts por inferencia visual en aplicaciones donde las APIs no existen.
- Generacion de datos de trayectoria para entrenamiento: el modelo puede producir trayectorias de cursor etiquetadas sobre capturas para entrenar otros modelos o sistemas de UI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de ~12B en fp16/bf16 requiere aproximadamente 24 GB de memoria (16 bits por parametro); en cuantizacion de 8 bits ~12-13 GB; en 4 bits ~7-8 GB. Estos calculos son estimaciones a partir del numero de parametros y no se publican cifras oficiales.
- GPU recomendadas: para inferencia en bf16, A100 40GB, H100 80GB o un par de RTX 4090 (24 GB cada una) para repartir pesos; en cuantizacion 4/8 bits cabe en una RTX 4090 24 GB, RTX 3090 24 GB o incluso RTX 4080 16 GB.
- Compatibilidad con GPU de consumo: si, en cuantizacion 4 bits cabe en tarjetas de 8-12 GB con cuidado de contexto; en bf16 no cabe en GPU de consumo de una sola tarjeta.
- Opciones de despliegue: transformers (pipeline `image-text-to-text`), servidores compatibles con la API de Hugging Face (`endpoints_compatible`). No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| FerroLoop/Dextra-1.5-12B-G4-Uncensored | 12B | no disponible | si | Apache 2.0 | VLM uncensored, GUI grounding, computer use |
| google/gemma-4-12B-it | ~12B | no disponible | si | Gemma Terms | Base oficial, filtro de seguridad activo |
| FerroLoop/Dextra-1-12B-G4-Uncensored | 12B | no disponible | si | Apache 2.0 | Iteracion previa de la misma familia |
| trohrbaugh/gemma-4-12b-it-heretic | ~12B | no disponible | si | no disponible | Gemma 4 abliterada, sin finetune de grounding |

La comparativa con alternativas externas de GUI grounding (por ejemplo, modelos de la familia Qwen-VL o UI-TARS) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo abliterated, el filtrado de respuestas inseguras o incorrectas esta reducido; en produccion conviene acoplar capas de validacion y guardrails externos.
- Sesgos conocidos: no se documentan; el modelo hereda sesgos de Gemma 4 y de la variante heretic sin analisis publicado.
- Idioma: solo se declara ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado ni medido.
- Contexto y ventana: no se publica longitud de contexto, lo que dificulta dimensionar conversaciones largas o multiples imagenes.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base (google/gemma-4-12B-it) esta sujeto a Gemma Terms; revisar la compatibilidad de ambas licencias antes de desplegar en produccion.
- Acceso restringido: el repositorio es gated (requiere aceptar condiciones en Hugging Face), lo que afecta a la distribucion automatizada en pipelines.
- Censura "uncensored": puede generar contenido inapropiado si se expone a usuarios finales sin moderacion.
- Implementacion del mecanismo de foveal zoom no documentada publicamente; no es posible reproducir el preprocesamiento sin informacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored
- Modelo base (iteracion previa): https://huggingface.co/FerroLoop/Dextra-1-12B-G4-Uncensored
- Gemma 4 abliterada: https://huggingface.co/trohrbaugh/gemma-4-12b-it-heretic
- Google Gemma 4 base: https://huggingface.co/google/gemma-4-12B-it
