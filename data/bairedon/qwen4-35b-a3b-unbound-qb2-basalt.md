# BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-QB2-Basalt es un paquete de cuantizacion de pesos publicado por BaireDon sobre el modelo base nokeepai/Qwen4-35B-A3B-Unbound v1.3, una variante sin censura ("uncensored/unbound") de la familia Qwen4. El modelo es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura 35B-A3B), con soporte multimodal de entrada imagen-texto y capacidad de prediccion multi-token (MTP).

El paquete no es un modelo nuevo, sino una cuantizacion "QB2" (QuantBase 2) del modelo Unbound, distribuida en dos formatos propietarios del motor Basalt: un pack Ampere de 37,75 GB orientado a GPU RTX 30 (incluida la RTX 3090) y un pack MXFP6 de 36,56 GB para GPU Blackwell (RTX 50). El autor reporta mejoras de velocidad frente al pack NVFP4 oficial de Qwen4-35B-A3B y una fidelidad respecto al modelo BF16 original del 82,43% de coincidencia en el token top-1.

Su relevancia practica es que permite ejecutar un MoE de 35B con vision, MTP y decodificacion especulativa (DFlash 2) en GPU de consumo de 16-24 GB, algo que con pesos BF16 o NVFP4 estandar seria inviable. La licencia es Apache 2.0, aunque el modelo base ha sido afinado para eliminar restricciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal imagen-texto, con MTP (multi-token prediction) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible (el autor reporta pruebas de prefill a 16K y 64K) |
| Tipos de cuantizacion | QB2 (QuantBase 2): pack Ampere (mxfp6/nvfp4, 37,75 GB) y pack MXFP6 (36,56 GB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (formato del motor Basalt), con configuracion JSON asociada |
| Tamano del repo | 74,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (v1.3) |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 35B parametros totales con ~3B activos por token, lo que reduce el coste computacional por token frente a un denso de tamano equivalente. Incluye modulos de vision para entrada imagen-texto, una cabeza MTP (multi-token prediction) que permite decodificar varios tokens por paso y soporte de DFlash 2, un esquema de decodificacion especulativa que el autor compara en sus benchmarks. El pack QB2 incluye, segun la model card, el "engram", el modulo MTP, DFlash 2 y la vision en un unico archivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. El modelo Unbound de nokeep es un fine-tuning de Qwen4 orientado a eliminar rechazos de seguridad, pero la model card no detalla el procedimiento. La cuantizacion QB2 es una tecnica de compresion propietaria del autor; la unica metrica de fidelidad publicada es la coincidencia top-1 del 82,43% frente a Qwen4 BF16 en 32.736 posiciones, con una KLD media de 0,22770 y una loss de 2,88923 (frente a 2,88833 de BF16). El autor advierte que esta metrica mide similitud con Qwen4, no precision en tareas.

## Capacidades

- Generacion de texto y razonamiento general en el modelo base Qwen4.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text), con el modulo de vision incluido en los packs.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Decodificacion especulativa mediante DFlash 2.
- Soporte de conversacion multi-turno via servidor compatible con API OpenAI (`/v1` en `http://127.0.0.1:8080`).
- Modo "uncensored/unbound": el modelo sigue instrucciones que los modelos con alineamiento estandar rechazan.
- El autor reporta uso en coreano en sus benchmarks de chat, pero no se especifica la lista oficial de idiomas soportados.
- No se documenta explicitamente tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite estudiar respuestas a instrucciones dañinas sin filtros, util para evaluar la eficacia de politicas de moderacion y construir clasificadores de contenido.
- Ejecucion local de un MoE de 35B en GPU de consumo: con el pack Ampere de 37,75 GB cabe en una RTX 3090 de 24 GB (con el motor Basalt-Ampere y KV INT8) o en una RTX 5060 Ti de 16 GB con el pack MXFP6, permitiendo inferencia privada sin nube.
- Procesamiento de documentos con imagenes: el modulo de vision habilitado permite extraer texto y razonar sobre capturas, formularios o diagramas en un flujo local.
- Generacion de codigo y datos sinteticos en entornos aislados: la combinacion de MoE con 3B activos y MTP da un throughput alto (el autor reporta 232,8-301,9 tok/s en RTX 3090) adecuado para generar grandes volumenes de texto.
- Chat interactivo de baja latencia: con decodificacion especulativa (DFlash 2 a 280,8 tok/s en RTX 3090) es viable atender conversaciones multi-turno en tiempo real.
- Benchmarking de cuantizaciones: el paquete incluye scripts y CSV de resultados (calidad, velocidad, chat) que sirven para comparar tecnicas de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

Los datos publicados por el autor miden velocidad de inferencia y fidelidad de cuantizacion, no accuracy en tareas estandar.

| Metrica | Unbound QB2 Ampere | NVFP4 oficial |
|---|---|---|
| Decode con MTP (RTX 3090) | 301,9 tok/s | 236,1 tok/s |
| Decode con DFlash 2 (RTX 3090) | 280,8 tok/s | 261,1 tok/s |
| Prefill 16K | +7,5% frente a NVFP4 | referencia |
| Prefill 64K | +21,4% frente a NVFP4 | referencia |
| Decode general | +27,9% frente a NVFP4 | referencia |

