# buteleczka23/glosy-lektorow

## Resumen

Głosy lektorów es un repositorio de paquetes de voz en formato ONNX para síntesis de voz (text-to-speech) en polaco, publicado por el usuario buteleczka23. No se trata de un modelo único, sino de una colección de voces derivadas del modelo base machinekind/Matcha-TTS-PL-Edge y de Coqui TTS, empaquetadas para inferencia con ONNX Runtime. El repositorio incluye varias voces masculinas y femeninas, con la voz "Michał Matcha 2" como versión más reciente y ajustada.

La relevancia del repositorio radica en su utilidad práctica para desarrolladores que necesiten TTS en polaco sin depender de frameworks de entrenamiento completos: los archivos ONNX permiten desplegar la síntesis en entornos ligeros, y se incluye un checkpoint PyTorch para quienes quieran continuar el entrenamiento. El modelo base Matcha-TTS es una arquitectura de síntesis no autorregresiva basada en flujos de coincidencia (conditional flow matching) con vocoder HiFi-GAN, y las voces aquí presentes añaden ajuste fino sobre grabaciones adicionales en polaco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (conditional flow matching) con vocoder HiFi-GAN; una voz VITS (Coqui) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | fp32 (según la model card para michalmatcha2) |
| Idiomas soportados | polaco (pl) |
| Licencia | CC BY-SA 4.0 (voces Matcha); la voz VITS se rige por la licencia de Coqui TTS |
| Formato de pesos | ONNX (encoder.onnx, decoder_t4.onnx, vocoder.onnx, voices.json) y checkpoint PyTorch (matcha_resume.pt) |

## Arquitectura y entrenamiento

Las voces Matcha emplean la arquitectura Matcha-TTS, un modelo de síntesis no autorregresivo que combina un encoder de texto, un decoder basado en conditional flow matching con 4 pasos de muestreo (decoder_t4.onnx) y un vocoder HiFi-GAN para convertir el espectrograma en audio a 22 050 Hz. La voz michalvits utiliza VITS de Coqui TTS con entrada a nivel de carácter.

El entrenamiento parte del modelo Matcha-TTS-PL-Edge de machinekind. Las voces michalmatcha y michalmatcha2 son versiones modificadas de la voz male_voxcpm_3, dotrenadas con grabaciones adicionales en polaco que alteran la barra y el estilo de habla. El checkpoint PyTorch incluido corresponde al paso 60 000 con optimizador, lo que permite reanudar el ajuste fino. Las carpetas male_voxcpm_3 y female_voxcpm_2 son copias sin modificar de las voces originales del modelo base.

## Capacidades

- Síntesis de voz en polaco a partir de texto.
- Múltiples voces: masculinas (Michał Matcha 2, Michał Matcha, Michal VITS, male_voxcpm_3) y femenina (female_voxcpm_2).
- Inferencia mediante ONNX Runtime con archivos separados de encoder, decoder y vocoder.
- Salida de audio a 22 050 Hz en las voces Matcha.
- Reentrenamiento o ajuste fino mediante el checkpoint PyTorch incluido.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso, por tratarse de un modelo TTS.

## Casos de uso

- Lectura de textos en polaco para aplicaciones de accesibilidad: el modelo convierte texto a voz con voces masculinas y femeninas, adecuado para lectores de pantalla en polaco.
- Generación de audiolibros y narración: las voces de lector ("głosy lektorów") están orientadas a narración, y el formato ONNX permite procesar lotes de texto en servidores sin GPU dedicada.
- Asistentes de voz para atención al cliente en polaco: la inferencia ligera con ONNX Runtime facilita integrar TTS en servicios backend o en dispositivos con recursos limitados.
- Doblaje y locución automatizada de contenido audiovisual: el vocoder a 22 050 Hz y las distintas voces permiten generar pistas de voz para vídeos o presentaciones.
- Sistemas de megafonía o anuncios en transporte y comercio: el bajo coste de despliegue con ONNX permite ejecutar la síntesis en dispositivos embebidos.
- Investigación en TTS en polaco: el checkpoint PyTorch con optimizador y el código de voces permiten continuar el ajuste fino sobre nuevos corpus.
- Prototipado de interfaces conversacionales: al disponer de varias voces, se pueden comparar estilos y timbres antes de elegir una voz definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,0 GB en total, por lo que la inferencia de una sola voz en fp32 requiere una fracción de esa memoria.
- GPU recomendadas: no disponible; al ser modelos ONNX pequeños de TTS, no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido de los archivos ONNX, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (librería declarada: onnx); el checkpoint PyTorch permite usar Matcha-TTS en PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| buteleczka23/glosy-lektorow | TTS Matcha-TTS + VITS | pl | CC BY-SA 4.0 (Matcha) | ONNX, PyTorch | Hugging Face |
| machinekind/Matcha-TTS-PL-Edge | TTS Matcha-TTS | pl | no disponible | no disponible | Hugging Face |
| Coqui TTS (VITS) | TTS VITS | multilingüe | licencia de Coqui TTS | PyTorch | GitHub / Hugging Face |

## Limitaciones y advertencias

- El repositorio no incluye métricas de calidad (MOS, inteligibilidad) ni benchmarks; no hay evidencia publicada de rendimiento.
- La licencia CC BY-SA 4.0 exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar el uso comercial de las voces Matcha.
- La voz michalvits se rige por la licencia de Coqui TTS, distinta de la CC BY-SA 4.0 indicada para las voces Matcha; conviene verificar sus términos antes de usarla.
- El autor del modelo base no está afiliado ni respalda estas versiones modificadas.
- Solo se soporta polaco; no hay capacidades multilingües documentadas.
- No se documentan sesgos específicos ni riesgos de alucinación, aunque al ser un modelo TTS la principal advertencia es la fidelidad de la pronunciación en textos fuera del dominio de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/buteleczka23/glosy-lektorow
- Modelo base: https://huggingface.co/machinekind/Matcha-TTS-PL-Edge
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Coqui TTS: https://github.com/coqui-ai/TTS
