# AiArtifisens/michkat-tajweed-v1

## Resumen

Michkat Tajweed v1 es un modelo de reconocimiento de voz especializado en la evaluacion de la recitacion del Coran con las reglas de tajweed. Lo desarrolla AiArtifisens como componente de su plataforma Michkat Cloud LMS (michkat.app y maher.michkat.app), y esta disenado para verificar automaticamente si un recitador aplica correctamente las reglas de pronunciacion. El modelo parte del encoder de Whisper-base ajustado al arabe coranico (`tarteel-ai/whisper-base-ar-quran`) y anade cabeceras CTC multiples para transcribir fonetica y detectar diez reglas de tajweed (Sifat).

Con 20,6 millones de parametros, es un modelo compacto orientado a inferencia en produccion, con pesos disponibles tanto en safetensors (PyTorch) como en ONNX. Soporta las riwayat Hafs y Warsh mediante un embedding de riwayah, lo que permite cubrir dos tradiciones de recitacion con un unico modelo. Su licencia Apache 2.0 y su linaje a partir de proyectos abiertos (Hisnlabs/tajweed-v2 y obadx/quran-muaalem) lo hacen reutilizable, aunque su proposito declarado es servir como modelo "white-label" para el LMS del autor.

La relevancia actual radica en la escasez de modelos abiertos para evaluacion automatica de tajweed: la mayoria de sistemas de este tipo son propietarios o estan integrados en aplicaciones cerradas. Michkat Tajweed v1 ofrece una alternativa ligera, con contexto de audio limitado por la arquitectura Whisper y con salidas estructuradas por regla, lo que facilita su integracion en pipelines de correccion de recitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-base (ajustado a arabe coranico) + cabeceras CTC multiples + embedding de riwayah |
| Parametros totales | 20.630.091 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper-base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | arabe (recitacion coranica, riwayat Hafs y Warsh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de `tarteel-ai/whisper-base-ar-quran`, un Whisper-base adaptado al arabe coranico, sobre el que se anaden once cabeceras CTC: una para la transcripcion fonetica y diez para las reglas de tajweed (Madd 2/4/6, Ghunnah, Ikhfa, Iqlab, Idgham, Qalqalah y Shadda). Un embedding de riwayah permite seleccionar entre Hafs y Warsh, de modo que el mismo modelo cubre ambas tradiciones. La implementacion PyTorch se distribuye como `modeling.py`, y existe una exportacion ONNX para despliegue.

Segun la model card, el modelo se construye sobre `Hisnlabs/tajweed-v2` (Apache 2.0), que a su vez fue destilado de `obadx/quran-muaalem` (MIT). No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El codigo de entrenamiento esta publicado en el repositorio `zeddari/michkat-models`. La innovacion principal es la combinacion de un encoder de reconocimiento de voz con cabeceras multitarea que clasifican reglas de tajweed a nivel de fonema, junto con la invariancia al hablante declarada en la model card.

## Capacidades

- Reconocimiento de voz del arabe coranico con transcripcion fonetica mediante CTC.
- Evaluacion de reglas de tajweed: Madd (2, 4 y 6), Ghunnah, Ikhfa, Iqlab, Idgham, Qalqalah y Shadda, cada una con su propia cabecera.
- Soporte de dos riwayat: Hafs y Warsh, seleccionables mediante embedding.
- Invariancia al hablante declarada por el autor, orientada a evaluar recitaciones de distintos usuarios.
- Salidas estructuradas por regla, adecuadas para generar retroalimentacion automatica.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla del reconocimiento de voz.
- Capacidad multilingue limitada al arabe.

## Casos de uso

- Evaluacion de recitacion en plataformas de aprendizaje: el modelo procesa el audio del alumno y devuelve, por regla de tajweed, si se ha aplicado correctamente, permitiendo correcciones automaticas en el LMS.
- Correccion de Madd: la cabecera especifica de Madd 2/4/6 permite distinguir la duracion de la vocal larga y avisar al recitador cuando no se ajusta a la regla.
- Deteccion de Ghunnah e Ikhfa: util en aplicaciones de memorizacion del Coran para senalar pasajes donde la nasalizacion o la asimilacion no se han producido.
- Verificacion de Qalqalah: identifica la vibracion requerida en las letras de qalqalah, con aplicacion directa en ejercicios guiados de recitacion.
- Soporte de recitacion en Warsh: centros de ensenanza que siguen la riwaya Warsh pueden usar el mismo modelo seleccionando el embedding correspondiente, sin necesidad de un segundo sistema.
- Integracion en pipelines de evaluacion masiva: al ser un modelo de 20,6 M de parametros con exportacion ONNX, puede desplegarse en servidores modestos para procesar lotes de grabaciones de alumnos.
- Retroalimentacion en tiempo real en aplicaciones moviles: el tamano reducido y la exportacion ONNX permiten inferencia en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano del modelo (20,6 M de parametros); con pesos en fp32 el modelo ocupa del orden de 80 MB, y menos con cuantizacion, aunque no se detallan variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o superior queda sobredimensionada para este modelo. Tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime para la exportacion ONNX; PyTorch con el `modeling.py` incluido para la version safetensors. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a este tipo de arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Michkat Tajweed v1 | 20,6 M | no disponible | Evaluacion de tajweed (Hafs y Warsh) | Apache 2.0 | Hugging Face |
| Hisnlabs/tajweed-v2 | no disponible | no disponible | Evaluacion de tajweed | Apache 2.0 | Hugging Face |
| obadx/quran-muaalem | no disponible | no disponible | Evaluacion de tajweed (modelo base del linaje) | MIT | Hugging Face |

Los dos modelos comparables son los antecesores directos del linaje declarado en la model card; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta disenado como componente "white-label" del LMS de AiArtifisens; su uso fuera de ese contexto no esta documentado.
- Solo soporta arabe y las riwayat Hafs y Warsh; no cubre otras lenguas ni otras tradiciones de recitacion.
- No se han publicado benchmarks, por lo que el rendimiento real en evaluacion de tajweed no puede verificarse de forma independiente.
- No se detallan los datos de entrenamiento ni el proceso de destilacion, lo que dificulta evaluar sesgos o cobertura de acentos y hablantes.
- Riesgo de alucinacion en la transcripcion fonetica y en la clasificacion de reglas ante audio ruidoso o recitadores no representados en el entrenamiento; no cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los modelos de los que deriva (MIT en el caso de obadx/quran-muaalem) antes de un uso comercial.
- El numero de descargas (35) y la ausencia de likes indican una adopcion muy limitada; no hay evidencia de uso en produccion fuera del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiArtifisens/michkat-tajweed-v1
- Codigo de entrenamiento: https://github.com/zeddari/michkat-models
- Modelo base del linaje: https://huggingface.co/Hisnlabs/tajweed-v2
- Modelo origen de la destilacion: https://huggingface.co/obadx/quran-muaalem
- Encoder Whisper-base arabe coranico: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Plataforma del autor: https://michkat.app