| Metrica | Unbound MXFP6 (RTX 5060 Ti 16 GB) | NVFP4 oficial |
|---|---|---|
| Media en 10 respuestas de chat en coreano | 161,8 tok/s | 156,4 tok/s |

| Metrica de calidad (QB2) | Valor |
|---|---|
| Coincidencia top-1 con Qwen4 BF16 | 82,43% |
| KLD media | 0,22770 |
| Loss | 2,88923 (BF16: 2,88833) |

El benchmark de RTX 3090 uso KV INT8, un solo slot, seed 1512 y una ejecucion por configuracion, con un build local de Basalt-Ampere que incluye el PR #3 y optimizaciones propias; el autor advierte que el build publico puede dar velocidades distintas. El benchmark de RiT-MTP reporta 232,8 tok/s en tres respuestas de chat en coreano (7.147 tokens en 30,7 s) con un build ajustado.

No se han publicado resultados de benchmarks de accuracy (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 37,75 GB para el pack Ampere y 36,56 GB para el pack MXFP6 en pesos; en la practica el autor lo ejecuta en RTX 3090 de 24 GB con KV INT8 y un slot, y en RTX 5060 Ti de 16 GB con el pack MXFP6, lo que implica descarga de capas o comparticion con memoria del sistema segun el motor.
- GPU recomendadas: RTX 30 (Ampere, incluida RTX 3090) para el pack Ampere; RTX 50 (Blackwell) para el pack MXFP6.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y RTX 5060 Ti (16 GB) segun los benchmarks del autor.
- Opciones de despliegue: motor Basalt-Ampere (dunkman/Basalt-Ampere) para Ampere y fork yunjingyu/basalt rama `qwen4-mxfp6` para MXFP6; tambien existe una edicion GGUF del mismo autor. El loader stock de Basalt v0.7.3 no lee la seccion MXFP6.
- Throughput estimado: 301,9 tok/s con MTP y 280,8 tok/s con DFlash 2 en RTX 3090; 161,8 tok/s en RTX 5060 Ti 16 GB.
- El pack MXFP6 requiere compilar con CUDA 13 y los prerrequisitos de Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-QB2-Basalt | 35B totales, ~3B activos | No disponible (pruebas a 64K) | 301,9 tok/s MTP en RTX 3090 | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B-Basalt (NVFP4 oficial, jesdga) | 35B totales, ~3B activos | No disponible | 236,1 tok/s MTP en RTX 3090 | Apache 2.0 (segun modelo base) | Hugging Face, formato `.basalt` |
| nokeepai/Qwen4-35B-A3B-Unbound (v1.3) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, pesos sin cuantizar |
| Qwen4-35B-A3B-Unbound-QB2-GGUF (BaireDon) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- El modelo es "uncensored/unbound": sigue instrucciones dañinas que los modelos alineados rechazan. La propia model card del modelo base incluye un aviso de seguridad. No es apto para despliegues de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no hay benchmarks de accuracy publicados; la unica metrica de calidad es la similitud con Qwen4 BF16 (82,43% top-1), que no garantiza precision en tareas.
- La cuantizacion QB2 introduce divergencia respecto al BF16 original (KLD 0,22770); el autor advierte que sus resultados comparan packs con pesos y longitudes de respuesta distintos.
- Los resultados de velocidad provienen de builds locales optimizados (PR #3, ajustes propios, un solo run, seed 1512) y el build publico puede rendir menos.
- El pack MXFP6 no es compatible con el loader stock de Basalt v0.7.3 y exige un fork y compilacion con CUDA 13.
- El formato `.basalt` es propietario del motor Basalt; no es portable a vLLM, llama.cpp u Ollama sin conversion (existe una edicion GGUF separada).
- Los idiomas soportados no estan documentados; los benchmarks de chat son en coreano.
- El modelo base es un fine-tuning de Qwen4; la licencia Apache 2.0 se hereda, pero conviene verificar las condiciones del modelo base y del fine-tuning de nokeep antes de uso comercial.
- No se documenta contexto maximo oficial, tool calling ni capacidades agenticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Edicion GGUF: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF
- Motor Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- PR #3 de Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere/pull/3
- Fork Basalt qwen4-mxfp6: https://github.com/yunjingyu/basalt/tree/qwen4-mxfp6
- RiT-MTP: https://github.com/yunjingyu/RiT-MTP
- Guia de compilacion RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/BUILD.md
- Resultados de chat RiT-MTP: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/rit-mtp.csv
- Comparativa de velocidad Ampere: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/ampere/summary.csv
- Resultados de calidad QuantBase: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/ampere/quality.csv
- Chat coreano 10x: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/chat-ko-10x/summary.csv
- Server ABBA: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/server-abba/summary.csv
- Pack NVFP4 oficial de Qwen4-35B-A3B: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
