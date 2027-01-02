# AXERA-TECH/MiniMax-H3-AX8860

## Resumen

MiniMax-H3-AX8860 es una adaptación para hardware de borde del modelo de generación de vídeo MiniMax-H3, publicada por AXERA-TECH para su familia de aceleradores NPU AX8860 y AX8860P. El paquete no contiene pesos para GPU convencional: incluye binarios y pesos optimizados que ejecutan toda la cadena de difusión (codificador de texto, codificador visual, DiT, VAE de vídeo y VAE de audio) directamente sobre la NPU de cuatro núcleos, dentro del motor `axdiffusion.cpp`.

El modelo resuelve la generación de vídeo con audio sincronizado en dispositivos de baja memoria: produce clips a 24 fps y audio estéreo de 32 kHz mediante muestreo destilado de cuatro pasos sin CFG. Soporta texto a vídeo, primer fotograma, primer y último fotograma, y vídeo de referencia, con resoluciones desde 240p hasta 1344×768 en seis proporciones oficiales y duraciones de 3, 5 y 15 segundos.

Su relevancia actual es práctica: demuestra que un generador de vídeo de gran tamaño puede ejecutarse en una NPU de consumo profesional con un pico de memoria NPU de 8,4–9,9 GiB en modo de baja memoria, frente a los 33,5–42,0 GiB del modo residente de una sola etapa. El repositorio ocupa 87,2 GB, aunque la descarga se puede modular por directorios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con codificador de texto, codificador visual, VAE de vídeo y VAE de audio; inferencia por difusión destilada en 4 pasos sin CFG |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos en FP8 en el directorio `dit_fp8/`; no se detallan otros formatos de cuantización |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | other (licencia personalizada; no se especifican términos en la información disponible) |
| Formato de pesos | pesos propietarios empaquetados para NPU AX8860 junto con binarios nativos y AXCL; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La información disponible describe la topología de inferencia, no la del entrenamiento. La cadena completa se ejecuta sobre la NPU: codificador de texto, codificador visual (ViT), DiT, decodificador VAE de vídeo y VAE de audio. La generación emplea un esquema de destilación de cuatro pasos sin guía libre de clasificador (CFG), lo que reduce el número de evaluaciones del DiT frente a la difusión estándar.

El modo de baja memoria implementa una pipeline de dos etapas: la primera genera el clip completo a 672×384 durante 4 pasos, incluyendo el audio; después se aplica un aumento de resolución de 2× en el espacio latente y una segunda etapa de refinado a 1344×768, con 2 pasos para 5 segundos (121 fotogramas) y 3 pasos para 15 segundos (361 fotogramas). La memoria se gestiona cargando los pesos por capas desde disco de forma perezosa, lo que permite arranques en frío de 2–3 segundos y un uso en reposo de unos 3 GiB.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio estéreo de 32 kHz sincronizado y 24 fps.
- Generación de vídeo condicionada por primer fotograma, por primer y último fotograma, o solo por el último fotograma.
- Generación de vídeo a partir de una a tres imágenes de referencia (`MiniMax-H3-Ref2V-AX8860`).
- Duraciones de 3, 5 y 15 segundos; 361 fotogramas en el modo de 15 segundos.
- Resoluciones desde 240p, 360p y 480p hasta 768p y 1344×768.
- Seis proporciones oficiales, de 21:9 a 9:16, incluyendo 16:9, 1:1 y 9:16 para vídeo vertical.
- Ejecución en modo de dos etapas con refinado a 1344×768 y modo de memoria baja de 7–11 GiB.
- Servidor HTTP con interfaz web integrada y API asíncrona `/v1/videos`.
- Salida en MP4 con H.264 y AAC si `ffmpeg` está instalado en la placa; en caso contrario, Motion-JPEG AVI y WAV.
- no se documenta soporte de tool calling, agentes, modo de razonamiento ni visión sobre entrada de vídeo.

## Casos de uso

