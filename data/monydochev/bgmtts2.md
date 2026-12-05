# monydochev/bgmtts2

## Resumen

bgmtts2 es un modelo de síntesis de voz (text-to-speech) especializado en búlgaro, desarrollado por monydochev como parte del proyecto Glas BG, una iniciativa de BRAIN++ y colaboradores para crear modelos abiertos y gratuitos para el idioma búlgaro. Se trata de la segunda generación de bgmtts y su principal novedad es la incorporación de cuatro voces diferenciadas (dos femeninas y dos masculinas) que pueden alternarse dentro de un mismo texto mediante etiquetas, lo que permite generar diálogos y audiolibros con múltiples personajes en una sola pasada.

El modelo está diseñado para ejecutarse en CPU mediante onnxruntime, sin necesidad de GPU, y también funciona directamente en el navegador. Los archivos son ligeros: un modelo de voz de 45 MB y un modelo de acentuación de 18 MB, con un repositorio total de 0,4 GB. La salida de audio es float32, mono, a 24 kHz.

Su relevancia radica en cubrir un nicho poco atendido como es el TTS de calidad para búlgaro con soporte para habla directa (diálogos con guiones), normalización de números, fechas, unidades y abreviaturas, y un modelo de acentuación integrado que asigna las marcas de estrés a cada palabra. Todo ello bajo licencia MIT, lo que facilita su uso comercial y su integración en aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX para TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX ya optimizados para CPU) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (modelo de voz de 45 MB + modelo de acentuación de 18 MB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Se sabe que se distribuye como modelo ONNX y que se ejecuta mediante onnxruntime sobre CPU, lo que sugiere una arquitectura optimizada para inferencia ligera. El sistema se compone de dos piezas: un modelo de voz de 45 MB y un modelo de acentuación de 18 MB que asigna las marcas de estrés al texto antes de la síntesis.

El modelo incorpora un pipeline de normalización de texto que expande números, fechas, unidades de medida y abreviaturas antes de la síntesis, y un módulo de acentuación que coloca las marcas de estrés en cada palabra. No se han publicado datos sobre el volumen de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en búlgaro con cuatro voces: `жена` (mujer), `мъж` (hombre), `жена2` (mujer2) y `мъж2` (hombre2).
- Cambio de voz dentro del texto mediante etiquetas entre corchetes: `[жена]`, `[мъж]`, `[жена2]`, `[мъж2]`.
- Lectura de habla directa: los diálogos con guiones se interpretan como réplicas de personaje, adecuado para cuentos y audiolibros.
- Entonación expresiva para preguntas, exclamaciones, duda y alegría, con pausas y melodía que siguen el sentido de la frase.
- Igualación de volumen entre las cuatro voces para permitir mezclarlas en un mismo texto.
- Normalización de números, fechas, unidades de medida y abreviaturas.
- Modelo de acentuación integrado que asigna marcas de estrés a cada palabra.
- Control de velocidad mediante el parámetro `speed` (1.0 normal, 1.2 más rápido, 0.9 más lento).
- Ejecución en CPU sin GPU y en el navegador.
- Interfaz de línea de comandos y API de Python.

## Casos de uso

- Audiolibros y cuentos multivot: el modelo permite alternar entre las cuatro voces dentro de un mismo texto mediante etiquetas, de modo que un narrador y varios personajes se leen con voces distintas en una sola generación, lo que simplifica la producción de audiolibros y cuentos infantiles.
- Diálogos y guiones: la capacidad de habla directa interpreta los guiones como réplicas de personaje, lo que resulta adecuado para dramatizaciones, guiones radiofónicos y contenido narrativo con diálogo.
- Asistentes de voz para búlgaro: al ejecutarse en CPU y en el navegador, puede integrarse en aplicaciones web o de escritorio que necesiten síntesis de voz en búlgaro sin depender de servicios en la nube.
- Accesibilidad: lectura de textos en búlgaro para personas con discapacidad visual o dificultades de lectura, con la ventaja de que el modelo de acentuación y la normalización facilitan la pronunciación correcta de números, fechas y abreviaturas.
- Contenido educativo: generación de material audio para aprendizaje de búlgaro, con voces diferenciadas para ejemplos y diálogos.
- Atención al cliente automatizada: integración en sistemas de respuesta por voz en búlgaro que requieran una síntesis ligera y desplegable en infraestructura sin GPU.
- Pruebas y prototipado: al ser un modelo pequeño (45 MB + 18 MB) y con licencia MIT, es adecuado para prototipos rápidos y para incrustar en aplicaciones con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU mediante onnxruntime, sin necesidad de GPU.
- Modelo de voz de 45 MB y modelo de acentuación de 18 MB; el repositorio completo ocupa 0,4 GB.
- Cabe en cualquier equipo de consumo, incluidos portátiles y dispositivos de gama baja, al no requerir GPU.
- Funciona en el navegador (demo disponible en Hugging Face Spaces).
- Opciones de despliegue: paquete Python `bgmtts2` (instalable desde el wheel del repositorio), línea de comandos y API de Python.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio autor indica que bgmtts2 es la siguiente generación de bgmtts, del mismo autor, que carecía de las cuatro voces y del habla directa.

| Modelo | Idiomas | Voces | Ejecución | Licencia |
|---|---|---|---|---|
| bgmtts2 | búlgaro | 4 | CPU / navegador (ONNX) | MIT |
| bgmtts | búlgaro | no disponible | CPU (ONNX) | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta búlgaro; no está entrenado para otros idiomas.
- No se han publicado datos sobre sesgos, y al ser un modelo de síntesis de voz podría reflejar sesgos presentes en los datos de entrenamiento (por ejemplo, en la prosodia o en la caracterización de las voces).
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento o en nombres propios poco frecuentes, a pesar del modelo de acentuación.
- El control de velocidad por encima de 1.2 se realiza acelerando el audio generado a tempo normal, lo que puede afectar a la calidad.
- No se dispone de información sobre el volumen de entrenamiento ni sobre la cobertura del dataset, lo que limita la evaluación de su robustez.
- La licencia MIT permite uso comercial, pero se recomienda verificar las dependencias del paquete y del proyecto Glas BG.
- Al ejecutarse en CPU, la latencia dependerá del hardware; no se han publicado cifras de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmtts2
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmtts2-demo
- Proyecto Glas BG: https://brainplusplus.bg/bg/glas-bg/
- Modelo predecesor bgmtts: https://huggingface.co/monydochev/bgmtts
