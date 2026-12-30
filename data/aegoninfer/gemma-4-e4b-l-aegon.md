# AegonInfer/Gemma-4-E4B-L-aegon

## Resumen

Gemma-4-E4B-L-aegon es un paquete preempaquetado en formato `.aegon` v1 del modelo multimodal `google/gemma-4-E4B-it`, distribuido por AegonInfer para su motor de inferencia Aegon, un entorno sin SDK pensado para ejecutar modelos de lenguaje directamente en dispositivos Android con Snapdragon. El modelo base combina un decodificador de 42 capas con atencion deslizante y atencion completa, embeddings por capa (PLE), comparticion de KV y un codificador de vision integrado, ademas de un borrador auxiliar (drafter) para decodificacion especulativa.

El paquete esta cuantizado a 4 bits (`Q4_G32`, 4,5 bits por peso) a partir de los safetensors oficiales de Google con QAT de 4 bits (`google/gemma-4-E4B-it-qat-q4_0-unquantized`), con pesos RMSNorm en FP32. El archivo principal ocupa 4,55 GB (4,24 GiB) y esta alineado a 128 bytes para `mmap` sin copia. El repositorio completo ocupa 13,6 GB e incluye el drafter de 151,77 MiB.

Su relevancia radica en que permite ejecutar un modelo multimodal (texto e imagen) en un telefono de gama alta sin dependencias propietarias, con backends Vulkan (GPU Adreno), Hexagon (NPU) e hibrido, alcanzando hasta 216,3 tok/s de prefill y 32,0 tok/s de decodificacion en una Galaxy S24 Ultra. La licencia Apache 2.0 facilita tambien el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de 42 capas con atencion deslizante + atencion completa, Per-Layer Embeddings (PLE), comparticion de KV y codificador de vision integrado; drafter auxiliar para decodificacion especulativa |
| Parametros totales | No disponible (modelo base etiquetado E4B; cifra exacta no publicada en la ficha) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Perfil `q4`: `Q4_G32` simetrico por grupos de 32 (4,5 bits/peso, escalas FP16 alineadas a 128 bytes); RMSNorm en FP32; origen QAT de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con config, tokenizer y mmproj embebidos); drafter en `safetensors` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un transformer de 42 capas que alterna atencion deslizante y atencion completa, incorpora Per-Layer Embeddings (PLE) y comparte matrices de clave-valor (KV-sharing) para reducir el consumo de memoria. Incluye un codificador de vision integrado que permite entrada de imagen y texto, y se acompana de un drafter asistente oficial de Google (`gemma_assistant`) que acelera la decodificacion especulativa.

El paquete no entrena pesos nuevos: reempaqueta los safetensors BF16 con QAT de 4 bits de Google (`qat-q4_0-unquantized`) para evitar la doble cuantizacion. El perfil `q4` aplica cuantizacion simetrica por grupos de 32 elementos de forma `SoA` con escalas FP16 alineadas a 128 bytes, optimizada para cargas directas desde HVX, NEON y Vulkan. El codificador de vision (`gemma-4-E4B-it-mmproj.gguf`, SHA-256 `7498a37c...`) va embebido dentro del archivo `.aegon` mediante `aegon-pack --mmproj`, de modo que no requiere descargar un `mmproj` aparte. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en conversaciones multi-turno, con soporte de preguntas y respuestas generales (se muestra en el ejemplo del README sobre la capital de Francia).
- Entrada multimodal imagen-texto (`pipeline: image-text-to-text`): descripcion de imagenes mediante el codificador de vision embebido.
- Razonamiento y explicaciones tecnicas (el README incluye un ejemplo sobre como funcionan los compute shaders de Vulkan).
- Decodificacion especulativa con el drafter oficial de Google, que incrementa el rendimiento en texto libre (prosa) y en generacion condicionada a contexto.
- Ejecucion en dispositivo con tres backends: Vulkan (GPU Adreno), Hexagon v75 (NPU) e hibrido (prefill en Vulkan + decode en Hexagon).
- Soporte de cuantizacion QAT de 4 bits con escalas por grupo para inferencia de bajo coste en memoria.
- Carga zero-copy mediante `mmap` gracias a la alineacion a 128 bytes y a config y tokenizer embebidos.
- No se mencionan en la informacion disponible capacidades de tool calling, modo de razonamiento extendido, audio ni agentes multi-paso.

## Casos de uso

- Asistentes conversacionales en Android: el modelo cabe en memoria de un telefono de gama alta (RSS pico de 2330 MiB en Hexagon y 4512 MiB en Vulkan) y responde a preguntas en local sin conectividad, usando `aegon-cli` o la app Aegon Bench.
- Descripcion y etiquetado de imagenes en el dispositivo: la capacidad `image-text-to-text` con el `mmproj` embebido permite analizar fotos y generar descripciones en local, util para accesibilidad, clasificacion de fotos o toma de notas visuales.
- Asistencia tecnica offline en campo: el ejemplo de explicacion de compute shaders de Vulkan y el conocimiento de lenguajes tecnicos lo hacen adecuado para consultas de programacion en entornos sin red, por ejemplo en inspeccion de instalaciones.
- Prototipado de aplicaciones con inferencia local: el paquete `.aegon` con checksums SHA-256 y `manifest.json` permite integrar un modelo multimodal en apps Android mediante el motor Aegon sin convertir GGUF en el dispositivo.
- Comparacion de backends para elegir hardware: el caso de uso de medir prefill y decode en Vulkan frente a Hexagon (216,3 frente a 67,8 tok/s de prefill; 32,0 frente a 25,6 tok/s en decodificacion condicionada) sirve para decidir el backend segun memoria y rendimiento.
- Generacion de texto con latencia reducida en movilidad: la decodificacion especulativa con el drafter aporta hasta 22,1-23,5 tok/s en prosa, adecuada para dictado o respuestas cortas en apps de productividad.
- Evaluacion de modelos cuantizados para investigacion: los perfiles `q4` con QAT de 4 bits y las cifras de benchmark publicadas permiten estudiar el impacto de la cuantizacion en modelos multimodales en hardware movil.

