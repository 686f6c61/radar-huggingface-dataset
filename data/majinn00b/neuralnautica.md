# majinN00b/Neuralnautica

## Resumen

Neuralnautica es una aplicación Android (APK) distribuida a través de Hugging Face por el desarrollador independiente majinN00b. No se trata de un modelo de pesos en el sentido habitual, sino de un contenedor de despliegue que orquesta la generación de vídeo a partir de texto y de audio sincronizado de forma 100 % offline sobre las NPU Qualcomm Hexagon de los SoC Snapdragon. La aplicación actúa como frontend único desde el que se descargan y ejecutan distintos paquetes de modelos cuantizados alojados en repositorios separados.

El proyecto integra dos motores de vídeo: MiniMax H3 (variante "pi-H3" de 2 pasos) y LTX 2.5 destilado, además de un planificador de películas multi-plano basado en Gemma 4 E2B en formato GGUF. La app permite alternar entre motores y descargar los packs de pesos por Wi-Fi con verificación SHA-256 y reanudación de descargas. La versión documentada es la v0.20, con un APK de 18,75 MB y el identificador de paquete `io.github.majinn00b.neuralnautica`.

Su relevancia radica en llevar generación de vídeo con audio sincronizado a hardware móvil de consumo (smartphones con Snapdragon 8 Gen 3 o superior), sin conexión a la nube y con cuantizaciones agresivas de 4 a 8 bits. El repositorio de la ficha no contiene pesos: el tamaño del repo es de 0,0 GB y solo aloja el binario de la aplicación y su documentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (contenedor de app; los motores subyacentes son MiniMax H3 y LTX 2.5, arquitecturas no detalladas en la información) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit, 5-bit y 4-bit `IQ4_NL` según el motor y el pack (H3: 8-bit 53,1 GB / 5-bit 45,9 GB; LTX 2.5: 8-bit 38,3 GB / 5-bit 31,4 GB / 4-bit 29,0 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el código de la app; los pesos descargados conservan sus licencias respectivas (MiniMax H3 y LTX 2.x) |
| Formato de pesos | APK para la app; los packs de modelos se descargan en cuantizaciones propietarias del runtime (GGUF en el caso del planificador Gemma 4 E2B) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni el proceso de entrenamiento de los motores de vídeo, ya que la ficha corresponde a una aplicación de inferencia y no a un modelo entrenado por el autor. La app se apoya en tres componentes: MiniMax H3 en su variante "pi-H3" de 2 pasos para texto-a-vídeo e imagen-a-vídeo con primer y último fotograma; LTX 2.5 destilado para texto-a-vídeo, imagen-a-vídeo con primer fotograma y audio-a-vídeo con sincronización labial; y Gemma 4 E2B (QAT q4_0, GGUF) como planificador de películas multi-plano.

La innovación técnica destacable es el despliegue sobre la NPU Hexagon de Qualcomm mediante librerías específicas por versión de Hexagon (v73, v75, v79, v81, v85), con cuantizaciones de 4 a 8 bits que reducen los pesos a entre 29 y 53 GB. La app gestiona la descarga de pesos con verificación SHA-256 y reanudación, y realiza el ensamblado de audio AAC sincronizado con el vídeo generado. No se detallan datos de entrenamiento, número de tokens ni técnicas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (T2V) mediante MiniMax H3 y LTX 2.5.
- Generación de vídeo a partir de imagen con primer fotograma (I2V) y, en H3, con primer y último fotograma.
- Generación de audio sincronizado con el vídeo (A2V) y sincronización labial en LTX 2.5.
- Referencias visuales opcionales en H3 mediante el pack Ref2VA de 5 bits (14,3 GB).
- Planificación multi-plano de películas en el dispositivo con Gemma 4 E2B y unión de clips con audio AAC sincronizado.
- Ejecución 100 % offline una vez descargados los packs de modelos.
- Descarga de modelos por Wi-Fi con reanudación y verificación de integridad SHA-256.
- Conmutación entre motores de vídeo dentro de una única aplicación.
- No se documenta soporte de tool calling, agentes ni multi-step reasoning más allá del planificador de planos.

## Casos de uso

- Creación de vídeo generativo en movilidad: un usuario puede generar clips de texto a vídeo directamente en un smartphone Snapdragon sin conexión, útil para creadores de contenido que trabajan en exteriores o sin red.
- Prototipado rápido de storyboards: el planificador Gemma 4 E2B descompone una idea en varios planos y la app genera cada clip y los une con audio sincronizado, lo que permite previsualizar una secuencia antes de una producción mayor.
- Animación de imágenes fijas: con I2V y el soporte de primer y último fotograma de H3 se pueden animar fotografías o ilustraciones para redes sociales o presentaciones.
- Doblaje y sincronización labial: el modo A2V de LTX 2.5 permite generar vídeo con audio sincronizado, adecuado para localización de clips cortos o avatares parlantes.
- Demostraciones de IA en dispositivo para investigación: el proyecto sirve como banco de pruebas de inferencia de modelos de vídeo cuantizados sobre NPU Hexagon, útil para estudiar latencia, consumo y límites térmicos en móvil.
- Educación y talleres: al ser offline y de código abierto (Apache-2.0 en la app), puede usarse en entornos sin conectividad o con requisitos de privacidad para enseñar generación de vídeo en el dispositivo.
- Evaluación de cuantizaciones: los distintos packs (8, 5 y 4 bits) permiten comparar calidad frente a tamaño y requisitos de memoria en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon exclusivamente; no funciona en Pixel (Tensor), Exynos, MediaTek ni iOS.
- Android 13 o superior, 64 bits, y aproximadamente 6,5 GB de RAM libre durante la generación.
- Hardware probado: Motorola Razr Fold (Snapdragon SM8845, Hexagon v81, 16 GB) con todas las funciones, y Samsung Galaxy S24 Ultra (Snapdragon 8 Gen 3, Hexagon v75, 12 GB) con H3 de 5 bits y reposo térmico de la v0.20.
- Librerías incluidas pero no probadas: Hexagon v73 (8 Gen 2), v79 (8 Elite) y v85.
- Almacenamiento: los packs de modelos ocupan entre 29,0 GB (LTX 2.5 4-bit) y 53,1 GB (H3 8-bit), más 3,3 GB del planificador Gemma 4 E2B, además del APK de 18,75 MB.
- No aplican opciones de despliegue de servidor (vLLM, llama.cpp, Ollama, TGI); el despliegue es una app Android con runtime propio sobre Hexagon.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de generación de vídeo en dispositivo con las mismas características de despliegue sobre NPU móvil.

## Limitaciones y advertencias

- Compatibilidad restringida a Snapdragon con Hexagon; queda fuera una parte importante del parque móvil Android (Tensor, Exynos, MediaTek).
- Requiere unos 6,5 GB de RAM libre y entre 29 y 53 GB de almacenamiento para los packs de modelos, lo que limita su uso a dispositivos de gama alta con espacio suficiente.
- El repositorio de la ficha no contiene pesos (0,0 GB); los modelos se descargan de repositorios separados y conservan sus propias licencias, que pueden imponer restricciones distintas a las de la app.
- Proyecto no oficial, sin afiliación ni respaldo de MiniMax, Lightricks, Google ni Qualcomm.
- Solo se han probado dos dispositivos; las librerías para Hexagon v73, v79 y v85 se incluyen sin validar.
- Riesgo de alucinación y artefactos visuales inherente a los modelos generativos de vídeo; no se documentan evaluaciones de calidad.
- Idiomas soportados no disponibles; no se detalla el comportamiento multilingüe de los motores.
- Posibles limitaciones térmicas en sesiones prolongadas, mencionadas indirectamente en las notas de la versión v0.20.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/majinN00b/Neuralnautica
- Código fuente y releases en GitHub: https://github.com/MajinN00b/Neuralnautica
- Pack MiniMax H3 para NPU móvil: https://huggingface.co/majinN00b/MiniMax-H3-Phone-NPU
- Pack LTX 2.5 para NPU móvil: https://huggingface.co/majinN00b/LTX-2.5-Phone-NPU
- Planificador Gemma 4 E2B (GGUF): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
