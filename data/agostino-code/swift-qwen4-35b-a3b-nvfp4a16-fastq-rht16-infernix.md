# agostino-code/Swift-Qwen4-35B-A3B-NVFP4A16-FastQ-RHT16-Infernix

## Resumen

Swift-Qwen4-35B-A3B-NVFP4A16-FastQ-RHT16-Infernix es una conversion en formato Infernix v3 del modelo AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6, publicada por el usuario agostino-code. Se trata de un modelo derivado de la familia Qwen4 con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones de parametros activos (segun la nomenclatura 35B-A3B), cuantizado en NVFP4A16 (pesos en FP4 con activaciones en FP16) y empaquetado con un layout FastQ RHT-16 junto a un volumen complementario de n-gramas (`.ngram`).

El objetivo de esta publicacion no es entrenar un modelo nuevo, sino ofrecer un artefacto listo para ejecutarse en hardware NVIDIA DGX Spark con GPU GB10 (`sm_121a`), aprovechando las instrucciones de cuantizacion NVFP4 nativas de esa arquitectura. El repositorio ocupa 43,3 GB e incluye el fichero `.infernix` (22 GiB), el `.ngram` (20 GiB) y un informe `.conversion.json`.

Su relevancia es acotada: se trata de un artefacto de despliegue muy especifico para un runtime propietario (Infernix) y un chip concreto, con 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso experimental o interno mas que una distribucion amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la receta de arranque menciona un drafter DFlash2-IncoAI con 1M de contexto nativo, pero no confirma el contexto del modelo principal) |
| Tipos de cuantizacion | NVFP4A16 (pesos NVFP4, activaciones FP16) con layout FastQ RHT-16; empaquetado Infernix v3 (`.infernix` + `.ngram`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Infernix v3 (`.infernix`, 22 GiB) + volumen n-gram `.ngram` (20 GiB) + `.conversion.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 con arquitectura MoE de 35B parametros totales y 3B activos, segun la nomenclatura del identificador. Esta publicacion concreta es una reconversion del checkpoint AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6 aplicando la receta `qwen4_35b_a3b_nvfp4a16_fastq_rht16`, que produce pesos NVFP4A16 con layout FastQ RHT-16 y un volumen de n-gramas complementario para decodificacion asistida.

No se dispone de informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) ni sobre innovaciones tecnicas del modelo base mas alla de la propia cuantizacion NVFP4 y el uso de un drafter DFlash2-IncoAI para decodificacion especulativa en el preset de arranque. El runtime Infernix no es estandar: no se especifica compatibilidad con vLLM, llama.cpp, TGI ni Ollama.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4, aunque no se documentan capacidades concretas en la model card.
- Codigo y matematicas: presumibles por la familia Qwen4, sin confirmacion explicita en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Decodificacion especulativa: el preset de arranque menciona emparejamiento con un drafter DFlash2-IncoAI de 1M de contexto nativo y 1 lane, lo que sugiere soporte de generacion acelerada mediante borrador.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en DGX Spark GB10: el artefacto esta empaquetado especificamente para `sm_121a` con NVFP4A16 y layout FastQ RHT-16, por lo que su caso principal es ejecutar inferencia local en ese hardware con el runtime Infernix.
- Inferencia acelerada con drafter: el preset `swift-qwen4-35b-a3b-dflash2-incoai-1m.sh` permite combinar el modelo con un drafter DFlash2-IncoAI para decodificacion especulativa, reduciendo la latencia en generacion autoregresiva.
- Evaluacion de cuantizacion NVFP4: util como referencia para comparar calidad y velocidad de pesos NVFP4A16 frente a FP16/BF16 en el mismo modelo base.
- Prototipado interno de agentes: al ser un MoE con solo 3B parametros activos, el coste por token es bajo para experimentos de razonamiento multi-paso, siempre que el runtime Infernix este disponible.
- Servicio de generacion de texto en entornos aislados: la licencia Apache 2.0 permite uso comercial, aunque la dependencia del runtime Infernix limita su portabilidad.
- Investigacion sobre volumenes n-gram: el fichero `.ngram` de 20 GiB permite estudiar tecnicas de decodificacion asistida por n-gramas en modelos MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 43,3 GB; el fichero `.infernix` pesa 22 GiB y el `.ngram` 20 GiB. Se requiere al menos ~45 GB de memoria combinada para cargar ambos volumenes, mas overhead del runtime.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (`sm_121a`), unico hardware mencionado explicitamente.
- Compatibilidad con GPU consumer: no disponible; NVFP4 requiere soporte nativo de esa arquitectura, por lo que RTX 4090 u otras GPU sin NVFP4 no estan confirmadas.
- Opciones de despliegue: runtime Infernix con el preset `swift-qwen4-35b-a3b-dflash2-incoai-1m.sh`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4A16-FastQ-RHT16-Infernix | 35B totales / 3B activos | No disponible | Apache 2.0 | Infernix v3 (`.infernix` + `.ngram`) | 0 descargas, 0 likes |
| AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6 (modelo base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo de origen de esta conversion |
| Qwen4 35B-A3B (familia original) | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o calidad frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia de runtime propietario: el formato Infernix v3 no es estandar y no se documenta compatibilidad con herramientas habituales (vLLM, llama.cpp, TGI, Ollama).
- Hardware muy especifico: la cuantizacion NVFP4 y el objetivo `sm_121a` limitan la ejecucion a NVIDIA DGX Spark GB10; no hay confirmacion de funcionamiento en otras GPU.
- Sin datos de evaluacion: no hay benchmarks, ni informacion sobre calidad tras la cuantizacion NVFP4A16 respecto al modelo base en FP16/BF16.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican las caveats habituales de modelos generativos.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero la practicidad depende de la disponibilidad del runtime Infernix y del hardware objetivo.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento activo.
- El contexto real del modelo principal no esta confirmado; el dato de 1M corresponde al drafter DFlash2-IncoAI del preset, no al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/agostino-code/Swift-Qwen4-35B-A3B-NVFP4A16-FastQ-RHT16-Infernix
- Modelo base: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6
