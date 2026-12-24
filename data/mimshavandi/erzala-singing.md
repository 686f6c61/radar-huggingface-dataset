# mimshavandi/erzala-singing

## Resumen
Erzala Singing es una conversión on-device del modelo SoulX-Singer de Soul AI Lab, orientada a la síntesis de voz cantada (singing-voice synthesis) en un iPhone. El modelo permite que la aplicación Erzala cante canciones con la voz del propio usuario, ejecutando toda la inferencia localmente en el dispositivo sin depender de la nube.

No se trata de un entrenamiento nuevo: los pesos son los de SoulX-Singer y solo se han cambiado los formatos. La canalización acústica (un estimador de flow matching) se ha compilado a Core ML con pesos int8 y cómputo fp16 para el Neural Engine, mientras que el frontend de notas y fonemas y el vocoder Vocos se han exportado a ONNX con cuantización int8. El repositorio ocupa 1,6 GB e incluye además un extractor de espectrograma mel y el diccionario de pronunciación inglesa CMU.

Su relevancia es limitada pero concreta: demuestra una vía práctica de llevar un modelo generativo de audio a producción en móvil con formatos cuantizados y ejecución local. No dispone de métricas ni documentación de uso general fuera de la app, por lo que debe evaluarse como un artefacto de despliegue más que como un modelo de investigación autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador acústico de flow matching (conversión Core ML) con frontend de notas y fonemas (ONNX) y vocoder Vocos (ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (audio fijado a 1.100 frames por inferencia, batch 2 para classifier-free guidance) |
| Tipos de cuantizacion | Pesos int8 en estimador, frontend y vocoder; cómputo fp16 en Core ML |
| Idiomas soportados | no disponible (el diccionario incluido es de inglés, CMU Pronouncing Dictionary) |
| Licencia | Apache 2.0 (modelo base SoulX-Singer); CMU Pronouncing Dictionary con licencia de tipo BSD |
| Formato de pesos | Core ML compilado (.mlmodelc, weight.bin troceado en partes de 64 MB) y ONNX (.int8.onnx) |

## Arquitectura y entrenamiento
La conversión mantiene la arquitectura de SoulX-Singer: un estimador de flow matching como modelo acústico, un frontend que convierte texto y notas musicales en fonemas, y un vocoder Vocos que reconstruye la forma de onda. Adicionalmente se incluye melspec.onnx para extraer el espectrograma mel de la muestra de voz del usuario, que actúa como referencia de timbre.

No ha habido reentrenamiento ni ajuste fino. Los cambios documentados son de formato y cuantización: el estimador se convirtió a Core ML con formas de entrada fijas y cómputo fp16, con pesos cuantizados a int8; el frontend y el vocoder se exportaron a ONNX y se cuantizaron a int8. El estimador tiene longitud fija de 1.100 frames y batch 2 para classifier-free guidance. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento por preferencias.

## Capacidades
- Síntesis de voz cantada a partir de texto con notas musicales, orientada a generar una interpretación cantada.
- Clonación de timbre a partir de una muestra de voz del usuario, mediante el extractor de espectrograma mel incluido.
- Conversión de pronunciación a fonemas en inglés mediante el diccionario CMU incluido.
- Inferencia completamente local en dispositivo (on-device), sin necesidad de servicios externos.
- Despliegue específico en iPhone con Neural Engine, a través de Core ML.
- Exportación de frontend y vocoder en ONNX int8 para uso complementario.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada arbitrario ni capacidad multilingüe fuera del diccionario inglés.

## Casos de uso
- Karaoke personal en móvil: la app convierte la letra y las notas en una pista cantada con la voz del usuario, usando el estimador Core ML fijo a 1.100 frames por segmento y el vocoder ONNX para reconstruir el audio.
- Clonación de voz para canciones propias: el usuario graba una muestra, melspec.onnx extrae su espectrograma mel y el modelo aplica ese timbre a la síntesis, todo sin salir del dispositivo.
- Privacidad por diseño en aplicaciones de audio: al ejecutar la inferencia localmente con Core ML, la voz y la letra no abandonan el teléfono, lo que facilita cumplimiento de normativa de datos personales.
- Generación de demos musicales o maquetas: compositores pueden obtener rápidamente una versión cantada de una letra y una melodía con una voz de referencia antes de contratar a un vocalista.
- Prototipado de aplicaciones de accesibilidad: se puede habilitar una voz cantada personalizada para usuarios con dificultades del habla, con el procesamiento íntegramente en el dispositivo.
- Investigación en despliegue móvil de modelos generativos de audio: el repositorio sirve como referencia de cuantización int8 y troceado de pesos para Core ML y ONNX en un pipeline de tres etapas.
- Aplicaciones educativas de canto o idiomas: práctica de pronunciación inglesa aprovechando el diccionario CMU y la generación de ejemplos cantados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia pensada para el Neural Engine de iPhone mediante Core ML; el estimador está compilado con supuestos de aceleración Apple.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 1,6 GB y el weight.bin del estimador está troceado en partes de 64 MB que la app une tras la descarga.
- GPU recomendadas: no aplica en el caso principal (Apple Neural Engine); para el modelo base convertido no se documentan requisitos de A100, H100 o RTX.
- Uso en GPU consumer: no disponible; los artefactos incluidos no están formateados para llama.cpp, vLLM ni TGI.
- Opciones de despliegue: Core ML en iOS para el estimador; ONNX Runtime para frontend, vocoder y extractor de mel.
- Latencia y throughput: no disponibles; además, las formas de entrada son fijas (1.100 frames, batch 2), lo que limita la optimización dinámica.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| Erzala Singing (este) | Core ML + ONNX | int8 pesos, fp16 cómputo | Apache 2.0 | Hugging Face, enfocado en app Erzala |
| Soul-AILab/SoulX-Singer | Pesos originales | no disponible | Apache 2.0 | Hugging Face, referencia para uso general |
| Roadmap/Vocos | ONNX incluido en este repo | int8 | — | Componente del pipeline, no modelo comparable |

No se dispone de datos de parámetros ni de rendimiento para establecer una comparativa cuantitativa con alternativas de síntesis cantada.

## Limitaciones y advertencias
- Artefacto de despliegue con formatos y formas de entrada fijas (1.100 frames, batch 2): no está pensado para usarse tal cual fuera de la app Erzala; el autor recomienda partir del modelo original para otros usos.
- Idiomas: no se documentan idiomas soportados; el diccionario incluido es de inglés, por lo que la pronunciación castellana no está garantizada.
- Sin datos de benchmarks, sesgos ni evaluación de calidad o fidelidad de la voz clonada.
- Riesgo de alucinación y artefactos en la síntesis: no documentado en la información disponible.
- Licencia Apache 2.0 permitida para uso comercial, pero el componente CMU Pronouncing Dictionary tiene licencia de tipo BSD con condiciones propias y debe conservarse la atribución del modelo base Soul AI Lab.
- La cuantización int8 puede degradar la calidad respecto al modelo original; no se informa de métricas comparativas.
- El repo tiene 0 descargas y 0 likes, sin validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/mimshavandi/erzala-singing
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-Singer
- CMU Pronouncing Dictionary: no disponible en la información proporcionada
- Otros enlaces (papers, blogs, repos, demos): no disponible
