# junmo-k/valen-2b-ane

## Resumen

Valen-2B-ANE es un paquete de código portable que permite ejecutar localmente el modelo Valen-Decision-1.5-2B sobre la Apple Neural Engine (ANE). Lo publica el desarrollador junmo-k como conversión del checkpoint original de Valen-Team, fijado en el commit 1b89060, y está pensado para su uso con ANERun 0.3.6 o superior, la herramienta de inferencia del mismo autor. El modelo base es un modelo de decisión multimodal de 2B parámetros construido sobre Qwen3.5-2B, con licencia Apache-2.0.

La relevancia de este paquete no está en el modelo en sí, sino en el mecanismo de despliegue: compila los grafos fuente para el dispositivo y verifica la colocación en la ANE, de modo que la inferencia se ejecuta íntegramente en el motor neuronal de Apple en lugar de en CPU o GPU. Según la model card, el paquete está cualificado únicamente para dos destinos: el Mac mini M4 (identificador `h16g`) y el Mac Studio M5 Ultra (`h17d`), probados con macOS 27.0.1, Xcode 27 y el Metal Toolchain.

El repositorio ocupa 5,1 GB y la instalación descarga aproximadamente 4,7 GB. No se publican datos sobre el pipeline, los idiomas soportados ni la arquitectura interna del modelo base más allá de su origen Qwen3.5-2B; la model card remite a la ficha del modelo original para detalles de entrenamiento y calidad de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.5-2B; el paquete compila grafos para Apple Neural Engine) |
| Parametros totales | 2B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la comparación de referencia se hizo contra el original en FP32 sobre CPU) |
| Idiomas soportados | no disponible (el conjunto de prueba incluye 22 entradas en inglés y 22 en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete fuente portable para ANERun (grafos compilados para ANE); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card indica que Valen-Decision-1.5-2B se construye sobre Qwen3.5-2B y que su ficha original describe el entrenamiento y la calidad de tarea; este paquete no replica esos detalles. El modelo se presenta como un modelo de decisión multimodal, capaz de procesar entradas de texto e imagen y de elegir entre candidatos o responder a preguntas de sí/no.

La innovación técnica del paquete es el proceso de conversión: ANERun compila los grafos fuente para el dispositivo destino, verifica la colocación en la Neural Engine y prepara los activos derivados y la caché nativa. La validación se realizó comparando el paquete con el checkpoint original ejecutado en FP32 sobre CPU mediante el código del publicador, sobre un conjunto de 44 entradas cortas, 8 entradas largas de 622 a 3.105 tokens y una imagen de 256 × 256.

## Capacidades

- Decisiones de texto: selección entre candidatos y respuestas a preguntas de elección múltiple y de sí/no.
- Procesamiento de imagen: la model card reporta una prueba con una imagen de 256 × 256 píxeles.
- Entradas de contexto largo: el conjunto de validación incluye entradas de hasta 3.105 tokens.
- Multilingüe parcial: el conjunto de prueba cubre inglés y coreano.
- Ejecución local en Apple Neural Engine, sin depender de GPU discreta ni de servicios en la nube.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio adicionales: no disponible.

## Casos de uso

- Clasificación y enrutamiento de decisiones en aplicaciones macOS: el modelo elige entre candidatos predefinidos, lo que encaja en flujos de triaje o selección de acciones sobre entradas de texto cortas.
- Procesamiento local de documentos largos: con entradas de hasta 3.105 tokens validadas, puede resumir o clasificar fragmentos extensos sin salir del dispositivo.
- Verificación de imágenes en el dispositivo: la capacidad multimodal permite tareas de comprobación o etiquetado sobre imágenes pequeñas (256 × 256) ejecutadas en la ANE.
- Asistentes de escritorio con privacidad estricta: al correr íntegramente en la Neural Engine, los datos no abandonan el Mac, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Prototipado de pipelines de decisión en Mac mini M4: el hardware de gama de entrada cualificado permite desplegar el modelo en equipos de bajo consumo.
- Evaluación comparativa de conversiones a ANE: el paquete sirve como referencia para medir la fidelidad numérica de conversiones de modelos Qwen a la Neural Engine frente a la ejecución FP32 en CPU.

## Benchmarks y rendimiento

La model card publica una comparación de fidelidad frente al checkpoint original en FP32 sobre CPU, no benchmarks de calidad de tarea:

| Entradas | Respuestas coincidentes | Mediana (dif. abs. prob.) | Percentil 90 | Máximo | Latencia en caliente (Mac Studio / M4) |
|---|---:|---:|---:|---:|---:|
| 44 cortas | 43/44 | 0,00044 | 0,0017 | 0,0046 | 109 / 164 ms |
| 8 largas | 8/8 | 0,00097 | 0,0030 | 0,0030 | 1,29 / 1,90 s |
| 1 imagen (256 × 256) | 1/1 | — | — | 0,00027 | 235 / 330 ms |

La única respuesta discrepante corresponde a un empate técnico en el modelo original (0,4614 frente a 0,4607 para los dos candidatos principales). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware soportado: exclusivamente Mac mini M4 (`h16g`) y Mac Studio M5 Ultra (`h17d`). Otros chips, incluidos M4 Pro, M4 Max, M5, M5 Pro, M5 Max y toda la gama M1 a M3, no están soportados.
- Sistema: macOS 27.0.1, Xcode 27 y Metal Toolchain.
- Espacio en disco: descarga de aproximadamente 4,7 GB sobre un repositorio de 5,1 GB, más espacio adicional para activos derivados y caché nativa.
- Tiempo de instalación: 1.134 segundos en el Mac Studio y unos 25 minutos en el M4.
- Software: ANERun 0.3.6 o superior, con el perfil `valen-2b` incluido, instalando un commit completo del repositorio.
- VRAM: no aplica; la inferencia se ejecuta en la Neural Engine, no en GPU discreta.
- Opciones de despliegue: `anerun models install --model valen-2b` y `anerun serve --model valen-2b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: medianas de 0,44 ms (entradas cortas), 0,97 ms (entradas largas) y 0,27 ms (imagen) en el Mac Studio; en el M4, latencias en caliente de 164 ms, 1,90 s y 330 ms respectivamente. No se publica throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El paquete se compara únicamente con su propio checkpoint original ejecutado en FP32 sobre CPU, no con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad de hardware muy restringida: solo Mac mini M4 y Mac Studio M5 Ultra; el resto de chips Apple quedan fuera.
- Dependencia de una herramienta concreta: requiere ANERun 0.3.6 o superior y un build que incluya el perfil `valen-2b`.
- Instalación lenta y con requisitos de disco adicionales para activos derivados y caché nativa.
- Idiomas: solo se validan inglés y coreano; el resto de idiomas no está documentado.
- Contexto: no se especifica la longitud máxima de contexto del modelo; la entrada más larga probada es de 3.105 tokens.
- Fidelidad numérica: aunque las diferencias de probabilidad son pequeñas, existe al menos una discrepancia documentada en un caso de empate técnico.
- Sesgos y riesgo de alucinación: no documentados en la información disponible.
- Licencia Apache-2.0, que permite uso comercial; el paquete conserva la licencia y el aviso del modelo original.
- La model card remite al modelo base para cualquier evaluación de calidad de tarea; este paquete no aporta métricas propias de rendimiento en tareas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/junmo-k/valen-2b-ane
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Commit del modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B/tree/1b890606578ba0f40bb70ed46891ab65f778e76d
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia: https://huggingface.co/junmo-k/valen-2b-ane/blob/main/LICENSE
- Aviso de conversión: https://huggingface.co/junmo-k/valen-2b-ane/blob/main/NOTICE
