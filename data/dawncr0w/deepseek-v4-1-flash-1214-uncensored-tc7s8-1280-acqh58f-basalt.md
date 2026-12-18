# dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt es una conversión cuantizada y compactada del modelo DeepSeek-V4.1-Flash-1214 en su variante sin censura de OpenUncensored, publicada por el usuario dawncr0w bajo el formato propietario Basalt. Se trata de un modelo de mezcla de expertos (MoE) de solo texto, con 40 capas y 384 identidades de experto enrutado por capa (15.360 en total), del que se seleccionan seis expertos por token más un experto compartido.

El objetivo de esta build es reducir drásticamente el almacenamiento y el tráfico entre SSD, RAM y GPU: el par de ficheros ocupa 119,60 GB frente a los 293,64 GB de la comparativa M141-2fd90fbc0-Q5K (un 59,27 % menos) y los 510,30 GB del checkpoint original en 48 shards (un 76,56 % menos). Para lograrlo sacrifica anchura en las proyecciones feed-forward de los expertos y utiliza codecs de cuantización propietarios (TC7S8 para expertos y TCQ7 indexado para el módulo Engram).

Su relevancia radica en que permite ejecutar un MoE de gran tamaño con contexto muy largo (hasta 262.144 tokens) en una única GPU de consumo de gama alta (RTX 5090) con alrededor de 62 GiB de RAM del sistema, a costa de una pérdida medible de calidad en la predicción del siguiente token. No es compatible con GGUF ni con los cargadores estándar de Transformers: requiere el motor Basalt del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados por capa, 6 activos por token + 1 experto compartido) |
| Parametros totales | no disponible (15.360 identidades de experto enrutado; el repo pesa 119,6 GB) |
| Parametros activos | no disponible (6 de 384 expertos enrutados por token más el compartido) |
| Longitud de contexto | 262.144 tokens (3 × 262.144 en las pruebas de concurrencia) |
| Tipos de cuantizacion | TC7S8 (codec de expertos con escalas de 8 bits emparejadas), TCQ7 indexado de tasa variable, Q8_0 (proyecciones FP8 convertidas con escalas E8M0), Q5_K (overrides en 8.388.608 filas de alta frecuencia), MXFP4 (expertos heredados del modelo base) |
| Idiomas soportados | multilingüe, coreano (ko), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Basalt propietario (pack principal de 55.985.997.916 bytes + fichero .basalt.experts de 63.611.338.752 bytes + perfil de enrutado de 61.460 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de 40 capas con 384 identidades de experto enrutado por capa. En cada token se activan seis expertos más uno compartido. La innovación principal de esta build es la selección de canales basada en activaciones: reduce las proyecciones feed-forward originales de 2.304 canales a 1.280 para 368 expertos de cada capa, mientras que los 16 restantes conservan 1.792 canales en las capas 0-19 y 2.304 en las capas 20-39. Una compensación residual proyectada ajusta las rutas gate/up y down antes de la codificación Viterbi TC7 con escalas de 8 bits emparejadas. Esta compresión es con pérdida.

El módulo Engram utiliza TCQ7 indexado de tasa variable para empaquetar 768.022.850 filas de 256 valores; la selección de tasa se guía por pérdida de reconstrucción, energía y uso estimado, y 8.388.608 filas de alta frecuencia reciben overrides Q5_K. El modelo emplea formatos mixtos: TC7S8 describe el codec de expertos, no una profundidad de bits uniforme. La procedencia de pesos es múltiple: DeepSeek V4.1 Flash 1214 aporta los expertos MXFP4 y 107 tensores restaurados; OpenUncensored aporta 62 proyecciones FP8 editadas convertidas a Q8_0; AtomicChat aporta las secciones compatibles en GGUF. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en modo solo texto (no hay pesos de visión ni MTP separados).
- Razonamiento con modo thinking (incluido en la medición de tokens generados en las pruebas del autor).
- Contexto largo de hasta 262.144 tokens, con pruebas de concurrencia de tres peticiones simultáneas de ~253.000 tokens cada una.
- Capacidades multilingües declaradas, con énfasis en coreano e inglés.
- Evaluación en dominios de programación y matemáticas (el conjunto de desarrollo incluye 9.013 posiciones de programación y 17.232 de matemáticas).
- Variante sin censura ("uncensored") heredada de OpenUncensored, que elimina filtros de rechazo del modelo base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Revisión de código a gran escala: el modelo se evaluó con prompts de revisión de código en modo greedy sobre contextos de 32.729 y 261.443 tokens, lo que lo hace adecuado para analizar repositorios completos o diffs extensos en una sola pasada.
- Análisis de documentos largos en coreano e inglés: con 262.144 tokens de contexto puede procesar contratos, informes o expedientes completos sin troceado, aprovechando el soporte declarado de coreano.
- Asistente de programación local en estación de trabajo: con una RTX 5090 y ~62 GiB de RAM se obtienen 68,9-94,7 tokens/s de generación en contextos de 32.000 a 129.000 tokens, suficiente para uso interactivo individual.
- Procesamiento por lotes de tres peticiones concurrentes de ~253.000 tokens: el motor reporta ~9.000-9.500 tokens/s combinados de preprocesado y 17-61 tokens/s de generación por petición, útil para pipelines de resumen o extracción sobre corpus largos.
- Investigación sobre cuantización extrema de MoE: el par de ficheros y los datos de benchmarks permiten reproducir la comparativa entre Q5K y TC7S8 con métricas de next-token top-1, top-5 y NLL.
- Generación de contenido sin filtros de rechazo: la variante uncensored permite estudiar el comportamiento del modelo en dominios donde los filtros de seguridad del base interfieren, con la advertencia de que el contenido generado puede ser inexacto o dañino.
- Evaluación de matemáticas y razonamiento en contexto largo: el conjunto de desarrollo incluye 17.232 posiciones de matemáticas, lo que respalda su uso en problemas encadenados con contexto extenso.

## Benchmarks y rendimiento

Calidad en el conjunto de desarrollo (446 segmentos, 55.967 posiciones puntuadas: coreano 29.722, programación 9.013, matemáticas 17.232):

| Metrica | M141 Q5K | TC7S8 con calibracion | Cambio |
|---|---:|---:|---:|
| Next-token top-1 ↑ | 74,27 % | 72,38 % | −1,89 pp |
| Next-token top-5 ↑ | 92,76 % | 91,99 % | −0,76 pp |
| Mean negative log likelihood ↓ | 1,0873 | 1,2089 | +0,1216 |

Rendimiento comparado (RTX 5090, Ryzen 9 9950X3D, ~62 GiB de RAM, SSD, Windows, una petición activa, KV en FP8, presupuesto residente de 41 GiB, greedy, thinking y especulación desactivados):

| Entrada / salida (tokens) | M141 PP | TC7S8 PP | PP × | M141 TG | TC7S8 TG | TG × | Tiempo cliente (s) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32.729 / 256 | 2.276,5 | 7.600,6 | 3,34× | 25,7 | 68,9 | 2,68× | 24,45 → 8,11 |
| 261.443 / 512 | 6.967,7 | 11.935,7 | 1,71× | 29,5 | 66,1 | 2,24× | 55,05 → 29,71 |

Rendimiento del motor de la release (v951pa, 3 × 262.144, especulación 3, entradas en frío):

| Activas | Tokens de entrada | PP (tokens/s) | TG por peticion (tokens/s) | Primero visible / total (s) |
|---:|---|---:|---|---|
| 1 | 65.474 | 8.224 | 84,5 | 23,61 / 30,31 |
| 1 | 128.911 | 10.135 | 94,7 | 27,98 / 31,16 |
| 3 | 253.521 + 253.659 + 253.676 | ≈9.452 combinado | 19,4 / 29,9 / 59,2 | — |
| 3 | 251.702 + 251.856 + 251.839 | ≈9.058 combinado | 17,3 / 25,8 / 61,3 | — |

No hay porcentaje global de precisión en tareas ni datos de MMLU, HumanEval o GSM8K. Las cifras comparativas no aíslan el efecto de la compresión: el baseline usó un slot, 10 workers y una build anterior, mientras que la compacta usó tres slots, 14 workers y v834prof. No hay repeticiones aleatorizadas ni registros de límite de potencia.

## Requisitos de hardware

- Repo de 119,60 GB en disco (pack principal de ~56 GB más .basalt.experts de ~63,6 GB).
- Presupuesto residente de GPU de 41 GiB en las pruebas del autor, lo que implica al menos una GPU con 48 GB de VRAM o el uso de memoria del sistema como respaldo.
- Configuración de referencia: RTX 5090 con Ryzen 9 9950X3D y ~62 GiB de RAM utilizable, con tráfico entre SSD, RAM y GPU.
- Cabe en GPU de consumo de gama alta (RTX 5090) según las mediciones publicadas, aunque la información no detalla configuraciones con GPUs de menor VRAM.
- Motor de despliegue: únicamente el motor Basalt (github.com/DAWNCR0W/basalt-deepseek-1214), con binario para Windows x64 en la release v0.8.0-ds1214.1. GGUF y Transformers no soportan este formato.
- Throughput observado: 68,9-94,7 tokens/s de generación con una petición activa; 17,3-61,3 tokens/s por petición con tres peticiones concurrentes de ~253.000 tokens.
- Latencia: primer token visible en 23,61 s (entrada de 65.474 tokens) y 27,98 s (entrada de 128.911 tokens).

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto | Licencia | Calidad / rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280 (este) | Basalt, 119,60 GB | 262.144 | MIT | Top-1 72,38 %; 68,9-94,7 TG tokens/s en RTX 5090 | Hugging Face, motor Basalt |
| M141-2fd90fbc0-Q5K (Basalt local) | Basalt, 293,64 GB | no disponible (probado a 261.443 tokens) | no disponible | Top-1 74,27 %; 25,7-29,5 TG tokens/s | conversión local del autor |
| Checkpoint original en 48 shards | 510,30 GB | no disponible | no disponible | no medido en esta ficha | distribución original |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | checkpoint sin convertir | no disponible | no disponible | no medido en esta ficha | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | checkpoint oficial | no disponible | no disponible | no medido en esta ficha | Hugging Face |

## Limitaciones y advertencias

- La compresión es con pérdida: se pierden 1,89 puntos porcentuales de top-1 y 0,76 de top-5 frente a la build Q5K, con un aumento de NLL de 0,1216.
- El formato Basalt es propietario: no funciona con GGUF, llama.cpp, Ollama, vLLM ni Transformers; depende de un motor externo con binario publicado solo para Windows x64.
- El perfil de enrutado es específico de este par de ficheros; no es intercambiable con otras builds.
- La variante "uncensored" puede generar contenido inexacto o dañino, según advierte el propio autor.
- Los idiomas declarados son multilingüe, coreano e inglés; el rendimiento en castellano no está documentado.
- Las métricas de calidad son teacher-forced de siguiente token sobre un conjunto de desarrollo; no hay evaluación ciega de precisión en tareas.
- Las comparativas de velocidad mezclan cambios de motor y configuración (slots, workers, versión de build), por lo que no aíslan la ganancia de compresión; hay una sola muestra por condición y sin repeticiones aleatorizadas.
- El modelo es solo texto: no hay pesos de visión ni de MTP.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La licencia MIT se declara en la model card, pero las licencias de los checkpoints de origen (DeepSeek, OpenUncensored, AtomicChat) no se detallan en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt
- Modelo base (variante sin censura): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/227cd315e7a74007dae6a19f609dade894184dfa
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Secciones GGUF de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt: https://github.com/DAWNCR0W/basalt-deepseek-1214
- Binario Windows x64 (v0.8.0-ds1214.1): https://github.com/DAWNCR0W/basalt-deepseek-1214/releases/tag/v0.8.0-ds1214.1
- Datos de benchmarks: https://huggingface.co/dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt/blob/main/benchmarks.json
- Procedencia: https://huggingface.co/dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt/blob/main/provenance.json
