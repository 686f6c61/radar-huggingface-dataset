# mashbox-labs/maya1-TPU

## Resumen

maya1-TPU es un port experimental del modelo de síntesis de voz maya1, desarrollado originalmente por Maya Research, adaptado para ejecutarse sobre chips Google Cloud TPU mediante el paquete mashbox de MASHBOX Labs. El modelo convierte una descripción de voz más un texto de entrada en audio de 24 kHz, empleando el decodificador SNAC de 24 kHz para materializar la onda de audio. La adaptación a TPU se apoya en JAX puro, sin kernels compilados a medida, y se distribuye con pesos en formato GGUF de 16 bits.

El modelo resuelve el problema de la generación de voz expresiva controlable por descripción: el usuario especifica el timbre de voz deseado y el texto a sintetizar, e incluso puede insertar etiquetas de emoción en línea como `<laugh>` o `<whisper>`. Con 3.300.928.576 parámetros y un peso de repositorio de 6,7 GB, es un modelo de tamaño medio que cabe en un único chip TPU v5e o v6e.

Su relevancia actual radica en que demuestra la viabilidad de desplegar TTS de alta calidad sobre aceleradores TPU con latencias de primera respuesta inferiores a 0,3 s en v6e-1 y un throughput de 4,95 s de audio por segundo con 8 peticiones concurrentes. La licencia Apache-2.0 de los pesos facilita su uso comercial, si bien el proyecto se marca explícitamente como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz; decodificador SNAC 24 kHz) |
| Parametros totales | 3.300.928.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens por slot (8 slots concurrentes) |
| Tipos de cuantizacion | BF16 (GGUF de 16,00 bits por peso); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); código Apache-2.0 (MASHBOX Labs); SNAC MIT |
| Formato de pesos | GGUF (maya1-BF16.gguf); decodificador SNAC en NPZ |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo generador (número de capas, tipo de atención, composición del dataset ni proceso de alineación como RLHF o DPO). Lo que sí se especifica es que la inferencia se ejecuta sobre JAX puro, sin kernels compilados a medida, y que el audio se genera en 24 kHz a través del decodificador SNAC de 24 kHz. Este decodificador se distribuye como arrays NumPy en `snac/snac_24khz_decoder.npz` (0,05 GB) y alcanza un SNR de 109,9 dB o superior frente al decodificador oficial SNAC en float32 sobre 38 prompts.

El proceso de adaptación a TPU incluye compilación de programas JAX (las métricas se reportan "con programas compilados") y una decodificación solapada con la generación, lo que explica la baja latencia de primera respuesta. El modelo soporta etiquetas de emoción en línea dentro del texto de entrada, lo que sugiere un entrenamiento con anotaciones prosódicas y de estilo. No se han publicado detalles sobre el número de tokens de entrenamiento ni la composición del corpus.

## Capacidades

- Síntesis de voz a partir de una descripción de voz y un texto de entrada, con salida de audio a 24 kHz.
- Control de emoción mediante etiquetas en línea en el texto, como `<laugh>` o `<whisper>`.
- Generación de audio decodificada de forma solapada con la síntesis, lo que reduce la latencia de primera respuesta.
- Ejecución concurrente de hasta 8 peticiones simultáneas con 3.072 tokens por slot.
- Despliegue sobre un único chip TPU v5e-1 o v6e-1.
- Integración con el paquete mashbox mediante el comando `mashbox run maya1`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; se trata de un modelo especializado en texto a voz.

## Casos de uso

- **Locución automatizada para contenido editorial**: el modelo recibe una descripción de voz y el texto del artículo, y devuelve audio de 24 kHz listo para publicar; la latencia de primera respuesta inferior a 0,3 s en v6e-1 permite previsualizar tomas rápidamente.
- **Audiolibros con matices emocionales**: la inserción de etiquetas como `<laugh>` o `<whisper>` en el texto permite marcar pasajes concretos sin reentrenar el modelo, adecuado para narrativa con diálogos.
- **Atención al cliente con voz sintética**: con 8 slots concurrentes y 4,95 s de audio por segundo en v6e-1, un único chip puede atender varias conversaciones de voz simultáneas en un centro de contacto.
- **Generación de voces para vídeos y demos**: la descripción de voz permite generar variantes de timbre para prototipos sin necesidad de grabaciones adicionales, útil en equipos de producto que iteran sobre guiones.
- **Accesibilidad y lectura de contenidos**: conversión de texto a voz de 24 kHz para lectores de pantalla o interfaces de asistencia, con control de emoción para mejorar la comprensión.
- **Pruebas de doblaje y localización**: generación de pistas de voz provisionales para validar sincronización y tono antes de contratar actores, gracias al throughput de 4,95 s de audio por segundo.
- **Investigación en TTS sobre TPU**: el modelo sirve como referencia reproducible en JAX para estudiar latencia, concurrencia y calidad de decodificación SNAC en aceleradores Google Cloud.

## Benchmarks y rendimiento

