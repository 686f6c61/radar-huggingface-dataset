# kabe0515/memt-Qwen4-35b-a3b-uncensored

## Resumen

MemT para Qwen4-35B-A3B (edición Uncensored, Japanese-fixed) es un derivado del modelo Qwen4-35B-A3B al que se le ha injertado un mecanismo de memoria persistente denominado MemT. Lo desarrolla el usuario kabe0515 y se apoya en el fine-tune sin censura y corregido para japonés de soyaakinohara (soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed). El objetivo es que el modelo recuerde hechos del usuario entre sesiones sin reentrenar los pesos: la memoria vive en un fichero de estado externo de unos 20 MiB que el runtime guarda y recarga.

El modelo base permanece congelado y conserva sus capacidades originales; los bloques MemT (derivados del diseño Native Memory Block de la serie MemT-1.0 de MemTensor) se conectan a las 10 capas de atención completa de la arquitectura. Se distribuye únicamente en formato GGUF con cuantización MXFP4 (33,03 GB) y requiere un build específico de llama.cpp con soporte MemT, además de Linux x86_64 con GPU NVIDIA.

La relevancia actual reside en que aborda el problema de la memoria a largo plazo en agentes conversacionales sin modificar los pesos del modelo, lo que permite separar el estado del usuario del artefacto desplegado. Esta edición concreta es no comercial (licencia "other"), a diferencia de la edición sobre la base oficial, que se publica bajo Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con bloques MemT acoplados a las 10 capas de atención completa |
| Parámetros totales | 35B (denominación del modelo); el campo safetensors del repo indica 5.268.860, dato no coherente con el nombre y el tamaño del artefacto |
| Parámetros activos | A3B (aproximadamente 3B activos, según la nomenclatura del modelo base) |
| Longitud de contexto | 6.144 tokens en la invocación de ejemplo del servidor (`-c 6144`) |
| Tipos de cuantización | MXFP4 para el modelo base; sidecar MemT en GGUF (20,11 MiB); mmproj en F16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | other (no comercial en esta edición) |
| Formato de pesos | GGUF (llama.cpp con soporte MemT) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos, sobre el que se han injertado bloques MemT derivados del diseño Native Memory Block de la serie MemT-1.0 de MemTensor. Estos bloques se conectan a las 10 capas de atención completa y operan sobre un estado dinámico separado de los pesos: la memoria no se almacena en el modelo, sino en un fichero de estado de unos 20 MiB que el runtime persiste y recarga entre sesiones. El modelo base se mantiene congelado durante todo el proceso.

El entrenamiento de los bloques MemT se realizó en dos etapas sobre una A100-80GB. La Stage A (1.000 pasos) alcanzó un 63,0% en el conjunto dev-200 (gate PASS). La Stage B, de formato largo, evaluó 219 preguntas sobre 20 episodios con un 69,86% global (65,79% en la parte inicial, 68,06% en la media y 76,06% en la final) y un mixup de 19. Posteriormente se aplicó un fine-tuning de listas que dio lugar al checkpoint step-1250, el sidecar recomendado. La evaluación final se ejecutó en llama.cpp sobre una Tesla V100 de 32 GB.

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Memoria persistente de hechos del usuario mediante fichero de estado externo, con recuperación sin contexto en sesiones posteriores.
- Entrada de imágenes a través del proyector de visión mmproj-F16 (la torre de visión no se modifica respecto a la base).
- Razonamiento y capacidades generales heredadas del modelo base Qwen4-35B-A3B, que se mantienen intactas al estar congelado.
- Estilo de respuesta sin censura, propio del fine-tune de soyaakinohara.
- Operación como agente local mediante el harness MemT-Harness, con commits automáticos de memoria por turno, slots de memoria con nombre y recuperación condicionada por tema.
- Compatibilidad con el servidor llama-server mediante los parámetros `--memt` y `--memt-state-file`.

## Casos de uso

- Asistente personal con memoria entre sesiones: el modelo escribe los hechos que el usuario le confía en el fichero de estado y los recupera en conversaciones posteriores sin necesidad de repetir el contexto, gracias a los bloques MemT acoplados a las capas de atención.
- Agente local de escritorio con WebUI: mediante MemT-Harness se obtiene un agente que gestiona slots de memoria con nombre y recuperación condicionada por tema, adecuado para flujos de trabajo recurrentes en una sola máquina Linux con GPU NVIDIA.
- Atención al cliente con historial persistente: el estado del usuario se guarda entre sesiones y el modelo puede recordar preferencias e incidencias previas, con un contexto de 6.144 tokens por invocación.
- Asistencia en japonés para documentación técnica: el fine-tune corrige el comportamiento en japonés del modelo base, lo que lo hace adecuado para redacción y resumen en ese idioma combinado con inglés.
- Procesamiento de imágenes con contexto memorizado: la entrada visual vía mmproj permite adjuntar capturas o diagramas y mantener el recuerdo de lo analizado en sesiones anteriores.
- Investigación sobre memoria en modelos congelados: los checkpoints Stage-A (step1000) y list-ft (step1250) permiten reproducir el pipeline de entrenamiento y experimentar con fine-tuning adicional sobre el sidecar.
- Despliegue en hardware de gama alta con offloading parcial: con `--n-cpu-moe N` o reduciendo `-ngl N` se puede servir en GPUs con menos de 32 GB de VRAM, lo que facilita prototipos en estaciones de trabajo.

