# alfstg/transcribe-web

## Resumen

transcribe-web es un paquete de pesos en formato ONNX pensado para ejecutarse integramente en el navegador mediante transformers.js y WebGPU. No es un modelo unico, sino una composicion de cuatro componentes: Whisper small con marcas de tiempo a nivel de palabra (transcripcion), pyannote segmentation-3.0 (segmentacion de hablantes), WeSpeaker ResNet34-LM (embeddings de hablante) y Silero VAD v5 (deteccion de actividad de voz). Lo publica el desarrollador alfstg como soporte del prototipo de investigacion Transcribe, disponible en su web personal y en GitHub.

El objetivo es la transcripcion con diarizacion de hablantes sin que el audio abandone el dispositivo del usuario. La pagina descarga los ficheros desde un commit fijado del repositorio y verifica cada uno contra el SHA-256 declarado en `manifest.json`, cuyo propio hash esta anclado en la pagina. Es, por tanto, un artefacto de despliegue reproducible mas que un modelo entrenado desde cero: los pesos de Whisper se copian sin modificar y los de pyannote se exportaron con un script que valida cada exportacion contra PyTorch.

La relevancia es practica: demuestra que un pipeline completo de ASR mas diarizacion (dos tareas historicamente separadas y costosas) cabe en el cliente con un repositorio de 0,7 GB y sin backend. Whisper small aporta 244 millones de parametros y una ventana de 30 segundos por chunk; el resto de componentes son modelos ligeros de segmentacion y embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) + redes de segmentacion y embeddings (pyannote/WeSpeaker) + VAD (Silero) |
| Parametros totales | Whisper small: 244 M (aprox.); componentes de diarizacion: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio por ventana en Whisper; contexto de texto 448 tokens |
| Tipos de cuantizacion | ONNX; variantes cuantizadas incluidas en el repo (el detalle por fichero no esta en la model card) |
| Idiomas soportados | no disponible en la model card (Whisper small soporta multilingue, pero el autor no lo declara) |
| Licencia | Mixta: MIT (Whisper, segmentacion, VAD, constantes del pipeline) y CC BY 4.0 (embeddings WeSpeaker); ver "mixed-see-card" |
| Formato de pesos | ONNX (`onnx/*`, `diarization/*.onnx`), mas config/tokenizer en JSON |

## Arquitectura y entrenamiento

El componente de reconocimiento es Whisper small, un transformer encoder-decoder con atencion completa entrenado por OpenAI con supervision debil a gran escala (Radford et al., 2022). Aqui se usa la variante con marcas de tiempo a nivel de palabra de onnx-community/whisper-small_timestamped, convertida a ONNX y copiada sin cambios. La diarizacion sigue el esquema de pyannote: segmentation-3.0 produce mapas de actividad por hablante local mediante perdida powerset multi-clase (Plaquet y Bredin, 2023), WeSpeaker ResNet34-LM genera embeddings de hablante entrenados sobre VoxCeleb y las constantes de `diarization.json` reproducen el pipeline speaker-diarization-3.1. Silero VAD v5 filtra los tramos sin voz antes de procesar.

No hay entrenamiento propio ni ajuste fino por parte del autor: el trabajo tecnico consiste en la exportacion a ONNX (con validacion numerica contra PyTorch), la integracion del pipeline y la cadena de verificacion por hash. No se documentan volumenes de datos, composicion del dataset ni fases de RLHF o DPO, porque ninguno de los modelos base se ha reentrenado en este repositorio.

## Capacidades

- Transcripcion de voz a texto con marcas de tiempo a nivel de palabra.
- Diarizacion de hablantes: identifica quien habla en cada tramo y agrupa segmentos por hablante.
- Deteccion de actividad de voz (Silero VAD) para descartar silencios y reducir computo.
- Ejecucion local en navegador con transformers.js sobre WebGPU; el audio no se envia a ningun servidor.
- Verificacion de integridad de los pesos mediante SHA-256 contra un manifiesto con hash anclado.
- Capacidades multilingues: no declaradas explicitamente en la model card.
- No soporta tool calling, agentes, vision ni audio generation; es exclusivamente un pipeline de ASR y diarizacion.

## Casos de uso

