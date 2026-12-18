# erkint/zerre-tts-kurmanci

## Resumen

Zerre Kurmancî es un modelo de síntesis de voz (text-to-speech) de una sola voz para kurmancî (kurdo septentrional), desarrollado por el usuario erkint como un ajuste fino del modelo base Zerre Turkish. Convierte texto en alfabeto latino a audio a 24 kHz mediante una arquitectura de dos etapas: primero transforma el texto en fonemas con eSpeak NG (voz `ku`) y después sintetiza la señal de audio con un grafo ONNX ejecutado por ONNX Runtime Web.

El modelo destaca por su despliegue en navegador: tanto la conversión a fonemas como la síntesis se ejecutan íntegramente en el dispositivo del usuario, sin servidor. El grafo ONNX ocupa 21,4 MB en FP32 e incorpora ajustes de temporización y entonación, mientras que los pesos de inferencia en PyTorch ocupan 18,2 MB (paso 25.000). El repositorio, sin embargo, muestra un tamaño de 0,0 GB y cero descargas en el momento de la consulta.

Su relevancia radica en cubrir una lengua con recursos limitados (kurmancî) con un modelo ligero y ejecutable en el cliente, aunque condicionado por un corpus de entrenamiento reducido (3.636 clips, 6 horas y 9 segundos) y de naturaleza religiosa, lo que limita su calidad fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: eSpeak NG (texto a fonemas) + grafo ONNX de síntesis (base: Zerre Turkish) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | FP32 (grafo ONNX de 21,4 MB); pesos PyTorch de 18,2 MB |
| Idiomas soportados | kurmancî (kurdo septentrional, código `ku`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`), JSON de metadatos (`model.json`), PyTorch (`inference.pt`), sumas SHA-256 (`SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline TTS de dos etapas. La primera etapa, eSpeak NG con la voz `ku`, convierte el texto kurmancî en alfabeto latino a una secuencia de fonemas. La segunda etapa es un grafo ONNX (21,4 MB, FP32) que sintetiza audio a 24 kHz a partir de esos fonemas; el grafo incluye ajustes de temporización y entonación, reduce el zumbido periódico en consonantes sordas y modula pausas, duraciones vocálicas y tono durante la síntesis. El archivo `model.json` define el inventario de fonemas, el identificador de voz `KM01` y los metadatos de salida a 24 kHz.

El entrenamiento parte de Zerre Turkish (modelo base `erkint/zerre-tts`) y se prolonga durante 25.000 pasos. El corpus se filtró por calidad y se deduplicó, reteniendo 3.636 clips y 6 horas y 9 segundos de audio de 11.650 candidatos procedentes de 114 suras. Las particiones de entrenamiento, validación y test usan suras distintas: entrenamiento con 3.463 clips (5 h 43 m 44 s), validación con 83 clips (7 m 50 s) y test con 90 clips (8 m 35 s). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz (text-to-speech) de una sola voz (`KM01`) para kurmancî en alfabeto latino.
- Conversión de texto a fonemas mediante eSpeak NG con la voz `ku`.
- Salida de audio a 24 kHz con ajustes de pausas, duración vocálica y tono.
- Ejecución local en navegador mediante ONNX Runtime Web, sin servidor.
- Control de velocidad de habla en la demo de navegador.
- Inferencia local en Python 3.10+ con eSpeak NG instalado.
- No se documentan capacidades de visión, audio de entrada, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Lectura de texto kurmancî en aplicaciones web: el modelo se integra con ONNX Runtime Web para leer en voz alta contenido en kurmancî directamente en el navegador del usuario, sin enviar texto a un servidor y con un grafo de 21,4 MB.
- Accesibilidad para hablantes de kurmancî: permite convertir artículos, avisos o mensajes en audio para personas con discapacidad visual o dificultades de lectura, aprovechando la ejecución local en el cliente.
- Aprendizaje de idioma: los estudiantes de kurmancî pueden escuchar pronunciaciones de frases de ejemplo (como las incluidas en la demo) con control de velocidad para practicar la cadencia.
- Contenido educativo y cultural: narración de textos breves en kurmancî para materiales didácticos o páginas culturales, dado que el modelo se entrenó con narración de lectura.
- Prototipado de asistentes de voz en kurmancî: sirve como base para experimentos de interfaz voz-texto en una lengua con pocos recursos, con despliegue ligero en el cliente.
- Investigación en TTS de bajos recursos: el modelo y su pipeline (eSpeak NG + ONNX) ofrecen un punto de partida reproducible para ajustar síntesis de voz en lenguas minoritarias con corpus pequeños.
- Generación de audio sin conectividad: al ejecutarse en el dispositivo, es adecuado para aplicaciones offline en las que no hay acceso a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el grafo ONNX ocupa 21,4 MB en FP32 y los pesos PyTorch 18,2 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; al ser un modelo de 21,4 MB, la inferencia puede ejecutarse en CPU sin necesidad de GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del grafo; no se documentan requisitos mínimos concretos.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en Python (script `say_onnx.py`), y pesos PyTorch (`inference.pt`); requiere eSpeak NG con la voz `ku` para la etapa de fonemas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base Zerre Turkish (`erkint/zerre-tts`) es el único referente directo citado, del que este modelo es un ajuste fino para kurmancî; no se aportan métricas comparativas de parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- El modelo tiene una única voz (`KM01`); no soporta cambio de hablante.
- El habla conversacional puede conservar la cadencia del material religioso leído usado en el entrenamiento (114 suras), lo que puede resultar inadecuado para dominios coloquiales.
- La calidad de escucha entre dialectos y estilos de habla no se ha medido.
- El corpus de entrenamiento es reducido (3.636 clips, 6 horas y 9 segundos), lo que limita la cobertura de vocabulario y estilos.
- Solo acepta texto kurmancî en alfabeto latino; no se documenta soporte para otras variantes del kurdo ni otros alfabetos.
- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El repositorio figura con 0,0 GB de tamaño y cero descargas en la información consultada, lo que puede indicar disponibilidad limitada o reciente.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica en sentido estricto a un TTS, pero sí la fidelidad de la pronunciación, no medida).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erkint/zerre-tts-kurmanci
- Archivos del modelo: https://huggingface.co/erkint/zerre-tts-kurmanci/tree/main
- Modelo base: https://huggingface.co/erkint/zerre-tts
- Demo en navegador: https://erkinemreta1.github.io/zerre-tts-kurmanci/
- Código fuente: https://github.com/erkinemreta1/zerre-tts-kurmanci
- Guía de CLI: https://github.com/erkinemreta1/zerre-tts-kurmanci/blob/main/docs/cli.md
- Fuente del corpus: https://quranbikurdi.com/
