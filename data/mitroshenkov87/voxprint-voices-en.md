# Mitroshenkov87/voxprint-voices-en

## Resumen

VOXPrint open English voices es una coleccion de seis adaptadores LoRA para el modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base, publicada por el usuario Mitroshenkov87. No se trata de un modelo de lenguaje ni de un TTS completo e independiente, sino de seis voces en ingles empaquetadas como adaptadores que modifican el comportamiento del modelo base para reproducir el timbre y el ritmo de locucion de seis lectores voluntarios de LibriVox. Forma parte del proyecto VOXPrint AI Audiobook Builder, una aplicacion de codigo abierto orientada a la construccion de audiolibros.

Cada voz se entrena exclusivamente a partir de una lectura en solitario de dominio publico de LibriVox y se publica bajo licencia CC0-1.0, lo que permite uso libre, incluido el comercial, sin obligacion de atribucion (aunque se agradece). Las seis voces cubren tres voces masculinas y tres femeninas, con ritmos naturales que van de unas 131 a unas 187 palabras por minuto.

El interes practico es acotado pero claro: ofrece voces inglesas con licencia permisiva y empaquetadas para una app concreta de audiolibros, algo poco habitual en el ecosistema TTS, donde las voces comerciales suelen estar restringidas. El repositorio ocupa 0,3 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen3-TTS-12Hz-1.7B-Base (modelo TTS, no LLM) |
| Parametros totales | 1.7B en el modelo base; parametros de los adaptadores no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC0-1.0 |
| Formato de pesos | Paquetes `.zip` por voz (formato interno de pesos no disponible); checksums SHA-256 en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-TTS-12Hz-1.7B-Base, un sistema de sintesis de voz de Qwen con una tasa de tokenizacion de 12 Hz y 1.700 millones de parametros. Sobre el se aplican seis adaptadores LoRA independientes, uno por voz. Cada adaptador se entrena unicamente con una grabacion en solitario de un lector de LibriVox, de modo que la senal de entrenamiento es un solo hablante por adaptador y de dominio publico. No se especifican en la model card el numero de pasos, la duracion exacta del audio de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste adicionales.

La innovacion destacable no es arquitectonica sino de licenciamiento y empaquetado: voces derivadas de audiolibros de dominio publico, liberadas como CC0-1.0 y distribuidas como paquetes `.zip` que la aplicacion VOXPrint descarga directamente. Cada voz conserva el ritmo natural de su lector de origen, con rangos documentados de 131 a 187 palabras por minuto.

## Capacidades

- Sintesis de voz en ingles con seis timbres diferenciados (tres masculinos y tres femeninos).
- Reproduccion del ritmo de locucion natural de cada lector: Chenevert (~138 ppm), Gurzynski (~164 ppm), Tucker (~187 ppm), Neilson (~131 ppm), Carlyle (~145 ppm) y Smallheer (~181 ppm).
- Integracion directa con la aplicacion VOXPrint AI Audiobook Builder mediante paquetes `.zip` por voz.
- Verificacion de integridad de los paquetes mediante SHA-256.
- Uso libre, incluido comercial, gracias a la licencia CC0-1.0.
- No se documentan capacidades de clonacion de voz arbitraria, multilinguismo, control de emocion ni tool calling.

## Casos de uso

- Produccion de audiolibros: el caso disenado explicitamente; la app VOXPrint descarga el paquete de la voz y narra el texto con un timbre estable a lo largo de capitulos completos.
- Narracion de contenido largo de dominio publico: textos de Project Gutenberg o similares pueden convertirse en audio con voces cuya procedencia y licencia son trazables.
- Contenido educativo y divulgativo: seis voces permiten alternar narradores en un mismo curso o serie sin coste de licencia.
- Accesibilidad: conversion de documentos a audio para lectores con dificultades visuales, con licencia que no restringe la distribucion del resultado.
- Prototipado de productos de voz: al ser CC0, sirve para pruebas y demos comerciales sin negociar derechos de voz.
- Doblaje o locucion de bajo presupuesto: seleccion de una voz con el ritmo adecuado (por ejemplo, Tucker o Smallheer para ritmo agil, Neilson para ritmo calmado) segun el genero del texto.
- Integracion en pipelines de publicacion: el checksum SHA-256 permite automatizar la descarga y verificacion de voces en un flujo de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB, lo que sugiere que los adaptadores son ligeros; el modelo base de 1.7B debe descargarse aparte.
- VRAM estimada para el modelo base en precision completa: no disponible; para un transformer de 1.7B en FP16 cabe en GPUs consumer de 8 GB o mas, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Despliegue: la via documentada es la aplicacion VOXPrint AI Audiobook Builder; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a este TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| VOXPrint open English voices | LoRA sobre Qwen3-TTS | 1.7B (base) | Ingles | CC0-1.0 | Seis voces, empaquetado para una app concreta |
| Qwen3-TTS-12Hz-1.7B-Base | TTS base | 1.7B | No disponible | No disponible | Modelo subyacente; sin las voces LoRA |
| Alternativas TTS open source (p. ej. Piper, Coqui XTTS) | TTS | Variable | Multiples | Variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue documentado.
- Dependencia total del modelo base Qwen3-TTS-12Hz-1.7B-Base; los adaptadores no funcionan de forma aislada.
- Cada voz se entrena con un unico hablante y una unica grabacion, lo que puede limitar la variedad expresiva y aumentar el riesgo de artefactos fuera del dominio del texto de entrenamiento.
- Los nombres de las voces homenajean a los lectores de LibriVox; la model card aclara que esto no implica su respaldo.
- Riesgo de uso indebido para suplantar la identidad de los lectores, aunque la licencia CC0 no impone restricciones contractuales.
- Sin descargas ni validacion comunitaria en el momento de la consulta: madurez y soporte inciertos.
- No se documentan sesgos, tasas de alucinacion (aplicable a TTS como errores de pronunciacion) ni limites de longitud de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-voices-en
- Repositorio de la aplicacion VOXPrint AI Audiobook Builder: https://github.com/Mitroshenkov87/voxprint-audiobook-builder
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- LibriVox (fuente de las grabaciones): https://librivox.org
- Grabaciones de referencia: https://librivox.org/the-scarecrow-of-oz-by-l-frank-baum/, https://librivox.org/the-book-of-dreams-and-ghosts-by-andrew-lang/, https://librivox.org/incredible-adventures-by-algernon-blackwood/, https://librivox.org/the-history-of-lady-barton-by-elizabeth-griffith/, https://librivox.org/a-little-candy-book-for-a-little-girl-by-amy-lane-waterman/, https://librivox.org/lady-molly-of-scotland-yard-by-baroness-orczy/
