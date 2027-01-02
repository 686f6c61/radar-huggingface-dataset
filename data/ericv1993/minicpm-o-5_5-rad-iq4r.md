# EricV1993/MiniCPM-o-5_5-RAD-IQ4R

## Resumen

MiniCPM-o 5.5 IQ4R es un archivo experimental en formato RAD2 del modelo multimodal MiniCPM-o 5.5 de OpenBMB, publicado por el usuario EricV1993. No es un modelo nuevo, sino una reconversión de los pesos originales que preserva los nombres de tensores, la configuración y el tokenizador del modelo base, junto con los pesos de lenguaje, visión, audio y síntesis de voz. El objetivo es ofrecer una variante de 4 bits del checkpoint BF16 para desarrolladores que trabajan en inferencia multimodal.

El archivo principal ocupa 20,49 GiB y combina 330 tensores cuantizados en 4 bits con signo (incluidos 80 tensores de expertos apilados) y 1.391 tensores en BF16. La cuantización emplea una escala BF16 cada 128 valores, rotación FWHT128 y búsqueda de escalas por mínimos cuadrados, sin conjunto de calibración. La card del autor indica que requiere un plugin de runtime MiniCPMO específico que no se incluye en el repositorio, y que la calidad extremo a extremo de texto, voz y vídeo no ha sido verificada.

Es relevante únicamente como experimento de compresión para el ecosistema RAD/Radiance; no se debe considerar como un checkpoint validado para producción mientras no existan pruebas de tarea publicadas y el plugin compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal tipo MiniCPM-o (lenguaje, visión, audio y TTS); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (el archivo RAD ocupa 20,49 GiB) |
| Parametros activos | No disponible (el modelo base incluye 80 tensores de expertos apilados; MoE no confirmado explícitamente) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 330 tensores en 4 bits con signo y escala BF16 cada 128 valores (FWHT128 + búsqueda de escalas por mínimos cuadrados); 1.391 tensores en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se remite a los términos del modelo upstream openbmb/MiniCPM-o-5_5) |
| Formato de pesos | RAD2 (`.rad`, arquitectura `minicpmo`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una reconversión del checkpoint openbmb/MiniCPM-o-5_5, por lo que hereda su arquitectura multimodal de lenguaje, visión, audio y síntesis de voz. La card del autor no detalla capas, número de parámetros, ventana de contexto ni datos de entrenamiento. Los 330 tensores cuantizados corresponden a pesos del modelo de lenguaje e incluyen 80 tensores de expertos apilados, lo que sugiere componentes MoE en el modelo base.

La cuantización aplicada es de 4 bits con signo con una escala BF16 por cada 128 valores, rotación FWHT128 y búsqueda de escalas por mínimos cuadrados, sin calibración. Sobre 990 bloques muestreados de los tensores cuantizados, el error relativo L2 mediano fue del 9,89 % frente a los pesos BF16 de referencia; el autor advierte que esta métrica mide solo la reconstrucción de pesos y no predice precisión en tareas ni calidad de voz.

## Capacidades

- Generación de texto y razonamiento multimodal según las capacidades heredadas de MiniCPM-o 5.5 (no verificadas en este archivo).
- Procesamiento de visión y de vídeo mediante los tensores de visión conservados en BF16.
- Procesamiento de audio y síntesis de voz mediante los tensores de audio y TTS conservados en BF16.
- Se requiere un plugin de runtime MiniCPMO que interprete el layout de tensores original y las codificaciones del archivo RAD2.
- Soporte de tool calling, agentes, ventana de contexto y capacidad multilingüe: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Experimentación en compresión de modelos multimodales: comparar el archivo IQ4R de 20,49 GiB con el archivo BF16 del mismo autor para evaluar el impacto real de la cuantización en tareas de visión, audio y texto.
- Desarrollo de plugins de runtime: servir como caso de prueba para implementar el soporte RAD2 y el layout MiniCPMO en herramientas de inferencia propias.
- Investigación sobre cuantización sin calibración: reproducir el método FWHT128 y la búsqueda de escalas por mínimos cuadrados y contrastar el error relativo L2 reportado del 9,89 %.
- Evaluación de degradación en síntesis de voz: los tensores de TTS permanecen en BF16, por lo que el archivo permite aislar el efecto de la cuantización del modelo de lenguaje sobre la salida de audio.
- Validación de integridad en pipelines de artefactos: el repositorio incluye `SHA256SUMS` y un hash SHA-256 explícito para automatizar la verificación de descargas de 20 GiB.
- Prototipos internos de asistentes multimodales en entornos con memoria limitada: el formato IQ4R reduce el tamaño frente al BF16, aunque la ausencia de plugin y de verificación de calidad lo restringe a pruebas no productivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico del autor es la reconstrucción de pesos: error relativo L2 mediano del 9,89 % sobre 990 bloques muestreados, que no equivale a precisión en tareas.

## Requisitos de hardware

- El archivo RAD pesa 20,49 GiB; el tamaño del repositorio es de 22,0 GB. El autor aclara que se excluyen buffers de runtime y caché KV.
- VRAM estimada para inferencia: no disponible; dependerá del runtime, la caché KV y las modalidades activas (visión, audio, TTS).
- GPU recomendadas: no disponible. No hay datos de despliegue publicados para este archivo.
- Cabida en GPU de consumo: no confirmada; el peso del archivo por sí solo supera la VRAM de tarjetas de 16 GB y se acerca al límite de 24 GB antes de contar con buffers y caché KV.
- Opciones de despliegue: requiere un plugin de runtime MiniCPMO para el formato RAD2. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| EricV1993/MiniCPM-o-5_5-RAD-IQ4R | RAD2 (mixto 4 bits/BF16) | 20,49 GiB (archivo) | No disponible | Experimental, sin verificación de calidad | Requiere plugin MiniCPMO |
| EricV1993/MiniCPM-o-5_5-RAD-BF16 | RAD2 (BF16) | No disponible | No disponible | Archivo de referencia del autor | Mismo layout, sin cuantizar |
| openbmb/MiniCPM-o-5_5 | Hugging Face estándar | No disponible | Términos upstream | Modelo base oficial | Referencia de capacidades y licencia |

No hay datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Estado experimental: la inferencia con Radiance estándar y la calidad de voz, vídeo y texto no han sido verificadas por el autor.
- Dependencia crítica: se necesita un plugin de runtime MiniCPMO que no se incluye en el repositorio, junto con los assets del vocoder upstream.
- La licencia de este repositorio no está declarada; cualquier uso comercial debe remitirse a los términos de openbmb/MiniCPM-o-5_5.
- La cuantización se realizó sin conjunto de calibración, con un error relativo L2 mediano del 9,89 % en la reconstrucción de pesos; el impacto en precisión de tareas es desconocido.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no disponibles para este archivo; deben evaluarse sobre el modelo base.
- El tamaño de 20,49 GiB no incluye buffers de runtime ni caché KV, por lo que los requisitos reales de memoria son mayores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EricV1993/MiniCPM-o-5_5-RAD-IQ4R
- Variante BF16 del mismo autor: https://huggingface.co/EricV1993/MiniCPM-o-5_5-RAD-BF16
- Modelo base y términos de uso: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Revisión upstream referenciada: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/18ef3e5c94ad00c99fe984c8c111eda0d83c0152
- SHA-256 del archivo: `e92dc9bc8609d60a04a1044fc1f680911f7729a67e35b37e6b5f2e46c62f3daf`
