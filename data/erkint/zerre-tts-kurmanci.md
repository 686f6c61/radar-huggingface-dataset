# erkint/zerre-tts-kurmanci

## Resumen

Zerre Kurmancî es un modelo de síntesis de voz (text-to-speech) de una sola voz para kurdo septentrional (kurmanji), desarrollado por el usuario erkint. Se distribuye como grafo ONNX acompañado de un fichero de configuración JSON, e incorpora un frontend fonémico basado en eSpeak NG para convertir texto en fonemas antes de la inferencia con ONNX Runtime. El modelo genera audio a 24 kHz y deriva de un modelo base previo del mismo autor (erkint/zerre-tts), del que se han exportado los pesos de PyTorch correspondientes al paso de entrenamiento 25.000.

El modelo resuelve la necesidad de síntesis de voz en una lengua de bajos recursos como el kurdo kurmanji, para la que existen pocas alternativas open source. Su relevancia es principalmente práctica: al estar empaquetado en ONNX, puede ejecutarse en entornos sin PyTorch y desplegarse en CPU o GPU con dependencias mínimas. El corpus de entrenamiento es reducido (3.463 clips de entrenamiento, 83 de validación y 90 de prueba) y procede de lectura de texto religioso, lo que condiciona su comportamiento.

El repositorio no incluye información sobre licencia, arquitectura interna ni número de parámetros. El tamaño del repositorio aparece como 0,0 GB en los metadatos de Hugging Face, aunque la model card indica que deben descargarse conjuntamente `model.onnx` y `model.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (se distribuye como grafo ONNX; el modelo base es de tipo TTS, sin detalle publicado) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible (se distribuye un único `model.onnx`; el tag `quantized` aparece asociado al modelo base) |
| Idiomas soportados | kurdo (kurmanji, código `ku`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) más configuración `model.json`; pesos originales en PyTorch del modelo base |

## Arquitectura y entrenamiento

No se publica la arquitectura interna del modelo (tipo de red, capas, dimensión de embeddings ni mecanismo de atención). La model card describe únicamente el pipeline de inferencia: un frontend fonémico basado en eSpeak NG que convierte el texto kurmanji en fonemas, un grafo ONNX que genera la señal de audio a 24 kHz, y controles explícitos de excitación de consonantes sordas, temporización de frases y ajuste de tono. Los pesos exportados corresponden al paso de entrenamiento 25.000 del modelo base erkint/zerre-tts.

El entrenamiento se realizó sobre un corpus de 3.463 clips de entrenamiento, con 83 clips de validación y 90 de prueba. El material proviene de la lectura de una traducción del Corán al kurdo, con lectura atribuida a Mehmet Emin Yiğit y traducción a Abdullah Baykal, según la fuente enlazada (quranbikurdi.com). No se indica el número de tokens, la duración total de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO.

## Capacidades

- Síntesis de voz de una sola voz en kurdo kurmanji a 24 kHz.
- Conversión de texto a fonemas mediante frontend eSpeak NG, con el modelo consumiendo fonemas en lugar de texto crudo.
- Control de excitación de consonantes sordas, orientado a una articulación más nítida de fonemas sin vibración vocal.
- Ajuste de temporización de frases y de tono (pitch) a nivel de frase.
- Inferencia mediante ONNX Runtime, sin necesidad de PyTorch en producción.
- No se documentan capacidades de clonación de voz, multihablante, emoción explícita, tool calling ni razonamiento multi-paso; son capacidades ajenas al propósito del modelo.

## Casos de uso

- Lectura de contenido en kurmanji para aplicaciones de accesibilidad: el modelo convierte texto en audio a 24 kHz, adecuado para lectores de pantalla y sistemas de audio para personas con discapacidad visual que consuman contenido en kurdo.
- Locución de artículos y noticias en webs y aplicaciones: integrado mediante ONNX Runtime en un servicio backend, permite generar versiones en audio de textos periodísticos en kurmanji sin depender de APIs comerciales.
- Asistentes de voz de dominio restringido: con el frontend eSpeak NG y el control de temporización de frases, puede emplearse para respuestas habladas en sistemas de información (horarios, trámites, consultas) en kurdo.
- Aprendizaje de la lengua: generación de audio de apoyo para materiales didácticos de kurmanji, aprovechando el control de pitch y de articulación de consonantes sordas para una pronunciación más clara.
- Investigación en TTS de bajos recursos: el modelo sirve como línea base reproducible (paso 25.000, corpus de 3.463 clips, particiones documentadas) para experimentos de síntesis en lenguas con pocos datos.
- Despliegue en entornos con recursos limitados: al distribuirse en ONNX, puede ejecutarse en CPU o en GPUs modestas dentro de contenedores ligeros, sin pila de PyTorch, lo que simplifica el empaquetado en dispositivos o servicios edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, MCD ni comparaciones con otros sistemas) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; al no publicarse el número de parámetros ni el tamaño del fichero ONNX, no puede estimarse con rigor.
- GPU recomendadas: no disponibles. Al ser un modelo TTS de una sola voz y corpus pequeño, es probable que quepa en GPUs de consumo, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no confirmado; el despliegue en CPU mediante ONNX Runtime es una opción explícita en la documentación del autor.
- Opciones de despliegue: ONNX Runtime con el frontend de fonemas eSpeak NG, según las instrucciones del repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS en kurmanji ni datos de rendimiento que permitan una comparación fundamentada. El único pariente documentado es el modelo base erkint/zerre-tts, del que este repositorio es una exportación ONNX especializada para kurmanji.

## Limitaciones y advertencias

- Licencia no especificada: no puede confirmarse el uso comercial ni la redistribución; debe contactarse con el autor antes de emplearlo en producción.
- Corpus de entrenamiento reducido (3.463 clips) y de dominio único (lectura de texto religioso), lo que limita la cobertura fonética y de estilos.
- La model card advierte de que el modelo puede conservar una cadencia de recitación incluso en entradas conversacionales, un sesgo de estilo derivado del corpus.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio, préstamos léxicos y nombres propios, habitual en modelos con datos escasos.
- Una sola voz: no hay control de hablante ni de emoción más allá del pitch y la temporización de frase.
- El modelo genera voz sintética; debe informarse a los oyentes y evitarse su uso para suplantación o desinformación.
- Dependencia del frontend eSpeak NG: la calidad final depende de la corrección de la conversión texto-fonema en kurmanji.
- No se documentan sesgos demográficos ni de género más allá de la voz única entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erkint/zerre-tts-kurmanci
- Modelo base: https://huggingface.co/erkint/zerre-tts
- Código e instrucciones de uso (rama kurmanci-v1): https://github.com/erkinemreta1/zerre-tts/blob/kurmanci-v1/docs/kurmanci.md
- Fuente de las grabaciones: https://quranbikurdi.com/
