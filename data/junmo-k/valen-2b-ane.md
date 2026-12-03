# junmo-k/valen-2b-ane

## Resumen

Valen-2B para ANERun es un paquete de codigo fuente portable que ejecuta las decisiones de texto e imagen del modelo Valen-Decision-1.5-2B directamente sobre la Apple Neural Engine (ANE). Lo publica el usuario junmo-k y deriva del checkpoint Valen-Decision-1.5-2B de Valen-Team, fijado en el commit 1b89060. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del checkpoint original a grafos compilables para la ANE, con el objetivo de ofrecer inferencia local de baja latencia en hardware Apple Silicon.

El modelo subyacente es un modelo de decision de 2B parametros construido sobre una base Qwen3.5-2B, con capacidad multimodal (texto e imagen) y orientado a tareas de eleccion multiple y preguntas de si/no. La relevancia de este paquete radica en que demuestra la viabilidad de desplegar modelos de este tamano en la Neural Engine de Apple con latencias en el orden de milisegundos, algo poco habitual en el ecosistema de inferencia local.

La licencia es Apache-2.0, heredada del modelo original, y el repositorio ocupa 5,1 GB. La distribucion esta limitada a arquitecturas ANE concretas (M4 base y M5 Ultra), lo que restringe su uso a un conjunto muy especifico de dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B), convertido a grafos para Apple Neural Engine |
| Parametros totales | 2B (aproximado, segun nombre y modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluacion cubre entradas de hasta 3.105 tokens) |
| Tipos de cuantizacion | no disponible (se compara contra el original en FP32 en CPU) |
| Idiomas soportados | ingles y coreano (segun el conjunto de evaluacion; no se declara soporte oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete de codigo fuente compilable para ANE (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una conversion del checkpoint Valen-Decision-1.5-2B, que a su vez se apoya en una base Qwen3.5-2B. La model card indica que el modelo original es multimodal (texto e imagen) y esta orientado a decisiones, con tareas de eleccion multiple y preguntas de si/no. La conversion compila los grafos fuente para el dispositivo, verifica la colocacion en la ANE y prepara el modelo para su ejecucion mediante ANERun.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card remite a la model card del modelo original para esos datos. La innovacion tecnica principal es la compilacion de los grafos a la Neural Engine con verificacion de colocacion, lo que permite ejecutar el modelo sin GPU dedicada y con latencias muy bajas.

## Capacidades

- Decisiones de texto: responde preguntas de eleccion multiple y de si/no.
- Decisiones sobre imagen: procesa entradas de imagen (evaluado con una imagen de 256 x 256).
- Multimodal: combina texto e imagen en la misma tarea de decision.
- Multilingue limitado: evaluado en ingles y coreano.
- Ejecucion local en Apple Neural Engine mediante el perfil valen-2b de ANERun.
- No se documentan tool calling, function calling, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Clasificacion y decision local en macOS: usar el modelo para responder preguntas de si/no o elegir entre opciones sobre texto, ejecutandose en la ANE sin conexion a la nube.
- Filtrado y enrutamiento de contenido: decidir si un texto o una imagen cumple un criterio antes de pasarlo a un pipeline mayor, aprovechando la baja latencia (109-164 ms en entradas cortas).
- Asistentes de escritorio en Apple Silicon: integrar decisiones rapidas en aplicaciones nativas de macOS que requieran privacidad y no puedan enviar datos a servidores externos.
- Verificacion de imagenes en local: procesar imagenes pequenas (256 x 256) para tareas de decision binaria o de eleccion, con latencia de 235-330 ms.
- Procesamiento de documentos largos: manejar entradas de hasta 3.105 tokens (evaluadas en 1,29-1,90 s) para decisiones sobre fragmentos extensos.
- Prototipado de inferencia en ANE: servir como referencia para desarrolladores que quieran convertir otros modelos a la Neural Engine usando ANERun.

## Benchmarks y rendimiento

La model card presenta una comparacion contra el checkpoint original ejecutado en FP32 sobre CPU, con 44 entradas cortas (22 en ingles, 22 en coreano), 8 entradas largas de 622-3.105 tokens y una imagen de 256 x 256.

| Entradas | Respuestas coincidentes | Mediana (diferencia) | Percentil 90 | Maximo | Latencia en caliente (Mac Studio / M4) |
|---|---:|---:|---:|---:|---:|
| 44 cortas | 43/44 | 0,00044 | 0,0017 | 0,0046 | 109 / 164 ms |
| 8 largas | 8/8 | 0,00097 | 0,0030 | 0,0030 | 1,29 / 1,90 s |
| 1 imagen (256 x 256) | 1/1 | no disponible | no disponible | 0,00027 | 235 / 330 ms |

La unica respuesta discrepante corresponde a un empate casi exacto en el modelo original (0,4614 frente a 0,4607). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivos soportados: solo M4 Mac mini (arquitectura h16g) y M5 Ultra Mac Studio (h17d).
- No soportados: M4 Pro, M4 Max, M5, M5 Pro, M5 Max y toda la gama M1 a M3.
- Sistema: macOS 27.0.1 con Xcode 27 y Metal Toolchain.
- Descarga del instalador: aproximadamente 4,7 GB; se recomienda espacio adicional para activos derivados y cache nativa.
- Tiempo de instalacion: 1.134 segundos en el Mac Studio y unos 25 minutos en el M4.
- Despliegue: mediante ANERun con el perfil valen-2b (`anerun models install` y `anerun serve`).
- No se contemplan vLLM, llama.cpp, Ollama ni TGI; el paquete es especifico de la ANE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Valen-2B ANE (este paquete) | 2B | no disponible | Apache-2.0 | Solo M4 base y M5 Ultra |
| Valen-Decision-1.5-2B (original) | 2B | no disponible | Apache-2.0 | Hugging Face, ejecucion en CPU/GPU |
| Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | Hugging Face, amplia compatibilidad |

No se dispone de datos de rendimiento comparables de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona en M4 base y M5 Ultra; el resto de chips Apple no esta soportado.
- Requiere macOS 27.0.1, Xcode 27 y el Metal Toolchain, ademas de una build de ANERun con el perfil valen-2b.
- Idiomas evaluados limitados a ingles y coreano; no se declara soporte de castellano.
- La evaluacion es reducida (44 entradas cortas, 8 largas y una imagen), por lo que la calidad en produccion no esta garantizada.
- Riesgo de alucinacion y de respuestas erroneas en tareas de decision no evaluadas.
- No se documentan sesgos conocidos ni procesos de alineacion (RLHF/DPO) en la informacion disponible.
- Aunque la licencia es Apache-2.0, conviene revisar el aviso de conversion (NOTICE) y la licencia del modelo original para uso comercial.

## Enlaces

- [Hugging Face: junmo-k/valen-2b-ane](https://huggingface.co/junmo-k/valen-2b-ane)
- [Modelo base: Valen-Team/Valen-Decision-1.5-2B](https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B)
- [Checkpoint fijado (commit 1b89060)](https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B/tree/1b890606578ba0f40bb70ed46891ab65f778e76d)
- [Proyecto ANERun](https://github.com/junmo-kim/ANERun)
- [Licencia](LICENSE)
- [Aviso de conversion](NOTICE)