- Demostración en placa embebida: el modelo permite enseñar generación de vídeo con audio en un dispositivo AX8860 sin GPU dedicada, con arranque en frío de 2–3 segundos y un pico de 8,4 GiB en el modo de 5 segundos a 1344×768.
- Prototipado rápido de ideas: las resoluciones 240p, 360p y 480p tardan 19, 39 y 67 segundos en clips de 3 segundos, lo que sirve para iterar sobre el texto de entrada y la composición antes de lanzar un render a 768p.
- Generación de vídeo vertical para redes: la proporción 9:16 en 768p durante 3 segundos se ejecuta en modo residente de una etapa, adecuada para piezas cortas de formato móvil.
- Creación de clips largos de 15 segundos: el modo de dos etapas con memoria baja produce 361 fotogramas a 1344×768 en 543 segundos de texto a vídeo o 557 segundos con primer fotograma, con un pico de 9,2–10,7 GiB.
- Animación de imágenes o guiones gráficos: con primer y último fotograma se puede interpolar una transición concreta, por ejemplo un plano que pasa de una puerta a una ventana, a 480p y 3 segundos.
- Vídeo con personaje consistente: el directorio `MiniMax-H3-Ref2V-AX8860` acepta de una a tres imágenes de referencia para mantener la apariencia de un sujeto a lo largo del clip.
- Integración en servicios: el servidor HTTP con `/v1/videos` permite encolar trabajos de generación asíncronos desde una aplicación externa y recuperar el MP4 con un nombre que incluye tarea, tiempo, resolución, duración y semilla.
- Investigación en difusión de bajo consumo: la pipeline de dos etapas con ampliación latente de 2× y 2–3 pasos de refinado es un punto de partida reproducible para estudiar la relación entre memoria, pasos y calidad en NPU.

## Benchmarks y rendimiento

| Tarea y modo | Resolución y duración | Tiempo medido | Pico de memoria NPU | Notas |
|---|---|---:|---:|---|
| Texto a vídeo, dos etapas, memoria baja | 1344×768, 5 s (121 fotogramas) | 140 s | 8,4–9,9 GiB | Primera etapa 73 s, ampliación 5,6 s, refinado 30 s (2 pasos), decodificación 14 s |
| Primer fotograma, dos etapas, memoria baja | 1344×768, 5 s | 160 s | 8,4–9,9 GiB | — |
| Texto a vídeo, dos etapas, memoria baja | 1344×768, 15 s (361 fotogramas) | 543 s | 9,2–10,7 GiB | Unos 181 s por cada 5 s |
| Primer fotograma, dos etapas, memoria baja | 1344×768, 15 s | 557 s | 9,2–10,7 GiB | — |
| Vista previa rápida | 480p, 3 s / 5 s | 67 s / 126 s | 31–36 GiB (residente) | — |
| Vista previa rápida | 360p / 240p, 3 s | 39 s / 19 s | 31–36 GiB (residente) | — |
| Una etapa residente | 1:1, 3 s / 5 s | 116 s / 228 s | 33,5–42,0 GiB | Seis proporciones oficiales |
| Una etapa residente | 16:9, 5 s | 521 s (texto) / 581 s (referencia) | 33,5–42,0 GiB | — |

Condiciones declaradas: AX8860 o AX8860P de cuatro núcleos NPU con SDK V0.13.1 para los datos de memoria baja y 768p de 5 segundos; SDK V0.6.0 para el resto. El modo de memoria baja acelera 3,7× y reduce la memoria un 78 % respecto a la etapa única en el caso de 5 segundos a 768p. No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni métricas de vídeo como FVD).

## Requisitos de hardware

