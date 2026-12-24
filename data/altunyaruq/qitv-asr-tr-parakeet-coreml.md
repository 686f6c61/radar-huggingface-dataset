# AltunYaruq/qitv-asr-tr-parakeet-coreml

## Resumen

`AltunYaruq/qitv-asr-tr-parakeet-coreml` es una version en formato Core ML del modelo de reconocimiento automatico del habla (ASR) en turco QiTV ASR Turkish de Ozan Karaali, a su vez derivado de NVIDIA Parakeet TDT 0.6B v3. El modelo realiza transcripcion de voz a texto en local, sin conexion a internet, sobre dispositivos Apple (iPhone y Mac con Apple silicon).

La arquitectura subyacente es Parakeet TDT (Token-and-Duration Transducer), un transductor que predice tanto tokens como su duracion, con aproximadamente 0,6 mil millones de parametros. Esta conversio reutiliza los programas Core ML de FluidInference Parakeet v3, sustituyendo los pesos por los de QiTV y cuantizando el encoder a 8 bits y el decoder y la red conjunta a 16 bits. El vocabulario se reduce de 8.192 a 2.048 piezas de palabra, rellenando las posiciones sobrantes con tokens `<unused2048>` que nunca ganan en la decodificacion.

Es relevante porque demuestra el flujo de portar un modelo ASR especifico de un idioma a inferencia en dispositivo con Core ML, con licencia CC BY 4.0 que permite uso comercial con atribucion, y sin necesidad de reentrenamiento. No obstante, el autor no ha medido tasas de error en conjuntos de prueba publicos, por lo que el rendimiento real en turco no esta cuantificado en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), red de encoder, decoder y joint network |
| Parametros totales | Aproximadamente 0,6B (heredados de Parakeet TDT 0.6B v3) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder a 8 bits (int8V2); decoder y joint network a 16 bits; formato Core ML |
| Idiomas soportados | Turco (tr) y ingles (en) segun metadatos; el ingles no se probo en esta version |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (paquete de modelos para FluidAudio / Apple) |

## Arquitectura y entrenamiento

El modelo original QiTV ASR Turkish se construye sobre NVIDIA Parakeet TDT 0.6B v3, un transductor TDT en el que el decoder predice tokens y duraciones de emision. La conversion a Core ML reutiliza los programas de FluidInference Parakeet v3 (`Encoder_v2`) sin cambiar la topologia de red: unicamente se sustituyen los pesos por los de QiTV (commit `5f2c263`) y se ajusta la precision. El encoder queda cuantizado a 8 bits y el decoder y la red conjunta a 16 bits.

El vocabulario se adapta de 8.192 a 2.048 piezas de palabra propias de QiTV. Las 6.144 posiciones restantes se marcan como `<unused2048>` en `parakeet_vocab.json` y reciben una puntuacion que nunca gana, de modo que el decodificador las ignora. No se realizo ningun entrenamiento adicional durante la conversion. Los datos de entrenamiento originales, composicion del dataset y posible uso de RLHF/DPO no se detallan en la informacion disponible y se remiten a la pagina del modelo base.

## Capacidades

- Transcripcion de voz a texto (ASR) en turco en dispositivo, sin conexion.
- Decodificacion TDT con prediccion conjunta de tokens y duraciones.
- Compatibilidad con la libreria FluidAudio (probada con la version 0.18.7) mediante `AsrModels.loadLocal` y `AsrManager.transcribe`.
- Soporte de precision de encoder seleccionable (por ejemplo, `.int8V2`).
- Ejecucion en iPhone (probado en iPhone 17 con iOS 27) y en Mac con Apple silicon.
- Capacidad multilingue nominal turco e ingles, aunque el ingles no se valido en esta version.
- No dispone de vision, audio generativo, tool calling, modo razonamiento ni capacidades de agente.

## Casos de uso

