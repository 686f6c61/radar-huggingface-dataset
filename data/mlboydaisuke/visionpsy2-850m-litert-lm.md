# mlboydaisuke/VisionPsy2-850M-LiteRT-LM

## Resumen

VisionPsy2-850M-LiteRT-LM es una conversión al formato LiteRT-LM del modelo multimodal VisionPsy2-850M, desarrollado originalmente por qvac. El autor de esta conversión es mlboydaisuke, que ha empaquetado los pesos del modelo base en un único fichero `.litertlm` de 1,3 GB cuantizado a int8, pensado para ejecutarse en dispositivos Android mediante la librería LiteRT-LM de Google.

El modelo resuelve el problema de desplegar un sistema visión-lenguaje compacto (~850M parámetros) en hardware de gama móvil, sin necesidad de servidores ni GPUs dedicadas. El caso de uso declarado por el autor original es la investigación y la exploración educativa en sistemas visión-lenguaje eficientes para el borde (edge), no la producción en entornos críticos.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo temprano de pipeline de conversión HF a LiteRT-LM; por otro, sirve como referencia de las limitaciones reales de estos despliegues, ya que el autor solo ha validado el modelo en un Pixel 11 Pro y únicamente con preguntas de texto, dejando la entrada de imagen probada solo en CPU de escritorio Linux.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parámetros totales | ~850M (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (receta `int8` de hf-to-litertlm) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (1.303.966.384 bytes, sha256 `33e8b9062f6fb16e065d9e7b9692511d13347198621c06afcdb19689eb3e1b05`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base VisionPsy2-850M en la información proporcionada: no se detalla si es un transformer denso, híbrido o si emplea algún mecanismo de atención específico. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se conoce es el proceso de conversión: se partió de la revisión `f394118eec44` de qvac/VisionPsy2-850M y se aplicó la receta `int8` de la herramienta hf-to-litertlm (repositorio de john-rocky) para generar un único fichero `.litertlm`. Este formato está optimizado para la inferencia en dispositivos con LiteRT-LM v0.19.0, con soporte de backend CPU y GPU. La cuantización a int8 reduce el peso del fichero a 1,3 GB, lo que lo hace viable en almacenamiento de móvil, aunque el autor no detalla el impacto exacto en calidad respecto al modelo original en punto flotante.

## Capacidades

- Generación de texto y respuesta a preguntas cortas: el autor valida 8 preguntas de texto con respuesta conocida, con 8/8 aciertos tanto en CPU Linux como en Pixel 11 Pro CPU.
- Entrada de imagen (image-text-to-text): el pipeline declarado es multimodal; se comprobó con 3 fotos en CPU Linux comparando respuestas con el modelo original.
- Razonamiento aritmético básico: el ejemplo de la model card es "17 + 25", resuelto correctamente en las pruebas.
- Ejecución en dispositivo Android vía LiteRT-LM con backend CPU y GPU.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de preguntas y respuestas offline en móvil: el fichero `.litertlm` se puede empujar vía `adb` a `/data/local/tmp/llm` y ejecutar con `litert_lm_main`, lo que permite prototipar un asistente local sin conexión en un Pixel 11 Pro.
- Pruebas de concepto de visión-lenguaje en el borde: útil para investigadores que quieran medir latencia y calidad de un modelo de ~850M en hardware móvil antes de comprometerse con un modelo mayor.
- Validación de pipelines de conversión HF a LiteRT-LM: sirve como caso de referencia para verificar que la herramienta hf-to-litertlm produce artefactos funcionales con la receta int8.
- Docencia y experimentación: el modelo original está declarado para investigación y exploración educativa en sistemas visión-lenguaje eficientes, por lo que encaja en laboratorios y asignaturas de IA en el borde.
- Benchmarking de latencia en Android: con los datos de prefill (144,18 tok/s con 168 tokens) y decode (13,76 tok/s con 30 tokens) se puede usar como línea base para comparar otras conversiones o versiones de LiteRT-LM.
- Evaluación comparativa CPU frente a GPU en móvil: el autor reporta que en GPU el fichero cargó en 63 s y respondió correctamente a una de las 8 preguntas, lo que permite estudiar el trade-off de rendimiento entre backends.

## Benchmarks y rendimiento

Los únicos datos publicados son las comprobaciones del autor de la conversión, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Prueba | Resultado |
|---|---|
| 8 preguntas cortas de texto con respuesta conocida, CPU Linux, tras la conversión | 8/8 correctas (mínimo exigido: 6) |
| Las mismas 8 preguntas en Pixel 11 Pro CPU | 8/8 correctas (mínimo exigido: 6) |
| Velocidad en Pixel 11 Pro CPU | prefill 144,18 tok/s (168 tokens); decode 13,76 tok/s (30 tokens) |
| Carga en GPU (Pixel 11 Pro, `--backend=gpu`) | 63 s; respondió correctamente a 1 de las 8 preguntas (solo se puntuaron las respuestas de CPU) |
| Entrada de imagen | comprobada solo en CPU Linux con 3 fotos, comparando con el modelo original |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 1,3 GB en int8; se necesita al menos ese espacio de almacenamiento y una cantidad de memoria de trabajo no especificada por el autor.
- Dispositivo validado: Pixel 11 Pro (CPU y, parcialmente, GPU). El autor indica que es el único teléfono probado.
- Cabe en hardware de consumo: sí, al menos en un smartphone de gama alta reciente; no se documenta su comportamiento en GPUs de escritorio consumer (RTX 4090, etc.).
- Backends soportados por LiteRT-LM v0.19.0: CPU y GPU (`--backend=cpu`, `--backend=gpu`).
- Opciones de despliegue: LiteRT-LM (`litert_lm_main` y sus librerías `.so` compiladas para arm64 Android), con `adb push` del fichero al dispositivo.
- Latencia y throughput: en Pixel 11 Pro CPU, prefill de 144,18 tok/s y decode de 13,76 tok/s; en GPU, carga de 63 s, con velocidad "aún en ajuste" según el autor.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-850M-LiteRT-LM (esta ficha) | ~850M | no disponible | Apache-2.0 | `.litertlm` int8 | Hugging Face |
| qvac/VisionPsy2-850M (modelo base) | ~850M | no disponible | Apache-2.0 | no disponible | Hugging Face |
| Alternativas de ~850M visión-lenguaje | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Validación muy limitada: solo se ha probado en un Pixel 11 Pro con LiteRT-LM v0.19.0 y únicamente con preguntas de texto; la entrada de imagen solo se comprobó en CPU Linux.
- El backend GPU cargó el fichero pero solo respondió correctamente a 1 de las 8 preguntas puntuadas; el autor indica que la velocidad sigue en ajuste.
- El modelo original declara explícitamente que no debe desplegarse en sistemas automatizados médicos o legales críticos para la seguridad sin supervisión humana.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor no reporta tasas de error más allá de las 8 preguntas de control.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base está orientado a investigación y exploración educativa; conviene revisar la model card original antes de un despliegue productivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/VisionPsy2-850M-LiteRT-LM
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
