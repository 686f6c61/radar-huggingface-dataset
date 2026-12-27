# dimascr1978/NNL-4B-Roleplay-Heretic-Encoder-MOSS-MiniMaxH3-FP8

## Resumen

NNL-4B-Roleplay-Heretic-Encoder-MOSS-MiniMaxH3-FP8 es un codificador de texto (text encoder) de 4.000 millones de parametros desarrollado por dimascr1978 bajo la marca NodeNinoLabs, publicado en Hugging Face el 24 de diciembre de 2026 con licencia Apache 2.0. No es un modelo generativo de texto autonomo: es un componente especializado que traduce prompts en representaciones vectoriales para los pipelines de generacion de imagen MOSS-Image y de video y audio MiniMax-H3 dentro de ComfyUI.

Su relevancia tecnica radica en tres decisiones de diseno. Primera, es un modelo destilado (abliterated o heretic, es decir, con las capas de rechazo eliminadas) entrenado especificamente para prompts de rol de personaje, retratos expresivos, tejidos, iluminacion y movimiento dinamico. Segunda, incorpora un puente de proyeccion SwiGLU de 8 tomas (20480 a 4096) que compila los pesos de proyeccion dentro del propio safetensors, de modo que no requiere ficheros adaptadores externos ni llamadas a API. Tercera, y mas determinante para el despliegue, esta cuantizado en FP8_E4M3FN nativo con un peso de 4,90 GB, lo que permite ejecutar el codificador junto con el modelo de difusion o de video en GPU de 8 GB de VRAM (RTX 3060, 4060 o 5050) sin descarga a CPU.

El repositorio ocupa 5,3 GB y fue publicado con 0 descargas y 2 likes en el momento de la consulta. La model card declara idiomas ingles y ruso, aunque la ficha de metadatos de Hugging Face no informa de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-4B con puente de proyeccion SwiGLU de 8 tomas (20480 a 4096) y 4 bloques residuales |
| Parametros totales | 4.000 millones (aproximadamente 4B, segun el nombre y la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8_E4M3FN nativo (4,90 GB); la card menciona ademas BF16 (9B) e INT8 (9B) solo como variantes del profesor, no de este modelo |
| Idiomas soportados | Ingles y ruso segun la model card; no disponibles en los metadatos de Hugging Face |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero NodeNinoLabs-4B-Roleplay-Heretic-Encoder-v4-fp8.safetensors con pesos de proyeccion embebidos) |

## Arquitectura y entrenamiento

El modelo parte de un transformer denso de 4.000 millones de parametros (Qwen3.5-4B) con 32 capas. En lugar de utilizar solo la representacion de la ultima capa, el puente de proyeccion extrae 8 estados ocultos equiespaciados a lo largo de las 32 capas, concretamente en los indices 0, 4, 8, 12, 16, 20, 25 y 31. Cada toma se normaliza por RMS y las ocho representaciones concatenadas (dimensión 20480) se proyectan a 4096 mediante una red residual SwiGLU de 4 bloques. Esta proyeccion esta compilada dentro del propio safetensors, por lo que el despliegue en ComfyUI no necesita adaptadores ni ficheros adicionales.

El entrenamiento es un proceso de destilacion de conocimiento desde un profesor de 9B en BF16 (denominado "9B Heretic teacher"), que la card cifra en unos 18,50 GB. El conjunto de destilacion consta de 1.500 prompts alineados de retrato, tejidos, iluminacion y movimiento, con 6 epocas optimas. La model card informa de una funcion de perdida final de 0,0702 y una similitud coseno de 0,9951 (99,51 %) frente al profesor. No se indica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; el caracter abliterated/heretic implica que se ha eliminado o atenuado el comportamiento de rechazo, pero no se especifica el procedimiento exacto.

## Capacidades

- Codificacion de prompts de texto para pipelines de generacion de imagen (MOSS-Image) y de video con audio (MiniMax-H3) en ComfyUI.
- Sensibilidad especifica a prompts de rol de personaje, retratos expresivos, descripcion de tejidos, iluminacion y movimiento dinamico.
- Generacion de piezas de texto de control de voz para MiniMax-H3: la card indica que conviene especificar el timbre vocal explicitamente en el prompt (por ejemplo, voz femenina suave y melodiosa) para evitar voces masculinas.
- Funcionamiento 100 % offline: tokenizacion local instantanea dentro de ComfyUI, sin dependencias de API externas ni telemetria.
- Modo sin censura (abliterated/heretic) integrado en el modelo.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y ruso segun la model card; el resto de idiomas no estan documentados.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Generacion de retratos en ComfyUI con GPU de 8 GB: el codificador consume 4,90 GB en FP8 y deja margen suficiente para cargar simultaneamente el modelo de difusion MOSS-Image en una RTX 3060, 4060 o 5050, configuracion inviable con el profesor de 9B en BF16 (18,50 GB).
- Produccion de video con audio en MiniMax-H3: al reducir la huella del codificador a la mitad respecto al profesor, se evita la descarga a CPU que la card describe como causante de ralentizacion en la sintesis de video.
- Flujos de diseno de moda y tejidos: los prompts entrenados especificamente sobre descripciones de telas y materiales permiten generar variaciones de vestuario manteniendo el detalle textil en la representacion.
- Control de iluminacion en fotografia generada: la destilacion sobre prompts de iluminacion permite separar la descripcion del esquema de luz del resto del prompt sin reentrenar el modelo de difusion.
- Prototipado de personajes para narrativa interactiva y roleplay: el caracter abliterated elimina los rechazos en prompts de personaje, util en aplicaciones de ficcion y diseno de personajes.
- Despliegue en estudios sin conectividad a internet: el pipeline es completamente offline, sin llamadas a API ni telemetria, lo que encaja en entornos con requisitos de aislamiento de red.
- Integracion en pipelines de ComfyUI existentes mediante el workflow NNL_Roleplay_4B_Pipeline_v4.json y el nodo personalizado ComfyUI-NodeNinoLabs-PromptDirector.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. El unico dato de evaluacion disponible es la destilacion frente al profesor de 9B.

