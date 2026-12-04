# AnthonyFeliz/gota-modelos

## Resumen

Gota-modelos es un repositorio que agrupa dos modelos especializados de tamano reducido disenados para Gota, un asistente de escritorio para Windows con interfaz tipo Dynamic Island que funciona integramente en local, sin conexion a la nube. El repositorio lo publica AnthonyFeliz bajo licencia Apache-2.0 y contiene un interprete de comandos derivado de Qwen/Qwen3-0.6B mediante LoRA y un modelo de voz derivado de openai/whisper-small. Ambos se distribuyen en formato ONNX optimizado para CPU a traves de onnxruntime-genai.

El interprete de comandos (`ordenes-0.6b/`) convierte el habla transcrita (en espanol, ingles y otros siete idiomas segun la model card) en el JSON de acciones que consume Gota; no genera texto libre, lo que reduce el riesgo de alucinacion en la salida. El modelo de voz (`voz-small/` y `voz-small-gpu/`) transcribe comandos hablados en espanol e ingles, con una variante int8 para CPU y otra fp32 para DirectML.

La relevancia de esta ficha es acotada: no se trata de un modelo generalista, sino de un par de artefactos de inferencia para una aplicacion concreta. Aun asi, resulta interesante como ejemplo de destilacion de tareas (un LLM de 0,6 mil millones de parametros fine-tuneado para producir unicamente JSON estructurado) y de ajuste de Whisper small a un dominio cerrado de comandos, con cifras de evaluacion publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) para el interprete; encoder-decoder Transformer (Whisper small) para la voz |
| Parametros totales | 0,6 mil millones (interprete); aproximadamente 244 millones (Whisper small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 ONNX (interprete, CPU); int8 ONNX (voz, CPU); fp32 ONNX (voz, DirectML) |
| Idiomas soportados | Interprete: espanol, ingles y otros 7 idiomas segun la model card; voz: espanol e ingles |
| Licencia | Apache-2.0 (interprete); MIT (voz, heredada de Whisper) |
| Formato de pesos | ONNX (onnxruntime-genai); el repo ocupa 2,3 GB |

## Arquitectura y entrenamiento

El interprete parte de Qwen3-0.6B, un transformer decoder-only, y se ajusta mediante LoRA para una tarea de mapeo de instruccion a JSON de acciones. El entrenamiento emplea aproximadamente 25.000 frases de comando en espanol e ingles, generadas a partir del catalogo de acciones propio de Gota y de ejemplos; las frases del examen se excluyeron del conjunto de entrenamiento. La salida esta restringida al esquema JSON de acciones de la aplicacion, lo que explica que el autor afirme que devuelve JSON valido en todos los casos.

El modelo de voz parte de openai/whisper-small y se ajusta sobre dos fuentes: frases de comando de Gota leidas por voces sinteticas de Piper (licencia MIT) con ruido, eco de sala y simulacion de microfono, y habla real del dataset FLEURS (CC-BY 4.0), subconjuntos es_419 y en_us. Las voces de examen quedaron fuera del entrenamiento. El autor publica los kits de entrenamiento en el repositorio de Gota (`tools/entrenar-gota` y `tools/entrenar-voz`). No se detalla el numero de tokens de entrenamiento del LLM ni la composicion exacta del dataset de voz.

## Capacidades

- Conversion de lenguaje natural a JSON de acciones estructurado (interprete de comandos), sin generacion de texto libre.
- Comprension de comandos en espanol e ingles, con soporte declarado de siete idiomas adicionales en el interprete.
- Transcripcion de voz especializada en comandos hablados en espanol e ingles (Whisper small ajustado).
- Ejecucion integra en CPU mediante onnxruntime-genai, sin GPU ni conexion a red.
- Variante de voz para GPU via DirectML en fp32.
- No se documentan capacidades de tool calling generico, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Asistente de escritorio local: el interprete traduce la orden dictada por el usuario al JSON que ejecuta la accion correspondiente en Gota, con latencia de aproximadamente 1,2 s en CPU de portatil.
- Control por voz sin conexion: la pareja voz + interprete permite dictar comandos en espanol o ingles en equipos sin GPU y sin enviar audio a servicios externos.
- Automatizacion de escritorio con privacidad estricta: al ejecutarse 100 % en local, es adecuado para entornos donde el audio o las ordenes no pueden salir del equipo.
- Prototipado de interfaces de voz: sirve como referencia para construir pipelines ASR + NLU a JSON con modelos por debajo de 1 GB en cuantizacion int4/int8.
- Evaluacion de tecnicas de ajuste fino: los kits de entrenamiento publicados permiten reproducir el ajuste de Qwen3-0.6B con LoRA y de Whisper small sobre un dominio cerrado.
- Despliegue en hardware modesto: la cuantizacion int4 del interprete y la int8 de la voz permiten integrar ambos modelos en aplicaciones de escritorio con requisitos de memoria reducidos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Prueba | Resultado |
|---|---|
| Interprete, frases exactas (644 frases no vistas) | 94,3 % |
| Interprete dentro de Gota, frases mas dificiles (con reglas, router y modelo) | 85,0 % → 86,7 % |
| Interprete solo, frases mas dificiles, frente a Qwen3 1.7B sin ajuste | 21,7 % → 48,3 % |
| Interprete, validez del JSON | 100 % segun el autor |
| Interprete, latencia en CPU de portatil | aproximadamente 1,2 s |
| Voz, WER en comandos con voces no vistas | 18,4 % → 4,2 % |
| Voz, WER en habla cotidiana (FLEURS) | 6,1 % → 7,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el interprete en int4 y la voz en int8 estan pensados para CPU, por lo que no requieren VRAM en la configuracion por defecto.
- GPU recomendadas: no se especifican; la variante `voz-small-gpu/` en fp32 esta pensada para DirectML, compatible con GPUs integradas y dedicadas de Windows.
- Cabe en GPU de consumo: si, mediante la variante DirectML; el interprete esta disenado para CPU.
- Opciones de despliegue: onnxruntime-genai (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,2 s por comando en CPU de portatil para el interprete; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gota interprete (Qwen3-0.6B + LoRA) | 0,6 B | no disponible | NLU a JSON para una app concreta | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | LLM generalista | Apache-2.0 | Hugging Face |
| Qwen3 1.7B sin ajuste (referencia del autor) | 1,7 B | no disponible en esta ficha | LLM generalista | Apache-2.0 | Hugging Face |
| openai/whisper-small | aproximadamente 244 M | no aplica (ASR) | Transcripcion generalista | MIT | Hugging Face |

La comparacion con modelos generalistas no es directa: Gota-modelos esta especializado en una tarea cerrada y no compite en benchmarks abiertos. La referencia mas util es el Qwen3 1.7B sin ajuste citado por el autor, frente al cual el interprete ajustado mejora en las frases mas dificiles (48,3 % frente a 21,7 % en la prueba del modelo solo).

## Limitaciones y advertencias

- El interprete no genera texto libre: cualquier uso fuera del esquema JSON de acciones de Gota no esta soportado.
- El modelo de voz solo se usa para espanol e ingles segun la model card, pese a que el interprete declara mas idiomas.
- La transcripcion de voz se entrega en minusculas y sin puntuacion, lo que limita su uso como ASR general.
- El WER en habla cotidiana empeora ligeramente tras el ajuste (6,1 % → 7,0 % en FLEURS), lo que indica una especializacion a costa de rendimiento general.
- Los datos de evaluacion proceden del autor y no constan verificaciones independientes; el numero de descargas (19) y de likes (0) es muy bajo.
- Riesgo de alucinacion en el interprete no cuantificado mas alla de la afirmacion de JSON valido en el 100 % de los casos.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial mas alla de las licencias Apache-2.0 y MIT.
- No se especifica la longitud de contexto soportada, lo que impide evaluar su comportamiento con entradas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnthonyFeliz/gota-modelos
- Modelo base del interprete: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base de la voz: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio de Gota: https://github.com/AgenticalGRP
- Piper (voces sinteticas): https://github.com/rhasspy/piper