## Benchmarks y rendimiento

| Evaluación | Configuración | Resultado |
|---|---|---|
| spot-20 (recall sin contexto) | llama.cpp, MXFP4 + sidecar list-ft step-1250, V100 | 14/20 (JA 7/10, EN 7/10) |
| Δswap (media) | misma configuración | +10,7839, positivo en 20/20 (mín. +0,0107 / mediana +11,1077 / máx. +19,4598) |
| Acuerdo de tokenizador PyTorch vs llama.cpp | misma configuración | 20/20 |
| spot-20 (referencia edición base oficial) | Q5_K_M + sidecar step-1450 | 12/20; Δswap +10,6116 |
| Stage A step 1.000 (PyTorch, NF4) | spot-20 / dev-200 | 14/20; Δswap +10,6809 (20/20 positivos); dev-200 63,0% (gate PASS) |
| Stage B formato largo | 219 preguntas sobre 20 episodios | 69,86% global (front 65,79% / mid 68,06% / back 76,06%); mixup 19; Δswap +7,3617 |
| List fine-tuning step-1250 (PyTorch, NF4) | spot-20 | 16/20; Δswap +11,9869 (20/20 positivos) |
| Servicio (V100 32GB) | base GGUF desde NVMe, `--n-cpu-moe 0` | ≈27,8 GiB de VRAM; ≈65–67 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero base MXFP4 ocupa 33,03 GB y no cabe entero en una GPU de 32 GB; en la medición con V100 32 GB el servidor usó ≈27,8 GiB con offloading parcial.
- GPU recomendadas: A100-80GB para entrenamiento; V100 32GB validada para inferencia; se requiere GPU NVIDIA en Linux x86_64 (no funciona en Windows, macOS ni AMD).
- Cabe en GPU de consumo solo con offloading parcial: hay que subir `--n-cpu-moe N` o bajar `-ngl N` para descargar parte del modelo a RAM del sistema.
- Opciones de despliegue: exclusivamente llama.cpp con soporte MemT (build `llama.cpp-qwen4-memt-linux-x64-cuda12.9`), mediante `llama-server` o el script `start-memt-server.sh`; no es compatible con llama.cpp estándar, vLLM, TGI ni Ollama.
- Rendimiento medido: ≈65–67 tok/s en V100 32GB con `-ngl 99`, `-c 6144` y `-np 1`.
- El sidecar MemT ocupa 20,11 MiB y el proyector de visión mmproj-F16 899.283.200 bytes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| memt-Qwen4-35b-a3b-uncensored (este) | 35B totales / ~3B activos | 6.144 tokens en ejemplo | Sí, vía sidecar y fichero de estado | other (no comercial) | GGUF, runtime MemT propio |
| kabe0515/memt-Qwen4-35b-a3b (base oficial) | 35B totales / ~3B activos | no disponible | Sí, vía sidecar y fichero de estado | Apache-2.0 | GGUF, runtime MemT propio |
| soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed | 35B totales / ~3B activos | no disponible | No | no disponible | Pesos del fine-tune base |
| Qwen4-35B-A3B (base original) | 35B totales / ~3B activos | no disponible | No | no disponible | no disponible |

## Limitaciones y advertencias

- La persistencia depende exclusivamente del fichero de estado: si el runtime no lo guarda y recarga, la memoria no se conserva entre sesiones; no existe commit automático en segundo plano.
- Requiere un build específico de llama.cpp con soporte MemT; el llama.cpp estándar no puede cargar los bloques.
- Solo funciona en Linux x86_64 con GPU NVIDIA; no hay soporte para Windows, macOS ni AMD.
- El recall medido es parcial: 14/20 en spot-20 con la configuración desplegada, con aciertos de 7/10 en japonés y 7/10 en inglés.
- El modelo base es un fine-tune sin censura, lo que implica riesgo de generar contenido inapropiado o no filtrado en producción.
- La licencia "other" de esta edición restringe el uso comercial; para uso comercial debe considerarse la edición sobre la base oficial (Apache-2.0).
- El campo de parámetros safetensors del repo (5.268.860) no es coherente con el tamaño del artefacto ni con la denominación 35B, por lo que debe tratarse con cautela.
- El contexto de ejemplo es de 6.144 tokens, muy inferior al de modelos comparables de su categoría; no se documenta una longitud máxima soportada.
- Riesgo de alucinación y sesgos heredado del modelo base y del fine-tune, sin evaluaciones de seguridad publicadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kabe0515/memt-Qwen4-35b-a3b-uncensored
- Edición sobre la base oficial: https://huggingface.co/kabe0515/memt-Qwen4-35b-a3b
- Modelo base del fine-tune: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- Harness de agente MemT-Harness: https://github.com/kabedayo/MemT-Harness
