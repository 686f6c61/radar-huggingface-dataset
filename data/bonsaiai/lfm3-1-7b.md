# bonsaiai/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.728 millones de parametros desarrollado originalmente por Liquid AI, distribuido aqui por el usuario bonsaiai como una conversion especifica para aceleradores neuronales (NPU). No se trata de un modelo nuevo ni de un fine-tuning: es una cuantizacion y empaquetado de los pesos de LiquidAI/LFM3-1.7B en formatos propietarios de bonsaiai para ejecutarse en NPUs de AMD (XDNA1 y XDNA2), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN v73 y v81) y a traves de ggml en Hexagon.

Su relevancia radica en que permite ejecutar un modelo de 1.7B en hardware de consumo con NPU integrada (Ryzen AI, Mac con Apple Silicon, Snapdragon X) sin necesidad de convertir el checkpoint manualmente, con huellas de memoria de 1.7 a 3.3 GB y descargas de 1.49 a 3.13 GB segun plataforma. El modelo es solo de texto y esta pensado para tareas de agente ligero, como asistencia en editores de codigo.

La licencia es lfm-open-1.0, heredada del modelo base, con restriccion de uso comercial para organizaciones con ingresos anuales superiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (tablas), 8 bits con MLP up/gate en 4 bits (GGUF en Hexagon), q4 en exportaciones AMD IRON, q8/q128 en Core AI |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones USD de ingresos anuales del grupo) |
| Formato de pesos | tablas safetensors, exportaciones IRON (AMD), Core AI (Apple), paquetes QNN (Qualcomm), GGUF (ggml-hexagon) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo base ni su proceso de entrenamiento; remite a la ficha de LiquidAI/LFM3-1.7B para esos detalles. Lo que si documenta es el proceso de conversion: los pesos se transforman en tablas de 6 bits y se empaquetan en exportaciones especificas por acelerador. Para AMD se generan ficheros IRON (uno para XDNA1 con 4 columnas y otro para XDNA2); para Apple se generan exportaciones Core AI, algunas compiladas por adelantado por chip (`coreai-h13g`, `h14g`, `h15g`, `h16g`, `h17g` y variantes c/s/d); para Qualcomm se generan contextos precompilados para los drivers de los HTP v73 y v81, ademas de un GGUF para el backend Hexagon de ggml.

El repositorio incluye un directorio `any/` con las tablas de embeddings y el tokenizador compartidos por todas las plataformas, de modo que la maquina no descarga el checkpoint completo. La carpeta `original/OWNER/NAME` contiene los ficheros pequenos (configuraciones, tokenizadores) de los repositorios originales, no los pesos. El `config.json` de la raiz es una lista de contenidos propia de bonsaiai, no una configuracion de transformers.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion en NPU sin conversion previa mediante la herramienta `bonsaiai-chat -m LFM3-1.7B`.
- Descarga selectiva por plataforma: bonsaiai detecta la NPU de la maquina y descarga solo la carpeta correspondiente.
- Soporte de multiples backends de aceleracion: AMD XDNA1/XDNA2 (IRON), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN v73/v81) y Hexagon via ggml (GGUF).
- Pensado para ejecutarse detras de agentes como OpenCode, segun la model card.
- Capacidades multilingues: no disponible.
- Tool calling, vision, audio, modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre portatiles con NPU: el modelo puede ejecutarse detras de un agente como OpenCode en un Ryzen AI o un Snapdragon X, aprovechando la NPU para no consumir GPU ni CPU y manteniendo el contexto en local.
- Chat conversacional en equipos Apple Silicon: mediante la exportacion Core AI se puede integrar en aplicaciones macOS 27+ que usen el Neural Engine, con una huella en memoria de 1.7 GB.
- Despliegue en Windows on Arm: los paquetes QNN v73 y v81 permiten ejecutar el modelo en Snapdragon X y X2 sin compilar nada en la maquina, ya que los contextos vienen precompilados por el driver del HTP.
- Prototipado de agentes ligeros en Linux con Ryzen AI: la exportacion `amd-xdna2` es la misma en Linux y Windows, lo que simplifica el desarrollo cruzado.
- Evaluacion de modelos en hardware de bajo consumo: con 8 GB de RAM minima y descargas de 1.49 a 3.13 GB, es adecuado para probar inferencia de un LLM en dispositivos sin GPU dedicada.
- Integracion en pipelines de generacion de texto con requisitos de privacidad: al ejecutarse completamente en la NPU local, evita enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria minima de maquina: 8 GB en todas las plataformas soportadas.
- Memoria en ejecucion: 2.2 GB en AMD XDNA1/XDNA2, 1.7 GB en Apple Neural Engine, 3.3 GB en Qualcomm Hexagon (QNN y ggml).
- Descarga por plataforma: 2.28 GB en AMD, 3.13 GB en Apple, 1.49 GB en Qualcomm.
- Plataformas soportadas:
  - AMD Ryzen AI NPU XDNA2 (Strix Point y posteriores): Linux verificado; Windows via XRT no verificado.
  - AMD Ryzen AI NPU XDNA1 (Phoenix, Hawk Point): Linux y Windows no verificados (compilado en una maquina XDNA2).
  - Apple Neural Engine con Core AI: macOS 27 o posterior; chips h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d.
  - Qualcomm Hexagon NPU QNN v73 (Snapdragon X) y v81 (Snapdragon X2): Windows on Arm.
  - Qualcomm Hexagon via ggml (cualquier HTP, fichero GGUF): Windows on Arm.
- No se indica compatibilidad con GPU convencionales (NVIDIA, AMD Radeon) ni con CPU generica; el modelo esta empaquetado exclusivamente para NPUs.
- Opciones de despliegue: exclusivamente la herramienta bonsaiai (`bonsaiai-chat -m LFM3-1.7B`). La model card indica explicitamente que no es un modelo de transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bonsaiai/LFM3-1.7B | 1.728 M | no disponible | lfm-open-1.0 | NPUs (AMD, Apple, Qualcomm) via bonsaiai |
| LiquidAI/LFM3-1.7B (base) | 1.728 M | no disponible | lfm-open-1.0 | Hugging Face, formato original |
| Alternativas de ~1.7B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo funciona con la herramienta bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su portabilidad.
- La exportacion para AMD XDNA1 no se ha ejecutado en hardware real (compilada en una maquina XDNA2).
- El soporte en Windows para AMD XDNA2 via XRT no esta verificado.
- La licencia lfm-open-1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dolares (considerando el grupo completo); por encima de ese umbral no se permite uso comercial.
- Los pesos son derivados cuantizados del modelo base y heredan la misma licencia.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la documentacion disponible.
- El modelo es solo de texto; no se mencionan capacidades multimodales.
- El repositorio ocupa 27.5 GB en total, aunque cada maquina descarga solo la carpeta de su plataforma (1.49 a 3.13 GB).
- La fecha de creacion del repositorio (2026-12-08) y las fechas de los artefactos indican un proyecto muy reciente, con 789 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
