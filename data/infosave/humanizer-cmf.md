# infosave/humanizer-cmf

## Resumen

`infosave/humanizer-cmf` es un paquete cuantizado en formato CMF del modelo `humanizer` de 12B de jialinyyzz, un fine-tune de Gemma 4 12B de Google especializado en reescribir borradores generados por IA (correos, ensayos, informes, publicaciones de foro) para que suenen escritos por una persona, manteniendo cifras, unidades, fechas, nombres y citas. El paquete lo publica infosave para el motor de inferencia `cortiq`, escrito en Rust, sin Python ni frameworks de ML.

La relevancia de esta ficha radica en que ofrece una alternativa de deteccion-evasion con despliegue nativo en GPU (CUDA, Vulkan, DX12, Metal) y CPU, con dos niveles de cuantizacion documentados y metricas de fidelidad frente a los pesos bf16 originales. El modelo solo cubre ingles y chino, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Gemma 4 12B; detalles internos no disponibles) |
| Parametros totales | 12B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (`q8_2f`) y 4-bit FFN con atencion y embeddings a 8-bit (`q4tp-ffn`) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivos unicos para `cortiq`); GGUF disponible en el repo del autor original |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B de Google, sobre el que jialinyyzz ha realizado un fine-tune orientado a la reescritura de texto generado por IA. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La especializacion declarada es preservar fidelidad factual: el modelo esta entrenado para mantener cada numero, unidad, fecha, nombre y cita del borrador original.

El paquete CMF anade una capa de cuantizacion propia del motor `cortiq`, que empaqueta el modelo en un unico archivo. La cuantizacion `q8_2f` mantiene pesos a 8 bits con un 99,4 % de coincidencia top-1 frente a bf16 y una divergencia KL de 0,0008; la variante `q4tp-ffn` cuantiza las capas FFN a 4 bits y deja atencion y embeddings a 8 bits, con un 95,5 % de coincidencia top-1 y KL de 0,020. La perplejidad medida sobre 2.051 tokens es 2,1174 (`q8_2f`) y 2,1555 (`q4tp-ffn`), frente a 2,1168 en bf16.

## Capacidades

- Generacion de texto y reescritura estilistica de borradores en ingles y chino.
- Preservacion de entidades factuales: numeros, unidades, fechas, nombres y citas.
- Razonamiento y generacion de codigo no documentados explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidad especial: prompt y parametros de muestreo preconfigurados por los autores dentro del archivo CMF; el usuario pasa el borrador tal cual.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Reescritura de correos profesionales: el modelo recibe un borrador generado por un asistente y devuelve una version con estilo humano, manteniendo nombres, fechas y cifras; es adecuado porque su entrenamiento penaliza la alteracion de datos factuales.
- Redaccion de informes y ensayos academicos: se usa para humanizar textos antes de entregarlos, con la ventaja de que preserva citas y numeros, algo critico en documentacion tecnica.
- Publicaciones en foros y comunidades: permite adaptar respuestas generadas por IA a un tono conversacional en ingles o chino, con latencia de 2-3 s al primer token en GPU de 24 GB.
- Localizacion de contenido en ingles y chino: un mismo flujo de reescritura cubre ambos idiomas soportados, util para equipos que publican en los dos mercados.
- Integracion en pipelines de edicion editorial: mediante `cortiq serve` se puede exponer el modelo como servicio HTTP y encadenarlo a un CMS para humanizar borradores antes de revision humana.
- Despliegue en estaciones de trabajo sin Python: al ejecutarse con `cortiq`, se integra en entornos industriales o de escritorio (Mac y Windows) sin dependencias de frameworks de ML, con la variante `q4tp-ffn` en GPUs de 12 GB.
- Evaluacion de deteccion de IA: util para investigadores que estudian la robustez de detectores como Originality.ai frente a reescrituras controladas.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion frente a bf16 (medidas por el autor del paquete sobre 2.051 tokens de reescrituras bf16):

| Metrica | `q8_2f` | `q4tp-ffn` | bf16 (referencia) |
|---|---:|---:|---:|
| Coincidencia top-1 | 99,4 % | 95,5 % | 100 % |
| Divergencia KL | 0,0008 | 0,020 | 0 |
| Perplejidad | 2,1174 | 2,1555 | 2,1168 |
| Memoria GPU pico | 15,3 GB | 10,3 GB | no disponible |

Rendimiento de inferencia (`cortiq bench --core --ignore-eos`, una secuencia):

