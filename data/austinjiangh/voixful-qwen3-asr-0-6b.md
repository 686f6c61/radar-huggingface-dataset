# AustinJiangH/voixful-qwen3-asr-0.6b

## Resumen

voixful-qwen3-asr-0.6b es una conversion del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B de Alibaba Cloud al formato Apple Core AI, publicada por el desarrollador AustinJiangH. El modelo original combina un codificador de audio con un decodificador Qwen3 de 0.6 mil millones de parametros para realizar transcripcion multilingue, y esta version lo empaqueta para ejecucion local en Apple Silicon mediante el motor Voixful.

La relevancia de esta ficha reside en que demuestra un flujo de despliegue on-device de ASR en hardware de consumo Apple, con cuantizacion agresiva (4 bits en el codificador y 6 bits en el decodificador) que reduce el peso a 533 MB. El motor ejecuta el codificador de audio en CPU y el decodificador en la Neural Engine, una particion poco habitual que condiciona el rendimiento y la fidelidad de la transcripcion.

El modelo soporta 18 idiomas declarados en la model card (el modelo base upstream declara 52 idiomas y dialectos) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial. Esta pensado para aplicaciones de dictado, subtitulado y transcripcion privada en macOS, no para servir peticiones en infraestructura de GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador Qwen3 (modelo de lenguaje aumentado con audio) |
| Parametros totales | 0.6 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Codificador de audio palettizado a 4 bits, decodificador palettizado a 6 bits |
| Idiomas soportados | en, zh, de, fr, es, it, pt, ru, ja, ko, ar, nl, tr, pl, id, vi, th, hi (18 declarados; el base upstream declara 52 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI (.aimodel), 533 MB |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de los modelos ASR basados en LLM: un codificador de audio transforma la senal acustica en representaciones que el decodificador Qwen3 consume para generar el texto. El modelo base Qwen3-ASR-0.6B procede de Alibaba Cloud y esta entrenado para transcripcion multilingue; esta publicacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica de esta version es el pipeline de conversion a Apple Core AI y la estrategia de cuantizacion por componentes: el codificador admite 4 bits con palettizacion, mientras que el decodificador necesita 6 bits porque a 4 bits "colapsa" segun el autor. Ademas, el motor Voixful reparte la carga entre CPU (codificador) y Neural Engine (decodificador) con computo fp16, y advierte que ejecutar el codificador en fp16 sobre Neural Engine o GPU altera su salida, lo que indica una dependencia fuerte del entorno de ejecucion para reproducir resultados.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 18 idiomas declarados.
- Procesamiento multilingue con cobertura de idiomas europeos, asiaticos y de Oriente Medio (ingles, chino, aleman, frances, espanol, italiano, portugues, ruso, japones, coreano, arabe, neerlandes, turco, polaco, indonesio, vietnamita, tailandes e hindi).
- Ejecucion on-device en Apple Silicon, sin envio de audio a servidores externos.
- Integracion con el motor Voixful (v0.3.0 o superior) mediante el comando `voixful transcribe`.
- Uso previsto en la aplicacion PrivoVoice, orientada a transcripcion con privacidad.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modos de pensamiento en la informacion disponible.

## Casos de uso

- Dictado por voz en aplicaciones macOS: el modelo transcribe audio en local sobre Apple Silicon, lo que permite integrar dictado en editores de texto sin depender de servicios en la nube y sin exponer el audio del usuario.
- Subtitulado de reuniones y clases: con 18 idiomas soportados, se puede generar texto a partir de grabaciones y traducir o revisar posteriormente, manteniendo la privacidad del contenido al ejecutarse en el dispositivo.
- Notas de voz transcritas en movilidad: al pesar 533 MB y ejecutarse en Neural Engine, encaja en flujos de aplicaciones de notas que necesitan transcripcion rapida sin conexion.
- Cumplimiento y privacidad en sectores regulados: el procesamiento local evita transferir audio a terceros, lo que facilita el cumplimiento de politicas de datos en entornos sanitarios o legales.
- Accesibilidad: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas, con la ventaja de funcionar sin red.
- Investigacion en ASR multilingue on-device: sirve como referencia para estudiar el impacto de la cuantizacion palettizada por componentes (4 bits frente a 6 bits) en la calidad de transcripcion.
- Prototipado de asistentes de voz locales: combinado con un LLM pequeno, permite construir pipelines de voz a texto y respuesta completamente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa 533 MB en disco y se ejecuta en memoria unificada de Apple Silicon.
- GPU recomendadas: no se documentan GPU NVIDIA ni AMD; el destino es Apple Silicon (CPU + Neural Engine).
- Cabe en hardware de consumo Apple: si, en cualquier Mac con Apple Silicon que ejecute macOS 27, segun la model card.
- Opciones de despliegue: motor Voixful 0.3.0 o superior con el comando `voixful transcribe`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| voixful-qwen3-asr-0.6b | 0.6 mil millones | no disponible | 18 declarados | Apache-2.0 | Apple Core AI / Voixful |
| Qwen/Qwen3-ASR-0.6B (base) | 0.6 mil millones | no disponible | 52 idiomas y dialectos (upstream) | Apache-2.0 | Frameworks convencionales (no especificado) |
| Whisper small (referencia de categoria) | 244 millones | 30 s de audio por ventana | ~99 idiomas | MIT | whisper.cpp, Transformers, etc. |

La comparativa con Whisper small se incluye como referencia de categoria ASR de tamano similar, pero no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de plataforma: requiere macOS 27 y Apple Silicon; no es ejecutable en Linux, Windows ni GPU NVIDIA con el runtime documentado.
- Sensibilidad al entorno: el autor advierte que el computo fp16 del codificador en Neural Engine o GPU altera su salida, por lo que los resultados pueden variar segun el hardware y la version del motor.
- Cuantizacion agresiva: el decodificador a 4 bits "colapsa" segun la model card, lo que sugiere perdida de calidad frente al modelo original en fp16; no se cuantifica esa degradacion.
- Cobertura linguistica reducida respecto al base: 18 idiomas declarados frente a 52 del modelo upstream.
- Sesgos: no documentados en la informacion disponible; al derivar de un modelo entrenado con datos no especificados, pueden heredarse sesgos acusticos y linguisticos.
- Riesgo de alucinacion: no evaluado; en ASR, los errores se manifiestan como sustituciones o texto inventado en audio ruidoso.
- Licencia: Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a Alibaba Cloud como titular de los pesos originales.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria `voixful` es especifica del autor, lo que limita el soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-qwen3-asr-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio del motor Voixful: https://github.com/AustinJiangH/voixful
- Repositorio de PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
