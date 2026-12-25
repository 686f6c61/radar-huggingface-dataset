# afsalm/aneesa-voice-ar

## Resumen

Aneesa voice models es un repositorio de conversiones a Core ML de dos modelos de reconocimiento de voz en arabe, publicado por el usuario afsalm y utilizado en la aplicacion Aneesa para iPhone con el fin de seguir la recitacion de dhikr y del Coran. El paquete incluye dos variantes: una derivada del codificador de Whisper base con salida CTC a nivel de letra y otra derivada de wav2vec2-large-xlsr-53-arabic. Ambas aceptan audio mono de 16 kHz y devuelven, para cada trama de 20 ms, una puntuacion por cada letra del vocabulario.

El paquete principal (`voice-ar-v5b-q8-fp32.mlpackage`, 22 MB) anade el calculo log-mel y el padding dentro del modelo, de modo que admite audio plano de hasta 10 segundos y ofrece puntuaciones alineadas con un vocabulario de 51 entradas. El segundo paquete (`voice-ar-w2v2-q8-fp32-v2.mlpackage`, 318 MB) es una cuantizacion a 8 bits de wav2vec2-large-xlsr-53-arabic sin cambios en los pesos.

Su relevancia radica en el despliegue en el dispositivo: cuantizacion a 8 bits con calculo en float32 sobre CPU y ejecucion sin conexion en telefonos iPhone, lo que permite alineamiento fonetico y reconocimiento acustico en tiempo real para aplicaciones religiosas y de aprendizaje de recitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper base con salida CTC a nivel de letra (variante v5b); wav2vec2 large XLSR-53 (variante w2v2) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 10 s en la variante v5b; no disponible en la variante w2v2 |
| Tipos de cuantizacion | Pesos a 8 bits con operaciones en float32 |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage); tamano total del repo 0,3 GB |

## Arquitectura y entrenamiento

La variante principal se obtiene a partir de `ridloabelian/quran-recitation-align-onnx`, que corresponde al codificador de `openai/whisper-base` adaptado con una salida CTC a nivel de letra para recitacion del Coran. La conversion a Core ML almacena los pesos en 8 bits, incorpora el paso log-mel y el padding dentro del grafo y reorganiza las puntuaciones en el vocabulario de 51 entradas compartido con la segunda variante; las letras ausentes de ese vocabulario reciben puntuaciones muy bajas.

La segunda variante procede de `jonatasgrosman/wav2vec2-large-xlsr-53-arabic`, un modelo preentrenado multilingue XLSR-53 y ajustado en arabe. En este caso no se ha realizado ningun reentrenamiento ni ajuste adicional: unicamente se ha convertido el modelo a Core ML y se ha cuantizado a 8 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento acustico de arabe con salida CTC a nivel de letra en tramas de 20 ms.
- Alineamiento de recitacion del Coran y de dhikr mediante puntuaciones por letra.
- Entrada de audio mono a 16 kHz; la variante v5b admite audio de hasta 10 s con preprocesado log-mel integrado.
- Ejecucion en dispositivo sobre CPU con pesos de 8 bits y operaciones float32.
- Vocabulario de salida de 51 entradas en la variante principal, compatible con la puntuacion de la variante anterior.
- No se menciona soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Seguimiento de dhikr en aplicaciones moviles: la variante v5b procesa audio corto continuo y devuelve puntuaciones por letra cada 20 ms, lo que permite detectar el progreso de la recitacion en el telefono sin conexion.
- Alineamiento de recitacion del Coran: el modelo base esta orientado a la alineacion a nivel de letra para recitacion, por lo que se puede usar para senalar la posicion exacta del recitador en el texto.
- Aplicaciones de aprendizaje de recitacion: las puntuaciones por letra permiten marcar errores de pronunciacion o letras omitidas y ofrecer retroalimentacion en tiempo real.
- Funcionamiento sin conexion en iPhone: al estar convertido a Core ML y cuantizado a 8 bits, el modelo se ejecuta localmente en CPU, lo que evita enviar audio a servidores externos y protege la privacidad del usuario.
- Transcripcion de audio corto en arabe: reconocimiento fonetico/lexico de clips de hasta 10 segundos en un pipeline de reconocimiento de voz en el dispositivo.
- Comparacion entre dos arquitecturas: el repositorio ofrece dos modelos en el mismo formato Core ML (Whisper base CTC y wav2vec2 large XLSR-53) para valorar exactitud y consumo en el mismo entorno de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica, la ejecucion es en CPU con Core ML; el almacenamiento requerido es de aproximadamente 22 MB para la variante v5b y 318 MB para la variante w2v2.
- GPU: no se requiere GPU; el autor indica ejecucion en CPU con calculo float32 y pesos de 8 bits.
- Ejecucion en dispositivo: disenado para iPhone; por tamano, cabe holgadamente en dispositivos de consumo actuales (22 MB y 318 MB de pesos).
- Opciones de despliegue: Core ML en iOS/macOS (formato .mlpackage). La ejecucion en servidores Linux requeriria convertir de vuelta a ONNX o PyTorch a partir de los modelos base.
- Latencia y throughput: no disponibles en la informacion proporcionada; la salida CTC se emite por trama de 20 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana de audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afsalm/aneesa-voice-ar (v5b) | No disponible (derivado de Whisper base, 74 M aprox. segun el modelo base) | Hasta 10 s de audio | No disponible | Apache-2.0 | Core ML, repo de 0,3 GB |
| afsalm/aneesa-voice-ar (w2v2) | No disponible (derivado de wav2vec2-large, ~317 M segun el modelo base) | No disponible | No disponible | Apache-2.0 | Core ML, peso de 318 MB |
| jonatasgrosman/wav2vec2-large-xlsr-53-arabic | No disponible en la informacion proporcionada | No disponible | No disponible | Apache-2.0 | Hugging Face / PyTorch |
| ridloabelian/quran-recitation-align-onnx | No disponible en la informacion proporcionada | No disponible | No disponible | Apache-2.0 | ONNX |

## Limitaciones y advertencias

- Modelo especializado en arabe y en el dominio de recitacion del Coran y dhikr; su precision fuera de ese dominio no esta documentada.
- La variante v5b solo admite audio de hasta 10 segundos por inferencia; audios mas largos requieren segmentacion.
- La variante w2v2 no se ha reentrenado: proviene de un ajuste sobre arabe estandar, por lo que la recitacion coranica puede no estar tan alineada con su distribucion.
- El vocabulario de salida se ha reorganizado a 51 entradas; las letras existentes en el modelo original pero ausentes de ese vocabulario puntuan muy bajo y, por tanto, se pierde cobertura.
- No hay benchmarks publicados que respalden la calidad de la cuantizacion a 8 bits ni su impacto en la tasa de error de caracteres.
- No se indica el pipeline de la tarea en la ficha de Hugging Face (aparece como "no disponible"); la tabulacion de trama y el formato de salida han de verificarse contra el codigo de integracion.
- Licencia Apache-2.0: permite uso comercial, pero conviene mantener los avisos de licencia de los modelos base (ridloabelian y jonatasgrosman) y comprobar que las conversiones no alteran los terminos.
- Al ser conversion a Core ML, la inferencia queda ligada al ecosistema Apple; no hay artefactos para Linux o Windows en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/afsalm/aneesa-voice-ar
- Modelo base (variante v5b): https://huggingface.co/ridloabelian/quran-recitation-align-onnx
- Modelo base (variante w2v2): https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-arabic
- Modelo de referencia de Whisper base: https://huggingface.co/openai/whisper-base
