# Kritrim-lab/swar-s1

## Resumen

Swar S 1 es el primer modelo publicado del proyecto Swar, un sistema de síntesis de voz (text-to-speech) para nepalí desarrollado por Kritrim-lab. Se trata de un modelo experimental de voz femenina única que cubre siete estilos de habla (neutro más seis emociones) y que fue escrito y entrenado desde cero en PyTorch, sin pesos preentrenados de terceros. El pipeline es el clásico de TTS en dos etapas: un modelo acústico que convierte texto en mel-espectrograma y un vocoder neuronal que lo convierte en audio a 22.050 Hz mono.

El modelo acústico emplea un decodificador basado en flow matching con alineamiento y predicción de duraciones, mientras que el vocoder sigue una arquitectura generativa tipo Vocos. El conjunto pesa unos 0,1 GB en el repositorio: 68 MB para el modelo acústico (16,9 M de parámetros, pesos promediados tras 295.000 pasos) y 54 MB para el vocoder (13,5 M de parámetros, 220.000 pasos). Es relevante porque cubre una lengua de bajos recursos como el nepalí con un modelo ligero que se ejecuta en CPU, y porque publica pesos y código con licencias permisivas (CC BY 4.0 para los pesos, MIT para el código).

La entrada debe estar en escritura devanagari; el modelo no expande abreviaturas, decimales ni símbolos, y rechaza caracteres fuera de devanagari y puntuación básica. Los estilos se controlan con etiquetas insertadas en el texto (`[happy]`, `[sad]`, etc.) que persisten hasta la siguiente etiqueta o el final del texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: modelo acústico con decodificador de flow matching, alineamiento y duraciones; vocoder generativo tipo Vocos |
| Parámetros totales | 30,4 M (16,9 M modelo acústico + 13,5 M vocoder) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por fragmentos de texto; sin ventana de contexto definida) |
| Tipos de cuantización | no disponible (pesos distribuidos en punto flotante `.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | nepalí (ne), solo escritura devanagari |
| Licencia | pesos CC BY 4.0; código MIT |
| Formato de pesos | PyTorch `.pt` (`swar_acoustic.pt`, `swar_vocoder.pt`) |

## Arquitectura y entrenamiento

El sistema sigue un pipeline secuencial: texto nepalí en devanagari, codificador, módulo de alineamiento y predicción de duraciones, decodificador de flow matching que genera el mel-espectrograma, y vocoder que produce la forma de onda final a 22.050 Hz en mono. El modelo acústico tiene 16,9 M de parámetros y se distribuye con pesos promediados (weight averaging) tras 295.000 pasos de entrenamiento; el vocoder, con 13,5 M de parámetros, acumula 220.000 pasos. Ambos se entrenaron desde cero, sin inicialización desde pesos preentrenados, lo que constituye la principal particularidad técnica del proyecto.

Los datos de entrenamiento provienen del dataset AI4Bharat Rasa (nepalí, hablante femenina), con aproximadamente 28,7 horas en total: 21,2 horas en estilo neutro y 7,5 horas repartidas entre seis emociones. El dataset está bajo CC BY 4.0 y el repositorio no redistribuye audio ni texto de entrenamiento. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineamiento posteriores al entrenamiento supervisado. Los ficheros publicados son solo de inferencia: se han omitido el estado del optimizador y los discriminadores, por lo que no es posible reanudar el entrenamiento desde ellos.

## Capacidades

- Síntesis de voz en nepalí a partir de texto en devanagari, con salida de audio a 22.050 Hz mono.
- Siete estilos de habla: neutro (sin etiqueta) y seis emociones controladas por etiquetas en el texto: `[angry]`, `[disgusted]`, `[fearful]`, `[happy]`, `[sad]`, `[surprised]`.
- Control de velocidad mediante el parámetro `--speed` (valores por encima de 1 aceleran el habla).
- Control de calidad/velocidad del decodificador con `--steps` (32 por defecto; menos pasos implican mayor rapidez y menor calidad).
- Control de variación con `--temperature` (1.0 por defecto; valores bajos producen una voz más plana y robótica).
- Lectura de dígitos como palabras nepalíes.
- Ejecución en CPU, sin requerir GPU.
- Modo de habla en vivo (`say.py`) en Linux con PipeWire.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Accesibilidad para lectores de pantalla en nepalí: el modelo puede convertir texto devanagari en voz sintética comprensible ejecutándose en CPU, lo que permite integrarlo en dispositivos de gama baja o entornos sin GPU.
- Audiolibros y contenido narrado en nepalí: con 28,7 horas de datos de una hablante femenina y control de velocidad, es adecuado para narrar textos largos divididos en fragmentos, aplicando etiquetas de estilo para dar matices en diálogos.
- Sistemas de respuesta por voz (IVR) para servicios públicos o atención telefónica en nepalí: la inferencia en CPU y el reducido tamaño del modelo (0,1 GB) facilitan el despliegue en servidores modestos o en el borde.
- Prototipado de asistentes conversacionales en nepalí: al ser un modelo ligero y de código abierto, sirve para validar pipelines de TTS antes de invertir en modelos mayores o en datos propios.
- Investigación en TTS para lenguas de bajos recursos: el código escrito desde cero y los pesos publicados permiten estudiar el efecto del flow matching y del vocoder tipo Vocos en una lengua con pocos recursos, así como experimentar con estilos.
- Generación de material educativo o de divulgación en nepalí: lectura de textos con dígitos convertidos a palabras y posibilidad de marcar fragmentos con estilos para enfatizar contenidos.
- Pruebas de doblaje o previsualización de guiones: generar una pista de voz rápida para validar duraciones y ritmo antes de una grabación profesional, ajustando `--speed` y `--steps`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; el modelo está pensado para ejecutarse en CPU. En GPU, el conjunto de pesos (unos 122 MB en punto flotante) cabría en cualquier GPU con al menos 1 GB de memoria, aunque no se documentan requisitos formales.
- GPU recomendadas: no disponibles; el autor indica explícitamente que funciona en CPU.
- GPU de consumo: cualquier GPU moderna podría alojarlo por tamaño, pero no hay datos de rendimiento ni soporte documentado para aceleración por GPU.
- Opciones de despliegue: script oficial `synth.py` (síntesis a fichero WAV) y `say.py` (habla en vivo en Linux con PipeWire), ambos desde el repositorio de GitHub con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles. El único parámetro relacionado es `--steps` (32 por defecto), que permite reducir el coste del decodificador a cambio de calidad.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swar S 1 (Kritrim-lab) | TTS flow matching + Vocos | 30,4 M (16,9 M + 13,5 M) | Nepalí | Pesos CC BY 4.0, código MIT | Hugging Face y GitHub |
| Modelos TTS multilingües de gran escala (p. ej. familia XTTS) | TTS neuronal | No disponible en la información proporcionada | Múltiples | No disponible | No disponible |
| Vocoders tipo Vocos genéricos | Vocoder | No disponible en la información proporcionada | No aplica (vocoder) | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (TTS para nepalí), por lo que la comparación cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Pronunciación incorrecta de palabras poco o nada vistas en entrenamiento, como préstamos del inglés ("CLI"); el autor recomienda reescribirlas en devanagari según su sonido.
- Las preguntas tienen una entonación ascendente menor que la de la hablante real.
- Aparición ocasional de momentos con volumen alto o sonido robótico.
- Las emociones son sutiles y no existe control de intensidad; los estilos afectan sobre todo a volumen y ritmo.
- Entrada restringida a devanagari y puntuación básica: no se expanden abreviaturas, decimales ni símbolos, y se rechazan caracteres fuera de ese conjunto.
- Una sola voz (femenina) y un solo idioma (nepalí); no hay soporte multilingüe.
- Riesgo de alucinación acústica: al ser un modelo generativo, puede producir artefactos o pronunciaciones erróneas no presentes en el texto.
- Sesgos derivados de los datos: el modelo reproduce las características de una única hablante del dataset AI4Bharat Rasa, sin diversidad de voces ni de variedades dialectales.
- Uso responsable: es voz sintética modelada sobre grabaciones de una persona real; no debe emplearse para suplantar, engañar sobre quién habla ni atribuir contenido a la hablante original. Debe indicarse a los oyentes que el audio es sintético.
- Licencia: los pesos son CC BY 4.0 (uso comercial permitido con atribución a Swar S 1 de kritrim-lab y al dataset AI4Bharat Rasa); el código es MIT. Es necesario cumplir la atribución en ambos casos.
- Los ficheros publicados no permiten reanudar el entrenamiento (sin estado del optimizador ni discriminadores).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kritrim-lab/swar-s1
- Repositorio de código: https://github.com/kritrim-lab/Swar
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/Rasa
