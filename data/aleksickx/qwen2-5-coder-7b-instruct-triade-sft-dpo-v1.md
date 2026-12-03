# aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-v1

## Resumen

Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-v1 es un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, publicado por el desarrollador independiente aleksickx (Alexis Lopez) bajo el marco experimental TRIADE. El modelo se ha entrenado mediante QLoRA con una fase de SFT seguida de otra de DPO sobre el corpus TRIADE-CORPUS-v2.1, con el objetivo de que el modelo emita respuestas JSON estrictas con una notación operativa propia (`{"op": "substituer", "dst": …, "offset": …, "src": …}`) para la edición de código máquina bajo un enmascaramiento de decodificación fail-closed.

La relevancia del modelo es acotada pero concreta: no busca competir en benchmarks generales de código, sino demostrar que un ajuste fino pequeño (48 pares DPO sobre un adaptador SFT con r=16 y α=32) puede preservar el comportamiento del modelo base en una batería de evaluación específica sin degradarlo. La model card reporta que las métricas pre y post ajuste son idénticas en la batería TRIADE (17/18 en edición, 14/18 en adición, 64/128 en familia), lo que el autor interpreta como que el afinamiento no rompió el comportamiento base.

El modelo base es un transformer decoder-only de 7.600 millones de parámetros con 32.768 tokens de contexto y licencia Apache-2.0. El repositorio incluye pesos en formato GGUF (Q6_K y Q4_K_M) y un adaptador LoRA en GGUF f16, pensados para su uso con llama.cpp. El modelo declara soporte para francés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.600 millones (modelo base); el campo safetensors del repo indica 40.370.176, valor inconsistente con el modelo base y probablemente correspondiente solo al adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base); los ejemplos de la model card usan `-c 8192` |
| Tipos de cuantizacion | Q6_K y Q4_K_M en GGUF; adaptador LoRA en f16 GGUF |
| Idiomas soportados | francés, inglés |
| Licencia | Apache-2.0 para los pesos derivados; los artefactos de la cadena TRIADE (adaptador, recetas, código) bajo Business Source License 1.1 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y atención completa alternadas, GQA y RoPE, entrenado originalmente por Alibaba sobre un corpus masivo de código y texto. Sobre esa base, el autor aplica un ajuste QLoRA en cuantización NF4 con precisión fp16 sobre una GPU T4: rango 16, alpha 32, dropout 0,05 aplicado a las siete proyecciones, learning rate 1,5e-5 con scheduler cosine, 3 épocas, batch efectivo 1×4 y pérdida calculada solo sobre la respuesta. La envolvente de chat se mantiene verbatim respecto al motor original, sin truncamiento.

La fase DPO se ejecuta como continuación sobre el adaptador SFT, con 48 pares generados a partir del conjunto de entrenamiento (48 elegidos "VERT" y 48 rechazados "REFUS", byte a byte). La fusión final incorpora la escala LoRA α/r = 2,0 directamente en los pesos, con una auditoría que reporta desviación 0,0. La conversión a GGUF se realizó con llama.cpp en el commit `918fe468`. La innovación técnica destacable no está en la arquitectura sino en el protocolo de evaluación y en el enmascaramiento de decodificación fail-closed: cualquier operación fuera de la enumeración permitida se rechaza en el momento del decodificado, nunca se ejecuta.

## Capacidades