| Metrica | Valor |
|---|---|
| Similitud coseno frente al profesor 9B Heretic | 0,9951 (99,51 %) |
| Funcion de perdida final | 0,0702 |
| Epocas de destilacion | 6 |
| Prompts de entrenamiento | 1.500 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,90 GB para el fichero FP8_E4M3FN. La model card afirma que deja margen suficiente en GPU de 8 GB para cargar ademas el modelo de difusion o de video.
- GPU objetivo declaradas: RTX 3060, RTX 4060 y RTX 5050 (8 GB).
- Cabe en GPU de consumo: si, en cualquier tarjeta con 8 GB o mas de VRAM; es el objetivo explicito del proyecto.
- Opciones de despliegue: ComfyUI con el nodo custom ComfyUI-NodeNinoLabs-PromptDirector (extrayendo __init__.py del archivo NodeNinoLabs-4B-Roleplay-Encoder-v4-Node.zip en ComfyUI/custom_nodes/). El fichero safetensors se coloca en ComfyUI/models/text_encoders/. No se documentan vLLM, llama.cpp, Ollama ni TGI; al tratarse de un codificador FP8 con pesos de proyeccion embebidos, su uso previsto es el pipeline de ComfyUI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: la card menciona FP8_E4M3FN nativo; no especifica si las GPU de la generacion Ampere (RTX 3060) ejecutan esa precision de forma nativa o mediante emulacion, por lo que el rendimiento real en 3060 frente a 4060 o 5050 no esta documentado.
- Requisito de workflow: hay que importar NNL_Roleplay_4B_Pipeline_v4.json, mantener bridge_name en "embedded (built-in)" y reiniciar ComfyUI tras instalar el nodo.

## Comparativa con modelos similares

La comparativa se limita a las variantes que la propia model card incluye.

| Modelo | Formato | Tamano de fichero | Margen en GPU de 8 GB | Puente |
|---|---|---|---|---|
| Profesor 9B original | BF16 | 18,50 GB | Requiere descarga intensiva a CPU | 9B nativo |
| 9B cuantizado | INT8 | 9,60 GB | Ajuste justo; ralentiza la sintesis de video | 9B nativo |
| NNL 4B Roleplay Encoder v4.0 (este repo) | FP8_E4M3FN | 4,90 GB | Margen amplio para difusion y video | SwiGLU de 8 tomas (20480 a 4096) |

No hay datos publicados frente a otros codificadores de texto de proposito general (por ejemplo, T5-XXL o otros encoders de 4 a 5B) en la informacion disponible, por lo que no se puede comparar calidad ni latencia con ellos.

## Limitaciones y advertencias

- Alucinacion: el modelo es un codificador, no un generador de texto; el riesgo se traslada a la sintesis posterior (imagenes o video que no corresponden al prompt). La similitud coseno de 0,9951 respecto al profesor sugiere una perdida pequena, pero no elimina el riesgo.
- Caracter abliterated/heretic: el modelo esta explicitamente liberado de mecanismos de rechazo. No es adecuado para aplicaciones con requisitos de moderacion sin una capa de filtrado propia.
- Sesgos: no hay informacion disponible sobre sesgos de genero, etnia, cultura o idioma del dataset de destilacion, compuesto por 1.500 prompts.
- Cobertura linguistica: solo se declaran ingles y ruso. El resto de idiomas, incluido el castellano, no estan documentados y su comportamiento no puede asumirse.
- Longitud de contexto: no disponible, dato critico para prompts largos de cinematografia o de multiples personajes.
- Licencia: Apache 2.0, lo que permite uso comercial con las obligaciones habituales de atribucion y de proporcionar el texto de la licencia. Conviene verificar el origen y la licencia de los pesos base Qwen3.5-4B y del profesor destilado antes de uso comercial.
- Codigo de terceros: la model card incluye bloques de codigo marcados con la advertencia en ruso "Используйте код с осторожностью" (utilice el codigo con precaucion), referida a las instrucciones de instalacion y al nodo personalizado.
- Madurez del repositorio: 0 descargas y 2 likes en la fecha de consulta; es una publicacion reciente (24 de diciembre de 2026) sin validacion comunitaria.
- Acoplamiento al ecosistema: el uso esta ligado a ComfyUI y al nodo ComfyUI-NodeNinoLabs-PromptDirector; no se documentan runners alternativos.
- Sin datos de evaluacion independiente: no hay resultados de benchmarks publicados, por lo que las afirmaciones de calidad provienen unicamente de las metricas de destilacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/dimascr1978/NNL-4B-Roleplay-Heretic-Encoder-MOSS-MiniMaxH3-FP8
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios de codigo o demos) asociados al modelo.
