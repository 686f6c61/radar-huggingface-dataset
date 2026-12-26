# FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored

## Resumen

Dextra-1.5-26B-A4B-G4-Uncensored es un modelo de vision-lenguaje de tipo mezcla de expertos (MoE) publicado por FerroLoop el 21 de diciembre de 2026. Se trata de un ajuste fino de una cadena de derivados que parte de google/gemma-4-26B-A4B-it, pasa por trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 y por FerroLoop/Dextra-1-26B-A4B-G4-Uncensored, y culmina en esta version 1.5. El identificador indica 26.000 millones de parametros totales y 4.000 millones activos, con arquitectura gemma4 y modalidad image-text-to-text.

El modelo esta orientado a tareas de computer use y GUI grounding: interpretar capturas de pantalla, localizar elementos de interfaz y generar trayectorias de cursor en formato de trayectoria de cursor, con una innovacion declarada de zoom foveal y vision pura. Ademas, se distribuye en una variante sin censura y con pesos abliterated, lo que elimina mecanismos de rechazo de la version instruct original.

Su relevancia practica es limitada pero concreta: esta orientado a desarrolladores que construyen agentes de escritorio o automatizacion de interfaces y necesitan un VLM local pequeño en activos (A4B) con licencia Apache-2.0. El acceso esta restringido en Hugging Face y el modelo lleva apenas 14 descargas y 0 me gusta, por lo que no existe validacion externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre base gemma4; vision-lenguaje |
| Parametros totales | 26.000 millones (segun identificador; recuento sin verificar) |
| Parametros activos | 4.000 millones (segun identificador; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano de repo: 52,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de la familia gemma4, con 26.000 millones de parametros totales y 4.000 millones activos por token. Es multimodal: recibe imagenes y texto, con pipeline image-text-to-text. Segun las etiquetas del repositorio, incorpora mecanismos especificos para computer use, GUI grounding, trayectorias de cursor, zoom foveal y vision pura, lo que sugiere un preprocesado que enfoca regiones de la pantalla a mayor resolucion en lugar de procesar la captura completa de una sola pasada. No se especifica en la informacion disponible si usa atencion completa o lineal, ni el detalle exacto del routing de expertos.

El entrenamiento se documenta solo como cadena de derivacion: google/gemma-4-26B-A4B-it como origen, trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 como derivado intermedio, y FerroLoop/Dextra-1-26B-A4B-G4-Uncensored como base directa de esta version. Las etiquetas "uncensored", "abliterated" y "heretic" indican que los pesos han sufrido una ablacion dirigida a eliminar los mecanismos de rechazo de la version instruct. No se indica el volumen de tokens de ajuste, la composicion del dataset, ni si hubo RLHF o DPO especificos. Tampoco hay datos sobre el procedimiento de entrenamiento de las capacidades de cursor o zoom foveal.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de imagenes de entrada.
- Interpretacion de capturas de pantalla y grounding de elementos de interfaz (GUI grounding).
- Generacion de trayectorias de cursor para tareas de computer use, presumiblemente secuencias de acciones de raton y teclado.
- Zoom foveal: enfoque en regiones de alto detalle de la imagen, etiquetado como capacidad propia del modelo.
- Salida de texto sin mecanismos de rechazo por contenido (variante abliterated).
- Capacidad multimodal con vision propietaria; no se documentan capacidades de audio.
- Soporte de texto en una unica lengua: ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito ("etiquetas think") en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio: el modelo puede recibir capturas de pantalla y producir trayectorias de cursor para ejecutar tareas repetitivas en interfaces legadas sin API. Es adecuado por su especializacion declarada en GUI grounding y computer use, aunque exige validacion manual de las acciones.
- Testing visual de aplicaciones: introducir una captura de la UI y pedir al modelo que localice un botón o campo concreto para verificar que los selectores visuales resisten cambios de layout.
- Agentes de navegacion web con presupuesto de VRAM limitado: al mantener solo 4.000 millones de parametros activos, el coste por token es aproximadamente el de un modelo de 4B, lo que permite servir varias instancias de agente con una misma GPU.
- Extraccion de informacion de formularios y dialogos: con vision pura y sin dependencias de OCR externo, se pueden transcribir campos y comparar con el estado esperado.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con licencia Apache-2.0, sirve para estudiar que comportamientos de rechazo se eliminan y como afecta a las tasas de alucinacion.
- Prototipado de asistentes de accesibilidad: describir la pantalla actual y sugerir la siguiente accion sobre el elemento relevante para usuarios con discapacidad motora.
- Evaluacion comparativa de modelos MoE con vision: banco de pruebas para medir el impacto del routing de 4B activos frente a modelos densos del mismo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 52,7 GB en safetensors, lo que corresponde aproximadamente al peso en precision 16 bits de 26.000 millones de parametros. No se debe inferir VRAM a partir del recuento de parametros de la ficha.
- Para inferencia en BF16 sobre pesos completos se necesita un entorno con al menos 55-60 GB de capacidad entre VRAM y memoria de sistema, segun el paralelismo elegido.
- No se ofrecen cuantizaciones GGUF ni AWQ en el repositorio; el uso en GPUs de consumo exigiria cuantizar los safetensors con herramientas propias, cuyo comportamiento no esta verificado para esta arquitectura.
- GPU orientativas no verificadas para pesos completos: A100 80 GB, H100 80 GB o dos GPUs de 40 GB con paralelismo de tensor. No hay confirmacion de que quepa en una RTX 4090 sin cuantizar.
- Opciones de despliegue: transformers (libreria declarada en el repositorio) y endpoints compatibles del hub. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dextra-1.5-26B-A4B-G4-Uncensored | 26B totales, 4B activos (sin verificar) | no disponible | no disponible | Apache-2.0 | Gated en HF, 14 descargas |
| google/gemma-4-26B-A4B-it | Familia 26B-A4B | no disponible | no disponible | Terminos de Gemma | Publico en HF |
| trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 | Familia 26B-A4B | no disponible | no disponible | no disponible | Publico en HF |
| FerroLoop/Dextra-1-26B-A4B-G4-Uncensored | Familia 26B-A4B | no disponible | no disponible | no disponible | Gated en HF |

La comparativa se limita a la cadena de derivacion documentada. No hay datos para contrastar frente a otros VLM de computer use.

## Limitaciones y advertencias

- Solo ingles: no hay evidencia de soporte multilingue, lo que limita su uso en interfaces o contenidos en castellano.
- Variante abliterated: la eliminacion de mecanismos de rechazo aumenta el riesgo de salidas nocivas o no filtradas en produccion; requiere moderacion externa.
- Riesgo de alucinacion en grounding: no constan evaluaciones de precision en coordenadas ni de tasa de clics erroneos.
- Sin validacion externa: 0 me gusta y 14 descargas; no hay informes de terceros sobre fiabilidad.
- Acceso restringido: el repositorio esta gated y exige aceptar condiciones en Hugging Face, lo que complica la integracion automatizada en CI/CD.
- Licencia: Apache-2.0 en el repositorio, pero los modelos derivados de Gemma pueden arrastrar condiciones de la licencia original; conviene revisar los terminos de uso antes de explotacion comercial.
- Parametros sin verificar: tanto el total como los activos provienen del identificador del modelo, no de un recuento oficial.
- Recuento de parametros: no se debe deducir tamano de pesos ni requisitos de VRAM de esa cifra sin verificar en el propio repositorio.
- No se documenta longitud de contexto, cuantizaciones soportadas ni soporte de tool calling, lo que impide asumir integracion directa con frameworks de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored
- Base directa: https://huggingface.co/FerroLoop/Dextra-1-26B-A4B-G4-Uncensored
- Derivado intermedio: https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
