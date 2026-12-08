# majinN00b/LTX-2.5-Phone-NPU

## Resumen

LTX-2.5-Phone-NPU es una conversión no oficial de LTX 2.5 (Lightricks) para ejecutarse íntegramente en la NPU Hexagon de teléfonos Android con SoC Qualcomm Snapdragon, dentro de la aplicación Neuralnautica. El autor, majinN00b, ha repaquetado y cuantizado los pesos del modelo original (un DiT de dos etapas con generación conjunta de audio y vídeo, 48 bloques) para el motor `ggml-hexagon` de `llama.cpp` (build b12898), de modo que la inferencia se realiza sin conexión, sin PC y sin API en la nube.

El modelo conserva las capacidades del LTX 2.5 original: generación de vídeo con audio sincronizado a 48 kHz, condicionamiento por imagen inicial y lip-sync a partir de una grabación de audio o vídeo. Añade el codificador de texto Gemma 4 (8 bits) y los conectores de vídeo/audio de LTX. La resolución está limitada a 640×384 o 384×640 y a clips de hasta 5 segundos a 24 fps, condicionado por la memoria y la potencia de la NPU móvil.

Es relevante porque demuestra la viabilidad de ejecutar un modelo generativo de audio-vídeo de gran tamaño en hardware de consumo móvil, algo poco habitual. El repositorio ocupa 60,7 GB y ofrece tres cuantizaciones (Q8_0 de 38,3 GB, Q5_0 de 31,4 GB e IQ4_NL de 29,0 GB) con calidad visual y de audio equivalente en las pruebas del autor. La licencia es la LTX-2 Community License, con restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de dos etapas con generación conjunta de audio y vídeo; 48 bloques; VAE de vídeo y VAE de audio a 48 kHz; codificador de texto Gemma 4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), Q5_0 (5 bits), IQ4_NL (4 bits); codificador de texto en 8 bits; VAE de imagen y codificador de audio en FP16 |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License (ltx-2-community-license) |
| Formato de pesos | pesos pre-empaquetados en layout tiled de `ggml-hexagon` para `llama.cpp` b12898; ficheros `.ltx*` (`.ltxe`, `.ltxu`, `.ltxd`, `.ltxs`, `.ltxa`, `.ltxi`) |
| Resoluciones | 640×384 (horizontal) y 384×640 (vertical) |
| Duración máxima | 5 segundos a 24 fps |
| Audio | 48 kHz sincronizado (voz, efectos, ambiente) |
| Tamaño del repositorio | 60,7 GB |

## Arquitectura y entrenamiento

El modelo base es LTX 2.5 de Lightricks, un diffusion transformer destilado de dos etapas que genera vídeo y audio de forma conjunta. La conversión mantiene los 48 bloques del transformer, el upscaler latente, el decodificador VAE de vídeo y el decodificador VAE de audio a 48 kHz. El codificador de texto es Gemma 4 de Google (licencia Apache-2.0), con conectores específicos de vídeo y audio de LTX en 8 bits.

La innovación principal de esta conversión no está en el entrenamiento (no se ha reentrenado nada) sino en el despliegue: los pesos se pre-empaquetan en el layout tiled de `ggml-hexagon` para transmitir los bloques directamente a la NPU Hexagon sin repaquetado en el dispositivo. La app Neuralnautica descarga los ficheros por Wi-Fi y verifica su SHA-256. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esa información corresponde al modelo original y no se detalla en la model card de esta conversión.

## Capacidades

- Generación de texto a vídeo con audio sincronizado (T2V) mediante el pipeline destilado de dos etapas de LTX 2.5.
- Generación de vídeo a partir de una imagen inicial (I2V) usando el codificador de imagen VAE 2D en FP16 (`picture.ltxi`).
- Lip-sync a partir de una grabación de audio o vídeo (A2V): se codifica la voz en la NPU (`voice.ltxa`) y se genera un clip sincronizado con esa grabación.
- Continuación desde el último fotograma de un clip previo.
- Películas multi-toma combinadas con el planificador de películas Gemma 4 E2B en el dispositivo.
- Audio a 48 kHz integrado: voz, efectos de sonido y ambiente.
- Ejecución 100 % offline en la NPU Hexagon, sin PC ni API en la nube.
- Tres modos de descarga con calidad equivalente en las pruebas del autor: 8 bits, 5 bits y 4 bits.

## Casos de uso

- Creación de clips cortos para redes sociales directamente en el teléfono: el modelo genera vídeo vertical de 384×640 con audio sincronizado en menos de 4 minutos, sin necesidad de subir material a la nube, lo que resulta útil para creadores que trabajan en movilidad.
- Doblaje y lip-sync de grabaciones existentes: a partir de un vídeo o audio con voz, el modelo A2V genera un clip con los labios sincronizados, adecuado para localización de contenido o corrección de tomas.
- Previsualización de storyboards: partiendo de una imagen inicial (I2V) se obtiene un clip animado de hasta 5 segundos, útil para validar una idea antes de producir con herramientas de escritorio.
- Generación de clips con ambiente y efectos de sonido: el audio de 48 kHz integrado permite crear contenido con sonido ambiental sin postproducción adicional.
- Películas multi-toma en el dispositivo: combinado con el planificador Gemma 4 E2B, permite encadenar varias tomas y continuar desde el último fotograma, útil para narrativas breves.
- Demostraciones y prototipos en ferias o entornos sin conectividad: al ser totalmente offline, el modelo funciona en escenarios donde no hay red ni PC disponible.
- Investigación sobre inferencia generativa en NPU móvil: sirve como referencia para estudiar el rendimiento de DiT cuantizados en Hexagon y comparar cuantizaciones (Q8_0, Q5_0, IQ4_NL) en hardware real.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en dispositivos concretos, no benchmarks estándar de la comunidad.

