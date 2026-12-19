# davolu/modcluster-3d-showcase-v32

## Resumen

ModCluster 3D Showcase v3.2 (`scene3d-gen-v32`) es un modelo de lenguaje pequeno y especializado, de 23,5 MB en su fichero de pesos, desarrollado por davolu (Noohra Innovate) y entrenado desde cero para generar escenas interactivas de WebGL con Three.js y shaders GLSL personalizados a partir de prompts en lenguaje natural y un sistema de diseno. El modelo se integra en la plataforma ModCluster Website Studio y su SDK open source, y esta disenado para ejecutarse al 100 % en el navegador, de forma offline, tanto en portatil como en movil, sin llamadas a servidor ni costes de API.

Su relevancia radica en la combinacion de un tamano extremadamente reducido (23,5 MB) con una tarea muy acotada: la generacion de codigo 3D interactivo. Cubre 12 categorias de escena (relojeria tourbillon, hardware de audio de estudio, frascos de fragancia, monolitos tecnologicos, morphing de metal liquido, cintas de seda aurora, monolitos de vidrio arquitectonico, anillos giroscopio, constelaciones neuronales en GPU, galaxias de particulas, tarjetas flotantes 3D y emblemas toroidales parametricos), con 4 variaciones por categoria, lo que suma 48 escenas base. La licencia es Apache-2.0 y los pesos son de descarga libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de lenguaje entrenado desde cero; no se detalla si es transformer u otra) |
| Parametros totales | No disponible (pesos de 23,52 MB en formato int8) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (fichero `scene3d-gen-v32.int8.bin`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propietario int8 (`.bin`) con `tokenizer.json` y `hf_tokenizer.json` |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero exclusivamente para la generacion de escenas WebGL 3D interactivas, pero no detalla la arquitectura interna (no se especifica si es un transformer, un modelo hibrido ni el numero de capas o cabezas de atencion). Tampoco se publican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datos disponibles sobre el entrenamiento se limitan a la existencia de un fichero `training_summary.json` en el repositorio, que no se ha incluido en la informacion proporcionada. Si se documenta que el modelo esta disenado para leer la paleta y el estado de animo de diseno de un modelo companion (Model 1, Design System) y armonizar colores, iluminacion y fondo de la escena generada. El tamano reducido (23,5 MB en int8) sugiere un modelo de muy pocos parametros, orientado a inferencia en navegador.

## Capacidades

- Generacion de codigo Three.js y shaders GLSL para escenas WebGL interactivas a partir de prompts en lenguaje natural.
- Generacion de 12 categorias de escena 3D con 4 variaciones cada una (48 escenas base).
- Armonizacion con un sistema de diseno companion: lectura de paleta, tono de iluminacion y fondo.
- Ganchos de interaccion de orbita y scroll en las escenas generadas (12/12 en la evaluacion publicada).
- Inferencia 100 % offline en navegador, sin llamadas a servidor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Generacion de escenas 3D para landing pages de producto: el modelo produce codigo Three.js y GLSL a partir de un prompt descriptivo y una paleta de diseno, lo que permite montar escenas interactivas de producto (por ejemplo, un reloj de tourbillon o un frasco de perfume) sin escribir shaders a mano.
- Prototipado rapido de portfolios y sitios editoriales: con prompts como "portfolio editorial en terracota y crema para un estudio de escultura en bronce", el modelo genera tarjetas flotantes 3D o emblemas toroidales parametricos que se integran directamente en la pagina.
- Demos offline en dispositivos sin conectividad: al ejecutarse en el navegador con 23,5 MB de pesos, es adecuado para presentaciones en ferias, quioscos o entornos con red restringida donde no se puede depender de una API externa.
- Integracion en pipelines de diseno con sistema de paleta: el modelo lee la paleta del Design System companion, por lo que encaja en flujos donde el color y la iluminacion deben ser coherentes con una guia de marca ya definida.
- Generacion de fondos animados para cabeceras de blog o secciones hero: las categorias de cintas de seda aurora, galaxias de particulas y constelaciones neuronales producen fondos WebGL animados con ganchos de scroll.
- Educacion y talleres de WebGL: al ser un modelo pequeno y offline, sirve para ensenar generacion de codigo 3D en el aula sin depender de servicios en la nube ni de cuotas de API.
- Evaluacion de modelos especializados en generacion de codigo grafico: el repositorio incluye una evaluacion live de 12 prompts abiertos no vistos, lo que lo hace util como caso de estudio de modelos tiny para tareas acotadas.

## Benchmarks y rendimiento

La model card publica una evaluacion live en navegador sobre 12 prompts abiertos no vistos, encadenando el modelo Design System (Model 1) con el modelo 3D (Model 3) y sin post-procesado:

| Metrica | Resultado |
|---|---|
| Render WebGL valido y sin errores | 12 / 12 |
| Ganchos de orbita/scroll interactivos y armonia de paleta | 12 / 12 |
| Coincidencia exacta de categoria | 8 / 12 |
| Categoria distinta pero escena valida y armonizada | 4 / 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 23,52 MB en int8, por lo que el modelo cabe holgadamente en memoria de cualquier dispositivo con navegador moderno.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en navegador en portatil o movil, sin requerir GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer y en GPUs integradas, dado el tamano del fichero de pesos.
- Opciones de despliegue: inferencia en navegador (runtime propio de ModCluster Website Studio y SDK `modcluster-sdk`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (modelos tiny especializados en generacion de escenas WebGL/Three.js) en la informacion disponible.

## Limitaciones y advertencias

- La arquitectura interna, el numero de parametros y la longitud de contexto no estan documentados, lo que dificulta evaluar su comportamiento fuera del caso de uso previsto.
- La coincidencia exacta de categoria fue de 8/12 en la evaluacion publicada: en 4 de 12 prompts el modelo genero una escena valida pero de categoria distinta a la solicitada.
- El modelo esta entrenado exclusivamente para generacion de escenas WebGL 3D; no se documentan capacidades de texto general, codigo fuera de Three.js/GLSL, matematicas ni razonamiento.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, aunque al ser un modelo generativo de codigo existe riesgo de producir codigo GLSL/Three.js no valido en prompts fuera de distribucion.
- Los idiomas soportados no estan disponibles; la evaluacion publicada usa prompts en ingles.
- La licencia Apache-2.0 permite uso comercial, pero los pesos se distribuyen en un formato binario propietario (`.bin` int8) y dependen de un runtime de navegador especifico de ModCluster, lo que puede limitar la portabilidad a otros frameworks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el fichero de pesos es de 23,52 MB con checksum SHA-256 publicado; conviene verificar el checksum antes de usarlo en produccion.
- No se ha publicado informacion sobre el dataset de entrenamiento ni sobre posibles sesgos de composicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-3d-showcase-v32
- Plataforma ModCluster: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
