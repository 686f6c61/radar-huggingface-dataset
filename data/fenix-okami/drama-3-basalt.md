# Fenix-Okami/Drama-3-Basalt

## Resumen
Drama-3-Basalt es una conversión no oficial a formato Basalt y cuantización NVFP4 de Fish Audio Drama 3, un modelo de texto a voz (TTS) multi-hablante con clonación de voz. Lo publica el usuario Fenix-Okami en Hugging Face y no cuenta con el respaldo de Fish Audio, autor del modelo original. Su relevancia radica en empaquetar en un único archivo de 25,6 GB todo el pipeline: backbone MoE (Mixture of Experts), decodificador de codebook, códec de forma de onda, tokenizador y aviso de licencia.

El modelo mantiene los 256 expertos por capa del original, pero los ruteados pasan de FP8 a NVFP4, lo que permite ejecutarlo en una GPU NVIDIA Blackwell de 16 GB (probado en una RTX 5070 Ti) con descarga de expertos a RAM del sistema cuando no caben en VRAM. Requiere exclusivamente el fork basalt-drama3, ya que ni Basalt estándar ni vLLM, SGLang, llama.cpp o audio.cpp soportan este formato. Soporta inglés, español y mandarín, y está pensado para generación de voz con hasta 16 hablantes y voces derivadas de muestras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer MoE (256 expertos por capa, 40 capas) + decodificador de codebook + códec de forma de onda |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 en expertos ruteados; Q8_0 en atención, atención lineal y proyecciones de expertos compartidos; FP8 en cabeza de salida; BF16/FP32 sin cambios en embeddings, routers, decodificador de codebook y códec; el decodificador de codebook se redondea a INT8 al cargar |
| Idiomas soportados | Inglés, español, mandarín |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | Basalt (archivo único `Drama-3-NVFP4.basalt`, 25,6 GB) |

## Arquitectura y entrenamiento
El modelo deriva de fishaudio/drama-3 en la revisión `9718202c34c295af2c12a665b715f2669797a2c3`. La arquitectura del backbone es un transformer MoE con 256 expertos por capa a lo largo de 40 capas; el pipeline completo añade un decodificador de codebook y un códec de forma de onda para sintetizar audio a partir de tokens de texto. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión modifica únicamente los tipos de los pesos: los expertos ruteados pasan de FP8 a NVFP4, las proyecciones (atención, atención lineal y expertos compartidos) de BF16 a Q8_0 y la cabeza de salida de BF16 a FP8. Embeddings, routers, decodificador de codebook y códec se conservan sin cambios. Dado que Fish publica los expertos en FP8, la segunda cuantización introduce un error relativo medio del 8,1 % por matriz. No hay innovaciones propias de entrenamiento; la innovación de esta ficha es la cuantización NVFP4 y el empaquetado en un único archivo Basalt.

## Capacidades
- Generación de voz a partir de texto (text-to-speech) en inglés, español y mandarín.
- Voz multi-hablante con soporte de diálogos de hasta 16 hablantes.
- Clonación de voz a partir de muestras de audio.
- Síntesis en streaming y uso desde Python mediante el fork basalt-drama3.
- Ruteo de expertos que permite ejecutar el modelo aunque no quepa en VRAM, descargando los expertos menos usados a RAM del sistema.
- Capacidades de tool calling, agentes, visión, audio o matemáticas: no disponibles o no documentadas para este modelo.

## Casos de uso
- Audiolibros y locución en inglés, español y mandarín: el modelo sintetiza narración continua con la ventana de vocabulario y la clonación de voz disponibles.
- Diálogos multi-hablante con hasta 16 personajes: útil para guiones de ficción o dramatización, aprovechando que el códec mantiene la coherencia por hablante.
- Clonación de voz para accesibilidad: generar voces personalizadas a partir de muestras (siempre con consentimiento del titular) para lectores de pantalla.
- Prototipado de asistentes de voz en local: en una GPU Blackwell de 16 GB se consigue 3,9 veces tiempo real, adecuado para desarrollo e investigación sin servicios en la nube.
- Investigación sobre cuantización MoE y formatos Basalt: el archivo permite estudiar el impacto de NVFP4 y Q8_0 en el habla generada.
- Conversión y evaluación de modelos TTS bajo licencia comunitaria: el pipeline documentado con 200 muestras en tres idiomas sirve como referencia para validar conversiones propias.
- Evaluación de despliegue en hardware modesto: el fallback a RAM permite ejecutar un MoE de 256 expertos por capa en una tarjeta de 16 GB, útil para pruebas comparativas de latencia con diferentes cuellos de botella (PCIe, RAM, CPU).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