- Hardware obligatorio: AX8860 o AX8860P con NPU de cuatro núcleos. No es un modelo ejecutable en GPU convencional con los artefactos proporcionados.
- Dos vías de despliegue: placa de desarrollo con programas nativos en `bin/native/` y host aarch64 con tarjeta PCIe AX8860 mediante programas AXCL en `bin/`. Las presets de memoria baja y de dos etapas solo están validadas en la versión nativa de placa.
- SDK recomendado: V0.13.1. El modo residente de una etapa es compatible con V0.6.0 o superior.
- Memoria: 8,4–9,9 GiB de pico en NPU para 5 segundos a 1344×768 con memoria baja; 9,2–10,7 GiB para 15 segundos; 33,5–42,0 GiB en una etapa residente; 31–36 GiB en las vistas previas de baja resolución en modo residente. Aproximadamente 1,1 GiB adicionales de memoria del sistema operativo del host.
- Arranque y reposo: 2–3 segundos en frío y unos 3 GiB en reposo con memoria baja.
- Almacenamiento: el repositorio completo ocupa 87,2 GB. Las descargas parciales declaradas son unas 68,3 GiB para texto, primer fotograma y 5/15 s a 768p; unas 32,5 GiB para una etapa residente sin `dit_fp8/` ni `refine/`; y unas 32,4 GiB para referencia a vídeo con los directorios compartidos.
- Dependencias: `huggingface_hub` 1.0 o superior para la descarga; los binarios requieren permiso de ejecución; `ffmpeg` es opcional para MP4.
- Interfaces de servicio: `axdiffusion-cli` y `axdiffusion-server`, este último con web integrada en el puerto 18500 y API asíncrona `/v1/videos`.
- Latencia y rendimiento: los tiempos de la tabla de benchmarks son los únicos datos publicados; no se informa de throughput agregado ni latencia por solicitud en concurrencia.

## Comparativa con modelos similares

| Modelo | Plataforma de ejecución | Parámetros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AX8860 | NPU AX8860 / AX8860P | no disponible | 3, 5 y 15 s; hasta 1344×768 | other | Hugging Face, AXERA-TECH |
| `MiniMax-H3-Ref2V-AX8860` | NPU AX8860 / AX8860P | no disponible | Vídeo de referencia con 1–3 imágenes | other | Mismo repositorio y directorio compartido |
| Otras variantes de MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con cifras verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos en la información disponible, por lo que el uso comercial requiere revisar el texto de licencia del repositorio antes de desplegar.
- Dependencia de hardware propietario: los artefactos solo funcionan en NPU AX8860 y AX8860P con SDK V0.13.1 o V0.6.0+; no hay pesos genéricos para vLLM, llama.cpp, Ollama ni TGI.
- La modalidad de memoria baja y la pipeline de dos etapas solo están medidas en la versión nativa de placa, no en la tarjeta PCIe con AXCL.
- Los tiempos publicados corresponden a la primera solicitud tras arrancar el proceso; no se informa de rendimiento bajo concurrencia.
- Idiomas limitados a chino e inglés en los metadatos; no se documenta comportamiento en castellano.
- Riesgo de alucinación y de artefactos de vídeo, típico de la generación por difusión: no se aportan métricas de fidelidad, coherencia temporal ni calidad de audio.
- La generación de clips de 15 segundos exige más de 9 GiB de NPU y casi diez minutos por clip; no es adecuada para flujos interactivos.
- El repositorio pesa 87,2 GB y la descarga selectiva es imprescindible en placas con almacenamiento reducido.
- La estructura de directorios es sensible: los directorios `text_encoder/`, `vae/` y `vit/` deben estar en `MiniMax-H3-AX8860/` y compartidos con el directorio de referencia; moverlos sin actualizar impide el arranque.
- El objetivo de salida MP4 requiere `ffmpeg` instalado; sin él se obtienen Motion-JPEG AVI y WAV.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860
- Motor y documentación de la API: https://github.com/AXERA-TECH/axdiffusion.cpp
- Model card en inglés: README_EN.md dentro del repositorio de Hugging Face
- Página de AXERA-TECH en Hugging Face: https://huggingface.co/AXERA-TECH
