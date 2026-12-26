# BrnCorp/wwt-tester-transcript-parakeet-ultra-sm8750

## Resumen

Wwt-tester-transcript-parakeet-ultra-sm8750 es un paquete de reconocimiento automático del habla (ASR) multilingüe, en formato LiteRT y optimizado para el NPU de Qualcomm, publicado por BrnCorp.ie para la aplicación Android "What was that?". No es un modelo entrenado desde cero: se trata de una conversión para inferencia en dispositivo de moondream/parakeet-ultra, que a su vez es un fine-tune de nvidia/parakeet-tdt-0.6b-v3 (CC-BY-4.0), con pesos sin cambios respecto al modelo base (almacenamiento fp16 o int8).

Su función es la transcripción de voz a texto completamente offline en un teléfono, pensada para llamadas y reuniones, sin que los datos salgan del dispositivo. El repositorio ocupa 1,32 GB y contiene un único archivo `wwt-parakeet-ultra-snapdragon-SM8750-split8.zip` verificado por sha256 por la propia aplicación.

Es una build de prueba (tester) publicada el 26 de diciembre de 2026, sin descargas ni likes, y el autor advierte explícitamente de que el rendimiento (velocidad, memoria y precisión) todavía no se ha medido en un teléfono real: solo se ha comprobado que el texto de una ventana de prueba en el simulador QNN coincide con el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de NVIDIA Parakeet TDT 0.6B v3; detalles de arquitectura no indicados en la ficha) |
| Parametros totales | No disponible (el modelo del que deriva tiene 0,6 B segun su nombre, nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (modelo ASR; no se indica duracion maxima de audio por ventana) |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos, segun la model card |
| Idiomas soportados | sk, cs, en, de, pl, es, hu, uk, ru, fr, it (11 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT (compilado para QNN/NPU); distribucion en ZIP de 1,32 GB, no safetensors/GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Se sabe que el modelo original es moondream/parakeet-ultra, un fine-tune de nvidia/parakeet-tdt-0.6b-v3 de NVIDIA; por la nomenclatura de este último (TDT 0.6B) se trata de un modelo de reconocimiento del habla de unos 600 millones de parámetros del tipo transductor TDT, pero la ficha no confirma detalles de capas, atención ni codificador acústico.

El entrenamiento es el del modelo base: BrnCorp.ie solo ha realizado la conversión para inferencia en dispositivo mediante LiteRT y sherpa-onnx, conservando los pesos originales en fp16 o int8. No hay entrenamiento adicional, ni RLHF/DPO, ni datos de entrenamiento propios. Se advierte en la ficha que la salida puede aparecer en minúsculas y sin puntuación donde el modelo base se entrenó con texto normalizado.

## Capacidades

- Transcripción de voz a texto (speech-to-text) multilingüe en 11 idiomas: eslovaco, checo, inglés, alemán, polaco, español, húngaro, ucraniano, ruso, francés e italiano.
- Ejecución offline en el NPU de Qualcomm: los datos no salen del teléfono.
- Empaquetado para la aplicación Android "What was that?", que descarga el ZIP y comprueba su sha256.
- Inferencia mediante LiteRT + QNN, precompilada solo para Snapdragon 8 Elite (SM8750).
- No se documentan capacidades de resumen, traducción, tool calling, agentes, visión ni audio a texto más allá de la transcripción.

## Casos de uso

- Transcripción offline de llamadas telefónicas: la aplicación "What was that?" usa el paquete para convertir audio de llamada en texto localmente, sin enviar datos a servidores externos; adecuado para usuarios con requisitos de privacidad.
- Actas de reuniones en el teléfono: la transcripción de voz a texto en el dispositivo permite generar borradores de actas o notas de reunión sin conexión, aunque sin funcionalidad de resumen integrada.
- Aplicaciones de accesibilidad: subtitulado en tiempo real de conversaciones presenciales en un Android con Snapdragon 8 Elite, con 11 idiomas disponibles.
- Notas de voz convertidas a texto: el paquete puede integrarse en flujos de captura de voz en móviles de gama alta para obtener transcripciones sin salida a la nube.
- Documentación regulatoria y privacidad: escenarios donde se exige que el audio no abandone el dispositivo (sanidad, legal, empresa), ya que la inferencia se ejecuta en el NPU local.
- Evaluación de ASR en dispositivo: el propio autor indica que sirve para medir velocidad, memoria y precisión en un teléfono real; útil para equipos que quieran comparar rendimiento de transcripción en NPU frente a CPU/GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha solo indica que no se ha medido en un teléfono, y que el texto de una ventana de prueba en el simulador QNN coincide con el modelo original.

## Requisitos de hardware

- VRAM/RAM: se requiere un dispositivo con Qualcomm NPU y 8 GB de RAM o más, según la model card.
- GPU/NPU recomendados: exclusivamente Snapdragon 8 Elite (SM8750), con LiteRT + QNN precompilado; no se indica compatibilidad con A100, H100, RTX 4090 ni otras GPUs.
- Cabe en consumer GPU: no aplica; el paquete está compilado solo para el NPU del móvil concreto.
- Opciones de despliegue: LiteRT con QNN y sherpa-onnx para la conversión/inferencia en dispositivo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en un teléfono; no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-parakeet-ultra-sm8750 | No disponible (base 0,6 B por nombre) | No disponible | No medido en telefono | CC-BY-4.0 | LiteRT + QNN, solo Snapdragon 8 Elite |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B (segun nombre) | No disponible | No disponible en la informacion | CC-BY-4.0 | Hugging Face (modelo original) |
| moondream/parakeet-ultra | No disponible | No disponible | No disponible en la informacion | CC-BY-4.0 | Hugging Face (modelo base del paquete) |

No se dispone de datos de rendimiento del paquete ni de los modelos base, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- Es una build de prueba (tester) para testers de WWT; el autor advierte de que puede fallar o ser reemplazada en cualquier momento.
- No se ha medido en un teléfono real: velocidad, memoria y precisión son desconocidas; solo hay una comprobación en el simulador QNN.
- Compatibilidad restringida: solo funciona en el NPU de Snapdragon 8 Elite (SM8750), con 8 GB de RAM o más; no es portable a otros chips.
- La salida puede aparecer en minúsculas y sin puntuación, porque el modelo base se entrenó con texto normalizado; puede requerir post-procesado.
- Es un modelo de transcripción, no de resumen ni de análisis: la ficha advierte que el propósito es speech to text, no summaries.
- Riesgo de alucinación en ASR con audio ruidoso o idiomas poco representados: no se publican datos de precisión por idioma, aunque la licencia CC-BY-4.0 permite uso comercial con atribución.
- No se indican sesgos conocidos, pero al ser un modelo multilingüe entrenado por NVIDIA con datos no documentados en la ficha, no hay garantías de equidad por variedad dialectal o acento.
- La atribución es obligatoria: CC-BY-4.0 exige acreditar a moondream/parakeet-ultra y a NVIDIA (nvidia/parakeet-tdt-0.6b-v3) y a BrnCorp.ie por la conversión.

## Enlaces

- [Hugging Face: BrnCorp/wwt-tester-transcript-parakeet-ultra-sm8750](https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-ultra-sm8750)
- [Modelo base: moondream/parakeet-ultra](https://huggingface.co/moondream/parakeet-ultra)
- [Modelo original: nvidia/parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- [Licencia CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)
