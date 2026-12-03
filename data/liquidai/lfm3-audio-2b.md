# LiquidAI/LFM3-Audio-2B

## Resumen

LFM3-Audio-2B es un modelo multimodal de audio desarrollado por LiquidAI, disenado para ejecutarse localmente en portatiles y dispositivos edge. Forma parte de la familia LFM3, que incluye variantes base, de texto, vision, audio, omni y decision. El modelo acepta texto o audio como entrada y puede responder con texto, habla o ambos, lo que lo convierte en una pieza central para interfaces conversacionales por voz sin dependencia de la nube.

Con aproximadamente 2.000 millones de parametros, el modelo integra un backbone LFM3, un codificador de audio causal propio y un tokenizador de audio LiquidCodec tambien desarrollado internamente. Segun el autor, esta combinacion mejora la calidad del habla respecto a su predecesor LFM2.5-Audio. Su enfoque en eficiencia y despliegue en dispositivo lo posiciona como una alternativa practica para asistentes de voz, transcripcion y control por voz en aplicaciones de consumo.

El modelo soporta 18 idiomas para tareas de habla multilingue (transcripcion, sintesis y traduccion), aunque la conversacion por voz en tiempo real con respuestas habladas esta limitada al ingles en esta version. Incluye capacidades de tool calling a partir de peticiones habladas, lo que permite controlar aplicaciones y dispositivos mediante voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LFM3, codificador de audio causal y tokenizador de audio LiquidCodec |
| Parametros totales | 2.002.332.928 (2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh (18 idiomas) |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un backbone LFM3 con un codificador de audio causal y un tokenizador de audio LiquidCodec, ambos desarrollados internamente por LiquidAI. Esta arquitectura any-to-any permite procesar entradas de texto y audio y generar salidas de texto y habla. El codificador de audio causal esta pensado para flujos de streaming, lo que habilita respuestas de voz en tiempo real. El tokenizador LiquidCodec se encarga de la representacion y sintesis del habla, con mejoras de calidad declaradas frente a LFM2.5-Audio.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en la informacion proporcionada. El modelo incluye un modo de razonamiento previo a la respuesta para salidas solo de texto en conversacion por voz. La model card no detalla innovaciones adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Conversacion por voz: permite formular preguntas en voz alta y recibir respuestas en streaming en texto y habla. Para respuestas solo de texto, el modelo puede razonar antes de contestar. Limitado al ingles en esta version.
- Habla multilingue: transcripcion, sintesis y traduccion de voz en 18 idiomas.
- Comprension y razonamiento de audio: interpreta grabaciones y responde preguntas sobre el habla, los sonidos y los eventos contenidos en ellas.
- Tool calling: convierte peticiones habladas en llamadas a herramientas para controlar aplicaciones y dispositivos, con texto o habla junto a las llamadas.
- Generacion de texto y razonamiento: capacidad de razonamiento previo a la respuesta en modo texto.
- Salida multimodal: puede generar texto, habla o ambos de forma combinada.
- Capacidades multilingues: cobertura de 18 idiomas para tareas de habla.

## Casos de uso

- Asistentes de voz en dispositivo: el modelo puede gestionar conversaciones habladas en local en portatiles y dispositivos edge, sin enviar audio a la nube, lo que reduce latencia y mejora la privacidad.
- Transcripcion multilingue: permite transcribir audio en cualquiera de los 18 idiomas soportados, util para actas de reuniones, subtitulado o documentacion de entrevistas.
- Traduccion de voz: al soportar sintesis y traduccion de habla, puede emplearse en sistemas de interpretacion en tiempo real entre pares de idiomas.
- Control por voz de aplicaciones y dispositivos: mediante tool calling a partir de peticiones habladas, se puede integrar en asistentes domesticos o interfaces de manos libres que ejecuten acciones concretas.
- Analisis de grabaciones: el modelo responde preguntas sobre el habla, sonidos y eventos de una grabacion, lo que sirve para auditoria de llamadas, analisis de contenido o accesibilidad.
- Interfaces conversacionales accesibles: respuestas en texto y habla simultaneas para usuarios con discapacidad visual o en entornos donde la pantalla no es accesible.
- Atencion al cliente por voz en ingles: conversaciones multi-turno con respuesta hablada en streaming para lineas de soporte automatizadas desplegadas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2B parametros en safetensors (repo de 4,2 GB), la inferencia en precision completa requiere aproximadamente 4 GB de pesos, mas memoria para el codificador de audio y el estado de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: el autor indica que el modelo esta disenado para ejecutarse localmente en portatiles y dispositivos edge, lo que sugiere compatibilidad con hardware de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: la model card referencia la libreria transformers con codigo personalizado (custom_code) y una API en la consola de LiquidAI. No se detallan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas de habla | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM3-Audio-2B | 2B | no disponible | 18 | lfm1.0 | Audio any-to-any en dispositivo |
| LFM2.5-Audio | no disponible | no disponible | no disponible | no disponible | Predecesor de la misma familia, calidad de habla inferior segun el autor |
| Otros modelos de audio de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La conversacion por voz con respuestas habladas esta limitada al ingles en esta version; el resto de idiomas se cubren para tareas de habla como transcripcion, sintesis y traduccion.
- No se detalla la longitud de contexto, lo que impide planificar conversaciones o audios de larga duracion con garantias.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la interpretacion de audio ambiguo o con ruido.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Licencia lfm1.0 (categoria "other"): es necesario revisar los terminos del archivo LICENSE antes de un uso comercial, ya que puede imponer restricciones.
- El despliegue requiere codigo personalizado (custom_code) en transformers, lo que puede complicar la integracion en pipelines estandar.
- No se publican benchmarks, por lo que la evaluacion de rendimiento en produccion debe hacerse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Blog de lanzamiento LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API: https://console.liquid.ai/dashboard
- Playground de voz: https://playground.liquid.ai/talk
- Coleccion LFM3 en Hugging Face: https://huggingface.co/collections/LiquidAI/lfm3
- Paper (referencia arXiv): arxiv:2612.00514
