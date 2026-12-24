# martinaasa/kodukeel-nora

## Resumen

Kodukeel Nora es una voz sintetica en estonio para la aplicacion Kodukeel, una app gratuita de aprendizaje de estonio. El modelo convierte texto en audio en el propio dispositivo del usuario mediante ONNX y `onnxruntime-web`, de modo que la aplicacion no necesita enviar texto a un servidor para reproducir la voz. Lo publica el usuario `martinaasa` y parte del modelo base `cbentes/pocket-tts-estonian`, a su vez derivado de Pocket TTS de Kyutai.

El repositorio ocupa 0,2 GB e incluye el modelo de habla, la lista de palabras y los estados iniciales en formato ONNX. La model card indica que la voz se entreno con el Estonian Emotional Speech Corpus, leido por una mujer para el Institute of the Estonian Language, y que cada frase nueva parte de una muestra breve de otra voz de FLEURS-R. No se aportan datos sobre arquitectura interna, numero de parametros ni longitud de contexto.

Su relevancia actual es limitada pero concreta: cubre una lengua con pocos recursos (estonio) y prioriza la inferencia local en navegador. La licencia es mixta y restrictiva: una parte esta bajo CC BY-SA 4.0 y otra solo se permite para Kodukeel, por lo que no es un modelo listo para reutilizacion comercial general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz en ONNX; la model card no detalla la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se indica que el modelo base se cuantizo, pero no la tecnica concreta) |
| Idiomas soportados | estonio (`et`) |
| Licencia | mixta: `other` / `see-the-table-below`; parte CC BY-SA 4.0 y parte solo para Kodukeel |
| Formato de pesos | ONNX (incluye `first.onnx` y otros ficheros ONNX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo mas alla de indicar que es un modelo de text-to-speech convertido a ONNX y ejecutable con `onnxruntime-web`. Se sabe que deriva de `cbentes/pocket-tts-estonian`, que a su vez procede de Pocket TTS de Kyutai y de datos de habla estonia de TalTech. El autor indica que su version es mas pequena que la base y que la ha convertido a ONNX.

El entrenamiento combina varias fuentes: el Estonian Emotional Speech Corpus (voz femenina grabada para el Institute of the Estonian Language), FLEURS-R de Google para los estados iniciales de cada frase y Sidon de SARULab para el paso y el generador de sonido. No se especifican numero de tokens, horas de audio, composicion del dataset ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en estonio a partir de texto.
- Inferencia en el dispositivo del usuario mediante ONNX y `onnxruntime-web`.
- Una unica voz femenina.
- Incluye un componente denominado "listener" que comprueba una frase nueva antes de reproducirla (segun la model card, solo para Kodukeel).
- No consta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.
- No se indica soporte multilingue: el unico idioma declarado es el estonio.

## Casos de uso

- Aprendizaje de estonio en aplicaciones moviles o web: el modelo permite reproducir palabras y frases en el propio dispositivo con `onnxruntime-web`, sin depender de una API externa y con un repositorio de 0,2 GB.
- Lectura en voz alta de vocabulario y ejercicios: la voz unica y el formato ONNX facilitan integrarla en una app educativa para pronunciar listas de palabras y frases de practica.
- Aplicaciones sin conexion: al ejecutarse en local, es adecuado para escenarios con conectividad limitada o donde no se quiere enviar texto del usuario a un servidor.
- Prototipos de accesibilidad para hablantes de estonio: sirve para generar avisos o contenidos hablados en estonio en interfaces web, siempre que se respete la licencia.
- Investigacion en TTS de bajos recursos: el modelo y sus creditos documentados permiten estudiar la adaptacion de Pocket TTS a una lengua con menos datos.
- Evaluacion de despliegue en navegador: util para medir el rendimiento de modelos TTS ONNX en `onnxruntime-web` antes de adoptar una solucion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,2 GB, pero no se detalla el consumo en ejecucion.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en dispositivo con ONNX, no se indican GPU concretas.
- Cabe en GPU de consumo: no se confirma; al estar orientado a `onnxruntime-web`, el objetivo declarado es la ejecucion en el dispositivo del usuario.
- Opciones de despliegue: ONNX y `onnxruntime-web`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martinaasa/kodukeel-nora | no disponible | no disponible | sin benchmarks publicados | mixta: CC BY-SA 4.0 y solo Kodukeel | Hugging Face, ONNX |
| cbentes/pocket-tts-estonian | no disponible | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Licencia restrictiva: parte de los componentes (el paso, el generador de sonido y el listener) solo se permiten para Kodukeel "por ahora"; no se puede asumir uso comercial general.
- Modelo inacabado: la model card indica explicitamente que no esta terminado y que se planea compartir la voz completa mas adelante.
- Una sola voz: no hay variedad de hablantes.
- Errores de pronunciacion: algunos nombres extranjeros y palabras comunes pueden sintetizarse mal.
- Consentimiento de las voces: la voz se basa en grabaciones de dos mujeres que no han revisado ni aprobado el modelo; el autor ofrece cambiar la voz o retirarla a peticion.
- Aviso de transparencia: la model card pide indicar a los oyentes que la voz es generada por ordenador.
- Sin datos tecnicos publicos: faltan parametros, arquitectura, cuantizacion y benchmarks, lo que dificulta evaluar calidad y coste.
- Cobertura limitada: solo estonio; no se declaran otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/martinaasa/kodukeel-nora
- Modelo base: https://huggingface.co/cbentes/pocket-tts-estonian
- Pocket TTS (Kyutai): https://huggingface.co/kyutai/pocket-tts
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Estonian Emotional Speech Corpus: https://doi.org/10.6084/m9.figshare.25249744.v1
- FLEURS-R: https://huggingface.co/datasets/google/fleurs-r
- Sidon: https://huggingface.co/sarulab-speech/sidon-v0.1
