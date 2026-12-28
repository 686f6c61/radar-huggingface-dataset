# lucasgelfond/LFM3-1.7B-DFlash2-CoreML

## Resumen

LFM3-1.7B-DFlash2-CoreML es la conversion no oficial a Core ML del modelo borrador (draft model) DFlash2 de LiquidAI, disenado para decodificacion especulativa sobre el modelo objetivo LFM3-1.7B. Lo publica el usuario lucasgelfond en Hugging Face y su funcion es proponer bloques de tokens candidatos que LFM3-1.7B verifica despues, acelerando la generacion de texto en dispositivos Apple sin cambiar la salida del modelo objetivo.

El artefacto esta empaquetado como `drafter.mlpackage` con pesos cuantizados a 8 bits y pensado para ejecutarse en el Apple Neural Engine, con requisitos de iOS 18 o macOS 15. Incorpora la cabeza de salida del modelo objetivo derivada de sus pesos QAD Q4_0 y expone los dos codebooks del selector de candidatos en un fichero binario aparte. El repositorio ocupa 0,7 GB.

Es relevante para desarrolladores que quieran desplegar inferencia acelerada de LFM3-1.7B en portatiles y dispositivos Apple con Neural Engine, un escenario donde la decodificacion especulativa en el ANE libera a la GPU del modelo objetivo. El autor reporta una mejora media de unas 2,2 veces en tokens por segundo sobre cuatro prompts de codigo, frente a ejecutar sin borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el borrador en la informacion proporcionada (modelo base de la familia LFM3 de LiquidAI; se trata de un modelo borrador para decodificacion especulativa) |
| Parametros totales | 1.7B nominales en el nombre del modelo base (LFM3-1.7B-DFlash2); numero exacto de parametros del borrador no disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (el borrador lee hasta 16 filas nuevas del contexto del modelo objetivo por paso) |
| Tipos de cuantizacion | Pesos a 8 bits en Core ML; cabeza de salida tomada de pesos QAD Q4_0 del objetivo; codebooks en float16 |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (licencia `other`, `license_name: lfm1.0`) |
| Formato de pesos | Core ML (`drafter.mlpackage`), fichero `codebooks.bin` y metadatos `drafter.json`; el borrador original esta tambien en GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del borrador. Se sabe que deriva de LiquidAI/LFM3-1.7B-DFlash2, un drafter de la familia LFM3 de LiquidAI pensado para decodificacion especulativa junto a LFM3-1.7B. En este esquema, el drafter propone un bloque de tokens candidatos y el modelo objetivo los verifica en paralelo, de modo que la salida final es la del modelo objetivo y no la del borrador.

La conversion realizada por el autor aplica tres cambios respecto al original: conversion de safetensors a un paquete Core ML con cuantizacion de pesos a 8 bits; integracion de la cabeza de salida de LFM3-1.7B extraida de sus pesos QAD Q4_0; y eliminacion de la capa `fc`, de forma que el modelo consume las capas capturadas del objetivo despues de `fc`. Los dos codebooks del selector de candidatos (predecesor y sucesor, cada uno de 128.000 x 256 en float16) se distribuyen por separado en `codebooks.bin` para que el llamador los use. El paquete `drafter.mlpackage` ejecuta un paso que lee hasta 16 filas nuevas del contexto del objetivo y puntua un bloque de 15 tokens. `drafter.json` contiene el token de mascara, la base RoPE y la escala de los embeddings.

No se dispone de informacion sobre volumenes de entrenamiento, composicion del dataset ni procesos de RLHF o DPO aplicados al borrador.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa: produce bloques de hasta 15 tokens candidatos que el modelo objetivo LFM3-1.7B verifica.
- No genera texto de forma autonoma: es exclusivamente un borrador, no un modelo conversacional.
- Puntuacion de multiples candidatos mediante dos codebooks de 128.000 x 256 en float16 que el sistema anfitrion debe cargar y aplicar.
- Procesamiento incremental del contexto del objetivo: consume hasta 16 filas nuevas de contexto por paso.
- Ejecucion en Apple Neural Engine con pesos a 8 bits, lo que habilita la aceleracion en dispositivos con chip Apple silicon.
- Compatibilidad con el ecosistema Core ML y con la libreria `coreml`; requiere iOS 18 o macOS 15.
- No se han documentado capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingues para este artefacto.

## Casos de uso

