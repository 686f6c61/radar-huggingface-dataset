# diwass/nepali-english-codemixed-vits

## Resumen

El modelo `diwass/nepali-english-codemixed-vits` es un sistema de síntesis de voz (text-to-speech) para nepalí con mezcla de inglés, el fenómeno conocido como code-mixing o code-switching, que refleja el habla cotidiana de muchos hablantes nepalíes. Lo desarrollan Diwas Shrestha, Aagav Ojha y Aabartan Man Karmacharya como proyecto de fin de semestre en el Pulchowk Campus del Institute of Engineering de la Tribhuvan University, bajo la supervisión del profesor Sanjivan Satyal. Se basa en la arquitectura VITS y se obtiene mediante un ajuste fino en dos etapas a partir del checkpoint `Dragneel/nepali-vits-tts`.

La innovación principal es metodológica: el modelo solo lee Devanagari, de modo que el inglés se representa transliterado a ese alfabeto, lo que permite compartir un único script y un único modelo para ambos idiomas. No se usaron grabaciones code-mixed para el entrenamiento, únicamente datos monolingües de nepalí (OpenSLR 43) e inglés (LJSpeech), más 1,39 horas de grabaciones propias de un hablante bilingüe para fijar la voz final. El resultado es una voz masculina única que pronuncia inglés con acento nepalí.

Es relevante para la comunidad de investigación en TTS de bajos recursos porque demuestra que es posible obtener síntesis bilingüe code-mixed sin corpus paralelos code-mixed, liberando además ambos checkpoints intermedios y el código de entrenamiento completo. El repositorio ocupa 1,2 GB e incluye pesos en PyTorch y exportaciones ONNX para inferencia en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), fine-tuning en dos etapas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos completos en `.pth` y exportaciones ONNX) |
| Idiomas soportados | nepalí (ne) e inglés (en), ambos escritos en Devanagari |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch `.pth` (`model.pth`, `model_stage1.pth`) y ONNX (`model.onnx`, `model_stage1.onnx`) |
| Frecuencia de muestreo de salida | 22.050 Hz mono |
| Modelo base | Dragneel/nepali-vits-tts (checkpoint G_211000) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

VITS es un modelo end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo, todo entrenado con pérdida adversarial más pérdida de reconstrucción espectrograma y duración. El ajuste se realizó en dos etapas sobre el checkpoint base `Dragneel/nepali-vits-tts`: la etapa 1 parte de ese modelo y entrena con LJSpeech (13.100 clips en inglés transliterados a Devanagari) más OpenSLR 43 (2.064 clips en nepalí, repetidos tres veces), con el objetivo de aprender la pronunciación inglesa sin olvidar el nepalí. La etapa 2 parte del modelo de la etapa 1 y se entrena con 1.122 grabaciones propias de un único hablante bilingüe (800 en nepalí y 322 en inglés, aproximadamente 1,39 horas), congelando el codificador de texto para preservar la pronunciación bilingüe aprendida y adaptar el decodificador a la voz objetivo.

La decisión técnica clave es la transliteración del inglés a Devanagari, siguiendo el trabajo de Joshi y Garera (2023) para hindi-inglés, de forma que un solo vocabulario y un solo modelo cubren ambos idiomas sin necesidad de datos code-mixed. El diccionario de transliteración se construyó con AI4Bharat IndicXlit. El repositorio incluye los checkpoints del generador y del discriminador de ambas etapas, el código de entrenamiento y una configuración lista para reutilizar, lo que permite adaptar el modelo a nuevas voces partiendo de la etapa 1 o seguir refinando la voz actual desde la etapa 2.

## Capacidades

