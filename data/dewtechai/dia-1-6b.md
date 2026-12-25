# DewTechAI/Dia-1.6B

## Resumen

Dia-1.6B es un modelo de texto a voz (text-to-speech) orientado a la generacion de dialogo, desarrollado por Nari Labs y distribuido en Hugging Face bajo el identificador DewTechAI/Dia-1.6B. Con aproximadamente 1.611 millones de parametros, el modelo convierte directamente una transcripcion de texto en audio realista de varios hablantes, marcando los turnos mediante las etiquetas `[S1]` y `[S2]`. Ademas del habla, puede emitir comunicaciones no verbales como risas, toses o suspiros, y permite condicionar la salida en audio para clonar voz y controlar emocion y tono.

El modelo resuelve un problema concreto del ambito de la sintesis de voz: generar conversaciones naturales con turnos alternos y efectos paralinguisticos, algo que la mayoria de sistemas TTS clasicos no cubre. Su relevancia radica en que se publica con pesos abiertos bajo licencia Apache 2.0, codigo de inferencia y un espacio demo en ZeroGPU de Hugging Face, lo que facilita la investigacion y la experimentacion sin depender de APIs propietarias.

Segun los metadatos del Hub, el repositorio ocupa 12,9 GB y solo soporta generacion en ingles en el momento de la publicacion. El modelo fue creado por Nari Labs y subido a la plataforma mediante la integracion PytorchModelHubMixin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto a voz; el autor no detalla la arquitectura interna) |
| Parametros totales | 1.611.160.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor anuncia una version cuantizada futura) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con PyTorchModelHubMixin) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se trata de un modelo de texto a voz con 1,6 mil millones de parametros que genera audio a partir de una transcripcion de dialogo, empleando un codec de audio (Descript Audio Codec) que debe descargarse en la primera ejecucion. El modelo produce aproximadamente 86 tokens por cada segundo de audio generado.

No se han publicado en la informacion proporcionada datos sobre el volumen de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El autor indica que el modelo no fue ajustado para una voz concreta, por lo que cada ejecucion puede producir voces distintas salvo que se fije la semilla o se aporte un prompt de audio para mantener la consistencia del hablante.

## Capacidades

- Generacion de dialogo hablado mediante las etiquetas `[S1]` y `[S2]` para alternar turnos de hablante.
- Generacion de comunicaciones no verbales mediante etiquetas como `(laughs)`, `(coughs)`, `(sighs)`, `(gasps)`, `(singing)`, `(mumbles)`, `(applause)`, `(sneezes)` y otras hasta una veintena de etiquetas reconocidas (el autor advierte que pueden producir resultados inesperados).
- Clonacion de voz y condicionamiento en audio para controlar emocion y tono.
- Control de consistencia del hablante fijando la semilla o mediante un prompt de audio con su transcripcion.
- Salida de audio a 44.100 Hz, escribible directamente a fichero (por ejemplo, MP3) con bibliotecas como soundfile.
- Soporte de inferencia sobre GPU con PyTorch 2.0+ y CUDA 12.6; el soporte de CPU esta anunciado como pendiente.
- No dispone de capacidades de vision, tool calling, agentes ni razonamiento multi-paso: es un modelo especializado exclusivamente en sintesis de voz a partir de texto.

## Casos de uso

- Prototipado de contenido de audio con varios hablantes: a partir de un guion con turnos `[S1]`/`[S2]` se obtiene una conversacion sonora completa, util para podcasts, audiolibros dialogados o bocetos de ficcion sonora sin contratar locuciones.
- Investigacion en sintesis de voz: el modelo sirve como linea base reproducible bajo licencia Apache 2.0 para comparar tecnicas de generacion de dialogo y control paralinguistico, con pesos abiertos y codigo de inferencia publico.
- Generacion de efectos paralinguisticos en contenido audiovisual: el uso de etiquetas como `(laughs)` o `(applause)` permite incorporar reacciones no verbales en la pista de dialogo, algo dificil de conseguir con sintetizadores convencionales.
- Clonacion de voz para doblaje interno o accesibilidad: mediante un prompt de audio con su transcripcion, el modelo reproduce la voz de un hablante autorizado para generar nuevas locuciones, por ejemplo en materiales de formacion o lectura de textos.
- Desarrollo de interfaces de voz para aplicaciones: la libreria Python (`Dia.from_pretrained`) y la interfaz Gradio incluida permiten integrar la sintesis en demos locales y pruebas de producto con un requisito de unos 10 GB de VRAM.
- Evaluacion comparativa de sistemas TTS: el autor publica una pagina de demo que compara Dia con ElevenLabs Studio y Sesame CSM-1B, lo que facilita reproducir dichas comparaciones con los pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento aportado por el autor es de velocidad de inferencia: en una GPU A4000 genera aproximadamente 40 tokens por segundo, equivalentes a un poco menos de medio segundo de audio por segundo (86 tokens = 1 segundo de audio), y en GPUs de gama empresarial alcanza generacion en tiempo real. El uso de `torch.compile` incrementa la velocidad en GPUs compatibles.