- Aceleracion de autocompletado de codigo en editores macOS y iOS: el borrador propone bloques de codigo que LFM3-1.7B verifica, con mejoras reportadas de 96 a 315 tokens por segundo en tareas como arboles binarios de busqueda.
- Generacion de JSON estructurado en aplicaciones locales: el escenario de extraccion de JSON del autor pasa de 96 a 407 tokens por segundo con el borrador en el Neural Engine, lo que resulta adecuado para rellenar plantillas y validaciones repetitivas.
- Asistentes locales en MacBooks con Neural Engine: al ejecutar el borrador en el ANE y el modelo objetivo en la GPU, se reparte la carga entre unidades de computo y se reduce la latencia de respuesta.
- Autocompletado de configuracion y parsers en herramientas de desarrollo: tareas de baja entropia como interpretar una duracion mejoran de 98 a 167 tokens por segundo, utiles en formularios y lineas de comandos escritas en lenguajes regulares.
- Implementacion de caches y estructuras de datos guiadas por plantilla: el caso de cache LRU reporta 164 tokens por segundo frente a 97 sin drafter, aplicable a generacion de boilerplate de estructuras repetitivas.
- Evaluacion de pipelines de decodificacion especulativa en dispositivos Apple: el paquete permite comparar el rendimiento del drafter en ANE frente al drafter original en GPU dentro de un mismo entorno.
- Integracion en aplicaciones iOS 18 o macOS 15 que requieran inferencia local sin conexion: el borrador reduce el coste por token del modelo objetivo en escenarios de texto predecible.

## Benchmarks y rendimiento

El autor publica datos de velocidad (tokens por segundo) en un Apple silicon con LFM3-1.7B QAD Q4_0 en la GPU, modo de razonamiento desactivado, decodificacion greedy, hasta 220 tokens y una ejecucion por prompt.

| Prompt | Sin drafter | Este drafter en Neural Engine | Drafter original en GPU |
|---|---|---|---|
| Arbol binario de busqueda | 96 | 315 | 309 |
| Cache LRU | 97 | 164 | 202 |
| Extraer JSON | 96 | 407 | 527 |
| Parsear una duracion | 98 | 167 | 200 |

La mejora media reportada es de aproximadamente 2,2 veces sobre los cuatro prompts, y de unas 1,2 veces en texto mas dificil de predecir, como un modelo razonando en voz alta. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Dispositivo con Apple Neural Engine y sistema operativo iOS 18 o macOS 15 como minimo.
- Tamanio del repositorio: 0,7 GB, con pesos a 8 bits en el paquete Core ML y codebooks en float16 (dos matrices de 128.000 x 256).
- GPU del modelo objetivo: el autor ejecuta LFM3-1.7B en cuantizacion QAD Q4_0 en la GPU de un Mac con Apple silicon; la VRAM o memoria unificada concreta no se especifica.
- No se dispone de datos sobre requisitos de VRAM en GPUs NVIDIA (A100, H100, RTX 4090) porque el artefacto esta orientado a Core ML.
- Opciones de despliegue: Core ML en el Neural Engine para el borrador y ejecucion del modelo objetivo en GPU; el borrador original esta disponible en GGUF y puede ejecutarse con llama.cpp u otros runners compatibles.
- Rendimiento reportado: entre 164 y 407 tokens por segundo con borrador en los cuatro prompts citados, y 96 a 98 tokens por segundo sin borrador.
- Latencia no reportada de forma independiente; los datos disponibles son de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-DFlash2-CoreML (este) | 1.7B nominales en el nombre del base | No disponible | Core ML, pesos 8 bits | LFM Open License v1.0 | Conversion no oficial para Neural Engine; entre 164 y 407 tokens/s con borrador |
| LiquidAI/LFM3-1.7B-DFlash2 | 1.7B nominales en el nombre del base | No disponible | Safetensors / GGUF | LFM Open License v1.0 | Borrador original de LiquidAI, ejecutable en GPU; entre 200 y 527 tokens/s en los mismos prompts |
| LiquidAI/LFM3-1.7B | 1.7B | No disponible | Safetensors / GGUF | LFM Open License v1.0 | Modelo objetivo que este borrador acelera; sin borrador rinde entre 96 y 98 tokens/s |
| Otros borradores de decodificacion especulativa para Apple silicon | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un borrador y no un modelo generativo autonomo: no debe usarse para producir texto final sin el modelo objetivo LFM3-1.7B.
- Conversion no oficial: no la ha realizado LiquidAI, por lo que no cuenta con el respaldo ni las garantias del autor original.
- Requiere iOS 18 o macOS 15 y hardware con Apple Neural Engine; no es portable a otros backends sin reconversion.
- La aceleracion es menor en texto poco predecible: unas 1,2 veces frente a aproximadamente 2,2 veces en los prompts de codigo reportados.
- El llamador debe gestionar y aplicar los codebooks (`codebooks.bin`) y los metadatos (`drafter.json`) de forma manual; el paquete Core ML no es autosuficiente para todo el flujo de decodificacion especulativa.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia LFM Open License v1.0: las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el fichero LICENSE antes de desplegar en produccion.
- No se han publicado evaluaciones de calidad ni de sesgo; al ser un borrador verificado por el modelo objetivo, el riesgo de alucinacion depende del objetivo y no del borrador.
- Los datos de rendimiento provienen de una unica ejecucion por prompt y de un solo Mac con Apple silicon, por lo que su variabilidad es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucasgelfond/LFM3-1.7B-DFlash2-CoreML
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Fichero de licencia: https://huggingface.co/lucasgelfond/LFM3-1.7B-DFlash2-CoreML/blob/main/LICENSE