- Síntesis de voz en nepalí con inserción de términos y cláusulas en inglés, ambos representados en Devanagari.
- Lectura de texto escrito íntegramente en Devanagari, incluidas palabras inglesas transliteradas (por ejemplo, मिटिङ, डक्टर, फोन).
- Conversión automática de palabras inglesas comunes escritas en alfabeto latino mediante un diccionario de palabras; las palabras no reconocidas se notifican para que el usuario las reescriba en Devanagari.
- Voz masculina única, sin control de emoción, estilo ni prosodia más allá de la puntuación.
- Inferencia en CPU sin necesidad de la extensión `monotonic_align` utilizada en entrenamiento.
- Exportación ONNX para inferencia en navegador mediante ONNX Runtime Web.
- Entrenamiento adicional posible: se liberan generador, discriminador, código y configuración para ajuste fino.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de noticias y artículos nepaleses con terminología técnica en inglés: el modelo pronuncia de forma natural anglicismos frecuentes en prensa (tecnología, economía, deportes) sin cambiar de motor, gracias a la representación unificada en Devanagari.
- Asistentes de voz para atención al ciudadano en Nepal: permite sintetizar respuestas que mezclan frases administrativas en nepalí con términos legales o técnicos en inglés, un patrón habitual en el habla real.
- Accesibilidad para personas con discapacidad visual: lectura de contenidos digitales que combinan ambos idiomas, con la ventaja de ejecutarse en CPU y poder integrarse en dispositivos de bajo coste.
- Investigación en TTS de bajos recursos: los dos checkpoints liberados permiten estudiar el efecto de cada etapa de entrenamiento y reproducir el método de transliteración para otros pares de idiomas con mezcla de scripts.
- Aprendizaje de idiomas: generación de audio para practicar la pronunciación del inglés con acento nepalí y del nepalí con anglicismos, útil en materiales didácticos locales.
- Prototipado de interfaces conversacionales en navegador: la exportación ONNX permite demostraciones web sin backend, útil para validar productos de voz antes de invertir en infraestructura.
- Doblaje y locución de bajo presupuesto: generación de pistas de voz para vídeos educativos o institucionales donde el texto mezcla nepalí e inglés y no se requiere variedad de voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, MCD ni comparaciones cuantitativas con otros sistemas; únicamente se ofrece una demo pública en Hugging Face Spaces para evaluación subjetiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo declara ejecución en CPU con `torch`, `numpy` y `scipy`, lo que sugiere un consumo moderado, compatible con equipos sin GPU dedicada.
- GPU recomendadas: no disponible; al ser un modelo VITS de tamaño contenido, cualquier GPU consumer reciente debería poder ejecutarlo, pero el autor no especifica modelos concretos.
- Cabe en GPU consumer: sí, según la indicación de que funciona en CPU y se exporta a ONNX para navegador; no se detallan requisitos mínimos de memoria.
- Opciones de despliegue: script `synthesize.py` incluido en el repositorio, exportación ONNX con ONNX Runtime Web para navegador, y el código de entrenamiento de VITS incluido en `training/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto / script | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diwass/nepali-english-codemixed-vits | VITS, fine-tuning en 2 etapas | nepalí e inglés (Devanagari) | TTS, sin ventana de contexto | CC BY-SA 4.0 | Hugging Face, pesos `.pth` y ONNX |
| Dragneel/nepali-vits-tts (modelo base) | VITS | nepalí | TTS monolingüe | MIT | Hugging Face |
| VITS original (Kim, Kong & Son, 2021) | VITS | multilingüe según entrenamiento | TTS genérico | MIT | Repositorio GitHub |
| LJSpeech-based VITS (referencia inglesa) | VITS | inglés | TTS monolingüe | Dominio público (datos) | Múltiples checkpoints comunitarios |

La comparación cuantitativa de rendimiento entre estos sistemas no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la cobertura bilingüe con mezcla de idiomas y la voz única adaptada; frente a VITS original, la especialización en el par nepalí-inglés y el método de transliteración.

## Limitaciones y advertencias

- El conjunto de datos de la voz objetivo es pequeño (aproximadamente 1,39 horas), por lo que palabras poco frecuentes y frases largas pueden sonar toscas.
- El inglés se pronuncia con acento nepalí y la calidad depende de cómo se escriba la palabra en Devanagari; las grafías cercanas a las usadas en entrenamiento funcionan mejor.
- La puntuación afecta a la voz: durante la etapa 1 el punto final se asoció al hablante inglés de entrenamiento, y aunque la etapa 2 usa punto para ambos idiomas, puntuaciones inusuales pueden alterar la salida.
- Una sola voz, sin control de emoción ni estilo.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos en entradas fuera de distribución; no se han publicado evaluaciones objetivas que lo cuantifiquen.
- Sesgos: la voz y el acento están ligados a un único hablante y a los corpus de entrenamiento (OpenSLR 43 y LJSpeech), lo que limita la diversidad de habla y puede introducir sesgos de género y de registro.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que condiciona el uso comercial y la integración en productos propietarios.
- Uso ético: el autor pide explícitamente no usar el modelo para suplantar a personas, crear audio engañoso o presentar la voz generada como una grabación real; la voz pertenece a uno de los autores, que consintió su liberación para investigación y educación.
- No apto para tool calling, agentes, visión ni tareas de razonamiento; es exclusivamente un modelo de síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diwass/nepali-english-codemixed-vits
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/diwass/nepali-english-codemixed-tts
- Modelo base: https://huggingface.co/Dragneel/nepali-vits-tts
- Repositorio VITS original: https://github.com/jaywalnut310/vits
- OpenSLR 43 (datos de TTS en nepalí de Google): https://www.openslr.org/43/
- LJSpeech 1.1: https://keithito.com/LJ-Speech-Dataset/
- AI4Bharat IndicXlit: https://github.com/AI4Bharat/IndicXlit
- Referencia sobre transliteración hindi-inglés (Joshi & Garera, 2023): no disponible el enlace directo en la información proporcionada
- Paper de VITS (Kim, Kong & Son, 2021): no disponible el enlace directo en la información proporcionada