| Chip | Medida | Resultado | Baseline |
|---|---|---|---|
| TPU v6e-1 | Primera respuesta de audio, 1 petición, decodificada durante la generación (programas compilados) | 0,266 a 0,269 s | n/a |
| TPU v6e-1 | Cómputo por segundo de audio, 1 petición, toma completa | 0,536 a 0,545 s | n/a |
| TPU v6e-1 | 8 peticiones simultáneas | 4,95 s de audio por segundo | n/a |
| TPU v6e-1 | Pico de memoria del chip (8 slots, 3.072 tokens cada uno) | 11,33 GB | n/a |
| TPU v5e-1 | Primera respuesta de audio, 1 petición, decodificada durante la generación | 0,450 a 0,452 s | n/a |
| TPU v5e-1 | Cómputo por segundo de audio, 1 petición, toma completa | 0,903 a 0,917 s | n/a |
| TPU v5e-1 | 8 peticiones simultáneas | 4,65 s de audio por segundo | n/a |
| TPU v5e-1 | Pico de memoria del chip (8 slots, 3.072 tokens cada uno) | 11,29 GB | n/a |

Calidad de la cuantización: `maya1-BF16.gguf` (6,60 GB, 16,00 bits por peso) presenta un KL medio de 0,00255 y una concordancia top-1 del 91,4 % frente a la referencia float32, medida sobre 38 prompts y 15.392 códigos. El decodificador SNAC en NPZ alcanza 109,9 dB SNR o más frente al decodificador oficial en float32 sobre 38 prompts. No se han publicado resultados de benchmarks de calidad de voz subjetiva (MOS, CMOS) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria de chip**: pico de 11,33 GB en TPU v6e-1 y 11,29 GB en TPU v5e-1 con 8 slots de 3.072 tokens; pesos GGUF de 6,60 GB.
- **GPU**: no se documenta soporte para GPU en esta ficha; el port está orientado a TPU.
- **TPU soportadas**: v5e-1 y v6e-1 (un único chip). Las slices v5p-8 y v6e-4 figuran como no probadas.
- **Consumer GPU**: no disponible; no se indica compatibilidad con RTX 4090 u otras GPU de consumo.
- **Despliegue**: paquete `mashbox[tpu]>=0.1.15` sobre Python 3.12, instalado con `uv`; ejecución mediante `mashbox run maya1`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este port.
- **Latencia y throughput**: primera respuesta de 0,266 a 0,269 s en v6e-1 y de 0,450 a 0,452 s en v5e-1; 4,95 s de audio por segundo en v6e-1 y 4,65 s en v5e-1 con 8 peticiones concurrentes.
- **Kernels**: JAX puro, sin kernels compilados a medida; las métricas se obtienen con programas compilados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| maya1-TPU (este) | 3.300.928.576 | 3.072 tokens por slot, 8 slots | Apache-2.0 | TPU v5e-1 / v6e-1 vía mashbox | Port experimental a JAX; decodificador SNAC 24 kHz |
| maya1 (original, Maya Research) | no disponible en la información | no disponible | Apache-2.0 | no disponible en la información | Modelo base del que deriva este port |
| SNAC 24 kHz (hubertsiuzdak) | no disponible | no aplica | MIT | NumPy/JAX | Decodificador neuronal de audio usado por maya1 |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad de voz.

## Limitaciones y advertencias

- **Estado experimental**: la model card marca el port como experimental; no se garantiza estabilidad de API ni de resultados en producción.
- **Sesgos**: no se documentan análisis de sesgos de voz, acento o género; la descripción de voz podría reproducir estereotipos si no se controla.
- **Alucinación y fidelidad**: no se reportan métricas de fidelidad al texto de entrada (por ejemplo, tasa de errores de pronunciación o de omisión de palabras); conviene validar en el dominio de uso.
- **Idiomas**: no se especifican los idiomas soportados; el rendimiento fuera del idioma de entrenamiento es desconocido.
- **Contexto**: 3.072 tokens por slot y 8 slots concurrentes; textos más largos requieren troceado manual.
- **Hardware**: solo TPU v5e-1 y v6e-1 probadas; v5p-8 y v6e-4 no testeadas; no se documenta soporte GPU.
- **Licencia**: pesos Apache-2.0 y código Apache-2.0, lo que permite uso comercial; el decodificador SNAC es MIT y su LICENSE se distribuye sin cambios. Verificar la procedencia de los datos de entrenamiento originales antes de un despliegue comercial a gran escala.
- **Cuantización**: solo se ofrece BF16 en GGUF; no hay variantes de 8 o 4 bits para reducir memoria.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/mashbox-labs/maya1-TPU)
- [Modelo original maya1 (Maya Research)](https://huggingface.co/maya-research/maya1)
- [Repositorio de código mashbox](https://github.com/mashbox-labs/mashbox/tree/v0.1.15/src/mashbox/models/maya1)
- [Guía para ejecutar maya1 en TPU](https://mashbox.gg/docs/models/maya1)
- [Guía de configuración en Google Cloud](https://mashbox.gg/docs/google-cloud)
- [AGENTS.md para agentes de código](https://github.com/mashbox-labs/mashbox/blob/v0.1.15/AGENTS.md)
- [Paquete mashbox 0.1.15 en PyPI](https://pypi.org/project/mashbox/0.1.15/)
- [Decodificador SNAC 24 kHz](https://huggingface.co/hubertsiuzdak/snac_24khz/tree/d73ad176a12188fcf4f360ba3bf2c2fbbe8f58ec)
- [Repositorio SNAC](https://github.com/hubertsiuzdak/snac/tree/8f79a718f1ad71f94f79999f0071348227aff22e)
- [Perfil en X de MASHBOX](https://x.com/mashboxgg)