| Métrica | Valor documentado |
|---|---|
| Muestras evaluadas | 200 tomas cortas en inglés, español y mandarín, sin fallos |
| Reconocimiento automático | 195/200 coincidencias en el primer reconocedor; las 5 restantes correctas en un segundo reconocedor |
| Rendimiento en generación | 84,7 fotogramas de audio por segundo, 3,9 veces tiempo real (mediana de 100 tomas) |
| Tiempo hasta primera señal | 0,31 s |
| Tiempo total de petición | 3,2 veces tiempo real en textos cortos; 3,5 veces en un pasaje de 28 s |

La comparación subjetiva de calidad frente a versión oficial de Fish Audio no se ha realizado, y no se han evaluado otras lenguas ni etiquetas como `[laughs]`.

## Requisitos de hardware
- VRAM: archivo de 25,6 GB en disco; en la prueba documentada funciona en una GPU NVIDIA Blackwell con 16 GB, descargando a RAM los expertos que no caben.
- GPU recomendada: NVIDIA Blackwell, probada con GeForce RTX 5070 Ti de 16 GB. Otras GPU y Linux no están evaluados.
- RAM del sistema: 64 GB DDR4-3600 en dos canales en la máquina de pruebas; no se especifica mínimo.
- Otros requisitos: SSD NVMe para el archivo, CUDA 13.5, Visual Studio 2026 y Python 3.12 en la prueba.
- Opciones de despliegue: únicamente el fork basalt-drama3; vLLM, SGLang, llama.cpp y audio.cpp no están soportados.
- Latencia y throughput: 3,9 veces tiempo real generando, 0,31 s hasta primera señal y 3,2–3,5 veces tiempo real en petición completa; dependientes del enlace PCIe, la RAM y el procesador.

## Comparativa con modelos similares

| Modelo | Tipo | Expertos/lenguajes | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-Basalt (esta ficha) | TTS multi-hablante, NVFP4 | 256 por capa, en/es/zh | Basalt | Fish Audio Community License 1.0 | Hugging Face, 0 descargas |
| fishaudio/drama-3 (original) | TTS multi-hablante | FP8 experts, en/es/zh (según origen) | Pesos convencionales | Fish Audio Community License 1.0 | Hugging Face |
| Basalt estándar | Motor para modelos de texto y visión | no aplica | Basalt | MIT (código) | GitHub |

No se conocen otros modelos TTS comparables en la información disponible.

## Limitaciones y advertencias
- La calidad de voz no se ha comparado con la versión oficial de Fish Audio; la coincidencia de palabras no garantiza fidelidad acústica.
- Otras lenguas y cues como `[laughs]` no se han evaluado.
- La cuantización adicional a NVFP4 sobre expertos que ya estaban en FP8 introduce un error relativo medio del 8,1 % por matriz.
- El decodificador de codebook se redondea a INT8 durante la carga, lo que puede afectar al resultado audible.
- El modelo solo funciona con el fork basalt-drama3; los errores deben reportarse a ese repositorio, no a Basalt ni a Fish Audio.
- La licencia restringe el uso comercial a ingresos anuales inferiores a 500 000 USD salvo acuerdo con Fish Audio; ofrecerlo como servicio de voz alojado requiere acuerdo aparte; prohíbe imitar voces reales sin consentimiento y entrenar otros modelos TTS con su silencio.
- La cuantización es una conversión no oficial y no está respaldada por Fish Audio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Fenix-Okami/Drama-3-Basalt
- Modelo original: https://huggingface.co/fishaudio/drama-3
- Fork basalt-drama3: https://github.com/Fenix-Okami/basalt-drama3
- Basalt: https://github.com/jesdga95/basalt
- Issue de Basalt sobre Drama 3: https://github.com/jesdga95/basalt/issues/1692
- Documentación del fork: https://github.com/Fenix-Okami/basalt-drama3/blob/main/docs/fork.md
- Guía de drama-3 en el fork: https://github.com/Fenix-Okami/basalt-drama3/blob/main/docs/models/drama-3.md
- Documentación de formato: https://github.com/Fenix-Okami/basalt-drama3/blob/main/docs/model-file/drama-3.md
- Precisión y evaluación: https://github.com/Fenix-Okami/basalt-drama3/blob/main/docs/precision/drama-3.md
- Issues del fork: https://github.com/Fenix-Okami/basalt-drama3/issues