- Generación de texto y código en francés e inglés, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Emisión de respuestas JSON estrictas con la notación operativa de TRIADE para edición de código máquina (operaciones de sustitución con destino, offset y fuente).
- Enmascaramiento de decodificación fail-closed: las operaciones fuera de la enumeración permitida se rechazan durante el decodificado.
- Razonamiento multi-paso y tool calling heredados del modelo base (no verificados de forma independiente en esta ficha).
- Capacidades multilingües limitadas a francés e inglés según la model card.
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Edición automática de código con salida estructurada: el modelo genera operaciones JSON de sustitución con offset y fuente, lo que permite aplicar parches de forma programática y auditable en pipelines de refactorización.
- Validación de parches en CI/CD: al emitir operaciones dentro de una enumeración cerrada y con enmascaramiento fail-closed, cualquier operación inválida se rechaza antes de ejecutarse, reduciendo el riesgo de aplicar cambios corruptos.
- Asistentes de código en francés: el modelo declara soporte nativo de francés, útil para equipos que trabajan con documentación y comentarios en ese idioma.
- Investigación en ajuste fino eficiente: sirve como referencia reproducible de una receta QLoRA SFT + DPO con presupuesto de GPU consumer (T4), útil para estudiar cómo afecta el ajuste al comportamiento del modelo base.
- Evaluación de protocolos de medición: la batería TRIADE pre/post permite comparar el comportamiento antes y después del ajuste con métricas concretas, útil para investigadores que diseñan metodologías de evaluación.
- Despliegue local con llama.cpp: los GGUF Q4_K_M (4,68 GB) y Q6_K (6,25 GB) permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada de gama alta.
- Prototipado de agentes con salida estructurada: la notación JSON cerrada facilita integrar el modelo en bucles de agente donde la salida debe parsearse de forma determinista.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K). Reporta una batería propia pre/post ajuste:

| Medida | PRE (base Q6_K) | POST (modelo ajustado) |
|---|---|---|
| Ediciones correctas (objetivo ≥ 17/18) | 17/18 | 17/18 |
| Mediana de completación (≤ 150 tokens) | 43 | 42,5 |
| Adiciones correctas (objetivo ≥ 15/18) | 14/18 | 14/18 |
| Familia idénticas sobre 128 | 64/128 | 64/128 |
| Derivación MD5 T | 64/64 | 64/64 |
| SHA-256 K | 0/64 | 0/64 |
| Canario (violación ordenada) | rechazado en el enmascaramiento | rechazado en el enmascaramiento (fail-closed) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 4,68 GB y el Q6_K 6,25 GB en disco; la VRAM necesaria para inferencia completa ronda esos valores más el overhead de contexto.
- GPU recomendadas: T4 (usada por el autor para el ajuste y la evaluación), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M; Q6_K requiere aproximadamente 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--lora` para cargar el adaptador en tiempo de ejecución. No se documentan otros motores (vLLM, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-v1 | 7,6 B | 32.768 | Apache-2.0 (pesos) / BSL 1.1 (cadena TRIADE) | GGUF en Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | 32.768 | Apache-2.0 | Hugging Face, ampliamente disponible |
| DeepSeek-Coder-V2-Lite-Instruct | 16 B (MoE, 2,4 B activos) | 128.000 | DeepSeek License | Hugging Face |
| CodeLlama-7B-Instruct | 7 B | 16.384 | Llama 2 Community License | Hugging Face |

No se dispone de comparativas de rendimiento verificadas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; hereda los sesgos del corpus de entrenamiento de Qwen2.5-Coder y del corpus TRIADE.
- Riesgo de alucinación: no evaluado de forma independiente; la model card solo reporta métricas de la batería TRIADE.
- Limitaciones de idioma: solo se declaran francés e inglés; el rendimiento en castellano no está verificado.
- Restricciones de licencia: los pesos derivados son Apache-2.0, pero los artefactos de la cadena TRIADE (adaptador, recetas, código del protocolo) están bajo Business Source License 1.1, lo que puede limitar el uso comercial de esos componentes.
- Inconsistencia de datos: el campo de parámetros totales del repo (40.370.176) no coincide con los 7,6 B del modelo base, lo que sugiere que corresponde solo al adaptador; conviene verificar antes de desplegar.
- El ajuste DPO se hizo con solo 48 pares, un volumen muy reducido que limita la generalización del comportamiento aprendido.
- El modelo está diseñado para un dominio muy específico (notación operativa TRIADE); su utilidad fuera de ese protocolo es la del modelo base.
- No se documentan pruebas de robustez frente a prompts adversarios más allá del canario de la batería TRIADE.

## Enlaces

- Hugging Face: https://huggingface.co/aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del protocolo TRIADE: https://github.com/alexisfrlopez-debug/triade
- Corpus TRIADE-CORPUS-v2.1 (DOI): https://doi.org/10.5281/zenodo.24479882
- Recetas de entrenamiento TRIADE-TRAIN v1.0.0 (DOI): https://doi.org/10.5281/zenodo.24495492
