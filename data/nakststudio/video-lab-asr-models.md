# NAKSTStudio/video-lab-asr-models

## Resumen

NAKSTStudio/video-lab-asr-models es un repositorio que empaqueta un conjunto de modelos de reconocimiento automático del habla (ASR) para el runtime k2-fsa/sherpa-onnx, con 8,3 GB de tamaño total y sin descargas ni valoraciones registradas en Hugging Face. Lo desarrolla el usuario NAKSTStudio y actúa como distribución curada de pesos de terceros: SenseVoice (multilingüe inglés y Asia oriental), variantes romanizadas de Hinglish, modelos IndicConformer de AI4Bharat (hindi y bengalí), Parakeet TDT de NVIDIA para inglés y Parakeet para 25 lenguas europeas.

El problema que resuelve es la integración práctica de varios motores ASR bajo una interfaz común (sherpa-onnx, Apache 2.0), evitando al desarrollador la descarga y conversión individual de cada paquete. Es relevante ahora para proyectos de transcripción en producción que necesitan cobertura multilingüe y multirregional sin depender de un único proveedor.

La arquitectura, el número de parámetros y la longitud de contexto no están documentados en la información disponible; el repositorio se organiza en archivos ZIP independientes, uno por familia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquetes de terceros: SenseVoice, IndicConformer, Parakeet TDT; ejecutados con sherpa-onnx) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; sherpa-onnx admite cuantización en la práctica, pero el repo no la documenta |
| Idiomas soportados | Inglés; Asia oriental (CJK); Hinglish (escritura romanizada); hindi (devanagari); bengalí; 25 lenguas europeas (según el paquete parakeet-europe-25) |
| Licencia | Múltiple y heterogénea por paquete: FunASR Model Open Source License v1.1 (sensevoice-cjk-en); Apache-2.0 (hinglish-roman-swift); licencia incluida en el paquete (hinglish-roman-small y large, este último además con LICENSE-OpenAI-Whisper); MIT de AI4Bharat (hindi y bengalí); NVIDIA Open Model License (english-unified-tdt); CC-BY-4.0 (parakeet-europe-25) |
| Formato de pesos | Paquetes ZIP con pesos para sherpa-onnx (formatos concretos no especificados) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura, parámetros, tokens de entrenamiento ni procesos de alineación (RLHF/DPO) en la información proporcionada. La model card solo identifica los modelos subyacentes incluidos en cada ZIP y sus licencias: SenseVoice de FunASR para inglés y Asia oriental; modelos IndicConformer de AI4Bharat para hindi y bengalí; y modelos Parakeet de NVIDIA (incluida la variante TDT, Time-Delay Transducer) para inglés y para 25 lenguas europeas.

El runtime que unifica la ejecución es k2-fsa/sherpa-onnx, de código abierto bajo Apache 2.0, lo que permite usar los paquetes en distintos lenguajes de programación y plataformas sin reimplementar la inferencia. No se documenta ninguna innovación técnica adicional ni detalles de decodificación.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en varias familias lingüísticas.
- Soporte multilingüe por paquetes: inglés y Asia oriental, hindi, bengalí, Hinglish romanizado y 25 lenguas europeas.
- Variantes de tamaño diferenciadas en Hinglish (mini, small y large), lo que permite ajustar precisión frente a consumo de recursos.
- Ejecución mediante el runtime sherpa-onnx, con bindings para múltiples lenguajes.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de subtítulos en vídeo: el repositorio se enmarca en un proyecto "video-lab", y los paquetes pueden alimentar un pipeline que convierte la pista de audio en subtítulos por idioma usando el paquete correspondiente.
- Atención al cliente multilingüe: el paquete europeo de 25 lenguas y el multilingüe inglés/Asia oriental permiten transcribir llamadas o mensajes de voz en varios mercados con un único runtime.
- Evaluación comparativa de motores ASR: al incluir modelos de FunASR, AI4Bharat y NVIDIA, sirve como banco de pruebas para comparar precisiones sobre un mismo corpus de audio.
- Prototipos de transcripción en dispositivos con recursos limitados: sherpa-onnx está diseñado para despliegue local y las variantes mini/small reducen requisitos de memoria.
- Investigación en lenguas de baja representación: los paquetes hindi, bengalí y Hinglish romanizado son relevantes para estudios de ASR en el sur de Asia.
- Sistemas de accesibilidad: transcripción en tiempo real o diferida de audio para generación de texto accesible en inglés y lenguas europeas con Parakeet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 8,3 GB en su conjunto, pero no se indican tamaños por paquete ni requisitos en tiempo de ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; sherpa-onnx admite ejecución en CPU y en GPU en general, pero esta ficha no puede confirmar qué paquetes concretos caben en qué tarjeta sin datos del autor.
- Opciones de despliegue: sherpa-onnx (k2-fsa), Apache 2.0, con bindings multiplataforma; no se documentan vLLM, llama.cpp, Ollama ni TGI por no tratarse de modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Ambito | Licencia | Disponibilidad |
|---|---|---|---|
| NAKSTStudio/video-lab-asr-models | Paquete ASR múltiple vía sherpa-onnx | Múltiple por paquete | Hugging Face, 8,3 GB |
| Whisper (OpenAI) | ASR multilingüe generalista | MIT (código y pesos) | Público, ampliamente usado |
| SenseVoice (FunASR) | ASR inglés y Asia oriental | FunASR Model Open Source License v1.1 | Incluido dentro de este repo |
| Parakeet TDT (NVIDIA) | ASR inglés y europeo | NVIDIA Open Model License / CC-BY-4.0 | Incluido dentro de este repo |

No hay datos de rendimiento para confrontar este paquete frente a Whisper u otras alternativas; la comparativa se limita a licencias y ámbito lingüístico.

## Limitaciones y advertencias

- Licencias heterogéneas: cada ZIP tiene términos distintos (FunASR v1.1, NVIDIA Open Model License, CC-BY-4.0, MIT, Apache-2.0), por lo que antes de uso comercial hay que revisar paquete por paquete.
- El paquete hinglish-roman-large incorpora LICENSE-OpenAI-Whisper, lo que sugiere derivación de Whisper con las obligaciones de atribución correspondientes.
- La model card no documenta parámetros, contexto, benchmarks, sesgos ni requisitos de hardware; el desarrollador debe verificar directamente los pesos descargados.
- Sin descargas ni valoraciones en Hugging Face: no hay evidencia pública de uso ni de mantenimiento más allá de las fechas de creación (2026-12-24) y actualización (2026-12-31).
- El repositorio no declara cobertura de lenguas del Estado español (castellano, catalán, gallego o euskera); el paquete europeo cubre 25 lenguas, pero no se detalla cuáles.
- Al ser una distribución de pesos de terceros, los fallos de precisión o seguridad del proceso de entrenamiento original se heredan sin cambios.

## Enlaces

- Hugging Face: https://huggingface.co/NAKSTStudio/video-lab-asr-models
- Licencia FunASR: https://raw.githubusercontent.com/modelscope/FunASR/main/MODEL_LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Licencia AI4Bharat IndicConformerASR: https://raw.githubusercontent.com/AI4Bharat/IndicConformerASR/master/LICENSE
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.txt
- Runtime k2-fsa/sherpa-onnx (mencionado en la model card, sin URL explícita en la información disponible)
