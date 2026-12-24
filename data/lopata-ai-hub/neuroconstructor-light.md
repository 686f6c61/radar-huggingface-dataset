# LOPATA-AI-Hub/neuroconstructor-light

## Resumen

LOPATA Neuroconstructor Light es un paquete especialista local desarrollado por LOPATA-AI-Hub que resuelve una tarea concreta: seleccionar una de cuatro celdas de una pantalla dispuesta en una rejilla 2x2 a partir de una instruccion corta y de dos grabaciones de audio (WAV PCM mono) entre las que el usuario elige la primera o la segunda. No es un modelo de lenguaje generativo, sino una composicion fusionada de tres componentes preentrenados: el encoder multilingue MiniLM (sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2), el detector de iconos OmniParser v2.0 de Microsoft y el modelo de reconocimiento de voz Whisper Base de OpenAI.

El artefacto empaqueta las conexiones aprendidas y los componentes originales con sus atribuciones en un unico archivo de formato propietario (.lopatanet) de 1.077.152.563 bytes. El autor reporta una mejora de 6/32 a 18/32 aciertos en un conjunto de 32 comandos retenidos tras entrenar las conexiones con 64 ejemplos de entrenamiento y 24 de validacion, reduciendo la latencia media de 1,70 s a 0,37 s en un i9-13900KF con RTX 4090.

Su relevancia radica en ser un ejemplo de especializacion offline de modelos pequenos para control por voz y vision en local, sin depender de API externas, aunque su alcance es experimental y muy acotado a la tarea sintetica descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Composicion fusionada de tres especialistas: encoder MiniLM (paraphrase-multilingual-MiniLM-L12-v2), detector de iconos OmniParser v2.0 y Whisper Base |
| Parametros totales | No disponible (artefacto de 1,077,152,563 bytes; parametros individuales de los componentes no detallados) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (paquete propietario .lopatanet) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Other / component-specific (enlace a ATTRIBUTION.md) |
| Formato de pesos | Paquete propietario .lopatanet (formato de paquete 1); runtime lopata-neuro 1.2.0 |

## Arquitectura y entrenamiento

El sistema combina tres especialistas independientes: MiniLM como encoder de texto multilingue para la instruccion, OmniParser v2.0 para la deteccion y comprension de iconos en la captura de pantalla, y Whisper Base para transcribir las dos grabaciones de audio WAV PCM mono. Sobre estos componentes se aprenden conexiones (en el grafo de mensajes cuentan 132 bytes por tarea, excluyendo la carga de imagen, el subproceso de OCR y la sobrecarga del driver) que mapean las entradas hacia una de las cuatro posiciones de la rejilla, con 0 en la esquina superior izquierda.

El entrenamiento se realizo con 64 ejemplos de entrenamiento, 24 de validacion y 32 comandos retenidos para evaluacion; el autor indica que se completaron seis ciclos y que el ciclo 5 fue el elegido para exportar. El artefacto se exporto desde LOPATA 0.9.2-dev. No se detallan en la informacion disponible datos como numero de tokens, composicion del dataset ni uso de RLHF o DPO, ya que no se trata de un modelo generativo de lenguaje.

## Capacidades

- Deteccion y localizacion de iconos en una pantalla con rejilla 2x2 mediante OmniParser.
- Comprension de instrucciones cortas en ruso e ingles mediante MiniLM.
- Transcripcion de dos grabaciones de audio WAV PCM mono mediante Whisper Base para seleccionar entre la primera o la segunda.
- Seleccion de una de cuatro celdas como salida (posicion 0 a 3, 0 en la esquina superior izquierda).
- Ejecucion offline en local tras instalar las dependencias.
- No dispone de generacion de texto libre, tool calling, modo thinking, vision generativa ni razonamiento multi-paso fuera de la tarea de seleccion.

## Casos de uso

