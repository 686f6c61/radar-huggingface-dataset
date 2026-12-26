# datmt24/pocket-voices

## Resumen
Pocket Voices es una familia de modelos de texto a voz (TTS) de parametros muy reducidos (en torno a 5 M de parametros y 10 a 15 MB por fichero) que se ejecutan en el navegador o en la CPU de un portatil mediante ONNX Runtime. Los desarrolla el usuario datmt24 y siguen una arquitectura ligera con entrada en fonemas y salida de audio mono a 24 kHz, con varias voces por fichero y un modelo independiente por idioma.

El problema que resuelve es la sintesis de voz de baja latencia y footprint minimo en entornos sin GPU y sin servidor, como aplicaciones web cliente con WASM o herramientas de escritorio. Hay variantes para ingles (US), vietnamita (norte), coreano, japones y chino mandarin, con voces masculinas y femeninas, y se publican pesos, manifiestos, front-ends de normalizacion textual y grafema-a-fonema, muestras de audio y evaluaciones.

Es relevante ahora porque permite TTS multi-voz completamente local y offline con licencia Apache-2.0 sobre pesos, sin grabaciones de personas reales: el entrenamiento se hizo con voz sintetica generada por VoxCPM2 (tambien Apache-2.0) a partir de textos de fuentes publicas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | TTS ligera con entrada en fonemas y salida de audio mono a 24 kHz; exportada a ONNX (detalle interno de capas no disponible) |
| Parametros totales | Aproximadamente 5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de sintesis por fragmentos, no un LLM) |
| Tipos de cuantizacion | Exportacion FP16 (`model_fp16.onnx`); no se publican otras cuantizaciones |
| Idiomas soportados | Ingles (EE. UU.), vietnamita (norte), coreano, japones y chino mandarin (un modelo por idioma) |
| Licencia | Apache-2.0 (pesos) |
| Formato de pesos | ONNX (FP16) y checkpoints de PyTorch por idioma |
| Tamano del repositorio | 0,3 GB |
| Frecuencia de muestreo | 24 kHz, mono |
| Voces por modelo | Multi-hablante: masculina y femenina (dos, o tres voces femeninas en vietnamita v0.2 a v0.2.2) |
| Contrato de entrada/salida | Documentado en `docs/ONNX_CONTRACT.md` del repositorio de codigo |

## Arquitectura y entrenamiento
El modelo es de sintesis de voz desde fonemas: antes de la inferencia se aplica un front-end en JavaScript que normaliza el texto y lo convierte a fonemas (grafema-a-fonema), y el modelo ONNX produce audio mono a 24 kHz aparejado a un identificador de voz. Cada fichero `model_fp16.onnx` va acompanado de un `manifest.json` con entradas, voces, tabla de simbolos y frecuencia de muestreo. No se han publicado metricas de numero de tokens ni la composicion detallada del conjunto de entrenamiento mas alla de que los textos provienen de fuentes publicas y las senales de voz fueron generadas por VoxCPM2 (Apache-2.0); no hay grabaciones de personas reales.

Los idiomas tienen calidades muy distintas y el propio autor lo documenta: el japones se entrena con solo unas 1,4 h por voz (calidad inferior), el vietnamita dispone de ficha detallada con versiones y puntuaciones (`vi.md`) y en coreano y chino no hay revision nativa. No se documenta RLHF, DPO ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Sintesis de voz a partir de fonemas con salida de audio mono a 24 kHz.
- Multi-hablante: dos voces (masculina y femenina) por fichero de modelo, con control de voz.
- Inferencia en el navegador con ONNX Runtime y WASM, sin servidor.
- Inferencia en CPU de portatil con ONNX Runtime.
- Front-ends incluidos en el repositorio para normalizacion de texto y grafema-a-fonema en JavaScript.
- Soporte multilingue por modelos separados: ingles, vietnamita, coreano, japones y chino mandarin.
- Indice unico de modelos en `models.json` con idioma, voces y ficheros.
- Ejecucion completamente offline una vez descargados los pesos.

