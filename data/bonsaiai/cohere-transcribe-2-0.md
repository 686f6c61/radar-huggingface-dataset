# bonsaiai/cohere-transcribe-2.0

## Resumen

`bonsaiai/cohere-transcribe-2.0` es una conversión cuantizada a 8 bits del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0`, publicada por el usuario bonsaiai. No es un modelo nuevo ni un fine-tuning: es un empaquetado derivado de los pesos originales de CohereLabs, pensado para ejecutarse exclusivamente sobre unidades de procesamiento neuronal (NPU) mediante el runtime `bonsaiai`, no sobre GPU ni CPU con transformers o llama.cpp.

El modelo base tiene aproximadamente 2.125 millones de parámetros (según los metadatos del Hub, 2.125.781.504 pesos) y está orientado a transcripción de voz en 14 idiomas. La model card del autor cita un CER de 2,3 en japonés sobre el conjunto FLEURS, y aclara que el modelo no realiza traducción ni genera marcas de tiempo. La relevancia de este repositorio es de despliegue: permite ejecutar ASR en NPUs de AMD (XDNA2, Ryzen AI), Apple Neural Engine y Qualcomm Hexagon sin necesidad de convertir el modelo en local, con descargas de entre 2,2 y 2,7 GB según la plataforma.

La licencia es Apache 2.0, heredada del modelo base. El repositorio ocupa 11,9 GB en total porque contiene exportaciones específicas para cada arquitectura de NPU, no un único conjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de voz; la model card no detalla la arquitectura interna) |
| Parametros totales | 2.125.781.504 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (tablas de 8 bits, según la model card) |
| Idiomas soportados | 14 idiomas (lista no especificada en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones específicas por NPU: IRON para AMD XDNA2, Core AI para Apple Neural Engine, QNN para Qualcomm Hexagon, ggml-hexagon (GGUF) para Hexagon vía ggml, más `tables.safetensors` con las tablas de embeddings y tokenizador |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0` en los datos proporcionados: la model card de esta conversión remite a la ficha del modelo original para detalles de arquitectura y entrenamiento. Lo único que se indica es que se trata de un modelo de transcripción de voz de aproximadamente 2B de parámetros, con salida en 14 idiomas y sin capacidad de traducción ni de generar marcas de tiempo.

La contribución técnica de este repositorio es la conversión a formatos ejecutables en NPU. Cada carpeta contiene una exportación compilada o preparada para una arquitectura concreta: `amd-xdna2` (IRON, mismo fichero en Linux y Windows), `coreai` (Core AI para Apple Neural Engine, compilado en el Mac la primera vez si no existe carpeta específica de chip), `qnn-v73` y `qnn-v81` (contextos precompilados por el driver del HTP de Qualcomm, sin necesidad de compilar en el dispositivo) y `ggml-hexagon` (paquete GGUF para Hexagon vía ggml). La carpeta `any` contiene las tablas de embeddings y el tokenizador compartidos por todas las NPUs, de modo que no se descarga el checkpoint original.

## Capacidades

