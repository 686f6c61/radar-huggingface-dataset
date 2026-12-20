# loom-draft/HauhauCS-Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) generado por `loom-port` para el checkpoint GGUF `Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf`, publicado por el usuario HauhauCS. El autor del paquete es `loom-draft` y el objetivo es ejecutar ese GGUF concreto sobre GPUs AMD (en concreto Strix Halo) mediante el runtime `hrx-loom` de ROCm/hrx-system, sin necesidad de convertir ni reentrenar los pesos.

La relevancia es de infraestructura más que de modelado: Loom es un formato/runtime alternativo a llama.cpp para acelerar hardware AMD, y este paquete sirve como ejemplo reproducible de cómo portar un GGUF de Gemma 4 (arquitectura MoE con 26B totales y 4B activos, según la nomenclatura del nombre) a ese ecosistema. El paquete está marcado como *draft runtime*: requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

El modelo base es un fine-tune "uncensored" de Gemma 4 26B-A4B, es decir, una variante sin las capas de rechazo del modelo original, algo relevante para quien busque menor filtrado pero con implicaciones de seguridad y de licencia que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre `26B-A4B`; no detallada en la ficha) |
| Parametros totales | 26B (según nomenclatura del nombre) |
| Parametros activos | 4B (según nomenclatura del nombre) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); el GGUF base admite más |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el GGUF `Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf` en programas Loom generados automáticamente por `loom-port` (commit `85a695125d`), compilados contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime. No se proporciona información sobre la arquitectura interna del modelo base más allá de la nomenclatura MoE 26B-A4B, ni sobre el dataset de entrenamiento, tokens vistos, uso de RLHF/DPO o el proceso de "uncensoring" aplicado por HauhauCS.

La innovación técnica del paquete es de runtime: Loom compila kernels específicos para el hardware destino y ofrece un servidor compatible con la API OpenAI (`/v1/chat/completions`). El autor reporta mejoras moderadas frente a llama.cpp ROCm `b1412` en Strix Halo a 85 W, con decodificación de 62,5 tok/s en prompt corto (+4 %), 58,0 tok/s a 2k de contexto (+12 %) y 43,8 tok/s a 32k (empate). En prefill, Loom gana en documentos de 1k (+13 %) y 2k (+8 %), pero pierde en 8k (-3 %), 16k (-7 %) y 32k (-12 %). No hay decodificación especulativa (no existe cabeza MTP en el GGUF ni drafter publicado).

## Capacidades

- Generación de texto y conversación multi-turno vía API OpenAI-compatible.
- Contexto de hasta 40.960 tokens por petición en el preset Loom.
- Concurrencia: 1 petición simultánea (configuración del preset).
- Salida máxima: 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado en la ficha.
- Razonamiento / thinking: no determinado; el paquete no expone control de *reasoning effort*.
- Decodificación especulativa: no aplicable (sin drafter).
- Entrada de imagen y audio: no soportadas por Loom, aunque el modelo upstream sí las tiene.
- Muestreo: no determinado.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está optimizado para APUs Strix Halo a 85 W, con throughput medido de ~62 tok/s en decodificación y ~1.500 tok/s en prefill de 1k, lo que permite ejecutar un MoE de 26B en hardware de consumo AMD sin GPU dedicada.
- Servidor de chat local con API OpenAI: `loom-serve` expone `/v1/chat/completions`, de modo que se puede integrar con clientes que ya hablan el protocolo OpenAI sin reescribir integraciones.
- Evaluación comparativa de runtimes: sirve como banco de pruebas reproducible (mismo GGUF, mismos prompts, mismo runner) para comparar Loom frente a llama.cpp ROCm o Vulkan en hardware AMD.
- Procesamiento de documentos largos hasta 40k tokens: útil para resumen o extracción sobre documentos de decenas de miles de tokens, aunque el prefill decae por encima de 8k (-12 % frente a llama.cpp a 32k).
- Prototipado de aplicaciones con menor filtrado: al ser una variante "uncensored", encaja en investigación sobre comportamiento de modelos sin capas de rechazo, siempre con las cautelas de seguridad oportunas.
- Base para portar otros GGUF a Loom: el flujo `loom-fetch` + `loom-serve` documentado sirve de plantilla para empaquetar checkpoints propios en el formato `.loom`.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `b1412` en AMD Strix Halo (DevLab Dispatch, 85 W, mismo GGUF y mismos prompts):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 62,5 | +4 % |
| Decode, contexto 2k | 58,0 | +12 % |
| Decode, contexto 32k | 43,8 | 0 % |
| Prefill, documento 1k | 1505,8 | +13 % |
| Prefill, documento 2k | 1543,5 | +8 % |
| Prefill, documento 8k | 1403,6 | -3 % |
| Prefill, documento 16k | 1151,8 | -7 % |
| Prefill, documento 32k | 864,3 | -12 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las puertas de corrección del paquete (`kernel_tests`, `golden`, `compare`) figuran como "sin evidencia" en la ficha.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; un GGUF Q4_K_M de 26B ocupa del orden de 15-16 GB de pesos más overhead de contexto, aunque la cifra exacta no se publica en la ficha.
- Hardware objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; el paquete está orientado a AMD vía ROCm.
- Despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d`) o Lemonade (`lemonade pull ...`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no sirven estos programas.
- Opciones de despliegue alternativas: llama.cpp ROCm `b1412` con `-ngl 99 -cram 0 -c 65536 -np 1` como referencia.
- Latencia y throughput: ver tabla de benchmarks; decodificación de 43,8-62,5 tok/s según contexto y prefill de 864-1543 tok/s según longitud del documento.
- Concurrencia: 1 petición simultánea en el preset; el benchmark de 4 streams no se midió.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Gemma4-26B-A4B-Uncensored, Loom Q4_K_M) | 26B totales / 4B activos | 40.960 tokens (preset) | MIT | Hugging Face, runtime Loom en draft |
| GGUF original de HauhauCS | 26B totales / 4B activos | no disponible | MIT | Hugging Face |
| Gemma 4 26B-A4B oficial (referencia) | 26B totales / 4B activos | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo frente a alternativas; la única comparación publicada es de runtime (Loom vs llama.cpp) sobre el mismo GGUF.

## Limitaciones y advertencias

- El paquete está marcado como *draft runtime*: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde un commit concreto.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`) figuran como "sin evidencia", por lo que no hay garantía publicada de que la salida coincida token a token con llama.cpp.
- El modelo es una variante "uncensored": se ha reducido o eliminado el filtrado del modelo original, con mayor riesgo de generar contenido inapropiado; no es apto para producción orientada a usuarios sin moderación adicional.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados en la ficha.
- Idiomas soportados: no disponibles.
- Capacidades multimodales del upstream (imagen, audio) no están disponibles en Loom.
- Tool calling, razonamiento y configuración de muestreo figuran como "no determinado".
- La licencia declarada es MIT, pero conviene verificar la licencia del modelo base Gemma 4 y del fine-tune de HauhauCS antes de uso comercial.
- Concurrencia limitada a 1 petición por defecto; el rendimiento en 4 streams no se ha medido.
- El rendimiento medido corresponde a Strix Halo a 85 W; extrapolar a otras GPUs AMD o NVIDIA no está respaldado por datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-loom
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50561994139