## Benchmarks y rendimiento

Resultados medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75 NPU), `--temp 0` y sin SDK propietarios. Segun la nota del autor, estas cifras se midieron sobre paquetes `.aegon` del mismo perfil de cuantizacion pero construidos a partir del GGUF `Q4_K_M`, mientras que los archivos del repositorio se empaquetan desde los safetensors QAT de 4 bits de Google.

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Decode condicionado (tok/s) | Handoff | RSS pico |
|---|---:|---:|---:|---:|---:|---:|
| Vulkan (Adreno 750) | 216,3 (Q4) | 16,0 | 22,1 | 32,0 | — | 4512 MiB |
| Hexagon v75 | 67,8 | 15,9 | 23,5 | 25,6 | — | 2330 MiB |
| Hibrido | 205,9 | 15,1 | 23,0 | 27,2 | 15,4 ms | 4532 MiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de modelo ocupa 4,55 GB (4,24 GiB) en disco; el RSS pico medido es de 4512 MiB en Vulkan, 4532 MiB en hibrido y 2330 MiB en Hexagon v75.
- GPU objetivo: Adreno 750 (Snapdragon 8 Gen 3) mediante Vulkan 1.3; NPU Hexagon v75.
- Cabida en GPU de consumo: no se documenta ejecucion en GPU de escritorio (A100, H100, RTX 4090). El motor Aegon esta orientado a Android y a los backends Vulkan y Hexagon, por lo que una RTX 4090 no es un destino soportado en la informacion disponible.
- Despliegue: motor Aegon (app Aegon Bench en Android o CLI `aegon-cli`) con seleccion de backend `--backend vulkan`, `--backend hexagon` o hibrido, y `--draft-model ./drafter` para decodificacion especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la ficha.
- Latencia y rendimiento: prefill de 216,3 tok/s en Vulkan, 67,8 tok/s en Hexagon y 205,9 tok/s en hibrido; decode de 15,1-16,0 tok/s sin drafter y hasta 23,5 tok/s con drafter en prosa; handoff hibrido de 15,4 ms.
- Almacenamiento: el repositorio completo ocupa 13,6 GB, aunque el archivo necesario para inferencia es de 4,55 GB mas el drafter de 151,77 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / ejecucion |
|---|---|---|---|---|---|
| Gemma-4-E4B-L-aegon | No disponible (base E4B) | No disponible | Texto e imagen | Apache 2.0 | `.aegon` v1, Android (Vulkan/Hexagon) |
| google/gemma-4-E4B-it | No disponible (base E4B) | No disponible | Texto e imagen | Apache 2.0 | safetensors BF16 |
| google/gemma-4-E4B-it-qat-q4_0-gguf | No disponible (base E4B) | No disponible | Texto e imagen | Apache 2.0 | GGUF Q4_0 |

El paquete de AegonInfer se diferencia del modelo base y del GGUF oficial en el formato de ejecucion: el `.aegon` v1 integra configuracion, tokenizer y codificador de vision, alinea tensores a 128 bytes para carga zero-copy y anade tres backends para movil. No se dispone de datos de parametros ni de contexto para comparar el rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos del paquete; el comportamiento hereda los del modelo base `google/gemma-4-E4B-it`.
- Alucinacion: no se han publicado metricas de evaluacion de fidelidad en la informacion disponible; en uso conversacional y de descripcion de imagenes existe riesgo de respuestas plausibles pero incorrectas.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas soportados no estan disponibles; no se garantiza un rendimiento multilingue concreto.
- Rendimiento dependiente del hardware: las cifras de benchmark corresponden a una Galaxy S24 Ultra con Snapdragon 8 Gen 3; en otros chips con Vulkan o Hexagon los valores pueden variar y no estan medidos.
- Diferencia de origen de los paquetes: los numeros publicados se midieron con paquetes construidos desde GGUF `Q4_K_M`, mientras que los archivos del repositorio proceden de safetensors QAT de 4 bits, por lo que el rendimiento exacto de este repositorio puede diferir ligeramente.
- Compatibilidad restringida: el formato `.aegon` v1 no es un formato universal; solo es utilizable con el motor Aegon y la libreria `aegon`, no con vLLM, llama.cpp u otros runtimes sin conversion.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de consulta, creado el 21 de diciembre de 2026; no hay historial de uso ni validacion comunitaria.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de los terminos del modelo base de Google y conservar el archivo `LICENSE` incluido.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/Gemma-4-E4B-L-aegon
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Safetensors QAT de origen: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Drafter: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- GGUF oficial (mmproj): https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
