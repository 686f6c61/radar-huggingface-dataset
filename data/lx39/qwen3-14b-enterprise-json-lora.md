# Lx39/qwen3-14b-enterprise-json-lora

## Resumen

`Lx39/qwen3-14b-enterprise-json-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-14B` de Alibaba Qwen. Lo desarrolla el usuario Lx39 y su objetivo es forzar la generacion de JSON estricto con esquema fijo en entornos empresariales, reduciendo la tasa de respuestas mal formadas o con texto adicional. El adaptador se publica bajo licencia Apache 2.0 y ocupa aproximadamente 0,5 GB en el repositorio, lo que corresponde a los pesos del adaptador en precision BF16 con rango `r=32` y rsLoRA.

La model card presenta el adaptador como parte de un PoC de evaluacion ciega ("Dual-Track LoRA PoC") que compara el modelo base frente al modelo con LoRA y frente a un supuesto `Qwen4-35B-A3B` (modelo del que no se aportan mas datos). Segun esa evaluacion, el adaptador eleva el exact match de JSON del 57,0% del base al 92,3% en BF16 y en cuantizaciones GGUF Q4_K_M y AWQ-INT4, con un field F1 del 98,0% y un cumplimiento de esquema del 99,7%. Estos datos provienen exclusivamente de la model card y no se han verificado de forma independiente.

El interes del adaptador reside en su enfoque de despliegue: cabe en una unica GPU de 24 GB (RTX 4090, L4, A10) con cuantizacion de 4 bits y permite servir multiples LoRA dinamicos sobre el mismo modelo base. Es relevante para equipos que necesitan salidas JSON estrictas en pipelines de extraccion de datos o tool calling sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B; rango r=32 con rsLoRA, alcance all-linear (attention densa + MLP) |
| Parametros totales | Adaptador LoRA sobre un modelo base de 14B (parametros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | BF16, GGUF Q4_K_M, AWQ-INT4 (segun la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); se mencionan conversiones a GGUF y AWQ para el modelo fusionado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con rsLoRA aplicado sobre todas las capas lineales (attention densa y MLP) del modelo `Qwen/Qwen3-14B`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona dos variantes: "Core1024" y "Prod", lo que sugiere un conjunto de datos de entrenamiento de aproximadamente 1024 ejemplos para la version core, aunque este dato no se confirma explicitamente.

La innovacion principal descrita es la evaluacion "ciega" con intervalos de confianza al 95% y test exacto de McNemar para comparar pares de configuraciones. Tambien se reporta una metrica de "retention" (92,0% en el base, 94,0% en la variante Prod) y una tasa de "think leak" del 0,0%, lo que indica que el adaptador no filtra las etiquetas think en la salida JSON. No se detallan innovaciones arquitectonicas adicionales mas alla del uso de rsLoRA y del alcance all-linear.

## Capacidades

- Generacion de JSON estricto conforme a un esquema predefinido, con exact match del 92,3% en BF16 y en cuantizacion de 4 bits (datos de la model card).
- Cumplimiento de esquema del 99,7% y field F1 del 98,0%, orientado a extraccion de campos estructurados.
- Tasa de rechazo del 100,0% en la evaluacion, es decir, el adaptador no emite respuestas fuera de esquema cuando se le pide JSON.
- Ausencia de fuga de etiquetas think (0,0% de "think leak"), lo que simplifica el parseo en produccion.
- Capacidades heredadas del modelo base Qwen3-14B: generacion de texto, razonamiento, codigo y matematicas (no evaluadas de forma especifica en la model card).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la evaluacion del adaptador).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Extraccion de datos estructurados de documentos: el adaptador convierte texto libre (facturas, correos, contratos) en JSON conforme a un esquema, con un field F1 del 98,0% que reduce la necesidad de validacion posterior.
- Tool calling en agentes: al garantizar salida JSON valida, el adaptador es adecuado para generar argumentos de funciones en pipelines de agentes donde un JSON mal formado rompe la cadena de ejecucion.
- Integracion en APIs de backend: el cumplimiento de esquema del 99,7% permite conectar la salida directamente a validadores como Pydantic o JSON Schema sin capas de reparacion.
- Despliegue en GPU de consumo: con 13,5 GB de VRAM en una RTX 4090 o L4 de 24 GB, el adaptador fusionado y cuantizado permite servir el modelo en infraestructura de bajo coste con coste relativo 1,0x segun la model card.
- Multi-LoRA dinamico: la model card indica soporte de "Dynamic Multi-LoRA" en el perfil de 24 GB, lo que permite servir varios adaptadores (por ejemplo, distintos esquemas JSON) sobre el mismo modelo base en vLLM.
- Clasificacion y enrutamiento de tickets: la salida JSON estricta permite etiquetar tickets de soporte con categoria, prioridad y entidades extraidas en un unico paso.
- Generacion de payloads para integraciones B2B: el adaptador puede producir cuerpos de peticion JSON para APIs de terceros a partir de instrucciones en lenguaje natural, con menor riesgo de errores de sintaxis.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Arm | Modelo | Precision | Exact match (IC 95%) | Field F1 | Esquema % | Rechazo % | Think leak | Retention |
|---|---|---|---|---|---|---|---|---|
| Arm-1 | Base Qwen3-14B | BF16 / GGUF Q4_K_M / AWQ-INT4 | 57,0% [51,3; 63,3] | 61,2% | 62,3% | 11,9% | 0,0% | 92,0% |
| Arm-2a | LoRA Core1024 | BF16 | 83,7% [79,7; 88,0] | 94,6% | 99,3% | 100,0% | 0,0% | 92,0% |
| Arm-2b | LoRA Prod | BF16 + GGUF Q4_K_M / AWQ-INT4 | 92,3% [89,3; 95,0] | 98,0% | 99,7% | 100,0% | 0,0% | 94,0% |
| Arm-3 | Base Qwen4-35B-A3B | GGUF UD-Q4_K_XL / Q4_K_M | 3,0% [1,3; 5,0] | 26,4% | 32,3% | 2,4% | 0,0% | 90,0% |
| Arm-4 | LoRA Qwen4-35B-A3B Core1024 | GGUF UD-Q4_K_XL / Q4_K_M + LoRA F16 GGUF | 84,3% [80,3; 88,7] | 95,4% | 99,3% | 100,0% | 0,0% | 94,0% |

