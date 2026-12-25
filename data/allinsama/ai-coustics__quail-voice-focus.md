# Allinsama/ai-coustics__quail-voice-focus

## Resumen

Quail Voice Focus es un modelo de mejora de voz de tipo speech-to-speech desarrollado por ai-coustics, disenado para aislar al hablante principal y suprimir ruido, reverb, voces competidoras y habla de fondo en tiempo real. No es un modelo generativo de texto: su funcion es actuar como etapa de preprocesado en pilas de Voice AI para que los modelos posteriores de STT, VAD, turn-taking y speech-to-speech funcionen de forma fiable en condiciones reales de produccion.

El modelo se distribuye a traves del paquete `aic-sdk` (Python, Rust, C/C++, Node.js y WebAssembly) y declara una latencia de 30 ms sin requerir GPU ni dependencia de ONNX. Su relevancia actual reside en que reduce hasta un 43 % los errores de palabras en proveedores principales de STT segun la model card, un dato especialmente relevante para agentes de voz en entornos ruidosos o de campo lejano.

La ficha disponible no incluye datos sobre arquitectura interna, numero de parametros ni longitud de contexto, por lo que esos apartados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de procesado de audio por bloques; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; la model card lo describe como "language-agnostic" |
| Licencia | ai-coustics-model-license (licencia propietaria; enlace a https://ai-coustics.com/legal/model-license) |
| Formato de pesos | no disponible (distribucion mediante `aic.Model.download` del SDK; no se especifica formato de fichero) |

Otros datos disponibles: pipeline `audio-to-audio`, libreria `aic-sdk`, frecuencias de muestreo de 16 kHz (utilizable en pipelines de 8 kHz), latencia declarada de 30 ms, repo de 0.0 GB en Hugging Face, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de red, capas, parametros) ni sobre el conjunto de datos de entrenamiento, el numero de tokens o muestras de audio utilizadas, la composicion del dataset o si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas mas alla de las capacidades declaradas en la model card.

Lo que si se indica es el modo de ejecucion: inferencia por bloques (`config.block_size`) de audio mono float32, segura en tiempo real, con un parametro ajustable en ejecucion (`EnhancementLevel`, rango 0.0 a 1.0) para adaptar la intensidad de la mejora a un motor de STT concreto. El SDK obtiene los ficheros del modelo mediante `aic.Model.download("quail-vf-2.3-l-16khz", ...)`, lo que sugiere una variante identificada como 2.3 de 16 kHz, aunque no se detalla su composicion.

## Capacidades

- Aislamiento del hablante principal (voice isolation) con supresion de voces competidoras y habla de fondo.
- Reduccion de ruido, reverb y distorsion en tiempo real.
- Procesado de audio a audio (speech-to-speech) por bloques, con latencia declarada de 30 ms.
- Soporte de multiples frecuencias de muestreo de entrada; variante de 16 kHz utilizable en pipelines de 8 kHz.
- Funcionamiento sin GPU y sin dependencia de ONNX.
- Soporte de audio de campo lejano (far-field) para un unico hablante.
- Independencia del idioma ("language-agnostic"), sin lista de idiomas concreta.
- Ajuste en ejecucion de la intensidad de mejora mediante `EnhancementLevel` (0.0 a 1.0).
- Integracion con modelos de STT, VAD, turn-taking y speech-to-speech como etapa previa; la model card recomienda emparejarlo con VAD Voice Focus para turn-taking de hablante principal.
- No soporta escenarios multihablante; para ello se indica Quail Multi Speaker.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo se coloca en la cadena de entrada para aislar al cliente y suprimir voces de fondo antes del STT, mejorando la precision de transcripcion en entornos de oficina o call center con ruido ambiente.
- Transcripcion de campo lejano en salas o vehiculos: al soportar audio far-field de un unico hablante, permite alimentar motores de STT en escenarios donde el microfono esta a distancia del usuario.
- Pipelines de teleconferencia con un ponente principal: se usa como etapa de realce para el hablante en primer plano antes de VAD y turn-taking, con la pareja recomendada VAD Voice Focus.
- Integracion en sistemas de reconocimiento de voz en produccion: los desarrolladores pueden ajustar `EnhancementLevel` para optimizar la senal segun el proveedor de STT concreto, reduciendo errores de palabra segun la model card.
- Prototipado con agentes de codigo via MCP: el servidor MCP de ai-coustics (`https://mcp.ai-coustics.com/mcp`) permite a agentes como Claude Code, Codex o Gemini CLI obtener un token temporal, la documentacion y los ficheros del modelo para prototipar sin registro.
- Despliegue en dispositivos sin GPU: al no requerir GPU ni ONNX, el modelo puede ejecutarse en entornos de CPU, lo que resulta adecuado para edge o servidores sin aceleracion dedicada.
- Preprocesado para sistemas speech-to-speech: actua como entrada de modelos de voz conversacionales, aislando la voz del usuario antes de la etapa de generacion.

