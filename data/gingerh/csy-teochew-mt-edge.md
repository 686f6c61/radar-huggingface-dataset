# GingerH/CSY-Teochew-MT-Edge

## Resumen

CSY-Teochew-MT-Edge es un modelo de traduccion automatica bidireccional entre teochew (chaoshan, swatow, min nan) y mandarin, desarrollado por GingerH como parte del paquete de modelos de borde ChaoShengYi (CSY). El modelo traduce entre la ortografia china del teochew y el mandarin estandar, y esta disenado para inferencia offline en navegador o dispositivos de borde mediante ONNX Runtime.

Tecnicamente se trata de un estudiante destilado de 16 capas derivado de Qwen3-0.6B, con pesos cuantizados a int4 en bloques de 256 y embeddings en int8. El repositorio ocupa 0.2 GB y el archivo principal `model.onnx` pesa 202,2 MB. El modelo se entreno con aproximadamente 12.773 pares bidireccionales de pseudo-etiquetas generadas por un modelo profesor interno, a partir de texto de Teochew-Wild y otros corpus internos no publicos.

Su relevancia radica en cubrir un par linguistico de bajos recursos (teochew, una variedad del min nan con ortografia no estandarizada) en un formato compacto apto para ejecucion local sin conexion. La licencia CC BY-NC 4.0 restringe su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only destilado de Qwen3-0.6B, 16 capas |
| Parametros totales | No disponible (modelo estudiante de 16 capas derivado de Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 con bloques de 256 para pesos; int8 para embeddings |
| Idiomas soportados | Teochew (nan) y mandarin (zh) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | ONNX (`model.onnx`, 202.209.001 bytes) |
| Vocabulario | 46.101 tokens |
| Tamano del repo | 0.2 GB (203.756.956 bytes en archivos de modelo) |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas obtenido por destilacion de Qwen3-0.6B (licencia Apache-2.0). Los pesos se cuantizan a int4 con tamanos de bloque de 256 y los embeddings a int8, lo que reduce el archivo ONNX a unos 202 MB. El modelo se exporta a ONNX para ejecucion con ONNX Runtime en entornos de borde y navegador.

El entrenamiento se realizo sobre aproximadamente 12.773 pares bidireccionales de pseudo-etiquetas generadas por modelos profesor internos, no por anotacion humana. La base textual proviene de Teochew-Wild (`panlr/teochew_wild`) y de otros corpus internos no publicos cuyos detalles no se revelan. Los modelos profesor, los datos de destilacion y los corpus internos no se redistribuyen. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Traduccion bidireccional teochew a mandarin y mandarin a teochew.
- Generacion de texto mediante plantilla de chat (`chat_template.jinja`) y configuracion de generacion.
- Inferencia offline en navegador o dispositivo de borde con ONNX Runtime.
- Tokenizador completo de 46.101 tokens adaptado a la ortografia del teochew.
- Ejecucion ligera gracias a cuantizacion int4 e int8 (archivo de 202 MB).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de contenidos comunitarios en teochew a mandarin: el modelo permite convertir textos en ortografia teochew a mandarin estandar para difusion en comunidades de la diaspora, ejecutandose localmente sin enviar datos a la nube.
- Subtitulacion o transcripcion asistida en flujos con ASR: combinado con el modulo ASR del mismo autor (`CSY-Teochew-ASR-Edge`), se puede construir un pipeline de voz a texto en teochew seguido de traduccion a mandarin en el dispositivo.
- Aplicaciones educativas de aprendizaje de teochew: traduccion inversa de mandarin a teochew para generar material de estudio o ejercicios de practica de vocabulario y frases.
- Herramientas de accesibilidad para hablantes de teochew: traduccion de avisos, formularios o mensajes administrativos en mandarin a teochew en entornos sin conectividad, como zonas rurales o dispositivos sin red.
- Integracion en asistentes de voz locales: junto con los modulos TTS y ASR del paquete CSY, permite conversaciones basicas teochew-mandarin en dispositivos de borde sin dependencia de servicios externos.
- Investigacion linguistica y preservacion del teochew: generacion de pares paralelos teochew-mandarin para estudios de dialectologia o para ampliar corpus de una variedad de bajos recursos.
- Prototipado de traduccion en navegador: al ser un modelo ONNX de 202 MB, puede cargarse en una aplicacion web para demostraciones de traduccion sin backend.

## Benchmarks y rendimiento

| Direccion | Conjunto de evaluacion | chrF |
|---|---|---|
| Teochew a mandarin (fwd) | Teochew-Wild, 400 frases anotadas | 65.31 |
| Mandarin a teochew (rev) | Teochew-Wild, 400 frases anotadas | 82.89 |

Los resultados corresponden a una evaluacion interna sobre 400 frases del conjunto Teochew-Wild. El autor advierte de que la referencia fue generada por un proceso interno y no por evaluacion humana independiente, y que la cobertura de dominios es limitada. Los resultados previos sobre un conjunto de 40 frases (41.59 / 94.95) se consideran poco fiables y solo se incluyen como referencia historica. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX ocupa 202 MB en disco; en memoria, con pesos int4 e int8, la huella es del orden de cientos de megabytes, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: no se especifican; por su tamano es apto para CPU, GPUs de consumo y aceleradores de borde.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con mas de 1 GB de memoria, y en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (libreria declarada), en navegador o dispositivo de borde. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CSY-Teochew-MT-Edge | Estudiante de 16 capas derivado de Qwen3-0.6B | No disponible | Teochew, mandarin | CC BY-NC 4.0 | ONNX |
| Qwen3-0.6B (base) | 0.6B | No disponible en esta ficha | Multilingue | Apache-2.0 | Safetensors, GGUF |
| Modelos de traduccion genericos multilingues (p. ej. familia NLLB) | No disponible | No disponible | Multilingue, sin teochew especifico | No disponible | No disponible |

La comparativa se limita a la informacion disponible. No se identifican en la informacion proporcionada otros modelos de traduccion teochew-mandarin comparables.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: solo permite uso no comercial; cualquier uso comercial, incluido uso interno en empresa, requiere licencia escrita del titular.
- Entrenado con pseudo-etiquetas generadas por modelos profesor internos, no con anotacion humana: los datos pueden contener ruido, errores y sesgos.
- Evaluacion interna sobre 400 frases de un unico dominio (Teochew-Wild); no representa el rendimiento en dominios generales ni en frases largas.
- Puede fallar en lenguaje coloquial, frases largas, nombres propios, variantes ortograficas del teochew, palabras de baja frecuencia y entornos con ruido.
- No es adecuado para usos de alto riesgo como medicina, derecho o seguridad.
- No se documentan la longitud de contexto ni el comportamiento con entradas largas.
- Modelo de investigacion proporcionado "tal cual", sin garantias de exactitud, integridad ni idoneidad.
- Prohibido su uso para fines ilegales o para generar contenido que suplante a personas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GingerH/CSY-Teochew-MT-Edge
- Espejo de descarga: https://hf-mirror.com/GingerH/CSY-Teochew-MT-Edge/tree/main
- Modulo ASR relacionado: https://huggingface.co/GingerH/CSY-Teochew-ASR-Edge
- Modulo TTS relacionado: https://huggingface.co/GingerH/CSY-Teochew-TTS-Edge
- Conjunto de datos Teochew-Wild: https://huggingface.co/datasets/panlr/teochew_wild
