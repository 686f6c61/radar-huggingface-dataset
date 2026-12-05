# aisingapore/Gemma-SEA-LION-v5-E2B

## Resumen

Gemma-SEA-LION-v5-E2B es un modelo multimodal denso desarrollado por AI Singapore (AI Products Pillar), financiado por el National Research Foundation de Singapur, y construido mediante post-entrenamiento del modelo google/gemma-4-E2B-it de Google DeepMind. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos disenada especificamente para dar cobertura de calidad a las lenguas del sudeste asiatico, una region tradicionalmente infrarrepresentada en los grandes modelos genericos.

El modelo hereda de Gemma 4 E2B su arquitectura multimodal nativa: acepta texto, imagen y audio como entrada y genera texto, con una ventana de contexto de 128K tokens y 2,3B de parametros efectivos (5,1B contando embeddings, segun el recuento real de safetensors). AI Singapore ha realizado un post-entrenamiento en ingles y en lenguas SEA (burmés, chino, indonesio, filipino, malayo, tamil, tailandes y vietnamita) usando el dataset propio SEA-Instruct-2602, manteniendo intactos el tokenizador, los codificadores de vision y audio, la plantilla de chat y los valores por defecto de muestreo del modelo base.

Su relevancia actual reside en tres factores: es un modelo pequeno (apto para ejecucion local en portatiles y dispositivos moviles), es multimodal completo (texto, imagen, video por fotogramas y audio) y ofrece cobertura linguistica real de nueve idiomas con licencia MIT, lo que facilita su adopcion comercial en la region sin las restricciones habituales de las licencias de modelos propietarios o de uso condicionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (hereda Gemma 4 E2B); codificadores de vision y audio nativos |
| Parametros totales | 5.123.178.051 (5,1B, incluyendo embeddings); 2,3B efectivos segun la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | FP8, INT4 y GGUF (variantes publicadas por el autor); pesos originales en safetensors |
| Idiomas soportados | Burmés, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita (post-entrenamiento); mas de 35 idiomas out-of-the-box y pre-entrenamiento en mas de 140 |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers); variantes GGUF para llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 E2B: un transformer denso multimodal con 2,3B de parametros efectivos (5,1B incluyendo embeddings) que integra codificadores de vision y audio junto al decodificador de texto. AI Singapore no modifica la arquitectura, el tokenizador, los codificadores ni la plantilla de chat; el trabajo se concentra en el post-entrenamiento supervisado y de preferencias en ingles y lenguas del sudeste asiatico, empleando el dataset aisingapore/SEA-Instruct-2602. El unico cambio de comportamiento declarado respecto al modelo base es que el modo de razonamiento (thinking) queda habilitado por defecto en esta release.

Entre las innovaciones tecnicas heredadas destacan el modo de razonamiento integrado con etiquetas think, la comprension de imagenes a relaciones de aspecto y resoluciones variables (deteccion de objetos, parsing de documentos y PDF, comprension de pantallas y UI, graficos, OCR multilingue, reconocimiento de escritura manual y pointing), la comprension de video a partir de secuencias de fotogramas con texto e imagenes intercalados libremente, la entrada de audio para reconocimiento de voz y traduccion voz-a-texto, el function calling nativo para flujos agenticos y el soporte nativo del rol de sistema. El autor publica ademas un modelo borrador (Gemma-SEA-LION-v5-E2B-SpecDecoder) para acelerar la generacion mediante decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante modo thinking habilitado por defecto.
- Comprension de imagenes: deteccion de objetos, parsing de documentos y PDF, comprension de pantallas e interfaces, interpretacion de graficos, OCR multilingue, reconocimiento de escritura manual y pointing.
- Comprension de video a partir de secuencias de fotogramas, con texto e imagenes intercalados en un mismo prompt.
- Entrada de audio: reconocimiento de voz y traduccion de voz a texto traducido en varios idiomas.
- Function calling nativo para flujos agenticos y razonamiento multi-paso.
- Generacion, completado y correccion de codigo.
- Soporte nativo del rol de sistema para conversaciones estructuradas y controlables.
- Capacidades multilingues en nueve idiomas del sudeste asiatico mas ingles y chino, con soporte out-of-the-box de mas de 35 idiomas.
- Ejecucion local eficiente en portatiles y dispositivos moviles.

