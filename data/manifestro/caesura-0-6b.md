# manifestro/caesura-0.6B

## Resumen

Caesura es un modelo de texto a voz (TTS) de tipo speech language model desarrollado por Manifestro, entrenado sobre conversacion real no guionizada para que el habla generada incluya muletillas, pausas y vacilaciones de forma natural, sin insertarlas mediante reglas ni reescritura previa del texto con un LLM. El modelo tiene aproximadamente 620 millones de parametros (636.974.080 segun los metadatos del Hub) y se distribuye bajo licencia Apache 2.0, con soporte para kazajo, ruso e ingles.

La version 1.3 incorpora emocion derivada del propio texto y un parametro opcional `emotion=` (happy, sad, angry, surprised, fearful), ademas de entonacion interrogativa ascendente en ruso. El modelo usa el codec Mimi y la libreria `caesura-tts`, con 23 voces inventadas por el modelo y clonacion de voz a partir de clips de 3 a 10 segundos. Su relevancia actual radica en que cubre un nicho poco atendido: TTS conversacional expresivo para kazajo y ruso con licencia permisiva y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech language model con codec Mimi (detalles internos no disponibles) |
| Parametros totales | 636.974.080 (~620M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un speech language model que opera sobre el codec Mimi, lo que implica una representacion discreta del audio en tokens y una generacion autorregresiva sobre esas unidades. No se detallan en la informacion disponible el numero de capas, dimensiones, mecanismo de atencion ni la composicion exacta del dataset de preentrenamiento.

El entrenamiento se realizo sobre conversacion real no guionizada, lo que explica que las muletillas y pausas emerjan del propio modelo. La version 1.3 se ajusto con datos de habla emocional: KazEmoTTS, dialogos emocionales en ruso y NonverbalTTS. La model card reporta mejoras medibles con emotion2vec+ en kazajo (felicidad de 0.01 a 0.28, enfado de 0.01 a 0.19, tristeza de 0.26 a 0.39) y en ruso (sorpresa de 0.04 a 0.39, felicidad de 0.28 a 0.43). Como contrapartida, el ingles inserta menos muletillas en nivel 1 (6,2 frente a 8,4 por 100 palabras) y UTMOS en kazajo baja 0,07 en lineas neutras. La version 1.2 anadio kazajo y ruso con BPE cirilico, deteccion automatica de idioma o parametro `lang=`, 23 voces y clonacion desde clips WAV, MP3, OGG/Opus y M4A.

## Capacidades

- Generacion de voz a 24 kHz mono en kazajo, ruso e ingles, con deteccion automatica de idioma o seleccion explicita.
- Control de expresividad mediante un dial de tres niveles: 0 calmado, 1 animado, 2 muy animado.
- Insercion natural de muletillas, pausas y vacilaciones generadas por el modelo.
- Emocion inferida del texto y parametro opcional `emotion=` con cinco valores (happy, sad, angry, surprised, fearful).
- Entonacion interrogativa ascendente en ruso (+2,9 semitonos respecto a la misma frase afirmativa).
- 23 voces predefinidas inventadas por el modelo, cada una nacida hablando un idioma pero capaz de hablar los tres.
- Clonacion de voz a partir de clips de 3 a 10 segundos en WAV, MP3, OGG/Opus y M4A.
- Escritura de numeros como palabras en kazajo y ruso.
- No dispone de capacidades de vision, audio de entrada, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de sintesis de voz.

## Casos de uso

- Atencion al cliente automatizada en kazajo y ruso: el modelo genera respuestas habladas con pausas y muletillas naturales, lo que reduce la sensacion de locucion robotica en llamadas o mensajes de voz de soporte.
- Audiolibros y contenido editorial: el dial de expresividad y el control de emocion permiten adaptar la interpretacion a narracion neutra (nivel 0) o dialogos animados (nivel 2) sin reescribir el texto.
- Doblaje y localizacion de videojuegos o cortos: la clonacion desde clips de 3 a 10 segundos permite mantener la voz de un personaje en los tres idiomas soportados.
- Asistentes de voz embebidos: con ~620M de parametros y pesos safetensors, el modelo es candidato para despliegue en GPU de gama media o consumer, sirviendo respuestas habladas en aplicaciones de kiosco o automocion.
- Accesibilidad y lectura de pantalla: la generacion de numeros como palabras en kazajo y ruso facilita la lectura comprensible de cifras, importes y fechas en interfaces para personas con discapacidad visual.
- Prototipado de agentes conversacionales: al integrarse via PyPI (`caesura-tts`) y CLI (`caesura-say`), permite generar rapidamente muestras de voz para evaluar guiones de dialogo antes de contratar locucion humana.
- Contenido educativo en kazajo: la escasez de TTS abiertos de calidad en kazajo convierte al modelo en una opcion practica para materiales didacticos y cursos en linea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de emocion con emotion2vec+ y datos comparativos entre versiones (1.2 frente a 1.3), sin tablas de MMLU, HumanEval, GSM8K ni equivalentes de TTS como MOS o WER completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~620M de parametros, la inferencia en fp16 requiere del orden de 1,3 GB de pesos mas el overhead del codec Mimi y del runtime, pero no se confirma en la documentacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de ~620M de parametros, aunque no se especifican modelos concretos.
- Opciones de despliegue: libreria Python `caesura-tts` (PyPI) y CLI `caesura-say`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caesura 0.6B | ~620M | No disponible | kk, ru, en | Apache 2.0 | Hugging Face, PyPI, GitHub |
| Alternativas de TTS abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada sobre modelos comparables de la misma categoria (TTS expresivo abierto con soporte de kazajo y ruso), por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card reconoce que el ingles y el ruso siguen siendo debiles en enfado, miedo y tristeza, y que el control de emocion es mas fuerte en kazajo que en ruso.
- En la version 1.3, el ingles inserta menos muletillas en nivel 1 que en 1.2 y UTMOS en kazajo baja 0,07 en lineas neutras.
- No hay informacion sobre sesgos de generacion, riesgo de alucinacion de contenido hablado ni comportamiento en textos fuera de dominio.
- La longitud de contexto no esta documentada, por lo que no se conoce el limite maximo de texto por llamada.
- La clonacion de voz plantea riesgos de suplantacion; la licencia Apache 2.0 no impone restricciones de uso etico, por lo que el cumplimiento normativo en materia de deepfakes recae en el desplegador.
- El modelo es exclusivamente de texto a voz: no admite audio de entrada, vision ni razonamiento, y no debe evaluarse como LLM general.
- No se documentan cuantizaciones soportadas ni formatos distintos de safetensors, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/manifestro/caesura-0.6B
- Paper: https://arxiv.org/abs/2612.05410
- Demo en Spaces: https://huggingface.co/spaces/manifestro/caesura
- Muestras de audio: https://manifestro.io/models/caesura
- GitHub: https://github.com/Manifestro/caesura
- PyPI: https://pypi.org/project/caesura-tts/
