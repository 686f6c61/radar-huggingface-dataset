# ChromaticaHPCV/Chromatica-Michael

## Resumen

Chromatica-Michael es un modelo de conversión de voz (voice conversion) basado en RVC v2, desarrollado por ChromaticaHPCV para su plataforma Chromatica HPCV RT. A diferencia de un modelo de síntesis de voz completo, se trata de un conjunto de pesos de RVC (checkpoint `.pth` e índice `.index`) que transforman audio de entrada en la voz objetivo denominada "Michael", a 48 kHz.

La voz se entrenó exclusivamente con audio sintético: 200 frases en inglés (15 minutos y 36 segundos en total) generadas con Kokoro-82M y su voz oficial `am_michael`, ambos de hexgrad bajo licencia Apache 2.0. Sobre ese audio se aplicó un ajuste fino con Applio durante 250 épocas partiendo de los pesos preentrenados de RVC v2 a 48 kHz.

Es relevante porque ilustra una cadena de datos completamente sintética y de licencia permisiva: el modelo base Kokoro-82M es Apache 2.0 y el resultado también, sin grabaciones de personas reales. El repositorio ocupa 0,2 GB e incluye el checkpoint (57,5 MB) y el índice (147,8 MB) con sus hashes SHA-256 publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 con encoder ContentVec y vocoder HiFi-GAN, a 48 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en formato de checkpoint `.pth` para RVC) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint PyTorch) e `.index` (indice FAISS de RVC) |

## Arquitectura y entrenamiento

El modelo sigue el esquema estándar de RVC v2 (Retrieval-based Voice Conversion): un encoder de contenido ContentVec extrae representaciones del habla independientes del hablante, un vocoder HiFi-GAN reconstruye la forma de onda a 48 kHz y el indice `.index` permite el mecanismo de recuperación (retrieval) que mezcla características del hablante objetivo durante la conversión. Los pesos se entrenaron desde los pesos preentrenados de RVC v2 a 48 kHz de Applio, lo que reduce la cantidad de datos necesarios.

El entrenamiento utilizó únicamente audio sintético: 200 frases en inglés generadas con Kokoro-82M usando la voz `am_michael`, con una duración total de 15 minutos y 36 segundos. Sobre ese conjunto se ejecutaron 250 épocas con Applio. No se emplearon grabaciones de personas reales y no se documentan etapas de RLHF ni DPO, algo esperable en un modelo de conversión de voz.

## Capacidades

- Conversión de voz (voice-to-voice): transforma una grabación de entrada en la voz objetivo "Michael".
- Síntesis a 48 kHz, frecuencia de muestreo propia de la familia RVC v2 de alta tasa.
- Uso de índice de recuperación (`.index`) para mejorar la similitud tímbrica con la voz objetivo.
- Funciona en inglés, dado que el audio de entrenamiento fue exclusivamente en inglés.
- Integracion pensada para la plataforma Chromatica HPCV RT, segun la model card.
- No soporta generacion de texto, tool calling, agentes ni vision: es un componente de audio.

## Casos de uso

- Prototipado de voces sintéticas en proyectos de TTS: se puede usar la voz "Michael" como capa de conversion sobre la salida de un TTS para obtener un timbre consistente en demos y pruebas internas.
- Doblaje y localizacion en ingles: convertir narraciones grabadas por un locutor a la voz objetivo manteniendo la prosodia y el ritmo originales.
- Personajes para videojuegos o contenido interactivo en ingles: generar voces de NPC a partir de lineas producidas por un TTS, sin depender de grabaciones de actores.
- Produccion de audiolibros y podcast sinteticos: aplicar la voz de forma uniforme sobre guiones locutados por otra voz o por un TTS previo.
- Investigacion en conversión de voz: servir de punto de partida reproducible (con hashes publicados) para estudiar el efecto de entrenar RVC sobre datos 100 % sinteticos.
- Pruebas de la plataforma Chromatica HPCV RT: el modelo esta declarado como voz de referencia para esa plataforma, por lo que es el artefacto natural para validar su pipeline.
- Creacion de contenido accesible: adaptar voces de narracion a un timbre concreto para series educativas o materiales de formacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, similitud de hablante o error de reconstruccion.

## Requisitos de hardware

- No se dispone de datos oficiales de VRAM; el checkpoint `Michael.pth` ocupa 57,5 MB y el indice `Michael.index` 147,8 MB, por lo que el peso en disco es de unos 0,2 GB.
- Por el tamano, la inferencia deberia caber con holgura en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y probablemente tambien en CPU, aunque no hay cifras publicadas.
- Despliegue: el formato `.pth` + `.index` corresponde al ecosistema RVC/Applio (por ejemplo, Applio o interfaces RVC), no a vLLM, TGI o Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. La tasa de 48 kHz y el vocoder HiFi-GAN implican mayor coste de generacion que variantes a 32 o 40 kHz, pero sin mediciones publicadas no puede cuantificarse.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chromatica-Michael | RVC v2 (voice conversion) | 48 kHz | 200 frases sinteticas de Kokoro-82M (15 min 36 s) | Apache 2.0 | Hugging Face, 0 descargas |
| Kokoro-82M (voz `am_michael`) | TTS (sintesis texto-a-voz) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face (hexgrad) |
| Otros modelos RVC v2 a 48 kHz | RVC v2 (voice conversion) | 48 kHz | habitualmente audios de hablantes reales | variable segun autor | comunidad RVC/Applio |

La diferencia clave frente a Kokoro-82M es funcional: Kokoro es un TTS texto-a-voz, mientras que Chromatica-Michael es un modelo de conversion que transforma una voz existente. Frente a otros voces RVC de la comunidad, destaca por estar entrenado solo con audio sintetico y por declarar Apache 2.0 de forma explicita.

## Limitaciones y advertencias

- Solo ingles: el entrenamiento se hizo con 200 frases en ingles, por lo que no hay garantia de comportamiento con otros idiomas.
- Datos sinteticos muy limitados (15 minutos y 36 segundos), lo que probablemente restringe la cobertura de estilos, emociones y condiciones acusticas.
- Riesgo de artefactos y alucinaciones vocales propio de RVC cuando la voz de entrada difiere mucho del dominio de entrenamiento.
- Es un modelo de conversion de voz: implica consideraciones eticas y legales sobre suplantacion de identidad y voz, aunque la voz objetivo sea sintetica.
- Licencia Apache 2.0 permisiva para uso comercial, pero la model card aclara que Chromatica HPCV no esta afiliada a hexgrad ni al proyecto Kokoro.
- Sin telemetria de uso: 0 descargas y 0 likes en el momento de la ficha; conviene validar el modelo antes de integrarlo en produccion.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/ChromaticaHPCV/Chromatica-Michael
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Applio (framework de entrenamiento): https://github.com/IAHispano/Applio
- Licencia Apache 2.0 (referencia): https://www.apache.org/licenses/LICENSE-2.0
