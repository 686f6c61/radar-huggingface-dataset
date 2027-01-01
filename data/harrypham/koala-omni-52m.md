# harrypham/koala-omni-52m

## Resumen
Koala-Omni-52M es un modelo de texto a voz (TTS) de 52 millones de parámetros desarrollado por Harry Pham en Melipy AI Labs, distribuido en tres ficheros ONNX cuantizados a INT8 que suman 67,7 MB y que se ejecuta íntegramente en CPU sin necesidad de PyTorch. Deriva de modelos mayores (ResembleAI/chatterbox-turbo, ResembleAI/chatterbox y openbmb/VoxCPM2) mediante destilación, sin que contenga pesos de los profesores. Una única red sintetiza voz en inglés, español de América Latina y vietnamita del norte, con voces individuales de 17 KB cada una.

El modelo destaca por su expresividad acústica: admite etiquetas como `[laugh]`, `[chuckle]`, `[sigh]`, `[gasp]` y `[cough]` insertadas en el texto para generar risas, suspiros, jadeos o toses. Está pensado para despliegue on-device: 24 kHz de frecuencia de muestreo, inferencia en CPU y un tamaño total inferior a 70 MB lo hacen adecuado para aplicaciones en móviles, navegadores o dispositivos embebidos con recursos muy limitados.

Su relevancia radica en demostrar que un modelo TTS multilingüe y expresivo puede ocupar menos de 100 MB y ejecutarse sin GPU, algo poco habitual. La licencia MIT facilita su integración comercial. El autor lo presenta como un trabajo independiente, no asociado a Resemble AI ni a OpenBMB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal ligera de 52 M de parámetros; no se detalla la topología interna) |
| Parámetros totales | 52 millones |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto prolongado; entrada por enunciado) |
| Tipos de cuantización | INT8 (texto y flujo de red); vocoder a precisión completa en la evaluación, INT8 en los ficheros liberados |
| Idiomas soportados | inglés, español (variante latinoamericana) y vietnamita (variante del norte) |
| Licencia | MIT |
| Formato de pesos | ONNX (tres ficheros, 67,7 MB en total) |

## Arquitectura y entrenamiento
El modelo es una red destilada de 52 millones de parámetros que sintetiza audio a 24 kHz. No se detalla en la información disponible la arquitectura interna (transformer, flujo normalizador, vocoder, etc.). La model card indica que se compone de tres ficheros ONNX —red de texto, red de flujo y vocoder— cuantizados a INT8 para ejecución en CPU. Las voces se almacenan como ficheros independientes de 17 KB, lo que permite cambiar de hablante con un coste de almacenamiento mínimo.

El entrenamiento se realizó por destilación: la red pequeña se entrenó con voz generada por modelos mayores (ResembleAI/chatterbox-turbo, ResembleAI/chatterbox y openbmb/VoxCPM2), sin incluir sus pesos. El autor etiqueta el modelo como fine-tune en Hugging Face por falta de una etiqueta específica de destilación. No se dispone de datos sobre número de tokens o horas de audio de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. En el front-end de texto a fonemas, el inglés usa `misaki` (que descarga `en_core_web_sm` de spaCy) y opcionalmente eSpeak NG para palabras ausentes del diccionario; el español y el vietnamita usan reglas propias en `spanish.py` y `vietnamese.py`.

## Capacidades
- Síntesis de voz expresiva en inglés, español y vietnamita, con voces diferenciadas: Daisy (femenina, por defecto, en inglés y español), Kilo (masculina en inglés) y Linh (femenina en vietnamita del norte).
- Etiquetas de sonido no verbal insertables en el texto: `[laugh]`, `[chuckle]`, `[sigh]`, `[gasp]` y `[cough]`.
- Control de variabilidad mediante semilla (`--seed`), que produce distintas lecturas de la misma frase.
- Soporte de frases mixtas en vietnamita con palabras en inglés (lectura como inglés o forzada entre llaves).
- Conversión de texto a fonemas gestionada por el front-end (misaki para inglés, reglas para español y vietnamita).
- Ejecución en CPU sin dependencias de PyTorch, pensada para entornos on-device.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes: es un modelo exclusivamente de texto a voz.

## Casos de uso
- **Asistentes de voz en aplicaciones móviles**: el modelo ocupa 67,7 MB y corre en CPU, por lo que puede empaquetarse en una app iOS o Android para leer respuestas, notificaciones o guías paso a paso sin conexión ni GPU. Su soporte de inglés, español y vietnamita cubre aplicaciones multilingües.
- **Atención al cliente automatizada en IVR**: se integra en sistemas telefónicos o de chat con voz para generar respuestas en tiempo real. Las etiquetas `[sigh]` o `[chuckle]` permiten añadir naturalidad a las interacciones y reducir la rigidez percibida.
- **Lectura de contenidos en dispositivos embebidos o navegador**: con tres ficheros ONNX se puede desplegar en el cliente web (WebAssembly/ONNX Runtime) para leer artículos, páginas de accesibilidad o avisos sin enviar texto a la nube, lo que favorece la privacidad.
- **Aplicaciones de accesibilidad**: narración de pantallas, mensajes y contenidos para usuarios con discapacidad visual, en dispositivos de bajo coste donde no hay GPU disponible.
- **Generación de contenido multimedia y doblaje ligero**: producción de voces en off expresivas para vídeos cortos, presentaciones o cursos, usando las variantes Daisy, Kilo y Linh y los efectos de risa o suspiro para enriquecer la locución.
- **Prototipado de interfaces conversacionales**: desarrolladores que necesitan validar rápidamente un prototipo de agente de voz sin infraestructura de GPU pueden usar el modelo local para generar audio y evaluar la experiencia.
- **Educación y aprendizaje de idiomas**: pronunciación controlada de frases en inglés, español y vietnamita con entonación variable, útil para ejercicios de escucha y repetición en aplicaciones de autoaprendizaje.

