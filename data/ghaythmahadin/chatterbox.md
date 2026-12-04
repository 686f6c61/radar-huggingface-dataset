# GhaythMahadin/chatterbox

## Resumen

Chatterbox es una familia de modelos de síntesis de voz (text-to-speech) de código abierto desarrollada por Resemble AI. El repositorio `GhaythMahadin/chatterbox` redistribuye la versión Multilingual V3, un modelo de 0,5B parámetros con backbone Llama que soporta 23 idiomas y clonación de voz zero-shot. Resuelve el problema de generar habla natural y expresiva con control fino sobre la emoción sin depender de APIs propietarias, y resulta relevante porque ofrece una alternativa MIT a sistemas cerrados como ElevenLabs con calidad competitiva en evaluaciones ciegas.

La versión V3 mantiene el tamaño de 0,5B de las versiones anteriores pero mejora la similitud del hablante entre idiomas, reduce las alucinaciones (continuaciones no deseadas, repeticiones y habla fuera de guion) y produce habla conversacional más natural. Incluye además un Single Language Pack con finetunes dedicados para chino, español latinoamericano, portugués brasileño, español de España, portugués de Portugal e hindi.

El modelo está entrenado sobre 0,5 millones de horas de datos limpiados, incorpora marcas de agua en las salidas y expone controles únicos de exageración emocional e intensidad. El repositorio ocupa 13,9 GB, lo que sugiere la presencia de múltiples checkpoints o pesos en varios formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Llama (0,5B), inferencia guiada por alineamiento |
| Parametros totales | 500M (0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 23: arabe, danes, aleman, griego, ingles, espanol, finlandes, frances, hebreo, hindi, italiano, japones, coreano, malayo, neerlandes, noruego, polaco, portugues, ruso, sueco, suajili, turco, chino |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 13,9 GB; la libreria declarada es `chatterbox`) |

## Arquitectura y entrenamiento

Chatterbox se construye sobre un backbone Llama de 0,5B parámetros adaptado a la generación de habla. La inferencia está guiada por alineamiento ("alignment-informed inference"), un mecanismo que aporta estabilidad en la generación y reduce derivas como repeticiones o continuaciones fuera de prompt. El modelo se entrenó sobre 0,5 millones de horas de datos limpiados, una cifra considerable para un modelo de este tamaño.

La familia incluye controles específicos de exageración emocional e intensidad, junto con parámetros de classifier-free guidance (CFG) que permiten ajustar la expresividad y el ritmo. La versión V3 incorpora mejoras en similitud de hablante entre idiomas y estabilidad conversacional. Las salidas se marcan con watermark. No se detalla en la información disponible la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe en 23 idiomas con una única voz clonada.
- Clonación de voz zero-shot a partir de una muestra de referencia.
- Control de exageración emocional e intensidad para habla expresiva o dramática.
- Ajuste de CFG para modificar ritmo y expresividad (valores bajos para hablantes rápidos).
- Conversión de voz mediante script dedicado.
- Generación de habla conversacional natural con menor tasa de alucinación en V3.
- Preservación de identidad de hablante y acento entre idiomas.
- Salidas con marca de agua integrada.
- No se documenta soporte de tool calling ni razonamiento multi-paso (no aplica a TTS).

## Casos de uso

- Localización de contenidos: doblar un mismo vídeo o curso a los 23 idiomas manteniendo la voz del presentador original gracias a la clonación cross-lingüe y a la mejora de similitud de hablante de V3.
- Agentes de voz en atención al cliente: generar respuestas habladas en tiempo real con un modelo de 0,5B que puede desplegarse en infraestructura propia y evitar costes por token de APIs cerradas.
- Audiolibros y narración: usar el control de exageración para dar matices dramáticos o neutros según el pasaje, con CFG ajustable para ritmos de lectura distintos.
- Videojuegos y personajes: crear voces de NPC con variaciones emocionales controladas mediante el parámetro de exageración, sin depender de grabaciones adicionales.
- Accesibilidad: convertir texto a voz con voces personalizadas para usuarios que necesiten mantener su propia identidad vocal en lectores de pantalla.
- Creación de contenido para redes: generar memes, clips y narraciones con voz clonada y control de intensidad, usando el Single Language Pack para acentos regionales específicos (español de España, portugués de Portugal).
- Prototipado de asistentes conversacionales: integrar el modelo en pipelines de agentes donde se requiera baja latencia y licencia permisiva para modificar y redistribuir.

## Benchmarks y rendimiento

La model card afirma que Chatterbox supera a ElevenLabs en evaluaciones side-by-side (referencia a podonos.com) y que es "SoTA zero-shot English TTS", pero no se proporcionan cifras numéricas de benchmarks en la información disponible.

| Benchmark | Resultado |
|---|---|
| MMLU, HumanEval, GSM8K | no aplica (modelo TTS) |
| Evaluación side-by-side vs ElevenLabs | preferido según la model card (sin cifras) |
| MOS u otras métricas objetivas | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 0,5B parámetros es plausible que quepa en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del modelo sugiere que sí, pero falta dato oficial.
- Opciones de despliegue: la librería declarada es `chatterbox`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible para la versión open source; Resemble AI cita latencia inferior a 200 ms para su servicio propietario, no para el modelo local.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Chatterbox Multilingual V3 | 0,5B | 23 | MIT | Clonación zero-shot, control de exageración, watermark |
| ElevenLabs (propietario) | no disponible | múltiples | propietaria | Referencia de calidad; Chatterbox afirma superarlo en side-by-side |
| Otros TTS open source (p. ej. XTTS, Bark) | no disponible | variable | variable | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- Riesgo de alucinación de habla: aunque V3 lo reduce, pueden aparecer continuaciones, repeticiones o habla fuera de prompt en entradas atípicas.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse con 0,5M horas de datos puede heredar sesgos de acento, género y registro del corpus.
- Cobertura idiomática desigual: los 23 idiomas no tienen por qué rendir igual; el Single Language Pack existe precisamente para reforzar idiomas prioritarios.
- Licencia MIT: permite uso comercial, pero el watermark de las salidas y las implicaciones éticas de la clonación de voz deben gestionarse con consentimiento explícito.
- Clonación de voz: riesgo de suplantación; conviene implementar controles de consentimiento y detección de deepfakes en producción.
- Datos técnicos incompletos: no se publican contexto, cuantizaciones ni formatos de pesos, lo que dificulta planificar el despliegue.
- Repositorio redistribuido por un tercero (`GhaythMahadin`) con 0 descargas y 0 likes; conviene verificar la integridad frente a los repositorios oficiales de Resemble AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GhaythMahadin/chatterbox
- Página de demos: https://resemble-ai.github.io/chatterbox_demopage/
- Space de Chatterbox: https://huggingface.co/spaces/ResembleAI/Chatterbox
- Space de Multilingual V3: https://huggingface.co/spaces/ResembleAI/Chatterbox-Multilingual-TTS-V3
- Evaluación en Podonos: https://podonos.com/resembleai/chatterbox
- Resemble AI: https://resemble.ai
