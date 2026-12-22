# amkyawdev/burme-ghost-tts

## Resumen

burme-ghost-tts es un proyecto de sintesis de voz (text-to-speech) para birmano (myanmar) desarrollado por el usuario amkyawdev y publicado en Hugging Face bajo la libreria Piper. El repositorio define una arquitectura basada en VITS (modelo end-to-end de TTS) con exportacion a ONNX, disenada para ejecutarse en entornos con recursos limitados como edge, movil y servidores ligeros. El modelo cubre cuatro voces distintas (dos femeninas y dos masculinas), cada una con su propio archivo de pesos `nyein.onnx`, `thawtar.onnx`, `zayya.onnx` y `minkhant.onnx`.

El proyecto se encuentra en estado de desarrollo inicial: el propio autor indica explicitamente en la model card que **los pesos no estan disponibles todavia** y que el repositorio contiene unicamente el codigo, el pipeline de datos y los scripts de grabacion. La informacion publicada describe un plan de trabajo (dataset, entrenamiento, evaluacion, despliegue, mejoras y publicacion) pero no aporta metricas ni resultados de benchmarks. Es relevante ahora porque ocupa un nicho poco cubierto, el TTS en birmano con soporte multi-voz y despliegue ONNX, aunque su madurez es muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS), exportado a ONNX; libreria Piper |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano (`my`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`<speaker>.onnx` + `<speaker>.onnx.json`); pesos no publicados aun |

## Arquitectura y entrenamiento

La arquitectura declarada es VITS, un modelo generativo end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional y un decodificador neuronal, con exportacion a ONNX para inferencia en Piper. El pipeline incluye un tokenizador silabico (`g2p_my.py`), normalizacion de numeros a su forma hablada (`normalize_my.py`) y un postprocesado de emocion basado en pitch, rate y energy (`emotion_postprocess.py`).

El entrenamiento se plantea por hablante individual (un modelo por voz) y el dataset proviene de OpenSLR SLR80, importado mediante `import_slr80.py`. Los cuatro hablantes declarados son:

| id | Nombre | Genero | Utterances | Duracion | Modelo |
|---|---|---|---|---|---|
| `nyein` | Nyein | Femenino | 287 | 32,6 min | `nyein.onnx` |
| `thawtar` | Thawtar | Femenino | 288 | 25,8 min | `thawtar.onnx` |
| `zayya` | Zayya | Masculino | 1.454 | 135,0 min | `zayya.onnx` |
| `minkhant` | Minkhant | Masculino | 467 | 34,4 min | `minkhant.onnx` |

La voz `minkhant` se indica como sintetica. El formato de audio de entrenamiento es WAV mono 22,05 kHz 16 bits. No se especifica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF/DPO (no aplica en un modelo TTS).

## Capacidades

- Sintesis de voz (text-to-speech) en birmano con cuatro voces diferenciadas.
- Seleccion de hablante mediante archivo de modelo independiente (`nyein`, `thawtar`, `zayya`, `minkhant`).
- Exportacion a ONNX para inferencia en edge, movil (sherpa-onnx / ONNX Runtime Mobile, en roadmap) y servidor ligero.
- Servidor HTTP de inferencia incluido (`server/tts_server.py`).
- Normalizacion de numeros y tokenizacion silabica especifica para birmano.
- Control de emocion: en roadmap, sin datos de entrenamiento disponibles todavia.
- Tool calling / function calling: no disponible (no aplica a un modelo TTS).
- Capacidades multilingues: no, solo birmano (`my`).

## Casos de uso

