# 4-alokk/maya-go-macos

## Resumen

maya-go-macos es un paquete de pesos del modelo Maya 2 Native, un sistema de text-to-speech (TTS) para lenguas indicas e ingles desarrollado por maya-research y redistribuido por el usuario 4-alokk. El modelo resuelve la sintesis de voz en 12 idiomas (once lenguas indicas mas ingles) con 20 voces predefinidas y salida a 24 kHz. Su relevancia actual radica en que es una de las pocas alternativas abiertas de TTS multilingue para el subcontinente indio, un nicho tradicionalmente dominado por servicios propietarios.

Tecnicamente, el paquete se distribuye exclusivamente en formato MLX para macOS sobre Apple Silicon (Metal), lo que lo limita a ese ecosistema. El backbone es un transformer de aproximadamente 2.500 millones de parametros (2.502.398.656 segun los safetensors) con tokenizer Qwen3, acoplado al codec de audio Mimi de Kyutai. Los pesos originales estan en bfloat16 y el servidor Go de Adsorp los cuantiza a 8 bits en carga, con una variante pre-cuantizada a 6 bits incluida en el repositorio.

El modelo no es un LLM conversacional sino un generador de audio condicionado por texto, con priorizadores de duracion y de frames de texto para las guardas de parada. La licencia Apache 2.0 del modelo convive con la CC-BY-4.0 del codec Mimi, lo que exige atribucion. El repositorio ocupa 10,3 GB y acumula 133 descargas desde su publicacion en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone con tokenizer Qwen3) + codec de audio Mimi (Kyutai) |
| Parametros totales | 2.502.398.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (original), 8 bits (en carga), 6 bits (pre-cuantizado, grupo 64), 4 bits (experimental, obsoleto) |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 (modelo); CC-BY-4.0 (codec Mimi) |
| Formato de pesos | safetensors (MLX), index JSON, config JSON, manifest JSON |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces integradas | 20 voces con nombre en voices.json |
| Tamano del repositorio | 10,3 GB |
| Memoria unificada requerida | ~7 GB a 8 bits; menos a 6 bits |
| Plataforma | macOS Apple Silicon exclusivamente (MLX / Metal) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer de 2.500 millones de parametros con tokenizer Qwen3 y el codec neuronal Mimi de Kyutai para la decodificacion de audio a 24 kHz. El modelo base es maya-research/maya2-native, del que este repositorio es un fine-tune redistribuido sin modificaciones en los pesos originales. El paquete incluye dos priorizadores auxiliares, duration_prior.json y text_frames_prior.json, que alimentan las guardas de parada del servidor de inferencia para controlar la longitud generada.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del backbone mas alla de la integracion con Mimi. La model card unicamente documenta la disposicion de ficheros para el servidor Go de Adsorp, la cuantizacion a 8 y 6 bits y la ausencia del codificador de hablante ECAPA, por lo que la clonacion de voz no esta soportada en este paquete.

## Capacidades

- Sintesis de voz (text-to-speech) en 12 idiomas: assames, bengali, ingles, gujarati, hindi, kannada, malayalam, marati, oriya, punyabi, tamil y telugu.
- 20 voces predefinidas con nombre, seleccionables desde voices.json.
- Salida de audio a 24 kHz mediante el codec Mimi.
- Control de duracion mediante priorizadores (duration_prior y text_frames_prior) y guardas de parada.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal.
- Cuantizacion en carga a 8 bits y variante pre-cuantizada a 6 bits para reducir memoria y latencia.
- No soporta clonacion de voz (el codificador ECAPA no esta incluido).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje conversacional.
- No soporta vision ni audio de entrada; es un modelo texto-a-voz unidireccional.

## Casos de uso