| Hardware | Backend | Archivo | Decode (tok/s) | Prompt 1k (tok/s) | TTFT |
|---|---|---|---:|---:|---:|
| RTX PRO 4000 Blackwell 24 GB | Vulkan | `q4tp-ffn` | 41,6 | 430 | 2,3 s |
| RTX PRO 4000 Blackwell 24 GB | Vulkan | `q8_2f` | 31,7 | 393 | 2,6 s |
| Mac mini M4 24 GB | Metal | `q8_2f` | 6,6 | 68 | 14,7 s |
| Mac mini M4 24 GB | Metal | `q4tp-ffn` | 8,5 | 72 | 14,0 s |
| Mac mini M4 24 GB | CPU | `q8_2f` | 4,7 | no disponible | no disponible |
| RTX A5000 24 GB | CUDA | `q4tp-ffn` | 48,1-48,6 | 958 | 4,3 s (prompt 4096) |

El autor original reporta que Originality.ai en su ajuste mas estricto juzgo humano el 95 % de 210 reescrituras en ingles, y que un juez LLM estricto no encontro problemas factuales en 376 de 420 reescrituras en ingles. Estas cifras corresponden a los archivos originales del autor, no a los CMF de este repositorio.

## Requisitos de hardware

- VRAM estimada: 15,3 GB pico para `q8_2f`; 10,3 GB pico para `q4tp-ffn` (medido con nvidia-smi en RTX PRO 4000 con prompt de 1.000 tokens).
- GPU recomendadas: RTX PRO 4000 Blackwell (24 GB), RTX A5000 (24 GB); cualquier GPU con 16 GB o mas para `q8_2f` y 12 GB o mas para `q4tp-ffn`.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas con la variante `q4tp-ffn`; no cabe en GPUs de 8 GB segun los datos disponibles.
- Apple silicon: ambos archivos se ejecutan en un Mac mini M4 de 24 GB via Metal o CPU.
- Opciones de despliegue: `cortiq` (CLI y `cortiq serve`) en Linux, macOS y Windows, con backends CUDA, Vulkan, DX12, Metal y CPU. Para llama.cpp existe una version GGUF en `jialinyyzz/humanizer-GGUF`.
- Latencia y throughput: 41,6 tok/s (`q4tp-ffn`) y 31,7 tok/s (`q8_2f`) en RTX PRO 4000; una reescritura completa de un borrador de 957 tokens tarda 28,9 s (`q4tp-ffn`) o 36,4 s (`q8_2f`).
- Nota: `cortiq run` carga los pesos en GPU en cada arranque (primer token tras unos 4 s en RTX PRO 4000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `infosave/humanizer-cmf` | 12B | no disponible | en, zh | Apache 2.0 | CMF para `cortiq` |
| `jialinyyzz/humanizer` (original) | 12B | no disponible | en, zh | Apache 2.0 (segun este repo) | safetensors bf16 en HF |
| `jialinyyzz/humanizer-GGUF` | 12B | no disponible | en, zh | no disponible | GGUF para llama.cpp |
| Gemma 4 12B (base) | 12B | no disponible | no disponible | no disponible en esta ficha | HF |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de calidad en castellano.
- La evaluacion de deteccion (95 % humano segun Originality.ai) la realizan los autores sobre sus propios archivos y no sobre los CMF de este repositorio; debe tratarse como dato no verificado de forma independiente.
- La cuantizacion `q4tp-ffn` introduce degradacion: en una comprobacion factual greedy reescribio "$186,000" como "$186k", por lo que no es recomendable en contextos donde el formato exacto de las cifras sea critico.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el juez LLM del autor detecto problemas factuales en 44 de 420 reescrituras en ingles (376 sin problemas).
- La longitud de contexto no esta documentada, lo que dificulta planificar entradas largas.
- El modelo esta orientado a evadir detectores de contenido IA; su uso debe cumplir las politicas de la plataforma o institucion donde se aplique.
- Requiere `cortiq` 0.8.16 o superior; no es directamente compatible con transformers, vLLM ni TGI.
- El parametro `--max-tokens` por defecto (256) es insuficiente: una reescritura ocupa aproximadamente lo mismo que el borrador (932 tokens para 957 de entrada en las pruebas del autor).

## Enlaces

- Repositorio HF: https://huggingface.co/infosave/humanizer-cmf
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- Evaluacion del autor: https://huggingface.co/jialinyyzz/humanizer#evaluation-details
- GGUF para llama.cpp: https://huggingface.co/jialinyyzz/humanizer-GGUF
- Gemma 4 12B: https://huggingface.co/google/gemma-4-12B
- Motor cortiq (CMF): https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- App de escritorio (Mac y Windows): https://github.com/sgaofen/humanizer-local-model/releases/latest
- Codigo y documentacion del autor: https://github.com/sgaofen/humanizer-local-model
