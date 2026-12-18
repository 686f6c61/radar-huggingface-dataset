# erickdoppler/liltts-english

## Resumen

liltts-english es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario erickdoppler, consistente en un ajuste fino del modelo base skypro1111/liltts. El modelo incorpora 247 voces distintas, opera a 24 kHz en mono y cuenta con aproximadamente 14 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros capaces de ejecutarse en CPU y en el navegador mediante ONNX Runtime.

El modelo resuelve la necesidad de generar voz en inglés de forma local y con requisitos computacionales mínimos, sin depender de servicios en la nube. Su relevancia radica en la combinación de un tamaño reducido (repositorio de 0,1 GB), licencia MIT permisiva y soporte tanto para Python como para entornos web, lo que facilita su integración en aplicaciones de accesibilidad, asistentes locales y prototipos de bajo coste.

El ajuste se realizó sobre el modelo base ucraniano de liltts, entrenado adicionalmente con el corpus LibriTTS-R train-clean-100, que comprende aproximadamente 42 horas de habla y 27.423 grabaciones. Las cinco voces originales del modelo base fueron eliminadas del archivo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | liltts (modelo de síntesis de voz, detalles internos no disponibles) |
| Parametros totales | Aproximadamente 14 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en formato .pt y ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |
| Frecuencia de muestreo | 24 kHz mono |
| Voces disponibles | 247 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura interna del modelo liltts no está detallada en la información disponible. Se trata de un modelo de síntesis de voz con aproximadamente 14 millones de parámetros, distribuido en formato PyTorch y ONNX. El modelo base skypro1111/liltts fue entrenado originalmente para ucraniano y posteriormente ajustado por erickdoppler para inglés.

El proceso de entrenamiento consistió en 104.000 pasos para la voz base, seguidos de 20.000 pasos para cada una de las dos etapas de audio. Los datos de entrenamiento provienen de LibriTTS-R train-clean-100, con aproximadamente 42 horas de habla y 27.423 grabaciones. El modelo utiliza un diccionario de pronunciación (CMU Pronouncing Dictionary) para el front end del navegador, y las palabras ausentes del diccionario se procesan mediante reglas ortográficas simples.

## Capacidades

- Síntesis de voz en inglés a 24 kHz mono con 247 voces distintas (masculinas y femeninas).
- Ejecución en CPU sin necesidad de GPU.
- Ejecución en el navegador mediante ONNX Runtime.
- Uso desde Python mediante la librería liltts y desde el front end web con el diccionario CMU incluido.
- Selección de voz por identificador (por ejemplo, L1088, L6147, L6209, L8088) con género asociado en voices.json.
- No soporta etiquetas de emoción ni de estilo.
- No soporta otros idiomas distintos del inglés.
- No dispone de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).

## Casos de uso

- Lectura de textos en aplicaciones de accesibilidad: el modelo puede convertir texto en voz en inglés en tiempo real sobre CPU, lo que permite integrarlo en lectores de pantalla o aplicaciones de asistencia sin depender de servicios externos.
- Asistentes de voz locales: al ejecutarse en el procesador y en el navegador, es adecuado para asistentes embebidos o aplicaciones de escritorio que requieran privacidad y funcionamiento offline.
- Generación de audiolibros y narraciones: con 247 voces disponibles y 24 kHz de calidad, puede emplearse para narrar contenidos en inglés con distintas voces según el personaje o sección.
- Prototipado de interfaces conversacionales: su reducido tamaño (0,1 GB) y licencia MIT facilitan la experimentación rápida en entornos de desarrollo y pruebas de concepto.
- Sistemas de anuncios y avisos automatizados: la síntesis de frases cortas como avisos de reuniones o recordatorios es viable con baja latencia al ejecutarse en CPU.
- Aplicaciones web de aprendizaje de idiomas: la ejecución en navegador mediante ONNX permite ofrecer pronunciación de texto en inglés directamente en el cliente, sin backend.
- Generación de contenido para videojuegos o demos: las múltiples voces permiten asignar timbres distintos a personajes en prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica (ejecución en procesador).
- Cabe en cualquier equipo convencional: el repositorio ocupa 0,1 GB y el modelo tiene aproximadamente 14 millones de parámetros.
- Opciones de despliegue: Python mediante la librería liltts (comando `liltts speak`), ONNX Runtime y ejecución en navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base skypro1111/liltts (ucraniano, MIT) es el punto de partida del ajuste, pero no se han facilitado métricas comparativas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| liltts-english | ~14 M | No disponible | Inglés | MIT | .pt, ONNX |
| skypro1111/liltts (base) | No disponible | No disponible | Ucraniano | MIT | No disponible |

## Limitaciones y advertencias

- No soporta emociones ni etiquetas de estilo.
- Solo funciona en inglés.
- Las palabras que no están en el diccionario se leen mediante reglas ortográficas simples y pueden pronunciarse incorrectamente.
- La calidad varía entre voces: los lectores con más grabaciones recibieron más entrenamiento. No se realizó ninguna prueba de escucha formal.
- Las voces están modeladas a partir de personas reales que leyeron para LibriVox; estas personas no respaldan el modelo. No debe usarse una voz para suplantar a su lector ni para engañar.
- Aunque la licencia es MIT, el uso de las voces conlleva la advertencia ética anterior.
- El modelo no es un LLM: no genera texto, no razona ni soporta tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/erickdoppler/liltts-english
- Repositorio GitHub del ajuste: https://github.com/ErickDoppler/liltts-english
- Repositorio GitHub del modelo base: https://github.com/skypro1111/liltts
- Modelo base en Hugging Face: https://huggingface.co/skypro1111/liltts
- LibriTTS-R (OpenSLR): https://www.openslr.org/141/