- **Locucion de contenido en birmano para medios y blogs**: el modelo permite generar audio a partir de texto en birmano con cuatro voces distintas, util para narrar articulos o noticias sin necesidad de un locutor humano.
- **Accesibilidad para usuarios birmanoparlantes**: conversion de texto a voz en aplicaciones de lectura de pantalla o interfaces de accesibilidad, aprovechando la exportacion ONNX para ejecucion local en dispositivos moviles.
- **Asistentes de voz en aplicaciones moviles**: el formato ONNX y el diseno para edge permiten integrar el TTS en apps sin depender de servicios en la nube, reduciendo latencia y coste.
- **Sistemas de atencion automatizada en birmano**: el servidor HTTP incluido (`tts_server.py`) puede desplegarse en un VPS o contenedor para responder peticiones de sintesis desde bots o backends.
- **Generacion de audiolibros o resumenes hablados**: la disponibilidad de varias voces permite alternar narradores en un mismo contenido; util para resumenes de articulos o transcripciones.
- **Integracion en bots de mensajeria**: el roadmap menciona el uso desde un bot de Telegram (`tg-recap-bot`) mediante llamadas HTTP al servidor de TTS, para convertir resumenes en audio.
- **Prototipado de investigacion en TTS para lenguas de bajos recursos**: el pipeline de datos (importacion de SLR80, QC, normalizacion) sirve como base reproducible para experimentos con birmano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye en el roadmap metricas previstas (CER round-trip con ASR, MOS con 5 oyentes, RTF objetivo < 0,3 en CPU, precision de clasificador de emocion >= 70 %), pero ninguna esta medida ni reportada todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no estan publicados; al tratarse de VITS con exportacion ONNX, en la practica el modelo es ligero y suele ejecutarse en CPU).
- GPU recomendadas: el autor menciona RunPod RTX 4090 24 GB o A100 para el **entrenamiento**, no para inferencia.
- Cabe en GPU de consumo: si, previsiblemente cualquier GPU moderna o incluso CPU, dado el diseno ONNX para edge y movil (sin cifras confirmadas).
- Opciones de despliegue: Piper (`piper --model <speaker>.onnx`), servidor HTTP propio (`server/tts_server.py`), sherpa-onnx y ONNX Runtime Mobile (en roadmap).
- Latencia y throughput estimados: RTF objetivo < 0,3 en CPU segun el roadmap; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Formato | Licencia | Estado |
|---|---|---|---|---|---|---|
| burme-ghost-tts | VITS / Piper | birmano | 4 | ONNX (no publicado) | CC-BY-SA-4.0 | Pesos no disponibles |
| Piper (proyecto base) | VITS | multiples | variable | ONNX | MIT | Publicado |
| Modelos TTS de birmano en Hugging Face | no disponible | birmano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de TTS en birmano; la unica referencia clara es el propio framework Piper (MIT), sobre el que se construye este proyecto.

## Limitaciones y advertencias

- **Los pesos no estan publicados**: el autor lo indica explicitamente; el repositorio contiene codigo, pipeline de datos y scripts, no modelos entrenados.
- **Licencia CC-BY-SA-4.0**: impone atribucion y compartir bajo la misma licencia; es necesario revisar compatibilidad para uso comercial y derivados. El propio autor marca como tarea pendiente verificar la licencia del dataset (posible CC-BY-SA).
- **Idioma unico**: solo soporta birmano (`my`); no hay capacidades multilingues.
- **Emocion no implementada**: el control de emocion esta en roadmap y carece de datos de entrenamiento; el postprocesado actual es un baseline de pitch/rate/energy.
- **Voces con pocos datos**: dos de las cuatro voces tienen menos de 300 utterances (25-33 minutos), lo que puede limitar la calidad y cobertura fonetica.
- **Voz sintetica**: `minkhant` es una voz sintetica, con posibles artefactos y consideraciones eticas de uso.
- **Sin metricas publicadas**: no hay CER, MOS ni RTF medidos, por lo que no es posible evaluar calidad objetiva antes de entrenar.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto, pero en TTS puede haber pronunciaciones incorrectas o ininteligibles en texto fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/amkyawdev/burme-ghost-tts
- Piper (framework base): no disponible en la informacion proporcionada
- OpenSLR SLR80 (dataset de referencia): no disponible en la informacion proporcionada
- Documentacion interna del repo: `docs/emotion.md`, `docs/recording.md`, `docs/kaggle.md` (referenciados en la model card)