## Casos de uso
- Accesibilidad web sin coste de servidor: la aplicacion renderiza los 10 a 15 MB del modelo ONNX y sintetiza texto del DOM en el navegador mediante WASM, lo que evita enviar contenido del usuario a terceros.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al peso del modelo y el soporte de CPU, se puede integrar en electron o aplicaciones nativas sin GPU.
- Demos y prototipos de agentes conversacionales: permite anadir voz a un chatbot en un hackathon o demo sin cuotas de API de TTS.
- Contenido sintetico etiquetado como IA en entornos cerrados: generacion de locuciones para pruebas de sistemas de reconocimiento de voz o pipelines de datos sinteticos, donde el audio debe declararse como generado.
- Aprendizaje de pronunciacion de vietnamita (norte) fuera de linea: la version vietnamita tiene ficha propia con versiones, puntuaciones y registro de cambios, y varias voces.
- Verificacion y benchmarking de front-ends grafema-a-fonema: los scripts de normalizacion y G2P en JavaScript pueden probarse aisladamente frente a muestras de audio publicadas en `samples/<lang>/`.
- Generacion de audio en dispositivos con recursos muy limitados (Raspberry Pi, navegadores moviles) gracias a un footprint de decenas de megas y una salida de baja complejidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de terceros en la informacion disponible. El autor proporciona controles primarios de inteligibilidad con Whisper en la model card:

| Idioma | Control | Resultado reportado |
|---|---|---|
| Ingles (EE. UU.) | Revision humana de la voz masculina; WER de Whisper en voz femenina | Masculina verificada escuchando; femenina 0 % WER en 10 frases |
| Coreano | CER de Whisper | 0 % (control laxo, sin revision nativa) |
| Chino mandarin | CER de Whisper | Aproximadamente 11 % (control laxo, voces nunca evaluadas) |
| Japones | — | Sin revision nativa; entrenado con大约 1,4 h por voz, menor calidad |
| Vietnamita | Puntuaciones y WER en `vi.md` | Consultar `vi.md` (no se detallan en la model card) |

## Requisitos de hardware
- VRAM: practicamente nula; 10 a 15 MB por modelo en FP16, en torno a 5 M de parametros.
- GPU recomendadas: no hace falta GPU; el objetivo es CPU y navegador. Cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no se publican tiempos.
- Cabida en GPU de consumo: si, innecesaria. Tambien cabe en CPU de portatil, movil y navegador con WASM.
- Opciones de despliegue: ONNX Runtime (nativo o WASM), con los front-ends JavaScript incluidos; el repositorio tambien incluye checkpoints de PyTorch y scripts de entrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Voices (este) | Aprox. 5 M por idioma | No aplica (TTS) | WER 0 % en ingles (10 frases, Whisper), CER 0 % en coreano y aprox. 11 % en chino (controles laxos) | Apache-2.0 | ONNX + PyTorch, Hugging Face y demo web |
| VoxCPM2 | No disponible | No disponible | No disponible | Apache-2.0 | Fuente de los datos sinteticos de entrenamiento |
| Alternativas TTS pequenas en ONNX | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Calidad desigual entre idiomas: japones con solo unas 1,4 h por voz, chino con CER de alrededor de 11 % y ninguna voz juzgada, coreano sin revision nativa. Solo la voz masculina inglesa y el vietnamita tienen revision mas profunda.
- Riesgo de alucinacion o artefactos acusticos propio de modelos TTS pequenos de 5 M de parametros; no hay evaluacion MOS ni revision humana documentada para la mayoria de las voces.
- Entrada limitada a fonemas: el integrador debe incluir el front-end de normalizacion y grafema-a-fonema por idioma o los resultados seran incorrectos.
- La salida es audio sintetico: debe etiquetarse como generado por IA.
- Restricciones de uso de la voz: prohibido su uso para suplantar personas, fraude o desinformacion, segun la model card, aunque los pesos sean Apache-2.0.
- Sin datos publicados de latencia, throughput ni consumo en CPU; el rendimiento real en produccion debe medirse localmente.
- Repositorio con 0 descargas y 0 likes y creado pocos meses antes de la ultima actualizacion: escaso rodaje comunitario y soporte limitado.
- No se documenta cuantizacion INT8 ni versiones GGUF, lo que reduce opciones en pilas de inferencia alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/datmt24/pocket-voices
- Repositorio de codigo y scripts de entrenamiento: https://github.com/datmt/tiny-voca-vi
- Demo web en navegador: https://datmt.github.io/tiny-voca-vi/
- Space de demostracion: https://huggingface.co/spaces/datmt24/tiny-voca-vi
- Ficha completa del vietnamita: `vi.md` dentro del repositorio
- Contrato ONNX de entrada y salida: `docs/ONNX_CONTRACT.md` en el repositorio de codigo
- Indice de modelos: `models.json` en la raiz del repositorio
- Licencias de textos y diccionarios: `THIRD_PARTY_LICENSES.md` y `onnx/en/THIRD_PARTY_LICENSES.md`