- Control por voz de menus sencillos en local: el modelo transcribe dos opciones de audio y una instruccion para elegir una celda en una rejilla 2x2, util en interfaces accesibles que no pueden usar API en la nube.
- Automatizacion de escritorio offline: integrado con el runtime lopata-neuro 1.2.0, permite seleccionar iconos identificados por OmniParser en una captura de pantalla a partir de comandos hablados.
- Prototipos de investigacion sobre fusion de especialistas: sirve como caso de estudio reproducible (64 ejemplos de entrenamiento, 24 de validacion y 32 retenidos) para medir el efecto de aprender conexiones entre modelos preentrenados pequenos.
- Asistentes para personas con movilidad reducida: la entrada por audio con Whisper Base y la salida por seleccion de celda reducen la interaccion manual en pantallas con cuatro opciones.
- Evaluacion de latencia en hardware domestico: el autor mide 0,37 s por tarea tras la carga en un i9-13900KF con RTX 4090, lo que permite comparar configuraciones locales.
- Demostracion reproducible en espacios de Hugging Face: el Space neuroconstructor-study permite escuchar y comparar respuestas de los distintos ciclos frente al benchmark de 32 comandos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Aciertos antes de entrenar conexiones (independiente) | 6/32 |
| Aciertos tras entrenar conexiones (fusionado) | 18/32 |
| Latencia media antes (con modelos cargados) | 1,70 s por tarea |
| Latencia media despues (con modelos cargados) | 0,37 s por tarea |
| Hardware de medida | i9-13900KF con RTX 4090 |
| Trafico por tarea en el grafo | 132 bytes (excluye carga de imagen, OCR y driver) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El artefacto ocupa 1,077,152,563 bytes (aproximadamente 1,03 GiB); el tamano del repositorio en Hugging Face es de 1.1 GB.
- Los componentes originales son pequenos (MiniLM-L12, Whisper Base y OmniParser v2.0), por lo que la inferencia es viable en GPU de consumo; el autor reporto mediciones en una RTX 4090.
- GPU recomendadas: RTX 4090 (medida por el autor); no se detallan requisitos minimos de VRAM para otras GPU.
- Despliegue mediante el runtime `lopata-neuro` 1.2.0 (existe una wheel probada y una release de codigo fuente); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato propietario.
- Latencia: 0,37 s por tarea con los modelos cargados en i9-13900KF + RTX 4090; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOPATA Neuroconstructor Light | Paquete multimodal especialista | ~1,03 GiB empaquetado (3 componentes) | No disponible | Other / component-specific | Hugging Face + runtime lopata-neuro |
| microsoft/OmniParser-v2.0 | Detector de iconos y parser de pantalla | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| openai/whisper-base | ASR | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Encoder de texto multilingue | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |

No se dispone de modelos comparables de la misma categoria (paquetes especialistas fusionados con tarea de seleccion por voz y vision) en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy acotado: una unica tarea sintetica de seleccion de iconos en una rejilla 2x2; no es un modelo de proposito general.
- Rendimiento limitado: 18/32 aciertos en el conjunto retenido tras el entrenamiento, lo que supone un 56,25 %.
- Evaluacion realizada en un unico PC fisico y con una muestra pequena (64 de entrenamiento, 24 de validacion, 32 retenidos), por lo que la generalizacion no esta demostrada.
- Licencia "other / component-specific": las condiciones se detallan en ATTRIBUTION.md y dependen de los terminos de cada componente original; es necesario revisarlas antes de uso comercial.
- La medida de 132 bytes por tarea no incluye la carga de la imagen de origen, el subproceso de OCR ni la sobrecarga del driver, por lo que no debe interpretarse como coste total de red o sistema.
- El formato es propietario (.lopatanet) y requiere el runtime lopata-neuro 1.2.0; el paquete fue exportado desde una version de desarrollo (LOPATA 0.9.2-dev, formato de paquete 1).
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al integrar Whisper y OmniParser hereda los errores de transcripcion y deteccion de los componentes base.
- Idioma: solo ruso e ingles; no se indica soporte para castellano.
- El repositorio presenta 0 descargas y 0 likes en el momento del registro, lo que refleja un estado experimental y de baja adopcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-light
- Artefacto descargable: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-light/resolve/main/LOPATA-trio.lopatanet?download=true
- Space de estudio: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study
- Instrucciones de ejecucion: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study/blob/main/RUN.md
- Estudio y configuracion: https://huggingface.co/spaces/LOPATA-AI-Hub/neuroconstructor-study/blob/main/STUDY.md
- Atribuciones y terminos: https://huggingface.co/LOPATA-AI-Hub/neuroconstructor-light/blob/main/ATTRIBUTION.md
- Repositorio GitHub: https://github.com/PiTrolKun/LOPATA
- Perfil del autor: https://github.com/PiTrolKun
- YouTube: https://youtube.com/@lopata_ai_hub
- VK: https://vk.ru/lopata_ai_localhub
- Telegram: https://t.me/LOPATA_AI_Hub
