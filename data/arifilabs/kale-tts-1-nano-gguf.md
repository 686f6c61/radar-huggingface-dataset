# ArifiLabs/Kale-TTS-1-Nano-GGUF

## Resumen

Kale-TTS-1-Nano (GGUF) es una cuantización en formato GGUF del modelo de síntesis de voz neuronal Kale-TTS-1-Nano, desarrollado originalmente por Kale Computer y empaquetado por ArifiLabs para su uso con el runtime C++ `llama-voice.cpp`. Se trata de un modelo TTS en inglés de tamaño ultrarreducido (16,26 millones de parámetros, 22,6 MiB en disco) que sintetiza voz a 24 kHz sobre CPU pura, sin necesidad de GPU ni de dependencias de Python o Node.js.

El valor diferencial de esta versión GGUF es la consolidación en un único archivo de todos los componentes del pipeline original (pesos neuronales, 10 voces de EE. UU. y Reino Unido, léxicos CMUdict y el módulo de grafema-a-fonema KG2P basado en BiGRU), eliminando ONNX Runtime y los scripts `to_ids.mjs` en Node.js. Según el autor, alcanza 118,5 veces tiempo real en CPU con una paridad de forma de onda de coseno 0,9996 respecto al modelo original.

Es relevante para desarrolladores que necesitan TTS local de baja latencia en entornos sin GPU (edge, Raspberry Pi, servidores CPU-only) y con huella mínima de memoria. Su licencia Apache-2.0 facilita la integración comercial, aunque el runtime propietario de ArifiLabs usa una licencia propia (MITNC-1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal; pipeline con módulo G2P neuronal KG2P (BiGRU) y modelo acústico/vocoder empaquetado en GGUF |
| Parametros totales | 16.259.571 (~16,26 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no maneja contexto textual de LLM) |
| Tipos de cuantizacion | GGUF (archivo único `kale-nano.gguf`, 22,6 MiB); receta de cuantización no detallada |
| Idiomas soportados | Inglés (variantes EE. UU. y Reino Unido) |
| Licencia | Apache-2.0 (pesos); runtime `llama-voice.cpp` bajo MITNC-1.0 |
| Formato de pesos | GGUF |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces incluidas | 10 (EE. UU. y Reino Unido), p. ej. `kenzie` |
| Repositorio | 0,0 GB reportado por el Hub; archivo GGUF de 22,6 MiB |

## Arquitectura y entrenamiento

El modelo original de Kale Computer se distribuye como un grafo ONNX acompañado de scripts G2P en Node.js (`to_ids.mjs`) y tensores de voz separados. La conversión de ArifiLabs integra en un solo GGUF los pesos del modelo acústico, los léxicos CMUdict y el módulo neuronal KG2P (BiGRU) que convierte grafemas en fonemas, de modo que la inferencia no requiere Node.js ni ONNX Runtime. El runtime `llama-voice.cpp` (C++20 sobre ggml) ejecuta el pipeline completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste por RLHF/DPO ni detalles del vocoder o del decodificador acústico. El autor reporta una paridad de forma de onda con el modelo original de coseno 0,9996 y un rendimiento de 118,5 veces tiempo real en CPU pura. El proceso de cuantización concreto (tipo de cuantización GGUF, como Q4/Q8) no está detallado en la información disponible.

## Capacidades

- Síntesis de voz neuronal en inglés a 24 kHz en CPU pura, sin GPU (0 MiB de VRAM).
- 10 voces predefinidas de acento estadounidense y británico (por ejemplo, `kenzie`).
- Conversión grafema-a-fonema neuronal (KG2P con BiGRU) y léxicos CMUdict integrados en el GGUF.
- Inferencia autocontenida en un único archivo de 22,6 MiB, sin Python ni Node.js.
- Rendimiento reportado de 118,5 veces tiempo real en CPU.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento (es un modelo TTS puro).
- Capacidad multilingüe limitada al inglés (variantes EE. UU. y Reino Unido).

## Casos de uso

- Síntesis de voz en dispositivos edge sin GPU: el modelo cabe en 22,6 MiB y se ejecuta en CPU a 118,5 veces tiempo real, lo que permite generar locuciones en Raspberry Pi, routers o dispositivos IoT con presupuesto de memoria muy ajustado.
- Asistentes de voz locales en escritorio: integración con `llama-voice-cli` para convertir respuestas de texto en audio en tiempo real sin enviar datos a la nube, útil en aplicaciones de privacidad.
- Lectura de notificaciones y accesibilidad: generación de avisos hablados en inglés para sistemas operativos o aplicaciones de lectura de pantalla donde el coste de un TTS en la nube es prohibitivo.
- Prototipado rápido de interfaces conversacionales: al requerir solo dos comandos y ningún entorno Python, permite validar flujos de voz en demos y pruebas de concepto en minutos.
- Generación de audio para contenido en inglés: locuciones para vídeos, tutoriales o audiolibros de bajo coste donde la calidad no requiere modelos de mayor tamaño como Kokoro-82M.
- Pipelines de CI/CD y pruebas automatizadas: el binario C++ y el archivo GGUF único facilitan incluir síntesis de voz determinista en tests de integración sin dependencias pesadas.
- Servidores CPU-only con alta concurrencia: al no consumir VRAM y ser muy rápido en CPU, puede atender múltiples peticiones de TTS en paralelo en infraestructura sin aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD) en la información disponible. Los únicos datos de rendimiento reportados por el autor son:

