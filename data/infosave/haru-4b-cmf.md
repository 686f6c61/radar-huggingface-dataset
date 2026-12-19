# infosave/Haru-4B-cmf

## Resumen

Haru-4B-cmf es un empaquetado en un unico archivo CMF del modelo Haru-4B de higurashi-ai, un modelo de voz full-duplex que escucha y habla simultaneamente, a razon de una trama de audio de 133 ms por paso. El repositorio lo publica infosave y lo distribuye para `cortiq`, un motor escrito en Rust sin dependencias de Python ni de frameworks de aprendizaje automatico, que integra en un solo archivo el modelo de lenguaje Qwen3.5-4B, los proyectores de audio, la cabeza MeanFlow y el codec VibeVoice.

El modelo base esta disenado para conversacion natural en tiempo real: cada 133 ms consume una trama de audio del usuario y produce una trama de audio propio junto con texto. En una RTX A5000 con CUDA procesa cada trama en 23 ms, lo que supone 5,8 veces mas rapido que el tiempo real; con Vulkan son 53 ms y en un Apple M4 con Metal, 84 ms. El codec reproduce la referencia de PyTorch con un error de 1,3·10⁻³.

La relevancia de este paquete es de despliegue: reduce todo el pipeline de voz a un archivo de 6,37 GB y a un binario de Rust, sin entorno Python. Es un modelo base preentrenado orientado a investigacion, no un asistente instruido ni una fuente fiable de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Qwen3.5-4B con proyectores de audio, cabeza MeanFlow y codec VibeVoice; inferencia full-duplex trama a trama (133 ms) |
| Parametros totales | 4B en el modelo de lenguaje (el resto de componentes no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (8 bits) para el modelo de lenguaje; f16 para la cabeza y el codec. q4tp rompe el modelo |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (un unico archivo `haru-4b-q8_2f.cmf`, 6,37 GB) |
| Libreria de inferencia | cortiq (Rust) |
| Pipeline | audio-to-audio |
| Modelo base | higurashi-ai/Haru-4B |

## Arquitectura y entrenamiento

El paquete combina cuatro componentes en un unico archivo CMF: el modelo de lenguaje Qwen3.5-4B, los proyectores que convierten audio en representaciones para el modelo de lenguaje, una cabeza MeanFlow que genera el audio de salida y el codec VibeVoice que codifica y decodifica el audio. El funcionamiento es full-duplex: cada 133 ms entra una trama de audio del usuario y sale una trama de audio y texto del modelo, de forma que la escucha y el habla se solapan como en una llamada telefonica.

El modelo de lenguaje se ha recuantizado a 8 bits (q8_2f) y la cabeza y el codec se mantienen en f16. El autor advierte de que la cuantizacion a 4 bits (q4tp) degrada el flujo de texto hasta convertirlo en ruido, incluso si solo las capas feed-forward se reducen a cuatro bits, por lo que no existe una version mas pequena. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La fidelidad del codec frente a la implementacion de referencia en PyTorch es de 1,3·10⁻³.

## Capacidades

- Conversacion de voz full-duplex: escucha y habla de forma simultanea con tramas de 133 ms.
- Generacion de audio condicionada por una voz de referencia de entre 3 segundos y 3 minutos de un mismo hablante.
- Salida conjunta de audio y texto, con transcripcion opcional en formato JSONL.
- Conversacion multiturno natural en tiempo real.
- Soporte de prompt de sistema para definir un personaje (character card).
- Opcion de que el modelo hable primero (`--speak-first`).
- Control de generacion mediante temperatura (0,7 por defecto), top-k (25), guidance scale (1,5) y semilla.
- Multilingue: ingles, espanol, portugues, aleman, frances, chino, japones, ruso y coreano.
- Ejecucion en CUDA, Vulkan y Metal mediante el motor cortiq.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.

## Casos de uso

- Prototipos de asistente de voz en tiempo real: el modelo procesa tramas de 133 ms en 23 ms con CUDA, lo que deja margen para una conversacion fluida con microfono en bucle usando el bucle duplex de `cortiq`.
- Investigacion en interaccion full-duplex: permite estudiar solapamiento de turnos, tiempos de respuesta y naturalidad conversacional sin montar un pipeline Python completo.
- Evaluacion de motores de inferencia sin Python: sirve para medir latencia y portabilidad de cortiq en CUDA, Vulkan y Metal sobre un modelo de voz real.
- Generacion de voz con clonacion controlada: con `--reference` se fija una voz concreta de 3 s a 3 min para locuciones o dialogos sinteticos, siempre que se tengan derechos sobre la voz.
- Creacion de contenido de audio conversacional: el modo `--stereo` separa usuario en el canal izquierdo y modelo en el derecho, util para montar dialogos y transcripciones sincronizadas.
- Pruebas de personajes conversacionales: con `--system-prompt` se puede definir una ficha de personaje y evaluar su comportamiento en conversacion.
- Despliegue en equipos sin GPU NVIDIA: las rutas Vulkan (53 ms por trama) y Metal en Apple M4 (84 ms por trama) permiten ejecutar el modelo en hardware alternativo manteniendo el tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de latencia por trama:

| Plataforma | Backend | Latencia por trama de 133 ms | Factor frente a tiempo real |
|---|---|---|---|
| RTX A5000 (24 GB) | CUDA | 23 ms | 5,8x |
| RTX A5000 (24 GB) | Vulkan | 53 ms | ~2,5x |
| Apple M4 (24 GB) | Metal | 84 ms | ~1,6x |

El prompt y la referencia de voz se procesan una sola vez, con un coste de 4 a 13 s. La fidelidad del codec frente a la referencia de PyTorch es de 1,3·10⁻³.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 6,37 GB en disco; con el modelo de lenguaje en 8 bits y cabeza y codec en f16, el modelo cabe en GPUs de 24 GB con margen amplio. No se indica un minimo oficial de VRAM.
- GPU recomendadas: RTX A5000 (24 GB) es la referencia medida; Apple M4 (24 GB) con Metal funciona en tiempo real.
- Cabe en GPU de consumo: no se han publicado mediciones en GPUs de consumo, pero el tamano del archivo (6,37 GB) es compatible con tarjetas de 8-12 GB o superiores; no hay datos de latencia para confirmarlo.
- Opciones de despliegue: motor `cortiq` (Rust), con backend CUDA (feature `cuda`), Vulkan o Metal. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23 ms por trama de 133 ms en RTX A5000 con CUDA; 53 ms con Vulkan; 84 ms en Apple M4 con Metal. El procesamiento inicial de prompt y referencia tarda entre 4 y 13 s.
- No existe version de 4 bits: q4tp degrada la salida de texto hasta ruido, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Motor |
|---|---|---|---|---|---|
| Haru-4B-cmf (infosave) | 4B (LLM) | no disponible | audio-to-audio full-duplex | Apache-2.0 | cortiq (Rust) |
| Haru-4B (higurashi-ai) | 4B (LLM) | no disponible | audio-to-audio full-duplex | Apache-2.0 | PyTorch (referencia) |
| Alternativas de voz full-duplex | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo original higurashi-ai/Haru-4B: mismo modelo y misma licencia, pero el paquete de infosave lo recuantiza a 8 bits y lo empaqueta en un unico CMF para cortiq, eliminando la dependencia de Python y de PyTorch. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado para investigacion: mantiene conversacion natural, pero no es una fuente de hechos ni sigue instrucciones como un asistente.
- Riesgo de alucinacion alto en contenido factual, coherente con su naturaleza de modelo base no alineado como asistente.
- La cuantizacion a 4 bits rompe el modelo: no hay una version mas ligera que la de 6,37 GB.
- Clonacion de voz: el modelo imita la voz de la referencia; solo deben usarse voces sobre las que se tengan derechos.
- No hay datos sobre longitud de contexto, sesgos conocidos ni comportamiento fuera de los nueve idiomas listados.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio no esta hecho ni respaldado por higurashi-ai.
- El despliegue depende del motor cortiq y del formato CMF; no hay soporte documentado en los motores de inferencia habituales.
- El procesamiento inicial de prompt y referencia anade entre 4 y 13 s de latencia antes de la primera trama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Haru-4B-cmf
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Repositorio del motor CMF: https://github.com/infosave2007/cmf
- Repositorio Haru (demo en vivo con microfono): https://github.com/higurashi-ai/Haru
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Muestra de conversacion: https://huggingface.co/infosave/Haru-4B-cmf/resolve/main/samples/conversation_stereo.mp3
- Voz de referencia de la muestra: https://huggingface.co/infosave/Haru-4B-cmf/resolve/main/samples/voice_reference.mp3
- Perfil del autor: https://huggingface.co/infosave
