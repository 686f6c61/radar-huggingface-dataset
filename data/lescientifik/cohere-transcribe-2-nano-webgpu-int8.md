# lescientifik/cohere-transcribe-2-nano-webgpu-int8

## Resumen

`lescientifik/cohere-transcribe-2-nano-webgpu-int8` es una conversión a int8 de los pesos del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs, empaquetada específicamente para el motor WebGPU escrito a mano del proyecto `lescientifik/cohere-nano2`. No es un modelo nuevo ni un fine-tune: es una redistribución de pesos cuantizados a 8 bits en un formato propietario (`model.json` + `model.bin` de 444 MB) que no es compatible con `transformers`, pensada para ejecutar dictado en francés directamente en el navegador.

Su relevancia radica en que demuestra un flujo de despliegue edge/on-device para ASR: inferencia 100 % local en el navegador vía WebGPU, sin envío de audio a servidores, con un peso de repositorio de 0,4 GB y licencia Apache 2.0 heredada del modelo base. El alcance declarado es acotado: un único idioma (francés) y un único runtime (el motor WebGPU del autor), por lo que su utilidad fuera de ese contexto es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de voz; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados a 8 bits) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propietario del motor WebGPU: `model.json` (índice de tensores) + `model.bin` (444 MB); no compatible con `transformers` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano` (tipo de transformer, número de capas, dimensión oculta, mecanismo de atención o si emplea encoder de audio + decoder de texto). Lo único documentado es su función: reconocimiento automático del habla en francés.

El proceso de entrenamiento del modelo base tampoco está descrito en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO, etc.). La contribución de este repositorio es exclusivamente de conversión e infraestructura: los pesos originales en precisión completa se han cuantizado a int8 y se han empaquetado en un formato binario propio (`model.bin`, 444 MB) indexado por `model.json`, optimizado para el motor WebGPU de `lescientifik/cohere-nano2`. No se documenta el método de cuantización (simétrica/asimétrica, per-tensor o per-channel) ni la pérdida de precisión resultante.

## Capacidades

- Reconocimiento automático del habla (ASR) en francés.
- Inferencia local en el navegador mediante WebGPU, sin salida de datos del equipo del usuario.
- Dictado en francés en tiempo real (demo de dictado in-browser mencionada en la model card).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.
- Capacidad multilingüe: no; el modelo está etiquetado únicamente para francés.

## Casos de uso

- Dictado en el navegador: integrar el modelo en una aplicación web de escritura por voz en francés; al ejecutarse sobre WebGPU y con pesos int8 de 444 MB, el audio no abandona el dispositivo, lo que resulta adecuado para entornos con requisitos de privacidad.
- Transcripción de reuniones o notas de voz en local: procesar grabaciones en francés dentro de una PWA o extensión de navegador sin depender de APIs de terceros ni de conectividad.
- Accesibilidad web: añadir entrada de voz a formularios y editores para usuarios francófonos con dificultades motoras, aprovechando que no requiere instalación de software nativo.
- Prototipado de pipelines ASR edge: servir como referencia para evaluar el rendimiento de un motor WebGPU propio frente a alternativas WASM o servidor, dado que el repositorio incluye el formato de pesos y el motor asociado.
- Aplicaciones educativas offline: transcripción de ejercicios orales de idiomas en aulas con conectividad limitada, ejecutando el modelo íntegramente en el cliente.
- Investigación en cuantización int8 para ASR: comparar la calidad de transcripción de estos pesos int8 frente al modelo base en precisión completa en un conjunto de evaluación en francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate), latencia ni throughput, ni comparaciones con el modelo base en precisión completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB y el archivo de pesos `model.bin` pesa 444 MB, por lo que la huella de memoria del modelo en int8 es del orden de cientos de MB, más el overhead del runtime WebGPU.
- GPU recomendadas: no se especifican. Al ejecutarse vía WebGPU, requiere un navegador con soporte WebGPU (Chromium/Chrome/Edge recientes) y una GPU compatible con esa API.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPU integradas y dedicadas modernas con WebGPU, dado el tamaño reducido de los pesos; no hay datos oficiales de latencia por modelo de GPU.
- Opciones de despliegue: exclusivamente el motor WebGPU de `lescientifik/cohere-nano2`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| `lescientifik/cohere-transcribe-2-nano-webgpu-int8` | no disponible | no disponible | fr | Apache 2.0 | int8 propietario, motor WebGPU `cohere-nano2` |
| `CohereLabs/cohere-transcribe-2.0-nano` (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | pesos originales (compatibles con el ecosistema estándar, según el modelo base) |
| Otras alternativas ASR (p. ej. Whisper de OpenAI) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (ASR en francés ejecutable en navegador) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los archivos no son utilizables con `transformers`; solo funcionan con el motor WebGPU de `lescientifik/cohere-nano2`, lo que limita su portabilidad.
- Idioma único: solo francés; no se declara soporte para castellano ni otros idiomas.
- Sin métricas de calidad: no hay datos de WER ni de degradación por la cuantización int8 respecto al modelo base.
- Dependencia de WebGPU: requiere navegador y GPU compatibles; no hay ruta de ejecución en CPU documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día: madurez y mantenimiento no verificables.
- Riesgo de alucinación en transcripción: no documentado; como en todo ASR, cabe esperar errores en audio ruidoso, acentos marcados o vocabulario técnico, pero no hay evaluación publicada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del motor WebGPU asociado antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lescientifik/cohere-transcribe-2-nano-webgpu-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor WebGPU: https://github.com/lescientifik/cohere-nano2