- Audiolibros y narracion en lenguas indicas: el modelo permite generar narraciones en hindi, tamil, telugu y el resto de idiomas soportados con 20 voces distintas, adecuado para editoriales que necesiten producir contenido en varios idiomas del subcontinente sin depender de servicios cloud propietarios.
- Accesibilidad en aplicaciones macOS: integracion en apps nativas de Apple Silicon para lectura de pantalla y asistencia por voz a usuarios con discapacidad visual, aprovechando la ejecucion local en Metal y los ~7 GB de memoria unificada a 8 bits.
- Asistentes de voz para atencion al cliente en India: despliegue en servidores Go sobre Mac Studio o Mac mini con Apple Silicon para generar respuestas habladas en el idioma del usuario, con la ventaja de que los datos no salen del dispositivo.
- Localizacion de contenido audiovisual: doblaje de videos educativos o corporativos a las once lenguas indicas soportadas, usando las 20 voces para mantener consistencia de narrador entre episodios.
- Prototipado de interfaces conversacionales: investigadores que necesiten un TTS multilingue local para pruebas de usabilidad en macOS, sin coste por caracter y con control total sobre el modelo.
- Generacion de avisos y notificaciones habladas: sistemas de megafonia o apps de mensajeria que conviertan texto en audio en tiempo real en el dispositivo, beneficiandose de la cuantizacion a 6 bits para reducir latencia y huella de memoria.
- Investigacion en TTS para lenguas de bajos recursos: punto de partida para fine-tuning en variedades dialectales del hindi, bengali o marati, dado que los pesos estan en safetensors y la licencia Apache 2.0 permite modificacion y redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: aproximadamente 7 GB a 8 bits; menos a 6 bits, con mayor velocidad segun la model card.
- Plataforma: exclusivamente macOS sobre Apple Silicon (MLX / Metal). No funciona en Windows, Linux ni Macs con Intel.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No aplica a A100, H100 ni RTX 4090, que no ejecutan MLX de forma nativa.
- Cabe en equipos consumer Apple Silicon con al menos 8 GB de memoria unificada, aunque 16 GB o mas es recomendable para margen del sistema.
- Opciones de despliegue: servidor Go de Adsorp con soporte MLX; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a MLX ni a TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que la variante de 6 bits es mas rapida que la de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|---|
| maya-go-macos (Maya 2 Native) | 2,5 B | 12 (indic + en) | no disponible | Apache 2.0 | macOS Apple Silicon (MLX) | Hugging Face, 133 descargas |
| Maya 2 Native (upstream) | 2,5 B | 12 (indic + en) | no disponible | Apache 2.0 | Multiples (pesos originales) | Hugging Face, maya-research |
| Coqui XTTS v2 | ~0,8 B | 17 (multilingue) | no disponible | Coqui Public Model License | Multiples (PyTorch) | Hugging Face, muy extendido |
| Meta MMS-TTS | ~0,3 B por idioma | 1100+ | no disponible | CC-BY-NC 4.0 | Multiples (PyTorch) | Hugging Face |

La comparativa se limita a modelos de TTS multilingue con pesos abiertos; no se dispone de datos de benchmarks que permitan comparar calidad de sintesis entre ellos. Maya 2 Native destaca por su cobertura especifica de lenguas indicas y por su licencia Apache 2.0 permisiva, frente a la restriccion no comercial de MMS-TTS y la licencia especifica de Coqui.

## Limitaciones y advertencias

- Plataforma restringida: solo funciona en macOS sobre Apple Silicon con MLX; no es desplegable en Linux, Windows ni servidores con GPU NVIDIA, lo que limita su uso en produccion cloud convencional.
- Sin clonacion de voz: el codificador de hablante ECAPA no esta incluido, por lo que solo se pueden usar las 20 voces predefinidas.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en palabras poco frecuentes o en mezclas de idiomas.
- Cobertura limitada a 12 idiomas: no soporta otras lenguas, y dentro de las indicas puede haber variacion dialectal no cubierta.
- Dependencia del servidor Go de Adsorp: el paquete esta estructurado para ese servidor concreto (manifest.json, grupos full y q6), lo que complica su uso con otros frameworks.
- Cuantizacion a 4 bits desaconsejada: la model card indica que la variante q4 experimental producia calidad de voz claramente peor y ya no se usa.
- Atribucion obligatoria del codec Mimi bajo CC-BY-4.0, ademas de la licencia Apache 2.0 del modelo; es necesario revisar NOTICE.md y LICENSE antes de redistribuir.
- Fecha de creacion futura (2026-11-03) en los metadatos de Hugging Face, lo que puede indicar un error de marcado temporal o un repositorio de prueba; conviene verificar la procedencia antes de usarlo en produccion.
- Sin datos publicados de benchmarks, latencia ni throughput, lo que impide evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4-alokk/maya-go-macos
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Codec Mimi (Kyutai): https://huggingface.co/kyutai/mimi