- Transcripcion de reuniones internas con atribucion de intervenciones: el pipeline etiqueta cada turno con su hablante y, al ejecutarse en el cliente, evita enviar conversaciones confidenciales a terceros.
- Entrevistas de investigacion con consentimiento: util para proyectos academicos que exigen que el audio no salga del portatil del participante o del investigador.
- Subtitulado de contenido propio en el navegador: las marcas de tiempo por palabra permiten generar subtitulos sincronizados sin infraestructura de servidor.
- Prototipado rapido de funcionalidades de voz en aplicaciones web: al ser ONNX mas transformers.js, se integra en una pagina estatica sin backend ni GPU dedicada.
- Verificacion de integridad en despliegues: el esquema de manifiesto y hash sirve como referencia para distribuir pesos de terceros de forma auditable.
- Docencia y demos de diarizacion: permite mostrar el funcionamiento de segmentation, embeddings y clustering en un navegador, con codigo abierto en GitHub.
- Analisis de llamadas o grabaciones en entornos con restricciones de residencia de datos, donde subir audio a la nube no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, DER ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,7 GB y Whisper small en ONNX cuantizado ronda el orden de cientos de MB, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El diseno apunta a WebGPU en el navegador, por lo que el requisito real es un navegador con soporte WebGPU y una GPU integrada o dedicada compatible.
- GPU de consumo: presumiblemente viable en GPU integradas modernas y en cualquier dedicada reciente, dado el tamano de Whisper small; sin datos oficiales de rendimiento.
- Despliegue: transformers.js en navegador; los ficheros ONNX tambien pueden ejecutarse con onnxruntime fuera del navegador, aunque no es el caso de uso documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Diarizacion | Licencia | Ejecucion |
|---|---|---|---|---|---|
| transcribe-web (este) | Whisper small 244 M + componentes pyannote | 30 s por ventana | Si, integrada | Mixta (MIT / CC BY 4.0) | Navegador (WebGPU) |
| openai/whisper-small | 244 M | 30 s por ventana | No | MIT | Servidor o local |
| onnx-community/whisper-small_timestamped | 244 M | 30 s por ventana | No | MIT | Navegador o local |
| pyannote/speaker-diarization-3.1 | no disponible | no disponible | Si | MIT (con condiciones de acceso en el repo original) | Servidor (PyTorch) |

La diferencia frente a Whisper small aislado es la diarizacion integrada y el empaquetado ONNX verificado; frente a pyannote 3.1, la ventaja es la ejecucion en cliente y la ausencia de dependencia de PyTorch.

## Limitaciones y advertencias

- Licencia mixta: los embeddings WeSpeaker son CC BY 4.0 y exigen atribucion; el resto es MIT. La etiqueta "mixed-see-card" obliga a revisar cada componente antes de un uso comercial.
- Modelo de investigacion: el autor lo describe como prototipo; no hay garantias de soporte ni de mantenimiento.
- Sin datos de evaluacion: no hay WER ni DER publicados, por lo que el rendimiento real en acentos, ruido o solapamiento de hablantes es desconocido.
- Whisper small tiene una precision inferior a modelos mayores; en audio dificil puede degradar la transcripcion y, por extension, la diarizacion.
- La diarizacion depende del clustering de embeddings: voces similares o turnos muy cortos pueden asignarse al hablante equivocado.
- Ventana de 30 segundos por chunk: requiere segmentacion previa y puede perder contexto en intervenciones largas.
- Idiomas no declarados: no se puede asumir cobertura multilingue verificada solo por heredar de Whisper.
- Dependencia de WebGPU: en navegadores o equipos sin soporte, el rendimiento puede caer drasticamente o no funcionar.
- Riesgo de alucinacion propio de Whisper en silencios o ruido, mitigado parcialmente por el VAD pero no eliminado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alfstg/transcribe-web
- Demo: https://alfonsosantiago.me/transcribe/
- Codigo: https://github.com/alfonsostg/transcribe
- Whisper small original: https://huggingface.co/openai/whisper-small
- Conversion ONNX con timestamps: https://huggingface.co/onnx-community/whisper-small_timestamped
- pyannote segmentation-3.0: https://huggingface.co/pyannote/segmentation-3.0
- WeSpeaker ResNet34-LM: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
- pyannote speaker-diarization-3.1: https://huggingface.co/pyannote/speaker-diarization-3.1
- Silero VAD: https://github.com/snakers4/silero-vad