## Requisitos de hardware

- VRAM estimada: unos 10 GB para la version completa del modelo, segun el autor.
- GPU recomendadas: GPUs empresariales para generacion en tiempo real; en una A4000 se miden aproximadamente 40 tokens/s (86 tokens equivalen a 1 segundo de audio).
- GPUs de consumo: no se indica compatibilidad concreta con GPUs domesticas; con ~10 GB de VRAM, tarjetas como RTX 3080/3090/4080/4090 encajarian en teoria, pero el dato no esta confirmado por el autor.
- Opciones de despliegue: libreria Python (`from dia.model import Dia`), interfaz Gradio local via `uv run app.py`, espacio ZeroGPU de Hugging Face y wheel de PyPI anunciado como proximo.
- Latencia y throughput: ~40 tokens/s en A4000; real-time en GPUs empresariales; `torch.compile` mejora la velocidad en GPUs compatibles.
- CPU: el soporte de CPU esta anunciado como pendiente; la primera ejecucion es mas lenta porque ademas descarga el Descript Audio Codec.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dia-1.6B (Nari Labs) | 1,6B | no disponible | texto a voz de dialogo multihablante en ingles | Apache 2.0 | pesos abiertos en Hugging Face, codigo en GitHub y demo ZeroGPU |
| Sesame CSM-1B | 1B (segun el autor, no confirmado) | no disponible | texto a voz | no disponible en la informacion | citado por el autor como comparativa en su pagina de demo |
| ElevenLabs Studio | no disponible | no disponible | texto a voz propietario | comercial propietaria | servicio en la nube, comparado en la demo del autor |

Los datos de los modelos comparables no estan detallados en la informacion proporcionada; la comparativa se limita a lo que el autor menciona en su model card.

## Limitaciones y advertencias

- Solo soporta generacion en ingles; no hay capacidades multilingues disponibles.
- El modelo no fue ajustado para una voz concreta, por lo que las voces varian entre ejecuciones salvo que se fije la semilla o se use un prompt de audio.
- El autor advierte de que las etiquetas no verbales pueden producir resultados inesperados.
- Riesgo de alucinacion y de contenido no deseado en la sintesis: el autor prohibe explicitamente la suplantacion de identidad sin permiso, la generacion de contenido enganoso y cualquier uso ilegal o malicioso, y declina responsabilidad por mal uso.
- Uso previsto para investigacion y educacion, segun el propio aviso del autor, aunque la licencia Apache 2.0 no restringe por si misma el uso comercial.
- No hay datos publicados sobre sesgos del modelo ni sobre longitud de contexto.
- El soporte de CPU no esta disponible todavia y la cuantizacion esta anunciada pero no publicada.
- En el Hub el repositorio aparece bajo el identificador DewTechAI/Dia-1.6B con 0 descargas y 0 likes, mientras que la model card enlaza al original nari-labs/Dia-1.6B; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- La pagina de demo del autor enlaza a un dominio de Notion (yummy-fir-7a4.notion.site) y el acceso a versiones mayores se gestiona mediante lista de espera externa.

## Enlaces

- Hugging Face: https://huggingface.co/DewTechAI/Dia-1.6B
- Repositorio original en Hugging Face: https://huggingface.co/nari-labs/Dia-1.6B
- Codigo de inferencia (GitHub): https://github.com/nari-labs/dia
- Demo comparativa con ElevenLabs Studio y Sesame CSM-1B: https://yummy-fir-7a4.notion.site/dia
- Espacio ZeroGPU: https://huggingface.co/spaces/nari-labs/Dia-1.6B
- Servidor de Discord de la comunidad: https://discord.gg/bJq6vjRRKv
- Lista de espera para versiones mayores: https://tally.so/r/meokbo
- Referencia comparativa Sesame CSM-1B: https://github.com/SesameAILabs/csm
- Referencia comparativa ElevenLabs Studio: https://elevenlabs.io/studio
- Integracion PyTorchModelHubMixin: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
- Paper referenciado en las etiquetas: arxiv:2305.09636
