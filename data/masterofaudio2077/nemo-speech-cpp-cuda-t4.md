# masterofaudio2077/nemo-speech-cpp-cuda-t4

## Resumen

Este repositorio no contiene un modelo de IA en sentido estricto, sino un binario precompilado del servidor de inferencia `nemo-speech`, perteneciente al proyecto NeMo-Speech.cpp (una implementación basada en ggml/llama.cpp para ejecutar modelos de reconocimiento de voz de NVIDIA). Lo publica el usuario `masterofaudio2077` con el objetivo de que cuadernos de Kaggle y Colab puedan saltarse los aproximadamente 40 minutos de compilación que requiere el proyecto desde el código fuente.

El binario sirve para ejecutar el modelo de reconocimiento automático del habla NVIDIA Nemotron-3.5-Transcribe-30B-A4B, en su conversión a GGUF publicada por AtomicChat. Se ha compilado específicamente para GPU Turing con compute capability 7.5, es decir, para la Tesla T4, que es la GPU que ofrecen gratuitamente plataformas como Kaggle y Colab. No funcionará en otras arquitecturas como A100, L4 o P100.

La relevancia de este artefacto es práctica: elimina la barrera de entrada para probar un modelo ASR de 30.000 millones de parámetros con arquitectura MoE (A4B, alrededor de 4.000 millones de parámetros activos) en hardware de gama de entrada para centros de datos. El repositorio pesa 0,1 GB porque solo incluye el binario y sus bibliotecas, no los pesos del modelo, que deben descargarse por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto es un binario de inferencia; el modelo base es Nemotron-3.5-Transcribe-30B-A4B, presumiblemente MoE por el sufijo A4B) |
| Parámetros totales | 30B (según el nombre del modelo base) |
| Parámetros activos | Aproximadamente 4B (según el sufijo A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (las cuantizaciones concretas dependen del repo AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Other (modelo bajo licencia propia de NVIDIA; binario bajo licencias de NeMo-Speech.cpp, ggml y CUDA) |
| Formato de pesos | GGUF (pesos); el repositorio contiene un binario ELF empaquetado en `nemo-speech-cuda-t4.tar.gz` |
| Compute capability | 7.5 (Turing, Tesla T4 exclusivamente) |
| Versión de CUDA | 12.8 (build cuda_12.8.r12.8/compiler.35583870_0) |
| Commit de origen | NeMo-Speech.cpp `20999cc` con parche de reparto entre dos GPU |
| Driver de referencia | 580.178.04 sobre Linux 6.18.55+ x86_64, glibc 2.39 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto publicado es un binario compilado del servidor `nemo-speech` del proyecto NeMo-Speech.cpp, que implementa inferencia sobre ggml/llama.cpp. La compilación se realizó con el preset `cuda-server` y la opción `-DCMAKE_CUDA_ARCHITECTURES=75-real`, lo que restringe el binario a la arquitectura Turing de NVIDIA. El binario incluye un parche específico del cuaderno del autor para repartir la carga entre dos GPU, algo relevante porque el modelo base de 30B no cabe cómodamente en una sola T4 con 16 GB de VRAM.

Respecto al modelo subyacente, NVIDIA Nemotron-3.5-Transcribe-30B-A4B, la información disponible en este repositorio no detalla su arquitectura interna, composición del dataset de entrenamiento, número de tokens ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo A4B sugiere una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parámetros activos por token, pero no se confirma en la documentación proporcionada. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) y transcripción de audio a texto, según los tags del repositorio.
- Ejecución como servidor de inferencia mediante el subcomando `serve` de `nemo-speech`.
- Soporte de reparto de carga entre dos GPU gracias al parche incluido en la compilación.
- Compatibilidad con pesos en formato GGUF a través del motor ggml/llama.cpp.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá del ASR, modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de audio en cuadernos de Kaggle y Colab: el binario permite arrancar el servidor `nemo-speech` en una Tesla T4 sin compilar desde fuente, ideal para prototipado rápido de pipelines ASR.
- Evaluación comparativa de modelos ASR: al eliminar la fricción de compilación, se pueden lanzar experimentos controlados con distintos audios y cuantizaciones GGUF del modelo Nemotron-3.5-Transcribe en el mismo entorno.
- Demostraciones y tutoriales reproducibles: un cuaderno que descarga el binario, los pesos GGUF y ejecuta `nemo-speech serve` ofrece una receta autocontenida para que otros usuarios reproduzcan la transcripción.
- Generación de subtítulos en experimentos de investigación: la ventana de contexto y el tamaño del modelo base sugieren capacidad para tramos largos de audio, aunque el dato de contexto no está confirmado.
- Integración en servidores de inferencia autoalojados sobre hardware Turing: organizaciones con Tesla T4 en sus clústeres pueden desplegar el binario como servicio ASR interno sin recompilar.
- Pruebas de rendimiento en hardware de gama de entrada: útil para medir latencia y throughput de un modelo de 30B MoE en una GPU de 16 GB con reparto entre dos tarjetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Tesla T4 (compute capability 7.5). No funciona en A100, L4 ni P100 según la propia model card.
- VRAM: la T4 dispone de 16 GB; el modelo base es de 30B, por lo que se requiere el parche de reparto entre dos GPU incluido en el binario o cuantizaciones GGUF agresivas. El consumo exacto no está documentado.
- Driver: se necesita `libcuda.so.1` y un driver al menos tan reciente como el 580.178.04 usado en la compilación.
- Sistema: glibc y libstdc++ al menos tan recientes como los de la máquina de compilación (glibc 2.39); las dependencias exactas figuran en `ldd.txt`.
- Despliegue: servidor `nemo-speech serve --asr-model <model.gguf>`; los pesos se descargan del repositorio AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Transcribe-30B-A4B (este artefacto) | 30B (≈4B activos) | No disponible | Other (NVIDIA) | Binario T4 + pesos GGUF externos |
| Whisper large-v3 | ≈1,55B | 30 s por ventana | MIT | Pesos oficiales y múltiples runtimes |
| Alternativas ASR open source de gran tamaño | No disponible | No disponible | No disponible | No disponible |

La comparación con Whisper large-v3 es la más directa en cuanto a categoría (ASR open source), aunque las diferencias de tamaño y licencia son notables. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El binario solo funciona en Tesla T4 (compute capability 7.5); no es portable a otras GPU.
- No incluye los pesos del modelo: requiere descargar los GGUF desde otro repositorio.
- Depende de versiones concretas de driver, glibc y libstdc++; entornos más antiguos pueden fallar al cargar bibliotecas.
- La licencia del modelo base es la propia de NVIDIA ("other"), con posibles restricciones para uso comercial; debe revisarse antes de desplegar en producción.
- El binario sigue las licencias de NeMo-Speech.cpp, ggml y CUDA, que pueden imponer condiciones adicionales de redistribución.
- No hay información sobre sesgos, riesgo de alucinación en transcripciones, idiomas soportados ni calidad en audio con ruido.
- El repositorio tiene pocas descargas (42) y un solo "like", por lo que la validación comunitaria es mínima.
- No se documentan benchmarks ni métricas de error (WER) que permitan evaluar la calidad de la transcripción.

## Enlaces

- Repositorio del binario: https://huggingface.co/masterofaudio2077/nemo-speech-cpp-cuda-t4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Pesos GGUF: https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