| Metrica | Valor |
|---|---|
| Velocidad en CPU | 118,5x tiempo real |
| Paridad de forma de onda (coseno) vs. original | 0,9996 |
| VRAM requerida | 0 MiB (CPU pura) |
| Tamano del archivo GGUF | 22,6 MiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecución en CPU pura).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU x86-64 o ARM.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo es de 22,6 MiB.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20/ggml, CLI `llama-voice-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 118,5 veces tiempo real en CPU según el autor; latencia absoluta y throughput por núcleo no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kale-TTS-1-Nano (GGUF) | ~16,26 M | Inglés (EE. UU./RU) | No aplica | Apache-2.0 | GGUF | 22,6 MiB, 118,5x RT en CPU, 10 voces |
| Kokoro-82M (GGUF) | ~82 M | 9 idiomas | No aplica | Apache-2.0 | GGUF | Mayor riqueza vocal y cobertura multilingüe; mas pesado |
| Kale-TTS-1-Nano original | ~16,26 M | Inglés | No aplica | Apache-2.0 | ONNX + scripts Node.js | Requiere Node.js y ONNX Runtime; no autocontenido |

El propio autor recomienda Kale-TTS-1-Nano-GGUF cuando se prioriza el menor tamaño (22,6 MiB) y la máxima velocidad en CPU pura, y Kokoro-82M-GGUF cuando se necesita mayor riqueza vocal y cobertura de 9 idiomas.

## Limitaciones y advertencias

- Solo soporta inglés (variantes EE. UU. y Reino Unido); no hay soporte multilingüe.
- Es un modelo TTS puro: no realiza razonamiento, generación de texto, tool calling ni tareas de agente.
- No se han publicado métricas subjetivas de calidad (MOS) ni de inteligibilidad (WER); la calidad percibida no está verificada de forma independiente.
- El runtime `llama-voice.cpp` está bajo licencia MITNC-1.0 (MIT con exclusión para Anthropic/Claude), lo que puede requerir revisión de compliance en empresas; los pesos mantienen Apache-2.0.
- La receta de cuantización GGUF no está detallada, por lo que la pérdida de calidad respecto al modelo original no es cuantificable más allá de la paridad de forma de onda reportada.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí puede haber errores de pronunciación en palabras fuera del léxico CMUdict.
- El número de descargas (285) y likes (0) indica una adopción muy temprana; la madurez del ecosistema y del soporte comunitario es limitada.
- La fecha de creación en el Hub (2026-12-17) es posterior a la fecha actual conocida; verificar la autenticidad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kale-TTS-1-Nano-GGUF
- Modelo base original: https://huggingface.co/KaleComputer/kale-tts-1-nano
- Runtime `llama-voice.cpp`: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección de voces GGUF de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
