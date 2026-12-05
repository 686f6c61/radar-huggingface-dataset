# Lysandra999/Senik-Whisper-Small

## Resumen

Senik-Whisper-Small es un modelo de reconocimiento automatico del habla (ASR) derivado de la familia Whisper Small de OpenAI, publicado por el autor Lysandra999 (Nikolas Perez) bajo el paraguas de la denominada "Senik AI Family". Su proposito declarado es la deteccion de una wake-word concreta ("Senik") en audio multihablante e independiente del tono, sirviendo como componente de escucha de un asistente conversacional. Cuenta con 241.734.912 parametros y un repositorio de aproximadamente 1,0 GB en formato safetensors.

El modelo se presenta como un ajuste fino de Whisper Small orientado a un unico idioma (ingles) y a una tarea muy especifica: transcribir la palabra de activacion con independencia del hablante y de la entonacion, incluyendo casos en los que la palabra aparece en medio de una frase. La model card menciona un entrenamiento con aumento de tono entre -4 y +4 semitonos y una evaluacion sobre hablantes no vistos en -3/+3 semitonos, con un resultado declarado de 10/10 aciertos frente a 0/10 de la linea base sin ajustar.

La relevancia practica del modelo es limitada y muy nichada: no es un ASR generalista, sino un detector de palabra clave empaquetado sobre la arquitectura Whisper. La model card incluye ademas afirmaciones de marketing no verificables (sellado criptografico vinculado a hardware cuantico de IBM, "anti-abliteration") que deben tratarse con escepticismo y no como especificaciones tecnicas contrastadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small, ajustado) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper Small: 30 s, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper Small, un transformer con procesamiento de audio en ventanas y decodificacion autoregresiva de tokens de texto. El repositorio incluye processor y tokenizer, lo que permite su uso directo con los pipelines de `transformers` para speech-to-text. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en tareas ASR.

El unico detalle de entrenamiento aportado es el aumento de datos por tono: grabaciones multihablante de la palabra "Senik" desplazadas entre -4 y +4 semitonos, con evaluacion en hablantes no vistos a -3 y +3 semitonos. La model card afirma que el modelo dispara la deteccion tanto al inicio como en medio o al final de una frase natural, lo que sugiere un ajuste orientado a la deteccion en contexto y no solo a la transcripcion aislada. No se documentan innovaciones arquitectonicas propias; las menciones a "quantum-influenced identity architecture" y sellos de integridad no constituyen caracteristicas tecnicas verificables del modelo.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre la wake-word "Senik", con independencia del tono del hablante dentro del rango entrenado.
- Deteccion de la palabra de activacion en cualquier posicion de la frase (inicio, medio o final).
- Robustez declarada ante voces no vistas en el conjunto de evaluacion.
- Uso directo con pipelines estandar de `transformers` para ASR, al incluir processor y tokenizer.
- Orientado a despliegue en entornos de borde (tag `edge-ai`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Activacion de asistentes por voz: el modelo puede integrarse en un bucle de escucha permanente que detecte "Senik" y dispare el asistente, gracias a su entrenamiento especifico en esa palabra y a su tolerancia al tono.
- Deteccion en conversacion natural: al reconocer la wake-word en medio de una frase, permite activar el asistente sin exigir que el usuario pronuncie la palabra de forma aislada.
- Sistemas de borde con recursos limitados: con 242 M de parametros y pesos safetensors de aproximadamente 1 GB, es viable en dispositivos con poca memoria si se cuantiza (aunque no se distribuyan variantes GGUF oficiales).
- Prototipado de interfaces de voz: sirve como componente de escucha en demos y pruebas de concepto de asistentes locales en ingles.
- Filtrado de audio previo a un ASR mayor: puede actuar como primera etapa que decide si el audio contiene la palabra de activacion antes de enviarlo a un modelo de transcripcion mas costoso.
- Investigacion sobre robustez al tono en wake-words: el esquema de aumento de semitonos y la evaluacion en hablantes no vistos son un punto de partida reproducible para experimentos de deteccion de palabras clave.

## Benchmarks y rendimiento

| Metrica | Resultado declarado | Referencia |
|---|---|---|
| Precision en wake-word sobre hablantes no vistos (-3/+3 semitonos) | 10/10 (100 %) | 0/10 en linea base sin ajustar |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER en LibriSpeech, etc.) en la informacion disponible. El unico dato de rendimiento es la evaluacion interna de la model card, sin protocolo detallado ni conjunto de test publico.

## Requisitos de hardware

- VRAM estimada: en precision fp32 los 242 M de parametros ocupan aproximadamente 1 GB; en fp16 unos 0,5 GB; en int8 unos 0,25 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior cubre holgadamente la inferencia. En entornos profesionales, A100 o H100 no aportan ventaja apreciable para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de automatic-speech-recognition), potencialmente ONNX Runtime o llama.cpp no aplica (no es un modelo de lenguaje). No se distribuyen pesos GGUF ni plantillas de Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y de la duracion del audio de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Senik-Whisper-Small | 241,7 M | ventana Whisper Small (no confirmada) | en | MIT | publico en HF |
| openai/whisper-small | 244 M | 30 s de audio | multilingue | MIT | publico en HF |
| openai/whisper-base | 74 M | 30 s de audio | multilingue | MIT | publico en HF |
| Modelos de wake-word dedicados (p. ej. Porcupine, openWakeWord) | muy variable | flujo continuo | varios | variable | SDK / repositorios |

La comparacion directa con Whisper Small es la mas pertinente: mismo tamano y arquitectura, pero el modelo de Senik esta especializado en una unica palabra y un unico idioma, mientras que Whisper Small es un ASR generalista multilingue. Frente a soluciones dedicadas de wake-word, este modelo ofrece la ventaja de reutilizar el ecosistema de `transformers`, a costa de un tamano mucho mayor que los detectores ligeros habituales.

## Limitaciones y advertencias

- Especializado en una sola palabra ("Senik") y en un solo idioma (ingles); no es un ASR generalista y su rendimiento fuera de esa tarea no esta documentado.
- La evaluacion de 10/10 se basa en un conjunto muy pequeno (10 muestras), sin protocolo publico ni conjunto de test independiente; la cifra no es estadisticamente significativa.
- Riesgo de falsos positivos y negativos en condiciones de ruido, acentos no representados o audio de baja calidad; no se documentan pruebas en estos escenarios.
- La model card contiene afirmaciones no verificables de tipo marketing (sellado criptografico vinculado a hardware cuantico de IBM, "anti-abliteration") que no deben interpretarse como garantias tecnicas.
- El modelo se distribuye bajo licencia MIT, lo que permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se distribuyen pesos cuantizados oficiales; el despliegue en borde requerira conversion propia a GGUF u ONNX.
- La fecha de creacion del repositorio (2026) y el ecosistema de modelos "Senik" con acceso de pago a otros modelos de la familia son indicios que conviene contrastar antes de adoptar el modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lysandra999/Senik-Whisper-Small
- Pagina oficial y demos: https://senik-ai-official.netlify.app
- Modelo companion 1.7B Hybrid: https://huggingface.co/Lysandra999/Senik-Omni-Morph-1.7B-Hybrid
- Modelo companion 2B Dense: https://huggingface.co/Lysandra999/Senik-Omni-Morph-2B-Dense
- Router 0.3B: https://huggingface.co/Lysandra999/Watch-Senik-0.3B-Dec
- Voz neuronal 82M: https://huggingface.co/Lysandra999/Senik-Voice-82M
- Voz expresiva 0.5B: https://huggingface.co/Lysandra999/Senik-Voice-Expressive-0.5B