## Benchmarks y rendimiento

La model card no presenta tablas de benchmarks con metricas estandar (MMLU, HumanEval, GSM8K u otras). El unico dato de rendimiento declarado es cualitativo y agregado: "hasta un 43 % menos de errores de palabra en los principales proveedores de STT" y una latencia de 30 ms. No se especifican los proveedores evaluados, los datasets ni las condiciones de la medicion.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo declara funcionar sin GPU.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Compatibilidad con GPU consumer: no aplica segun la model card (no necesita GPU).
- Opciones de despliegue: SDK `aic-sdk` en Python, Rust, C/C++, Node.js y WebAssembly; procesado por bloques en tiempo real.
- Latencia: 30 ms declarada por el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Familia / funcion | Frecuencias | Latencia | Licencia | Notas |
|---|---|---|---|---|---|
| Quail Voice Focus | Aislamiento del hablante principal para Voice AI | 16 kHz (usable en 8 kHz) | 30 ms | ai-coustics-model-license | Hasta 43 % menos errores de palabra; no apto para multihablante |
| Quail Multi Speaker | Mejora para STT en entornos ruidosos y multihablante | 8 y 16 kHz | no disponible | ai-coustics-model-license | Hasta 30 % de reduccion de WER; denoiser optimizado para STT |
| Rook Multi Speaker | Mejora perceptiva para escucha humana (conferencia, telefonia) | hasta 48 kHz | no disponible | ai-coustics-model-license | No recomendado para casos de Voice AI |
| VAD Voice Focus | VAD de hablante principal para agentes de voz | no disponible | no disponible | ai-coustics-model-license | Recomendado como pareja para turn-taking con Quail Voice Focus |

Los cuatro modelos pertenecen al mismo proveedor (ai-coustics) y comparten licencia propietaria; no se dispone de comparativas con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- No es adecuado para escenarios multihablante; la model card remite a Quail Multi Speaker para esos casos.
- Requiere una clave SDK (`aic-sdk-key`) para la inferencia; existe una prueba gratuita de 30 dias en developers.ai-coustics.com, pero la operacion en produccion esta ligada a un servicio de licencia.
- La licencia es propietaria (`ai-coustics-model-license`); no se detallan en la ficha las condiciones de uso comercial, por lo que deben consultarse en el enlace de licencia antes de desplegar.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, composicion de datos de entrenamiento ni evaluaciones independientes.
- La mejora de la senal puede afectar la inteligibilidad de voces no objetivo; la model card sugiere calibrar `EnhancementLevel` segun el motor de STT.
- El repo en Hugging Face figura con 0 descargas y 0 likes, y no se especifica el formato de los pesos ni el tamano real del modelo.
- La lista de idiomas no esta disponible; aunque se declara independiente del idioma, no se aportan evaluaciones por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Allinsama/ai-coustics__quail-voice-focus
- Web ai-coustics: https://ai-coustics.com/
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Documentacion del modelo: https://docs.ai-coustics.com/models/
- Playground y claves SDK: https://developers.ai-coustics.com
- Paquete `aic-sdk`: https://pypi.org/project/aic-sdk/
- Servidor MCP: https://mcp.ai-coustics.com/mcp
- Quail Multi Speaker: https://huggingface.co/ai-coustics/quail-multi-speaker
- Rook Multi Speaker: https://huggingface.co/ai-coustics/rook-multi-speaker
- VAD Multi Speaker: https://huggingface.co/ai-coustics/vad-multi-speaker
- VAD Voice Focus: https://huggingface.co/ai-coustics/vad-voice-focus
- Tyto: https://huggingface.co/ai-coustics/tyto
