# BrnCorp/wwt-parakeet-ultra-npu-mediatek

## Resumen

`wwt-parakeet-ultra-npu-mediatek` es un paquete de reconocimiento automático del habla (ASR) multilingüe publicado por BrnCorp.ie para su aplicación Android "What was that?", orientada a la transcripción offline de llamadas y reuniones sin salida de datos del dispositivo. El paquete no es un modelo entrenado desde cero: deriva de `moondream/parakeet-ultra`, a su vez un fine-tune de `nvidia/parakeet-tdt-0.6b-v3` (NVIDIA, CC-BY-4.0), y se distribuye como archivo comprimido de 1,32 GB que la app descarga y verifica mediante sha256.

La pieza diferencial es la conversión a LiteRT/sherpa-onnx para ejecución en la NPU de MediaTek, con compilación por partes en el propio teléfono durante el primer uso. El autor reporta medidas sobre FLEURS (20 clips por idioma en un OPPO con Dimensity): 8,4 % WER en eslovaco limpio y 8,9 % en banda telefónica, 4,5 %/5,3 % en inglés, con 20-22 veces tiempo real. Es relevante porque demuestra que un ASR multilingüe de ~0,6 B parámetros puede correr íntegramente en NPU de móvil, sin nube, en 11 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) heredada de `nvidia/parakeet-tdt-0.6b-v3`, convertida a LiteRT/sherpa-onnx |
| Parametros totales | ~0,6 B (según el modelo base `parakeet-tdt-0.6b-v3`); cifra exacta del paquete no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 e int8 en almacenamiento de pesos (según la model card) |
| Idiomas soportados | sk, cs, en, de, pl, es, hu, uk, ru, fr, it (11 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT empaquetado en `wwt-parakeet-ultra-npu.zip` (1,32 GB); otros formatos no disponibles |

## Arquitectura y entrenamiento

El paquete conserva la arquitectura del modelo base: un Transducer Token-and-Duration (TDT) de la familia Parakeet de NVIDIA, con unos 0,6 B parámetros. La conversión realizada por BrnCorp.ie es exclusivamente de formato y despliegue (LiteRT / sherpa-onnx), sin entrenamiento adicional: los pesos son los del modelo original en almacenamiento fp16 o int8, y la NPU de MediaTek compila porciones del grafo en el dispositivo en el primer uso.

El modelo base `moondream/parakeet-ultra` es a su vez un fine-tune de `nvidia/parakeet-tdt-0.6b-v3`, entrenado por NVIDIA y publicado bajo CC-BY-4.0. No se proporcionan detalles sobre composición del dataset, número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información consultada. El autor advierte que la salida puede aparecer en minúsculas y sin puntuación en los casos en que el modelo base se entrenó con texto normalizado.

## Capacidades

- Reconocimiento automático del habla en 11 idiomas: eslovaco, checo, inglés, alemán, polaco, español, húngaro, ucraniano, ruso, francés e italiano.
- Transcripción offline en el dispositivo, sin envío de audio a servidores externos.
- Ejecución en NPU de MediaTek (Dimensity 9300/9400/9500) mediante LiteRT, con compilación en el teléfono en el primer uso.
- Tolerancia a audio en banda telefónica: el autor mide 8,9 % WER en eslovaco y 5,3 % en inglés en ese escenario.
- Rendimiento de 20-22 veces tiempo real sobre un OPPO con Dimensity.
- Integración con la app Android "What was that?" de BrnCorp.ie, que verifica la integridad del paquete por sha256.
- No se documentan capacidades de traducción, diálogo, tool calling, visión ni agentes: el modelo es estrictamente ASR.

## Casos de uso

- Transcripción de llamadas telefónicas offline: el paquete está calibrado para banda telefónica (5-9 % WER), lo que lo hace adecuado para grabar y transcribir llamadas directamente en el teléfono sin subir el audio.
- Actas de reuniones en el móvil: con 20-22 veces tiempo real, una reunión de una hora se transcribe en pocos minutos sobre NPU, sin conexión.
- Cumplimiento y privacidad en entornos regulados: al no salir el audio del dispositivo, encaja en escenarios donde el envío a la nube es inaceptable (salud, legal, banca).
- Aplicaciones de notas de voz multilingües en Europa central y del este: la cobertura de sk, cs, pl, hu y uk junto a los idiomas mayores permite un único paquete para usuarios de esa región.
- Subtitulado o dictado en Android en entornos sin cobertura (obra, campo, transporte), donde la nube no está disponible.
- Integración como motor ASR en apps de terceros Android mediante LiteRT/sherpa-onnx, si el desarrollador acepta la licencia CC-BY-4.0 y la atribución.
- Normalización de audio de archivo para pipelines de búsqueda o indexado local, dado el soporte multilingüe y el cómputo en dispositivo.

## Benchmarks y rendimiento

El autor publica resultados propios sobre FLEURS (20 clips por idioma, OPPO con Dimensity):

| Metrica | Valor |
|---|---|
| Eslovaco (sk), audio limpio | 8,4 % WER |
| Eslovaco (sk), banda telefónica | 8,9 % WER |
| Ingles (en), audio limpio | 4,5 % WER |
| Ingles (en), banda telefónica | 5,3 % WER |
| Velocidad | 20-22x tiempo real |

No se han publicado resultados de benchmarks en la información disponible para el resto de idiomas ni comparaciones frente a otros modelos.

## Requisitos de hardware

- NPU de MediaTek en la familia Dimensity 9300/9400/9500.
- Memoria: 8 GB de RAM o más en el dispositivo, según la model card.
- Almacenamiento: 1,32 GB para el archivo `wwt-parakeet-ultra-npu.zip`.
- No cabe en GPU de consumo en este formato: el paquete está compilado para NPU LiteRT, no para CUDA/ROCm.
- Opciones de despliegue: LiteRT y sherpa-onnx en Android; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20-22x tiempo real medidos en el dispositivo de pruebas; no se publican cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwt-parakeet-ultra-npu-mediatek` | ~0,6 B | No disponible | 4,5-8,9 % WER (FLEURS, 20 clips) | CC-BY-4.0 | Hugging Face, formato LiteRT |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | No disponible | No disponible en esta ficha | CC-BY-4.0 | Hugging Face |
| `moondream/parakeet-ultra` | No disponible | No disponible | No disponible en esta ficha | CC-BY-4.0 | Hugging Face |

No hay otros modelos comparables documentados en la información consultada; la comparación con las alternativas de la misma familia queda limitada por la ausencia de cifras públicas en esta fuente.

## Limitaciones y advertencias

- Es un pack de despliegue, no un modelo nuevo: no hay entrenamiento ni mejoras respecto a `moondream/parakeet-ultra`.
- La salida puede aparecer en minúsculas y sin puntuación en idiomas donde el base se entrenó con texto normalizado.
- Solo funciona en NPU MediaTek Dimensity 9300/9400/9500: no es portable a Qualcomm, Apple ni GPU de escritorio en este formato.
- Requiere 8 GB de RAM o más; en dispositivos menores puede no ejecutarse.
- El sha256 debe verificarse: la app comprueba `aa58bda999b254f52fbc0130bf4c879ae9b12e00678fde9c833cee07fde396d7`; una descarga corrupta invalida el paquete.
- Licencia CC-BY-4.0: el uso comercial está permitido, pero obliga a atribuir a NVIDIA, a moondream y a BrnCorp.ie.
- No se documentan sesgos, tasas de alucinación ni límites de longitud de audio más allá de los benchmarks citados.
- El rendimiento sólo está publicado para eslovaco e inglés; el resto de idiomas no tiene cifras verificables en esta fuente.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-parakeet-ultra-npu-mediatek
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- App "What was that?" de BrnCorp.ie: no disponible (no se enlaza URL en la model card)
- Paper, blog o repositorio adicionales: no disponibles en la información consultada
