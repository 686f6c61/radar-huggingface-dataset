# gvking123/browser-slm-shards

## Resumen

`gvking123/browser-slm-shards` es un repositorio de pesos derivados de Qwen/Qwen3-0.6B, publicado por el usuario gvking123 el 21 de diciembre de 2026, pensado para motores de inferencia dentro del navegador sobre WebGPU y WebAssembly. No se trata de un modelo nuevo, sino de una coleccion de ficheros en un formato propietario denominado `.slmshard`, junto con variantes cuantizadas y algunos ajustes finos sobre la base de Qwen3-0.6B.

El repositorio agrupa dos lineas: por un lado, una copia de Qwen3-0.6B con pesos de 4 bits sin cambios adicionales (`qwen3-0.6b.q4b32.slmshard`); por otro, modelos ajustados para una tarea sintetica de guiado de interfaz de usuario (`guide-0.6b`, en 8 y 4 bits) y modelos recortados a las 20 primeras capas de las 28 de Qwen3-0.6B, ajustados para senalar el siguiente control de una aplicacion (`guide-app` y `guide-k7r`).

Su relevancia es acotada pero concreta: ejemplifica una via de distribucion de modelos pequenos en el navegador con codificacion sin perdida orientada a carga progresiva por capas, lo que permite empezar a ejecutar las primeras capas mientras el fichero todavia se esta descargando. El tamano del repositorio es de 4,0 GB y la licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen/Qwen3-0.6B (28 capas en el modelo base; 20 capas en las variantes `guide-app` y `guide-k7r`) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); no se especifica el recuento exacto de las variantes recortadas |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (`q4b32`), 8 bits (`q8row`) y codificacion sin perdida adicional en `guide-k7r-t.q4b32.slrc` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.slmshard`, `.slrc` y `.rows` (formato propio para motor de inferencia en navegador con WebGPU y WebAssembly) |

## Arquitectura y entrenamiento

Los ficheros derivan de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros con 28 capas. El repositorio no entrena un modelo desde cero: cuantiza los pesos del base a 4 bits (`q4b32`) y, en las variantes `guide-0.6b`, aplica un ajuste fino sobre una tarea sintetica de guiado de interfaz de usuario, en versiones de 8 bits (`q8row`) y 4 bits (`q4b32`).

Las variantes `guide-app` y `guide-k7r` conservan solo las 20 primeras de las 28 capas del base y se ajustan para predecir el siguiente control de una aplicacion. El fichero `guide-app-t.q4b32.slrc` reordena la tabla de palabras al final para que las capas puedan ejecutarse mientras el fichero llega, y `.rows` contiene las filas de la tabla de palabras necesarias en primer lugar. `guide-k7r-t.q4b32.slrc` aplica una codificacion sin perdida mas fuerte y ocupa 90 MB. El autor indica que parte de los datos de practica provienen del split de entrenamiento de Mind2Web (Deng et al., 2023, CC BY 4.0) y que las peticiones de practica para `guide-app` y `guide-k7r` fueron escritas por IBM Granite 4.2 3B (Apache-2.0) y adaptadas de CLINC150 (CC BY 3.0) y BANKING77 (CC BY 4.0). No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3-0.6B en la variante sin ajustar.
- Guiado de interfaz de usuario en las variantes `guide-0.6b`: generacion de instrucciones de uso sobre una tarea sintetica.
- Prediccion del siguiente control de una aplicacion en `guide-app` y `guide-k7r`, orientada a agentes de automatizacion de interfaz.
- Inferencia en navegador mediante WebGPU y WebAssembly, con carga progresiva por capas en los ficheros `.slrc`.
- Ejecucion sobre 20 capas en lugar de 28 en las variantes recortadas, con menor coste computacional.
- No se documentan capacidades de tool calling, function calling, vision, audio, modo de razonamiento con etiquetas think ni soporte multilingue verificado.

## Casos de uso

- Asistente de ayuda dentro de una aplicacion web: las variantes `guide-0.6b` se ejecutan en el cliente con WebGPU y generan instrucciones de uso sin enviar datos a un servidor, lo que reduce la exposicion de informacion del usuario.
- Automatizacion de tareas guiadas en el navegador: `guide-app` y `guide-k7r` predicen el siguiente control a partir del estado de la interfaz, util para extensiones que asisten al usuario en formularios o flujos de varios pasos.
- Prototipado de agentes de escritorio y web sin backend: el modelo recortado a 20 capas cabe en memoria de navegador y permite iterar sobre politicas de senalamiento de controles antes de pasar a un modelo mayor.
- Demostraciones interactivas en paginas estaticas: los ficheros `.slmshard` y `.slrc` se sirven como activos y la inferencia ocurre en el cliente, lo que simplifica el despliegue de demos publicas de un modelo de 0,6 mil millones de parametros.
- Evaluacion de tecnicas de carga progresiva: la combinacion de `.slrc` con la tabla de palabras al final y `.rows` permite medir latencia hasta el primer token mientras el fichero de 90 MB se esta descargando.
- Generacion de texto general en dispositivos modestos: la variante `qwen3-0.6b.q4b32.slmshard` sirve como modelo base de 4 bits para tareas ligeras de resumen o clasificacion ejecutadas integramente en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 0,6 mil millones de parametros; a 4 bits los pesos ocupan del orden de 0,3-0,4 GB, aunque no se proporciona una cifra oficial en la informacion disponible.
- CPU o GPU con soporte de WebGPU (Chrome, Edge y versiones recientes de Firefox en plataformas compatibles) para la ejecucion en navegador.
- El modelo completo en memoria de navegador es viable en equipos de consumo con 4 GB de RAM o mas, dado el tamano de los pesos cuantizados; no se documenta un requisito oficial.
- Las variantes recortadas a 20 de 28 capas reducen el coste de atencion y de proyecciones en aproximadamente un tercio respecto al modelo completo.
- Opciones de despliegue: el formato `.slmshard` y `.slrc` esta pensado para un motor de inferencia en navegador con WebGPU y WebAssembly; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `gvking123/browser-slm-shards` | 0,6 B (0,6 B base; 20 de 28 capas en variantes recortadas) | no disponible | `.slmshard`, `.slrc`, `.rows` | Apache-2.0 | Pesos para motor de navegador; 0 descargas y 0 likes en el repositorio |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | safetensors | Apache-2.0 | Modelo base del que derivan todos los ficheros |
| IBM Granite 4.2 3B | 3 B | no disponible | no disponible | Apache-2.0 | Citado por el autor como generador de las peticiones de practica de `guide-app` y `guide-k7r` |

## Limitaciones y advertencias

- El autor declara explicitamente que son "research files" y que el formato puede cambiar, por lo que no son aptos como dependencia estable de produccion.
- No se documentan los idiomas soportados; la procedencia de Qwen3-0.6B sugiere cobertura multilingue en el base, pero no hay garantia para las variantes ajustadas.
- Los modelos `guide-app` y `guide-k7r` estan recortados a 20 de 28 capas, lo que degrada la calidad respecto al base completo en tareas generales.
- Los conjuntos de practica son en parte sinteticos (generados por IBM Granite 4.2 3B) y en parte adaptados de CLINC150 y BANKING77, dominios acotados de intenciones y banca; el rendimiento en otros dominios no esta medido.
- Riesgo de alucinacion propio de un modelo de 0,6 mil millones de parametros, agravado por la cuantizacion a 4 bits.
- El uso de datos de Mind2Web obliga a respetar su licencia CC BY 4.0, y el de CLINC150 y BANKING77 sus respectivas licencias CC BY 3.0 y CC BY 4.0, en cualquier redistribucion derivada.
- El formato `.slmshard` es propietario del autor y no hay documentacion publica del motor de inferencia asociado en la informacion disponible.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia externa de validacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gvking123/browser-slm-shards
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Mind2Web: https://github.com/OSU-NLP-Group/Mind2Web
- CLINC150: https://github.com/clinc/oos-eval
- BANKING77: https://github.com/PolyAI-LDN/task-specific-datasets
