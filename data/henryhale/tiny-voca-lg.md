# henryhale/tiny-voca-lg

## Resumen

tiny-voca-lg es un modelo de síntesis de voz (text-to-speech) para luganda, una lengua bantú hablada principalmente en Uganda, desarrollado por henryhale. Se trata de un ajuste fino del modelo inglés n4ze3m/tiny-voca (Apache-2.0) sobre las grabaciones de luganda del corpus WaxalNLP, en concreto sobre el subconjunto CraneAILabs/waxal-lug-clean. El resultado es un modelo extremadamente compacto, de 4.537.291 parámetros (aproximadamente 4,5 millones), que genera audio mono a 24 kHz con dos voces: F2 (femenina) y M2 (masculina).

La relevancia de este modelo radica en su tamaño reducido y su ligereza computacional: con solo 18 MB en float32 y versiones cuantizadas de hasta 3,3 MB en Q4_0, es viable ejecutarlo en navegador mediante onnxruntime-web, en CPU o en dispositivos con recursos muy limitados. Esto lo convierte en una pieza útil para aplicaciones de accesibilidad, lectura de contenido o interfaces de voz en contextos donde no hay GPU disponible y donde el luganda carece de soluciones TTS comerciales.

El modelo se distribuye con pesos en PyTorch (float32), ONNX (opset 17, float32) y GGUF en cuatro cuantizaciones (F32, F16, Q8_0 y Q4_0), lo que facilita su integración en distintos ecosistemas de inferencia. La licencia de los pesos es CC BY-SA 4.0, mientras que el código, incluido el front-end de luganda, es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en el diseño de tiny-voca; no se detalla en la model card) |
| Parámetros totales | 4.537.291 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; límite de 512 tokens y 32 segundos de audio por llamada |
| Tipos de cuantización | F32, F16, Q8_0, Q4_0 (GGUF); float32 en PyTorch y ONNX |
| Idiomas soportados | Luganda (lg) |
| Licencia | CC BY-SA 4.0 (pesos); Apache-2.0 (código) |
| Formato de pesos | PyTorch (.pt), ONNX (opset 17), GGUF (F32, F16, Q8_0, Q4_0) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces | F2 (femenina) y M2 (masculina) |
| Checkpoint | Paso 4.000 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base tiny-voca; se sabe que es un modelo TTS de pequeño tamaño que trabaja a partir de identificadores de fonemas y valores de estrés, y que devuelve la forma de onda directamente. El grafo ONNX recibe como entradas los tokens de fonemas, el estrés, la voz, la velocidad y los parámetros de tono (pitch shift y pitch range), y produce el audio y las duraciones. El texto se convierte a identificadores fuera del grafo mediante el front-end de luganda (`lug.py` / `lug.js`), que mapea la ortografía del luganda sobre el inventario de fonemas del modelo inglés original, sin añadir símbolos nuevos.

El ajuste fino se realizó sobre 3,2 horas de audio tras el corte y la alineación: 95 minutos de la voz F2 y 96 minutos de la voz M2, con 1.040 fragmentos de entrenamiento y 39 de validación de entre 4 y 18 segundos. Se partió de los pesos del tiny-voca inglés (`--init-weights`), con 4.000 pasos, lotes de 9.000 frames por GPU y tasa de aprendizaje 2e-4, sobre dos GPUs Kaggle T4 en paralelo de datos durante aproximadamente una hora. Las grabaciones largas de Waxal se cortaron en las pausas entre palabras, y las duraciones de los fonemas se obtuvieron por alineación forzada con facebook/wav2vec2-lv-60-espeak-cv-ft, usado únicamente para etiquetar los datos de entrenamiento.

## Capacidades

- Síntesis de voz en luganda a partir de texto escrito, con conversión de ortografía a fonemas mediante reglas de pronunciación.
- Dos voces seleccionables: F2 (femenina) y M2 (masculina).
- Control de velocidad de habla (`--speed`), desplazamiento de tono (`--pitch-shift`, donde 0,058 equivale aproximadamente a un semitono) y rango de tono (`--pitch-range`).
- Inferencia en PyTorch, ONNX Runtime y onnxruntime-web (navegador), además de formatos GGUF para motores compatibles.
- Procesamiento de una locución por llamada, con un máximo de 512 tokens y 32 segundos de audio; el texto más largo debe dividirse en frases.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo TTS.
- No dispone de capacidades multimodales de entrada (no procesa audio ni imagen); solo texto de entrada y audio de salida.
- No lee dígitos: los números deben escribirse con palabras.

