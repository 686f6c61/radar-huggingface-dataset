# destined/hurston-1

## Resumen

Hurston-1 es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario `destined`, obtenido mediante fine-tuning del modelo base `maya-research/maya1`. Está orientado específicamente a voz sintética en inglés con acentos marcados (africano-inglés y sur-americano-inglés) y a escenarios de telefonía de banda estrecha (narrowband TTS), un nicho poco cubierto por los modelos TTS generalistas actuales. Con 3.300.928.512 parámetros y un repositorio de 6,6 GB en formato safetensors, se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

El modelo resuelve un problema concreto: generar habla inteligible y natural en condiciones de audio degradadas (canales telefónicos de 8 kHz) y con variedades dialectales del inglés habitualmente infrarrepresentadas en los datasets TTS comerciales. Su relevancia radica en que permite construir sistemas de voz para atención telefónica automatizada, IVR o agentes conversacionales por voz sin depender de voces genéricas de estudio. La información pública disponible es limitada y procede principalmente de los metadatos del Hub, por lo que muchos detalles técnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: maya-research/maya1; etiqueta `llama` en el Hub) |
| Parametros totales | 3.300.928.512 (~3,3 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Tamano del repositorio | 6,6 GB |
| Acceso | restringido (gated) |
| Modelo base | maya-research/maya1 (fine-tune) |
| Fecha de creacion | 2026-10-15 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

No se dispone de documentación técnica detallada sobre la arquitectura interna de Hurston-1 en la información proporcionada. Los metadatos del Hub lo etiquetan con `llama` y lo vinculan como fine-tune de `maya-research/maya1`, lo que sugiere que hereda la arquitectura del modelo base, pero no se especifica si se trata de un transformer autoregresivo puro, un modelo híbrido con códec de audio o un sistema de dos etapas (LLM + vocoder). Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

Las etiquetas del repositorio indican que el entrenamiento se centró en acentos específicos (africano-inglés y sur-americano-inglés) y en síntesis de voz para telefonía de banda estrecha (`telephony`, `narrowband`, `nb-tts`). Esto implica un ajuste fino orientado a dominios de audio de baja frecuencia de muestreo y a variedades dialectales concretas, aunque no se publican los detalles del corpus utilizado ni las métricas de evaluación del fine-tuning.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Generación de habla con acentos específicos: africano-inglés y sur-americano-inglés.
- Optimizado para audio de banda estrecha (narrowband), adecuado para canales telefónicos.
- Soporte de salida de voz sintética para aplicaciones de telefonía (telephony TTS).
- Capacidades multilingües: limitadas al inglés (`en`); no se declaran otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo TTS, no un LLM conversacional).
- Modo de razonamiento (thinking mode), visión o audio de entrada: no disponible.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo genera voz sintética en banda estrecha (8 kHz) para IVR y sistemas de respuesta de voz interactiva, donde la inteligibilidad en canales telefónicos es prioritaria frente a la fidelidad de estudio.
- Sistemas de voz para mercados con acentos específicos: permite desplegar voces con acento africano-inglés o sur-americano-inglés en aplicaciones dirigidas a esas comunidades, mejorando la percepción de cercanía frente a voces genéricas.
- Agentes conversacionales por voz en producción: al ser un TTS de 3,3 mil millones de parámetros, puede integrarse como módulo de salida en pipelines de agentes de voz (ASR + LLM + TTS) para generar respuestas habladas en tiempo real.
- Audiolibros y contenido narrado con acentos dialectales: útil para editoriales o plataformas que necesitan voces con variedades del inglés poco representadas en los modelos TTS comerciales.
- Accesibilidad y lectura de texto en aplicaciones: conversión de notificaciones, mensajes o contenido web a voz para usuarios con discapacidad visual, con la ventaja de disponer de acentos alternativos.
- Generación de datasets sintéticos de voz: el modelo puede producir audio etiquetado con acentos concretos para entrenar o evaluar sistemas de reconocimiento de voz (ASR) en dominios telefónicos.
- Pruebas de concepto en telefonía VoIP: integración en centralitas o plataformas de telefonía para validar flujos de voz antes de invertir en voces comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,3 mil millones de parámetros en precisión completa (fp32) se requerirían aproximadamente 13,2 GB; en fp16/bf16, unos 6,6 GB; en cuantización de 8 bits, alrededor de 3,3 GB; en 4 bits, aproximadamente 1,7 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: para fp16/bf16 se recomienda una GPU con al menos 8 GB de VRAM (RTX 3070/4060 o superior); para fp32, una GPU de 16 GB o más (RTX 4080/4090, A10, L4). En entornos de servidor, A100 o H100 permiten mayor throughput y concurrencia.
- Cabe en GPU de consumo: sí, en cuantización de 8 o 4 bits cabe en GPUs consumer de 4-8 GB (RTX 3060, RTX 4060, etc.), siempre que el runtime soporte el formato de cuantización.
- Opciones de despliegue: no se especifican en la información disponible. Al estar en formato safetensors y etiquetado como `llama`, es plausible su uso con frameworks de inferencia estándar (vLLM, TGI, llama.cpp si se convierte a GGUF), pero no hay confirmación oficial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos TTS comparables en la documentación proporcionada para elaborar una comparativa rigurosa. El modelo base `maya-research/maya1` sería el comparable más directo, pero no se han facilitado sus especificaciones ni métricas. Otros sistemas TTS open source del mismo orden de magnitud (por ejemplo, modelos de la familia XTTS o Bark) no aparecen en la información disponible, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está especializado en dos acentos concretos del inglés; puede presentar sesgos de pronunciación o prosodia fuera de esas variedades.
- Riesgo de alucinación: en TTS, el riesgo se traduce en artefactos de audio, pronunciaciones incorrectas o prosodia anómala, especialmente con texto fuera de dominio o en idiomas distintos del inglés.
- Limitaciones de contexto o idioma: solo soporta inglés (`en`); no se declara soporte multilingüe. La longitud máxima de texto de entrada no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Caveats para producción: no hay benchmarks públicos ni documentación de arquitectura; el modelo tiene pocas descargas (101) y likes (28), lo que indica una validación comunitaria limitada. Se recomienda evaluar la calidad de audio y la inteligibilidad en el dominio objetivo antes de desplegarlo.
- Al ser un fine-tune de `maya-research/maya1`, las limitaciones del modelo base (no documentadas aquí) probablemente se hereden.

## Enlaces

- Hugging Face: https://huggingface.co/destined/hurston-1
- Modelo base: https://huggingface.co/maya-research/maya1
