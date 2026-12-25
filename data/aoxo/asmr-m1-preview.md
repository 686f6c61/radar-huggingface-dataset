# aoxo/asmr-m1-preview

## Resumen

asmr-m1-preview es un adaptador LoRA (PEFT) publicado por el usuario aoxo sobre el modelo base ResembleAI/chatterbox, orientado a síntesis de voz text-to-speech con estética ASMR y etiquetado bajo el proyecto webasmr. No es un modelo independiente: se distribuye como pesos de adaptador en safetensors que deben cargarse sobre Chatterbox, por lo que hereda de este su arquitectura, su tokenizador y su token de contexto.

El repositorio ocupa 0,2 GB y se publica con licencia MIT, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. A fecha de consulta no registra descargas ni "likes", y la información publicada no detalla el dataset de entrenamiento, el número de pasos ni las métricas de evaluación, lo que obliga a tratar esta ficha como una ficha preliminar de una versión preview.

Su relevancia es acotada pero concreta: permite experimentar con una voz ASMR en inglés sobre un TTS open source sin necesidad de reentrenar el modelo base, algo útil para creadores de contenido, prototipos de audio y pipelines de generación de voz con control de estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre ResembleAI/chatterbox, modelo text-to-speech |
| Parametros totales | No disponible (adaptador en repositorio de 0,2 GB; parametros del adaptador no publicados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende de Chatterbox) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

La arquitectura efectiva es la del modelo base ResembleAI/chatterbox, un sistema de text-to-speech; aoxo/asmr-m1-preview añade un adaptador de bajo rango (LoRA) mediante la librería PEFT, de modo que la inferencia se realiza cargando el adaptador sobre los pesos del modelo base. El repositorio ocupa 0,2 GB, coherente con un adaptador de rango reducido más los ficheros de configuración, y no con un modelo completo.

No se ha publicado información sobre el número de tokens o horas de audio empleados en el entrenamiento del adaptador, la composición del dataset, técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas específicas. Los tags indican exclusivamente PEFT, safetensors, text-to-speech, asmr, chatterbox, lora, webasmr, inglés y el modelo base ResembleAI/chatterbox.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés sobre el modelo base Chatterbox.
- Generación de voz con estética ASMR, presumiblemente con carácter susurrado o cercano, aunque la model card no lo detalla explícitamente.
- Carga mediante librería PEFT/LoRA, lo que permite combinar el adaptador con el modelo base sin reescribir los pesos originales.
- No disponible: soporte de tool calling, capacidad de agentes, capacidades multilingües más allá del inglés, visión, audio de entrada u otras modalidades.
- No disponible: control explícito de emociones, marcas de hablante o clonación de voz; cualquier capacidad de este tipo dependería de Chatterbox y no está documentada en el repositorio.

## Casos de uso

- Generación de audio ASMR para contenido en vídeo: el adaptador se aplica sobre Chatterbox para producir voz susurrada en inglés en piezas cortas, evitando entrenar un TTS desde cero.
- Prototipado de voces para podcasts o audiolibros: permite evaluar una voz ASMR concreta antes de comprometer recursos en un ajuste propio.
- Investigación en adaptadores LoRA de bajo rango aplicados a TTS: el repositorio es un ejemplo reproducible de ajuste de estilo sobre un modelo open source, útil como referencia metodológica.
- Pruebas de integración de PEFT con pipelines de audio: al cargarse con la librería PEFT, sirve para validar flujos de carga de adaptadores en entornos con transformers y modelos de audio.
- Generación de audios experimentales para instalaciones o piezas artísticas: el acceso restringido y la licencia MIT permiten uso creativo sin restricciones de licencia adicionales, siempre que se acepten las condiciones de acceso.
- Evaluación comparativa de estilos de voz en un mismo modelo base: al compartir arquitectura con Chatterbox, permite contrastar de forma aislada el efecto del adaptador frente al modelo sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas objetivas (MOS, WER, similares) ni comparaciones frente a modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Dado que el adaptador se carga sobre Chatterbox y el repositorio pesa 0,2 GB, los requisitos reales vendrán determinados por el modelo base, cuyos pesos y consumo de memoria no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Inferencia en GPU de consumo (RTX 4090, etc.): no disponible; depende del modelo base Chatterbox.
- Opciones de despliegue: no disponible. La librería declarada es PEFT, lo que implica un flujo con transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aoxo/asmr-m1-preview | Adaptador LoRA sobre Chatterbox | No disponible (repo de 0,2 GB) | No disponible | Ingles | MIT (gated) | Hugging Face, acceso restringido |
| ResembleAI/chatterbox | Modelo base TTS | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores LoRA sobre Chatterbox | Adaptadores PEFT | No disponible en la informacion proporcionada | No disponible | No disponible | Variable | Hugging Face |

No hay datos suficientes en la información proporcionada para comparar rendimiento, MER ni calidad subjetiva frente a TTS alternativos como XTTS, Kokoro o Bark.

## Limitaciones y advertencias

- Es una versión preview: el nombre del repositorio indica "preview" y el cambio de pesos se actualizó hasta el 25 de diciembre de 2026, lo que sugiere inestabilidad y posibles cambios sin aviso.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar; no es un modelo directamente instalable por cualquier usuario.
- Solo inglés: el tag de idioma es únicamente "en"; no hay evidencia de soporte para castellano ni otros idiomas.
- Sin documentación de entrenamiento: no se conocen los datos usados en el ajuste, por lo que no se pueden evaluar sesgos de voz, acentos o registro.
- Riesgo de alucinación y artefactos de audio: un TTS puede generar pronunciaciones incorrectas o ruido; no se publican métricas de calidad ni de inteligibilidad.
- Uso comercial permitido por la licencia MIT, pero sujeta a las condiciones del acceso restringido del repositorio y a la licencia del modelo base, que no está confirmada en la información disponible.
- Cero descargas y cero "likes": no hay evidencia comunitaria de uso en producción ni de estabilidad en entornos reales.
- Depende de Chatterbox: cualquier limitación de contexto, de tokenización o de hardware del modelo base afecta directamente a este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/aoxo/asmr-m1-preview
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