## Casos de uso

- Lectura por voz de contenido web en luganda: el modelo puede integrarse en el navegador mediante onnxruntime-web y el front-end en JavaScript (`lug.js`), permitiendo que una página lea artículos o avisos en luganda sin depender de un servidor ni de una GPU.
- Aplicaciones de accesibilidad para personas con discapacidad visual: al ser un modelo de 4,5 millones de parámetros y menos de 20 MB, puede empaquetarse dentro de una aplicación móvil o de escritorio y generar voz en luganda de forma local, sin conexión.
- Sistemas de anuncios públicos y megafonía: generación de avisos pregrabados o dinámicos en luganda para transporte, sanidad o administración local, con las dos voces disponibles para alternar locutores.
- Herramientas educativas de aprendizaje de luganda: reproducción de frases y vocabulario con pronunciación basada en reglas ortográficas, útil para materiales didácticos y aplicaciones de autoaprendizaje.
- Prototipado rápido de interfaces de voz: al ofrecer formatos ONNX y GGUF y una latencia baja esperable por su tamaño, sirve para validar flujos de TTS en luganda antes de invertir en modelos mayores o en grabaciones profesionales.
- Generación de audio para contenidos multimedia de bajo coste: doblaje o locución de vídeos cortos y pódcast en luganda, dividiendo el texto en frases de menos de 32 segundos y concatenando los fragmentos generados.
- Investigación en lenguas de bajos recursos: punto de partida reproducible (con código Apache-2.0 y pesos CC BY-SA 4.0) para experimentos de adaptación de TTS a otras lenguas africanas con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha realizado una evaluación formal ni una prueba de escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el modelo en float32 ocupa 18 MB y la versión Q4_0 en GGUF solo 3,3 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se hizo en dos Kaggle T4, lo que da una idea de la escala. Para inferencia no se requiere GPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o inferior, y también en CPU.
- Opciones de despliegue: PyTorch (paquete `tiny_voca`), ONNX Runtime (Python), onnxruntime-web (navegador), y motores compatibles con GGUF para los archivos cuantizados.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y los 32 segundos máximos de audio por llamada, se espera una generación rápida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / límite | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| tiny-voca-lg | 4,5 M | 512 tokens / 32 s por llamada | Luganda | CC BY-SA 4.0 (pesos), Apache-2.0 (código) | PyTorch, ONNX, GGUF |
| n4ze3m/tiny-voca (base) | No disponible | No disponible | Inglés | Apache-2.0 | No disponible |
| Modelos TTS multilingües de gran tamaño (p. ej. family de modelos TTS comerciales) | Cientos de millones a miles de millones | No disponible | Decenas de idiomas | Varía | Varía |

La comparación con alternativas de la misma categoría (TTS para lenguas de bajos recursos) no está disponible en la información proporcionada; no se conocen otros modelos TTS específicos de luganda con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La pronunciación se deriva de reglas ortográficas; el tono no se escribe en luganda y no está modelado, lo que puede producir una entonación poco natural.
- Los dígitos no se leen: es necesario escribir los números con palabras.
- Los préstamos del inglés y los nombres propios se leen con las reglas del luganda, lo que puede dar lugar a pronunciaciones incorrectas.
- El modelo se entrenó con unas 3 horas de audio de solo dos hablantes; la variedad de voces y de estilos es muy limitada.
- No se ha realizado ninguna evaluación formal ni prueba de escucha, por lo que la calidad subjetiva no está cuantificada.
- Riesgo de alucinación en el sentido de pronunciaciones erróneas o duraciones anómalas en textos fuera del dominio de entrenamiento; no hay datos sobre este comportamiento.
- La licencia CC BY-SA 4.0 de los pesos exige atribución y compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial y la distribución de adaptaciones.
- El audio puede superar el rango [-1, 1]; la model card recomienda normalizar la salida antes de guardarla.
- Límite de 512 tokens y 32 segundos por llamada: el texto más largo debe dividirse en frases y terminar cada una con un signo de puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryhale/tiny-voca-lg
- Repositorio de código: https://github.com/henryhale/tiny-voca-lg
- Demo en navegador: https://henryhale.github.io/tiny-voca-lg
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Dataset de entrenamiento: https://huggingface.co/datasets/CraneAILabs/waxal-lug-clean
- Dataset WaxalNLP: https://huggingface.co/datasets/google/WaxalNLP
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Modelo de alineación forzada: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