## Casos de uso

- Atencion al cliente en lenguas SEA: el modelo puede gestionar conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con 128K tokens de contexto, suficiente para arrastrar historial, politicas y documentacion de producto en una sola ventana.
- Digitalizacion de documentos y formularios: con OCR multilingue, parsing de PDF y comprension de documentos, se puede usar para extraer campos estructurados de facturas, permisos o formularios administrativos en varios idiomas regionales.
- Traduccion y localizacion de contenido: al cubrir nueve idiomas con post-entrenamiento especifico, resulta adecuado para localizar documentacion, menus o material de marketing entre ingles y lenguas del sudeste asiatico.
- Transcripcion y traduccion de audio: la entrada de audio permite transcribir reuniones o llamadas y traducirlas a texto en otro idioma, util en centros de contacto o servicios publicos multilingues.
- Asistentes agenticos con tool calling: el function calling nativo y el modo thinking permiten construir agentes que consulten APIs, ejecuten busquedas o encadenen pasos con razonamiento intermedio.
- Analisis de imagenes y pantallas en soporte tecnico: la comprension de UI y de graficos permite interpretar capturas de pantalla enviadas por usuarios y diagnosticar problemas de interfaz.
- Generacion y correccion de codigo en entornos con recursos limitados: al ser un modelo de 2,3B efectivos, puede desplegarse en portatiles para autocompletado y revision de codigo sin depender de la nube.
- Procesamiento de video por fotogramas: analisis de contenido audiovisual para moderacion, resumen o extraccion de informacion en flujos donde el video se muestrea como imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 10-11 GB considerando los 5,1B de parametros totales; la variante FP8 reduce el requisito aproximadamente a la mitad y la INT4 a unos 3-4 GB.
- GPU recomendadas para produccion: A100, H100 o L40S para despliegues con concurrencia; RTX 4090 y RTX 3090 para inferencia local de alta velocidad en BF16 o FP8.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas segun cuantizacion (RTX 3060 12 GB, RTX 4070, RTX 4090); las variantes INT4 y GGUF permiten ejecucion en equipos mas modestos e incluso en portatiles.
- Opciones de despliegue: Transformers (AutoModelForMultimodalLM), vLLM con parser de razonamiento y de tool calling gemma4, SGLang y llama.cpp mediante la variante GGUF; el autor publica tambien un modelo borrador para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con SpecDecoder esta pensada para reducir la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v5-E2B | 5,1B totales (2,3B efectivos) | 128K | Texto, imagen, audio, video por fotogramas | MIT | Hugging Face (safetensors, FP8, INT4, GGUF) |
| google/gemma-4-E2B-it (base) | 5,1B totales (2,3B efectivos) | 128K | Texto, imagen, audio, video por fotogramas | Terminos de Gemma | Hugging Face |
| Modelos SEA-LION de generaciones anteriores | No disponible | No disponible | Texto | No disponible | Coleccion SEA-LION en Hugging Face |

La comparativa con alternativas de otros fabricantes especializadas en lenguas del sudeste asiatico no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de 2,3B efectivos: la capacidad de razonamiento es limitada frente a modelos mucho mayores, especialmente en tareas de varios pasos.
- El post-entrenamiento cubre nueve idiomas; el rendimiento fuera de ese conjunto depende del modelo base y puede degradarse.
- El modo thinking esta habilitado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.
- Los sesgos concretos del modelo no estan documentados en la informacion disponible; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Aunque la licencia es MIT, el modelo base google/gemma-4-E2B-it esta sujeto a los terminos de Gemma, por lo que conviene revisar su compatibilidad para uso comercial.
- El recuento de parametros en safetensors (5,1B) incluye embeddings; el rendimiento real corresponde a 2,3B efectivos, lo que condiciona las expectativas en tareas complejas.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante FP8: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-FP8
- Variante INT4: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-INT4
- Variante GGUF (llama.cpp): https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-GGUF
- Modelo borrador para decodificacion especulativa: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-SpecDecoder
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Dataset de post-entrenamiento: https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602
- Sitio del proyecto SEA-LION: https://sea-lion.ai
- Licencia MIT: https://mit-license.org/
- Paper referenciado (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