| Dispositivo | SoC / Hexagon | RAM | Resultado medido |
|---|---|---|---|
| Motorola Razr Fold | Snapdragon SM8845 (v81) | 16 GB | Clip de 5 s a 640×384 desde frío: ~3,3–3,9 min (IQ4_NL ~184 s, Q5_0 ~196 s, Q8_0 ~218 s); I2V de primer fotograma ~40,1 dB de coincidencia; A2V lip-sync ~197 s; película de 2 tomas ~302 s |
| Samsung Galaxy S24 Ultra | Snapdragon 8 Gen 3, SM8650 (v75) | 12 GB | No verificado para LTX; el autotest de NPU pasa y H3 en 5 bits funciona, pero LTX está bloqueado por la regla de RAM del 55 % en dispositivos de 12 GB |
| Snapdragon 8 Gen 2 / 8 Elite / posteriores | v73, v79, v85 | 16 GB+ | Sin probar; las librerías de NPU están incluidas y la app exige superar el autotest de NPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU Hexagon de Qualcomm exclusivamente: teléfono Android de 64 bits con Snapdragon y Android 13 o superior. No funciona en Google Tensor (Pixel), Exynos, MediaTek ni Apple Silicon.
- RAM recomendada: 16 GB; 12 GB sin probar. El pico de memoria durante la decodificación es de ~6,5 GB y la regla de seguridad de Neuralnautica exige ~16 GB totales.
- Almacenamiento: entre 29,0 GB (IQ4_NL) y 38,3 GB (Q8_0) según la cuantización; el repositorio completo ocupa 60,7 GB.
- Generaciones de Hexagon con librerías incluidas: v73, v75, v79 y v85; solo se ha ejecutado de extremo a extremo en v81.
- Despliegue: únicamente a través de la app Neuralnautica (motor NPU nativo) sobre `ggml-hexagon` de `llama.cpp` b12898. No es compatible con vLLM, llama.cpp estándar, Ollama, TGI ni ComfyUI.
- Latencia medida: ~184 s (IQ4_NL), ~196 s (Q5_0) y ~218 s (Q8_0) para un clip de 5 s a 640×384 en un Motorola Razr Fold; el lip-sync A2V ronda los 197 s y una película de 2 tomas unos 302 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-Phone-NPU (esta conversión) | no disponible | no disponible | 640×384 o 384×640, hasta 5 s a 24 fps | LTX-2 Community License | Solo NPU Hexagon vía Neuralnautica |
| LTX 2.5 (Lightricks, original) | no disponible | no disponible | no disponible en la información | LTX-2 Community License | Pesos originales para PC/ComfyUI (no verificados aquí) |
| Alternativas de generación de vídeo en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (generación de vídeo con audio en dispositivo); la información proporcionada no incluye modelos comparables con especificaciones verificables.

## Limitaciones y advertencias

- Solo funciona en NPU Hexagon de Qualcomm Snapdragon; no es compatible con Google Tensor, Exynos, MediaTek ni Apple Silicon.
- Requiere 16 GB de RAM recomendados; en 12 GB el modelo está bloqueado por la regla de seguridad de memoria y no se ha verificado.
- No es para PC ni ComfyUI: los pesos están pre-empaquetados para `ggml-hexagon` (llama.cpp b12898) y el motor de Neuralnautica; no sirven para otros entornos.
- Solo se ha probado de extremo a extremo en Hexagon v81; v73, v75, v79 y v85 están sin validar.
- Limitaciones de modo: el condicionamiento por fotograma final y los packs multi-referencia son exclusivos de H3 por ahora; el lip-sync usa ficheros de audio o vídeo seleccionados, sin grabación en directo por micrófono ni lip-sync multi-toma.
- Resolución y duración limitadas: 640×384 o 384×640 y 5 segundos como máximo.
- Riesgo de alucinación y artefactos visuales o de audio inherente a los modelos generativos; no se documentan sesgos concretos en la información disponible.
- Idiomas soportados no disponibles; el codificador de texto es Gemma 4, pero no se detalla el soporte multilingüe efectivo.
- Licencia LTX-2 Community License con Acceptable Use Policy: prohíbe violencia gráfica, gore gratuito y contenido sexual, y exige declarar que el vídeo es generado por IA al compartirlo. Revisar los términos antes de uso comercial.
- Conversión no oficial: no está afiliada ni respaldada por Lightricks, Google ni Qualcomm.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/majinN00b/LTX-2.5-Phone-NPU
- Modelo base LTX 2.5: https://huggingface.co/Lightricks/LTX-2.5
- Repositorio de Neuralnautica: https://github.com/MajinN00b/Neuralnautica
- Licencia LTX-2 Community License: incluida en el repositorio (`LICENSE`)
- Acceptable Use Policy de Lightricks: incluida en el repositorio (`ACCEPTABLE_USE_POLICY.txt`)