- Transcripcion de notas de voz en movilidad: en una app de notas para iOS, el modelo procesa grabaciones en turco localmente sin enviar audio a servidores, gracias a la inferencia Core ML en el dispositivo.
- Subtitulado de contenido en turco: integrado en una app de edicion para macOS, transcribe entrevistas o videos en turco y genera subtitulos en tiempo de edicion sin conexion.
- Dictado en apps de productividad: reemplaza el dictado basado en nube por transcripcion local en turco, reduciendo latencia y coste por peticion.
- Accesibilidad y entrada de voz: permite dictado offline en entornos sin cobertura (transporte, zonas rurales) en aplicaciones para usuarios turcoparlantes.
- Archivado de reuniones internas: en pipelines de Mac, transcribe grabaciones de reuniones en turco bajo acuerdos de confidencialidad, al no salir el audio del equipo.
- Prototipado rapido de ASR turco en Core ML: sirve como base de referencia para desarrolladores que necesiten evaluar la precision de encoder int8 frente a otras configuraciones en Apple silicon.
- Sistemas embebidos y kioscos: despliegue en terminales macOS con reconocimiento de comandos de voz en turco sin dependencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se midio en conjuntos de prueba publicos y que las tasas de error reportadas en la pagina de QiTV podrian variar ligeramente en esta version Core ML.

## Requisitos de hardware

- Inferencia en dispositivo: no requiere VRAM de GPU dedicada; el almacenamiento del repositorio es de 0,6 GB y el modelo se ejecuta en el Neural Engine / GPU / CPU de Apple silicon.
- Dispositivos verificados: iPhone 17 con iOS 27 y Mac con Apple silicon. No se han publicado pruebas en otros dispositivos Apple ni en GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo (NVIDIA/AMD): no aplica, al ser un paquete Core ML.
- Despliegue: mediante FluidAudio (probado en 0.18.7) usando `AsrModels.loadLocal` y `AsrManager.transcribe`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones de velocidad ni de uso de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AltunYaruq/qitv-asr-tr-parakeet-coreml | ~0,6B | Core ML (cuantizado 8/16 bits) | tr, en (ingles no probado) | CC BY 4.0 | Hugging Face |
| ozankaraali/qitv-asr-tr-parakeet (base) | ~0,6B | Pesos originales (formato no detallado) | tr, en | CC BY 4.0 | Hugging Face |
| FluidInference/parakeet-tdt-0.6b-v3-coreml | ~0,6B | Core ML | Multilingue (v3) | Heredada de NVIDIA Parakeet v3 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | Pesos NVIDIA | Multilingue | CC BY 4.0 | Hugging Face |

Comparativa de contexto y rendimiento: no disponible. Las diferencias documentadas entre esta version y FluidInference Parakeet v3 Core ML son las de pesos y vocabulario (2.048 frente a 8.192 piezas), sin cambios de arquitectura.

## Limitaciones y advertencias

- Version no oficial: el autor aclara que no es una version oficial de QiTV, NVIDIA ni FluidInference.
- Rendimiento no medido: no hay tasas de error publicas en conjuntos de prueba para esta conversion; el rendimiento real en turco es incierto.
- Ingles no validado: aunque los metadatos declaran soporte de ingles, el autor indica que no se probo en esta version.
- Dependencia de FluidAudio: el uso documentado requiere FluidAudio 0.18.7 y trata el modelo como Parakeet v3; cambios de version podrian afectar la carga.
- Compatibilidad limitada a Apple silicon: no se documenta ejecucion en otros entornos (CUDA, ROCm, CPU Linux).
- Licencia: CC BY 4.0 permite uso comercial, pero exige atribucion a "QiTV ASR Turkish - Ozan Karaali" con enlace a la pagina original y declaracion de los cambios realizados; debe conservarse el NOTICE con la atribucion a NVIDIA Parakeet TDT 0.6B v3.
- Riesgo de alucinacion: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o acentos no vistos; no hay evaluacion publicada de este comportamiento.
- Sesgos: no hay informacion disponible sobre sesgos linguisticos o demograficos.
- Longitud de contexto: no disponible; no se especifican limites de duracion de audio admitidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AltunYaruq/qitv-asr-tr-parakeet-coreml
- Modelo base (QiTV ASR Turkish - Ozan Karaali): https://huggingface.co/ozankaraali/qitv-asr-tr-parakeet
- Modelo NVIDIA de origen: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Programas Core ML de referencia (FluidInference Parakeet v3): https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
- Libreria FluidAudio: https://github.com/FluidInference/FluidAudio
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