Significacion estadistica (test exacto de McNemar, segun la model card):

| Comparacion | EM izquierda | EM derecha | Delta EM | p-valor | Significativo |
|---|---|---|---|---|---|
| Arm-1 vs Arm-2a | 57,0% | 83,7% | +26,7% | 0,000000 | Si |
| Arm-1 vs Arm-2b | 57,0% | 92,3% | +35,3% | 0,000000 | Si |
| Arm-3 vs Arm-4 | 3,0% | 84,3% | +81,3% | 0,000000 | Si |
| Arm-2a vs Arm-4 | 83,7% | 84,3% | +0,7% | 0,838820 | No |
| Arm-2b vs Arm-4 | 92,3% | 84,3% | -8,0% | 0,000019 | Si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,5 GB en el perfil `qwen3_14b_24gb` con cuantizacion de 4 bits (GGUF Q4_K_M o AWQ-INT4), segun la model card.
- RAM de host recomendada: 32 GB para el perfil de 24 GB.
- GPU recomendadas: RTX 4090, L4 o A10 (24 GB) para el perfil cuantizado; el modelo base en BF16 requiere aproximadamente 28 GB, por lo que necesitaria A100-40G, L40S o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion de 4 bits; en GPUs de 16 GB no se garantiza segun los datos disponibles.
- Opciones de despliegue: vLLM con soporte de Dynamic Multi-LoRA (mencionado en la model card), llama.cpp/Ollama para GGUF y TGI como alternativas no confirmadas.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo aporta coste relativo (1,0x para el perfil de 24 GB frente a 3,0x para el perfil de 48-80 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lx39/qwen3-14b-enterprise-json-lora (Arm-2b) | 14B + LoRA | No disponible | 92,3% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-14B (base, Arm-1) | 14B | No disponible | 57,0% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B + LoRA Core1024 (Arm-4) | 35B totales / 3B activos (MoE) | No disponible | 84,3% | No disponible | No disponible |
| Qwen4-35B-A3B base (Arm-3) | 35B totales / 3B activos (MoE) | No disponible | 3,0% | No disponible | No disponible |

La comparativa se limita a los brazos incluidos en la model card. No se dispone de datos de otros adaptadores JSON comparables (por ejemplo, adaptadores sobre Llama 3.1 8B o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks provienen unicamente de la model card del autor y no han sido replicados de forma independiente; deben tratarse como indicativos.
- El modelo `Qwen4-35B-A3B` que aparece en la comparativa no tiene ficha publica verificable en la informacion disponible; sus resultados no son contrastables.
- El adaptador esta especializado en JSON estricto; su uso para generacion libre, razonamiento abierto o codigo no ha sido evaluado y podria degradar las capacidades del modelo base.
- No se especifican los idiomas soportados; el comportamiento en castellano o en idiomas distintos del ingles no esta documentado.
- No se detalla la composicion del dataset de entrenamiento, lo que impide evaluar sesgos o cobertura de dominios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios terminos que deben revisarse por separado.
- La tasa de rechazo del 100,0% en la evaluacion sugiere que el adaptador puede rechazar entradas ambiguas en lugar de intentar una respuesta parcial; conviene disenar el pipeline para manejar rechazos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lx39/qwen3-14b-enterprise-json-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
