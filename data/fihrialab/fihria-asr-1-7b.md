# fihriaLab/fihrIA-ASR-1.7B

## Resumen

fihrIA-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por fihriaLab, un laboratorio centrado en el árabe marroquí (darija). Se trata de un ajuste fino del modelo Qwen3-ASR-1.7B de Alibaba, especializado en transcribir habla en darija con salida nativa en escritura árabe y manejo robusto de code-switching con francés e inglés. El modelo resuelve un problema concreto: la mayoría de sistemas ASR comerciales y open-weight tienen un rendimiento pobre sobre darija, un dialecto con escasos recursos y una fuerte variación léxica y fonética respecto al árabe estándar.

Con 1.909.159.552 parámetros reales (1.7B nominales) y pesos en BF16, este repositorio representa el techo de precisión de la familia fihrIA-ASR, que también incluye una variante de 0.6B orientada a despliegue en CPU y edge. Según la model card, el modelo alcanza un 6,1% de SER medio en un conjunto de evaluación de 508 clips, frente al 8,4% de Voxtral Mini 4B de Mistral y el 11,2% de MoulSot 1.7B, lo que lo sitúa como estado del arte entre los modelos ASR open-weight para darija según las métricas publicadas por el propio autor.

La relevancia actual del modelo radica en su combinación de licencia Apache 2.0, disponibilidad de pesos GGUF para despliegue en CPU y un rendimiento declarado de 243× tiempo real en GPU, lo que lo hace viable tanto para investigación lingüística sobre darija como para producción en servicios de transcripción, subtitulado o atención al cliente en Marruecos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (encoder de audio + proyector multimodal + modelo de lenguaje), registrada en transformers |
| Parametros totales | 1.909.159.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); Q4_K_M en el repo GGUF |
| Idiomas soportados | ar (árabe), ary (árabe marroquí / darija); code-switching con francés e inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen3_asr` del modelo base Qwen3-ASR-1.7B, que combina un encoder de audio, un proyector multimodal y un modelo de lenguaje. fihriaLab ha ajustado el modelo sobre el Qwen3-ASR original utilizando un tokenizer compartido de 89.000 tokens específico para darija, lo que permite una tokenización más eficiente del dialecto y presumiblemente mejora la fidelidad de la transcripción en escritura árabe. El repositorio incluye los pesos completos BF16 (encoder de audio, proyector y modelo de lenguaje) junto con las configuraciones de generación y del extractor de características de audio.

La model card no detalla el volumen de datos de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona que la evaluación se realizó bajo un protocolo unificado con cuatro jueces LLM independientes sobre 508 clips, y que el modelo está optimizado para code-switching natural entre darija, francés e inglés. La innovación principal declarada es el tokenizer específico de darija y el ajuste fino orientado a la salida nativa en escritura árabe, más que cambios arquitectónicos respecto al modelo base.

## Capacidades

- Transcripción de voz a texto en árabe marroquí (darija) con salida en escritura árabe nativa.
- Manejo robusto de code-switching: transcribe frases mixtas con palabras en francés e inglés embebidas en darija hablada.
- Procesamiento de audio a 16 kHz mono (según el clip de ejemplo incluido).
- Inferencia por lotes (batching) mediante el backend vLLM de `qwen-asr`.
- Despliegue en GPU (BF16) y en CPU (GGUF Q4_K_M) mediante llama.cpp.
- Soporte de tool calling / function calling: no disponible (modelo ASR, no orientado a agentes).
- Soporte de agentes y razonamiento multi-paso: no aplicable.
- Capacidades multilingües: limitadas a árabe/darija con code-switching francés-inglés.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en Marruecos: el modelo puede convertir audio de conversaciones reales en texto en escritura árabe, gestionando las mezclas naturales de darija con francés que aparecen en el habla cotidiana y profesional.
- Subtitulado automático de contenido audiovisual: adecuado para plataformas que distribuyen series, informativos o vídeos de creadores marroquíes, donde la alternancia de lenguas es habitual y los ASR genéricos fallan.
- Atención al cliente por voz: integrable en sistemas IVR o de transcripción de llamadas para centros de contacto en Marruecos, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones de atribución adicionales.
- Investigación lingüística sobre darija: el tokenizer de 89.000 tokens y las transcripciones en escritura árabe facilitan la creación de corpus anotados y estudios de variación dialectal.
- Archivado y búsqueda de audio histórico: transcripción de archivos de radio o televisión para hacerlos consultables por texto, aprovechando el rendimiento declarado de 243× tiempo real en GPU para procesar grandes volúmenes.
- Despliegue en edge o dispositivos sin GPU: mediante la variante GGUF Q4_K_M, que ocupa 1.642 MB y alcanza 5,98× tiempo real en CPU de portátil según el autor, útil para aplicaciones de transcripción en tiempo real en portátiles o dispositivos embebidos.
- Generación de actas y notas de voz: transcripción de mensajes de voz o dictados en aplicaciones móviles o de productividad, con salida directa en escritura árabe lista para su revisión.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (SER y CER menores es mejor; throughput mayor es mejor):

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Mistral Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| SER medio en held-out ↓ | 7,1% | 6,1% | 8,4% | 11,2% |
| DarijaCS CER (Prism / Probe, BF16) ↓ | 7,98 / 9,80% | 6,24 / 8,71% | 6,68 / 9,69% | 10,27 / 14,93% |
| Throughput en GPU ↑ | 255× tiempo real | 243× tiempo real | 34× | 147× |
| CPU de portátil, Q4 ↑ | 5,98× | no disponible | no disponible | 3,06× |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

Los resultados de SER held-out son la media de cuatro jueces LLM independientes sobre 508 clips. Las cifras de DarijaCS de Voxtral son las publicadas por Mistral; el resto son reruns del autor sobre los mismos clips. Para despliegue en Q4, el autor publica CER de 6,54 / 9,23% para el 1.7B y 7,98 / 9,84% para el 0.6B.

## Requisitos de hardware

- VRAM estimada para inferencia BF16: aproximadamente 8 GB (3,82 GB de pesos más caché KV y activaciones).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible; para alto throughput, GPU de datacenter como A100 o H100 con backend vLLM.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante) para BF16.
- Despliegue en CPU: mediante la variante GGUF Q4_K_M con llama.cpp; el autor reporta 5,98× tiempo real para el 0.6B en CPU de portátil, sin dato equivalente para el 1.7B.
- Opciones de despliegue: `qwen-asr==0.0.6` con backend transformers o vLLM; llama.cpp para GGUF.
- Latencia y throughput: 243× tiempo real en GPU según el autor; el entorno virtual requiere unos 6 GB en disco (PyTorch CUDA, transformers 4.57.6 y dependencias de UI/audio).
- Requisitos de software: Python 3.10–3.12 y driver CUDA compatible; `qwen-asr[vllm]==0.0.6` fija `vllm==0.14`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SER medio ↓ | Throughput GPU ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fihrIA-ASR-1.7B | 1,7B | no disponible | 6,1% | 243× | Apache 2.0 | safetensors + GGUF |
| fihrIA-ASR-0.6B | 0,6B | no disponible | 7,1% | 255× | Apache 2.0 | safetensors + GGUF |
| Mistral Voxtral Mini 4B | 4B | no disponible | 8,4% | 34× | no disponible en la información | pesos abiertos |
| MoulSot 1.7B | 1,7B | no disponible | 11,2% | 147× | no disponible en la información | pesos abiertos |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en darija y árabe; no es un ASR multilingüe general y su rendimiento en otros idiomas o dialectos árabes no está documentado.
- Los benchmarks publicados son del propio autor, con jueces LLM como evaluadores y sin comparación independiente; deben tomarse con cautela hasta que existan evaluaciones externas.
- No se documentan sesgos específicos, pero al ser un ajuste sobre Qwen3-ASR hereda los sesgos del modelo base y los del corpus de ajuste, que no se describe.
- Riesgo de alucinación en la transcripción: como todo modelo generativo de ASR, puede producir texto plausible que no corresponde al audio, especialmente en segmentos ruidosos o con habla solapada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3-ASR debe verificarse por separado por si tuviera condiciones propias.
- La inferencia BF16 en CPU es impracticable según el autor; para entornos sin GPU es obligatorio usar la build GGUF.
- El contexto máximo de audio y la longitud máxima de transcripción no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Variante 0.6B (safetensors): https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Variante 1.7B GGUF: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Variante 0.6B GGUF: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Repositorio de inferencia qwen-asr: https://github.com/QwenLM/Qwen3-ASR
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- PyTorch (instalación de wheels CUDA): https://pytorch.org/get-started/locally/