- Transcripción automática de voz (ASR) en 14 idiomas.
- Ejecución en NPU sin conversión previa por parte del usuario: el runtime `bonsaiai` descarga automáticamente solo los ficheros que la NPU de la máquina puede ejecutar.
- Compatibilidad con AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores), Apple Neural Engine (Mac con Core AI, macOS 27 o superior) y Qualcomm Hexagon NPU (Snapdragon X y Snapdragon X2, tanto vía QNN como vía ggml).
- No soporta traducción.
- No genera marcas de tiempo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Transcripción local en portátiles con NPU AMD Ryzen AI: el paquete `amd-xdna2` (2,69 GB de descarga, 3,4 GB en ejecución) permite transcribir audio en Linux o Windows sin GPU dedicada ni conexión a la nube, usando el runtime `bonsaiai-audio transcribe -m cohere-transcribe-2.0`.
- Dictado y notas de voz en Mac: la exportación Core AI (2,21 GB de descarga, 2,4 GB en memoria) se ejecuta en el Neural Engine de cualquier Mac con Core AI y macOS 27 o superior, con compilación en el primer arranque si no hay carpeta específica de chip.
- Transcripción en dispositivos Windows on Arm: los paquetes `qnn-v73` y `qnn-v81` (2,27 GB de descarga) están precompilados para los HTP de Snapdragon X y X2, de modo que el dispositivo no compila nada ni descarga el checkpoint original.
- Procesamiento de audio en entornos con memoria limitada: el requisito mínimo de máquina indicado es de 16 GB de RAM, y el consumo en ejecución se sitúa entre 2,4 y 3,4 GB según plataforma, lo que permite ejecutarlo en equipos de gama media sin GPU.
- Flujos de privacidad de datos: al ejecutarse íntegramente en NPU local, el audio no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad (transcripción de reuniones internas, atención clínica o legal).
- Integración en aplicaciones de escritorio multiplataforma: el mismo repositorio cubre Linux, macOS y Windows on Arm, lo que simplifica el empaquetado de una función de transcripción común para distintas plataformas.
- Evaluación de calidad ASR en japonés: la model card cita un CER de 2,3 en FLEURS para japonés, por lo que puede usarse como referencia en pruebas de transcripción en ese idioma.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es el CER de 2,3 en japonés sobre FLEURS, citado en la model card del autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| FLEURS (japonés, CER) | 2,3 | Dato citado en la model card |

## Requisitos de hardware

- VRAM/memoria en ejecución: entre 2,4 GB (Apple Neural Engine) y 3,4 GB (AMD XDNA2), según la tabla de la model card.
- Memoria mínima de máquina: 16 GB en todas las plataformas soportadas.
- GPUs: no aplica; el modelo está empaquetado exclusivamente para NPU y no se ejecuta con transformers, llama.cpp ni ONNX.
- NPUs soportadas: AMD Ryzen AI XDNA2 (Strix Point y posteriores), Apple Neural Engine (Mac con Core AI, macOS 27+), Qualcomm Hexagon v73 (Snapdragon X) y v81 (Snapdragon X2).
- Despliegue: runtime `bonsaiai` (repositorio github.com/shibukawa/bonsaiai). Comando: `bonsaiai-audio transcribe -m cohere-transcribe-2.0`. Descarga selectiva por carpeta con `hf download bonsaiai/cohere-transcribe-2.0 --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos ASR comparables en la información proporcionada (ni parámetros, ni contexto, ni benchmarks de alternativas), por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo base `CohereLabs/cohere-transcribe-2.0` es la alternativa directa para ejecución en GPU/CPU con transformers, mientras que esta conversión está restringida a NPU.

| Modelo | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| bonsaiai/cohere-transcribe-2.0 | 2,125B | no disponible | Apache 2.0 | NPU (AMD, Apple, Qualcomm) |
| CohereLabs/cohere-transcribe-2.0 | 2,125B | no disponible | Apache 2.0 | GPU/CPU (transformers) |
| Alternativas ASR de otros autores | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo funciona con el runtime `bonsaiai`; no es compatible con transformers, llama.cpp ni ONNX, y el `config.json` del repositorio no es un config de transformers.
- No realiza traducción ni genera marcas de tiempo.
- La lista concreta de los 14 idiomas soportados no está disponible en la información proporcionada.
- La cuantización a 8 bits puede degradar la precisión respecto al modelo base; no se publican métricas comparativas entre la versión cuantizada y la original.
- La cobertura de plataformas tiene matices: en AMD, Linux está verificado y Windows a través de XRT no está comprobado; en Apple se requiere macOS 27 o superior; en Qualcomm, Windows on Arm.
- El repositorio ocupa 11,9 GB en total, aunque cada máquina descarga solo entre 2,21 y 2,69 GB según su NPU.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo base CohereLabs.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- El modelo tiene 156 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
