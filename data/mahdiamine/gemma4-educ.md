# mahdiamine/gemma4-educ

## Resumen

gemma4-educ es un ajuste fino (fine-tuning) del modelo google/gemma-4-E2B-it, desarrollado por el usuario mahdiamine, orientado a tareas educativas. Concretamente, el modelo esta especializado en la planificacion de clases para el sistema educativo argelino: primaria (cursos 3PS, 4PS y 5PS) y secundaria (MS1 a MS4) en la asignatura de ingles, ademas de un modo de conversacion para docentes en ingles, frances y arabe. Forma parte de la aplicacion Educ+ Co-Teacher.

Tecnicamente se trata de un ajuste fino con QLoRA que posteriormente fue fusionado (merged) en los pesos base, y cuyo vocabulario fue podado para conservar unicamente los tokens de los idiomas ingles, frances y arabe. El artefacto publicado es una exportacion en formato LiteRT-LM con pesos cuantizados a int4 blockwise-32, embeddings en int8, embedder externalizado, plantilla de chat de Gemma 4 y cache KV de 4096, disenada para ejecutarse en telefonos con 6 GB de RAM o mas.

El modelo es relevante por su enfoque en despliegue en dispositivo (on-device) para un caso de uso educativo muy concreto y multilingue, aunque se trata de un ajuste reciente con cero descargas y cero likes en el momento de la consulta, y con informacion publica muy limitada sobre su proceso de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B-it); no se detalla la variante exacta |
| Parametros totales | no disponible (modelo base E2B; el ajuste no publica recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens de cache KV (segun la model card) |
| Tipos de cuantizacion | int4 blockwise-32 en pesos, int8 en embeddings (formato LiteRT-LM) |
| Idiomas soportados | Ingles (en), frances (fr), arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`model.litertlm`) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo de la familia Gemma 4 en su variante E2B (orientada a eficiencia). Sobre esa base se aplico un ajuste fino con QLoRA que despues se fusiono en los pesos, segun indica la model card. El vocabulario fue podado para retener solo los tokens de ingles, frances y arabe, lo que reduce el tamano del modelo y lo hace mas adecuado para ejecucion en dispositivos moviles.

El artefacto distribuido es una exportacion a LiteRT-LM con pesos int4 blockwise-32, embeddings int8 y embedder externalizado, ademas de la plantilla de chat de Gemma 4 y una cache KV de 4096 tokens. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO durante el ajuste.

## Capacidades

- Generacion de texto y planificacion de clases para primaria (3PS, 4PS, 5PS) y secundaria (MS1-MS4) de ingles en el contexto educativo argelino.
- Conversacion de apoyo al docente (teacher chat) en ingles, frances y arabe.
- Capacidades multilingues limitadas a los tres idiomas del vocabulario podado (en, fr, ar).
- Ejecucion en dispositivo movil mediante LiteRT-LM, con cuantizacion int4/int8.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Planificacion de clases de ingles para primaria argelina: el modelo genera planes de leccion adaptados a los cursos 3PS, 4PS y 5PS, aprovechando su ajuste especifico sobre el curriculo de Educ+ Co-Teacher.
- Planificacion de clases para secundaria (MS1-MS4): elaboracion de secuencias didacticas y materiales para los niveles de secundaria del sistema argelino.
- Asistente conversacional para docentes: un chat de apoyo en ingles, frances y arabe que permite a los profesores resolver dudas pedagogicas o generar borradores de material.
- Uso en dispositivos moviles sin conexion: al estar exportado en LiteRT-LM con cuantizacion int4/int8, puede ejecutarse en telefonos con 6 GB de RAM o mas, lo que facilita su uso en aulas con conectividad limitada.
- Traduccion y adaptacion de materiales entre los tres idiomas soportados: el vocabulario podado a en/fr/ar permite generar contenido educativo en cualquiera de las tres lenguas.
- Prototipado de aplicaciones educativas on-device: sirve como base para integrar funciones de generacion de contenido pedagogico directamente en apps moviles sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pensado para telefonos con 6 GB de RAM o mas, segun la model card.
- GPU recomendadas: no disponible; el formato LiteRT-LM esta orientado a aceleradores moviles (CPU/GPU/NPU de telefonos).
- Cabe en GPU de consumo: no disponible; el artefacto publicado es para despliegue en dispositivo, no para servidores.
- Opciones de despliegue: LiteRT-LM (formato `model.litertlm`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| gemma4-educ | no disponible (base E2B) | 4096 (KV) | en, fr, ar | Apache-2.0 | LiteRT-LM |
| google/gemma-4-E2B-it (base) | E2B (recuento no disponible) | no disponible | no disponible | Apache-2.0 (segun model card) | safetensors y otros |
| Alternativas educativas on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Informacion publica muy escasa: no se detallan datos de entrenamiento, evaluacion ni recuento de parametros, lo que dificulta validar su calidad.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.
- Vocabulario podado a en/fr/ar: el modelo no soporta otros idiomas y podria degradarse fuera de esos tres.
- Especializacion muy estrecha en el curriculo educativo argelino, lo que limita su utilidad general fuera de ese contexto.
- Riesgo de alucinacion en contenido pedagogico no verificado; se recomienda supervision docente.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4.
- Orientado a despliegue movil con LiteRT-LM; no se garantiza compatibilidad con frameworks de servidor habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahdiamine/gemma4-educ
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
