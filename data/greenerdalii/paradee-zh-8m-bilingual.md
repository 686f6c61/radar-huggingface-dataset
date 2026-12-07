# greenerdalii/paradee-zh-8m-bilingual

## Resumen

Paradee-zh es un modelo de síntesis de voz (text-to-speech) bilingüe de tan solo 7,885 millones de parámetros, distribuido como un grafo ONNX de 8,46 MB con cuantización int8 de solo pesos. Lo desarrolla el autor independiente greenerdalii como estudiante destilado de Kokoro-82M-v1.1-zh, apoyándose en la arquitectura de dos mitades del proyecto Paradee: una mitad textual que predice duraciones, F0, energía y características fonéticas, y un decodificador que convierte esas representaciones en audio mono a 24 kHz.

El modelo resuelve un problema muy concreto: la síntesis de voz de calidad aceptable en entornos sin GPU, incluyendo frases que mezclan mandarín e inglés dentro de la misma oración (code-switching), un fenómeno habitual en el habla técnica y profesional en comunidades sinohablantes. Con un vocabulario de 178 posiciones (171 símbolos) y dos voces incluidas (`zf_023` para mandarín y `af_heart` para inglés), el modelo alcanza entre 35 y 37 veces tiempo real en un solo hilo de CPU.

Su relevancia actual radica en la eficiencia extrema: un peso de menos de 9 MB que se ejecuta íntegramente en el navegador mediante ONNX Runtime Web, sin backend ni clave de API, y con una licencia Apache-2.0 que permite uso comercial. Está pensado para despliegues en el borde (edge), aplicaciones web estáticas y sistemas embebidos donde el coste de infraestructura debe ser prácticamente nulo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paradee de dos mitades (predictor textual de duración, F0, energía y fonemas + decodificador de audio), destilada de Kokoro-82M-v1.1-zh |
| Parámetros totales | 7,885 millones (7.885M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantización | int8 de solo pesos (weight-only), ONNX opset 17 |
| Idiomas soportados | chino mandarín (zh) e inglés (en), incluido code-switching intraoración |
| Licencia | Apache-2.0 (pesos y runtime) |
| Formato de pesos | ONNX (`paradee_int8.onnx`, 8.462.409 bytes) |
| Frecuencia de muestreo de salida | 24 kHz mono, `float32` |
| Vocabulario de entrada | 178 posiciones (171 símbolos) + velocidad + voz + ruido de excitación |
| Voces incluidas | `zf_023` (mandarín) y `af_heart` (inglés) |
| Tamaño del repositorio | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Paradee de dos mitades. La primera mitad, textual, recibe la secuencia de fonemas y predice duraciones, contorno de F0, energía y características fonéticas a nivel de trama. La segunda mitad, un decodificador, transforma esas predicciones en audio a 24 kHz. El resultado se exporta como un único grafo ONNX con cuantización int8 de solo pesos, lo que reduce el binario a 8,46 MB manteniendo la inferencia en coma flotante para las activaciones.

El entrenamiento es una destilación desde Kokoro-82M-v1.1-zh (el modelo profesor) hacia el alumno Paradee-zh, partiendo de la base de Paradee-8M-v1.3 de sahilmahendrakar. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí reporta una evaluación sobre un conjunto de retención de 600 frases (200 en mandarín, 200 en inglés y 200 con code-switching). No se documentan fases de RLHF ni DPO, algo esperable en un modelo TTS. La innovación principal es la compresión extrema: un modelo de 8 millones de parámetros que conserva una similitud de hablante de 0,9445 frente al profesor según la métrica CAM++.

## Capacidades

- Síntesis de voz en mandarín, en inglés y en frases que mezclan ambos idiomas dentro de la misma oración.
- Control de velocidad de habla mediante un parámetro de entrada dedicado.
- Dos voces predefinidas: una voz mandarín (`zf_023`) que también lee inglés intraoración y una voz inglesa (`af_heart`).
- Generación de audio mono a 24 kHz en formato `float32`.
- Inferencia sin GPU, sin red y sin backend: el grafo ONNX se ejecuta en CPU o en el navegador vía ONNX Runtime Web (wasm).
- Control de determinismo mediante el ruido de excitación de entrada, lo que permite reproducir exactamente una misma muestra.
- No soporta clonación de voz, control emocional, canto ni otros idiomas distintos del mandarín y el inglés.

## Casos de uso

- Lectura por voz en aplicaciones web estáticas: el modelo se ejecuta íntegramente en el navegador con ONNX Runtime Web, de modo que el texto del usuario nunca sale de la pestaña y no se necesita servidor de inferencia ni clave de API.
- Asistentes de accesibilidad sin conexión: aplicaciones de lectura de pantalla o de apoyo a personas con discapacidad visual que deben funcionar en dispositivos sin GPU y sin red, aprovechando los 35-37× tiempo real en un solo hilo de CPU.
- Contenido educativo bilingüe: generación de narraciones que alternan mandarín e inglés en la misma frase, útil para cursos de idiomas o materiales técnicos con terminología inglesa intercalada.
- Sistemas embebidos y dispositivos de borde: un peso de 8,46 MB cabe en memoria de dispositivos con recursos muy limitados (Raspberry Pi, routers, electrodomésticos conectados) y permite síntesis local sin dependencia de la nube.
- Prototipado rápido de interfaces de voz: integración en pipelines de CI/CD o demos internas donde se necesita audio sintético sin aprovisionar infraestructura de GPU.
- Audiolibros y avisos de corta duración: locución de frases sueltas, notificaciones o fragmentos breves en mandarín o inglés, siempre que no se requiera control emocional ni voces personalizadas.
- Pruebas de regresión de sistemas TTS: al ser determinista y ligero, sirve como referencia reproducible en tests automatizados de calidad de audio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de retención Paradee-zh (200 frases en mandarín, 200 en inglés y 200 con code-switching). Ninguno de los valores está verificado de forma independiente.

| Métrica | Valor | Herramienta de evaluación |
|---|---|---|
| CER en mandarín (↓) | 8,49 % | Paraformer-zh |
| WER en inglés (↓) | 3,31 % | Whisper large-v3 |
| CER en code-switching (↓) | 3,79 % | Whisper large-v3 |
| Similitud de hablante frente al profesor (↑) | 0,9445 | CAM++ |
| UTMOS22 en mandarín (↑) | 3,57 | UTMOS22 (solo relativo) |

Rendimiento de inferencia declarado: 35-37× tiempo real en un hilo de CPU y 53-55× en dos hilos (Apple M1 Pro, onnxruntime 1.30.0); 21-22× tiempo real en el navegador con 4 hilos wasm.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- GPU recomendadas: no disponible; no se documenta uso de GPU ni se proporcionan cifras de aceleración por GPU.
- ¿Cabe en GPU de consumo? Sí, con holgura, dado que el grafo pesa 8,46 MB, aunque el autor no reporta cifras de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (CPU nativa y Web/wasm), con posibilidad de ejecutarse en el navegador mediante un Space estático; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: 35-37× tiempo real en un hilo de CPU; 53-55× en dos hilos; 21-22× en navegador con 4 hilos wasm. Carga del modelo de aproximadamente 0,7 s en caliente y unos segundos en frío.
- Huella de instalación: 374,7 MiB para una instalación limpia desde cero.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Paradee-zh 8M (este modelo) | 7,885M | zh, en (code-switching) | ONNX int8 (8,46 MB) | Apache-2.0 | Destilado de Kokoro; inferencia en CPU y navegador |
| Kokoro-82M-v1.1-zh | 82M | zh, en | safetensors / ONNX | Apache-2.0 | Modelo profesor; mayor tamaño y presumiblemente mayor calidad, no cuantificado a este nivel |
| Paradee-8M-v1.3 | ~8M | no disponible | no disponible | no disponible | Base arquitectónica del alumno; no se documentan sus métricas en esta ficha |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No está diseñado para clonación de voz: solo incluye dos voces fijas y no permite adaptar la identidad del hablante.
- Solo cubre mandarín e inglés; cualquier otro idioma queda fuera de alcance.
- No soporta canto, control emocional ni prosodia expresiva más allá de lo que permita el contorno de F0 y la velocidad.
- No es adecuado para audiolibros de formato largo; está pensado para frases y fragmentos breves.
- Riesgo de alucinación o pronunciación incorrecta en palabras fuera del vocabulario de 171 símbolos, especialmente en términos técnicos o nombres propios.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La licencia Apache-2.0 permite uso comercial, pero exige conservar la atribución indicada en NOTICE y THIRD_PARTY_LICENSES.md.
- El modelo depende de ONNX Runtime 1.30.0; versiones distintas pueden alterar el comportamiento o el rendimiento.
- Al ser un modelo destilado de 8M de parámetros, la calidad de voz es inferior a la del profesor Kokoro-82M en escenarios exigentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual
- Demo en vivo (Space estático): https://huggingface.co/spaces/greenerdalii/paradee-zh-demo
- Repositorio GitHub: https://github.com/green-dalii/paradee-zh
- Guía ilustrada: https://green-dalii.github.io/paradee-zh/
- README completo en chino: https://github.com/green-dalii/paradee-zh/blob/main/README.zh-CN.md
- Modelo profesor Kokoro-82M-v1.1-zh: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Modelo base Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Repositorio Paradee original: https://github.com/sahilmahendrakar/paradee
- Paper de referencia (arXiv): https://arxiv.org/abs/2610.06817