## Benchmarks y rendimiento
La evaluación se realizó con UTMOS (puntuación automática de naturalidad de 1 a 5, no diseñada para español ni vietnamita) y transcripción con Cohere Transcribe 2. Las líneas usadas para seleccionar el checkpoint coinciden con las de evaluación, por lo que los resultados pueden ser algo optimistas. Se midió con las redes de texto y flujo en INT8 y el vocoder a precisión completa.

| Métrica | Inglés, Daisy | Inglés, Kilo | Español, Daisy | Vietnamita, Linh |
|---|---|---|---|---|
| UTMOS, frases | 4,16 | 3,67 | 3,65 | 3,23 |
| UTMOS del profesor | 4,22 | 3,81 | 3,76 | 3,38 |
| Errores de palabra en frases | 0,7 % | 1,7 % | 0,8–1,2 % | 0,6–1,0 % (sílabas) |
| Palabras sueltas correctas | 231 de 246 | 216 de 246 | 122 de 150 | 143 de 150 |
| Sonido correcto para una etiqueta | no medido | no medido | 90 de 120 | 70 de 120 |

Con los ficheros liberados (vocoder INT8) y ejecutados en su motor C++: español con 1,4 % de errores de palabra, 35 de 50 palabras correctas y UTMOS 3,64; vietnamita con 0,6 % de errores de sílaba, 45 de 50 palabras correctas y UTMOS 3,17. El reconocedor acertó todas las palabras en 21 de las 23 muestras de la model card; en dos muestras en inglés con hora transcribió «six to fifteen» por «6:15».

## Requisitos de hardware
- **VRAM estimada**: no requiere GPU; 67,7 MB de pesos ONNX pueden residir en memoria RAM o incluso en caché. En CPU, la huella de memoria es mínima.
- **GPU recomendadas**: no son necesarias; el modelo está diseñado para CPU. Cualquier GPU (incluidas integradas o consumer) puede ejecutarlo si el runtime ONNX lo permite.
- **Consumer GPU**: cabe en cualquier tarjeta o dispositivo, incluso en móviles y microcontroladores con memoria suficiente.
- **Opciones de despliegue**: ONNX Runtime (Python con `infer.py` incluido en el repositorio), motor C++ propio del autor, y cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime Web o móvil). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no se publican cifras de latencia ni de throughput. El ejemplo de uso en Python usa `threads=2`, lo que indica que la inferencia es multihilo en CPU, pero no se dan valores concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koala-Omni-52M | 52 M | no disponible | en, es, vi | MIT | Hugging Face (ONNX, 67,7 MB) |
| Koala-Solo-52M | 52 M | no disponible | en | no disponible en la información | Hugging Face |
| ResembleAI/chatterbox | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| openbmb/VoxCPM2 | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |

No se dispone de datos de parámetros, contexto ni licencia de los modelos base en la información proporcionada, por lo que la comparación cuantitativa detallada no está disponible. Koala-Omni-52M se posiciona como la versión multilingüe y expresiva de Koala-Solo-52M, manteniendo el mismo tamaño.

## Limitaciones y advertencias
- **Sesgos conocidos**: no se documentan; al ser un modelo destilado de profesores concretos, puede heredar sesgos de esos modelos, pero no hay datos disponibles.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero la model card advierte de errores de pronunciación en importes y horas; recomienda deletrear importes con guion («seventeen dollars and seventy-five cents») porque el modelo los lee mal en algunos casos.
- **Limitaciones de contexto o idioma**: el español es de variante latinoamericana y el vietnamita del norte; no hay voces para otras variantes. En vietnamita, las palabras que no son sílabas vietnamitas se leen como inglés salvo que se encierren entre llaves. El reconocedor falló en la lectura de horas («6:15» como «six to fifteen»).
- **Licencia**: MIT, lo que permite uso comercial, modificación y redistribución con atribución. No obstante, eSpeak NG (opcional como fallback en inglés) es GPL-3.0-or-later y no se incluye en el repositorio; su uso puede imponer obligaciones adicionales.
- **Caveats para producción**: los resultados de UTMOS se midieron con vocoder a precisión completa, mientras que los ficheros liberados usan vocoder INT8, con puntuaciones ligeramente inferiores en la evaluación del motor C++. Las líneas de evaluación coinciden con las de selección de checkpoint, por lo que las métricas pueden estar sesgadas al alza. UTMOS no está diseñado para español ni vietnamita y solo debe compararse dentro de un mismo idioma. El modelo no incluye datos sobre estabilidad en textos muy largos ni sobre voces fuera de las tres documentadas.

## Enlaces
- Hugging Face: https://huggingface.co/harrypham/koala-omni-52m
- Demo en navegador: https://huggingface.co/spaces/harrypham/koala-solo-52m-demo
- Koala-Solo-52M: https://huggingface.co/harrypham/koala-solo-52m-en
- misaki (front-end de texto a fonemas): https://github.com/hexgrad/misaki
- Modelo base ResembleAI/chatterbox-turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Modelo base ResembleAI/chatterbox: https://huggingface.co/ResembleAI/chatterbox
- Modelo base openbmb/VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
