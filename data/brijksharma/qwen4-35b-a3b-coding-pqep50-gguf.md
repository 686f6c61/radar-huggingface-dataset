# brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF

## Resumen

Qwen4-35B-A3B-Coding-PQEP50-GGUF es una version especializada en programacion del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario brijksharma (Kishor Sharma). Se ha obtenido aplicando una poda progresiva de expertos en dos pasos, denominada PQEP50 (Progressive Quantized Expert Pruning), que reduce los expertos enrutados por capa de 256 a 192 y despues a 128, es decir, un 50% menos, sin ningun tipo de ajuste fino ni calibracion con imatrix. El resultado es un modelo con un backbone de 18,92 B de parametros en GPU y una tabla PLE de 20,48 B que permanece en CPU o SSD, hasta un total de 39,40 B contados en el archivo.

La relevancia practica del modelo es que cabe en el rango de 16 GB de VRAM con una cuantizacion Q5_K_M: 13,09 GiB con una ventana de 16K y unos 14,7 GiB con 128K. En la comparativa publicada por el autor, esta poda progresiva supera a una poda de un solo paso con FP8 (REAP50-Q5_K_M) en las cuatro metricas de EvalPlus y reduce las perdidas criticas de expertos un factor de 10,5 respecto a una cuantizacion directa a 2 bits. El modelo se distribuye en formato GGUF para llama.cpp y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y tabla PLE separada (per_layer_token_embd) |
| Parametros totales | 39.401.452.672 (18,92 B en backbone GPU + 20,48 B en tabla PLE en CPU/SSD) |
| Parametros activos | No disponible (el modelo base es A3B, pero el dato de activos tras la poda no se publica) |
| Longitud de contexto | Hasta 131.072 tokens segun el comando de ejemplo de llama-server (codificado en q8_0 para K y V); la comparativa usa 16K y el autor menciona 128K |
| Tipos de cuantizacion | GGUF Q5_K_M (variante distribuida); el modelo base se evalua tambien con UD-IQ2_XS |
| Idiomas soportados | No disponibles en la metadata del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE en la que el token embedd se gestiona mediante una tabla PLE (per_layer_token_embd) que puede mantenerse fuera de la GPU. Sobre esa base se aplica PQEP50, una poda de expertos en dos etapas: la primera recorta un 25% de forma conservadora, con perfilado a sim1.5bit sobre 4096 trayectorias de codigo y agentes, lo que segun el autor provoca solo un 1,56% de bajas criticas; la segunda recorta hasta el 50% recargando los 192 expertos supervivientes a sim4bit y reperfilando 4096 muestras, con un 99,25% de convergencia Top-50% y un Spearman de 0,99899. El resultado son 128 expertos por capa.

No hay ajuste fino ni imatrix en el proceso. Segun la informacion del autor, la poda progresiva reduce las bajas criticas de expertos 10,5 veces respecto a una cuantizacion directa a 2 bits (de 18,40% a 1,76%), recupera el 94,4% de coincidencia Top-50% con una referencia FP8 y supera a la poda de un solo paso con FP8 en las cuatro metricas de EvalPlus, atribuyendo esta mejora a la adaptacion a la redistribucion de enrutamiento posterior al recorte. No se detallan la composicion exacta del dataset de entrenamiento original del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo: especializado en sintesis y completado de codigo; evaluado con HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento de codigo de un solo paso y en modo no-thinking en las evaluaciones, con soporte de formato de razonamiento compatible con deepseek en llama-server.
- Trayectorias agenticas: el conjunto de perfilado incluye trayectorias de codigo y agentes, lo que indica soporte de interacciones multi-paso.
- Modo conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Multilingue: no se especifica en la informacion disponible; hereda lo que ofrezca el modelo base.
- Cuantizacion Q5_K_M pensada para llama.cpp con expertos PLE fuera de la GPU.

## Casos de uso

- Asistente de programacion en local con GPU de 16 GB: desplegando el GGUF Q5_K_M con llama-server y descargando la tabla PLE a CPU por mmap, el modelo opera con 13,09 GiB de VRAM a 16K de contexto, lo que permite mantener un asistente de codigo en una unica NVIDIA L4 o equivalente en lugar de alojar el modelo base sin podar.
- Generacion de codigo en pipelines de CI/CD: el formato GGUF y llama.cpp permiten ejecutar funciones de sintesis o revision de codigo en un contenedor con GPU de gama media, con contexto suficiente para incluir varios ficheros.
- Evaluacion y construccion de codigo en contexto largo: con 128K de contexto declarado (unos 14,7 GiB de VRAM) se puede pasar un repositorio pequeno completo para tareas de refactorizacion o analisis.
- Investigacion sobre poda de MoE: el modelo es un caso reproducible de PQEP frente a REAP y a cuantizacion low-bit, respaldado por el dataset de saliencia 40x256 publicado por el autor.
- Prototipado de agentes de codigo: el perfilado sobre trayectorias agenticas sugiere buen comportamiento en bucles de edicion-ejecucion-diagnostico, integrantes de agentes de programacion.
- Comparativas de eficiencia en servidores pequenos: para laboratorios que quieran medir el impacto de podar el 50% de los expertos con Q5_K_M frente al modelo sin podar a 2 bits, el repositorio ofrece inferencia directa con llama-server y puntos de referencia publicados.
- Despliegue con offload controlado: la combinacion mmap, lazy-mode y per_layer_token_embd en CPU permite servir el modelo en nodos sin VRAM sobrada, manteniendo el backbone en GPU.

## Benchmarks y rendimiento

Resultados de EvalPlus en el tier de 16 GB de VRAM, GPU NVIDIA L4, decodificacion greedy (temp 0.0) y modo no-thinking:

| Modelo (tier 16 GB) | Metodo de poda | Expertos | VRAM (16K) | HumanEval | HumanEval+ | MBPP | MBPP+ | Tokens MBPP est. (media) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-PQEP50 (Q5_K_M) | 2 pasos sim1.5bit → sim4bit | 128 (-50%) | 13,09 GiB | 90,2% (+2,4%) | 85,4% (+0,6%) | 84,9% (+1,0%) | 72,0% (+1,4%) | 120.218 (318,0) |
| Qwen4-REAP50 (Q5_K_M) | 1 paso FP8 (24.576 muestras) | 128 (-50%) | 13,09 GiB | 87,8% | 84,8% | 83,9% | 70,6% | 130.851 (346,2) |
| Qwen4-Unpruned (UD-IQ2_XS) | Sin poda (cuantizacion dinamica 2 bits) | 256 (0%) | 12,13 GiB | 92,7% | 88,4% | 85,2% | 67,7% | 170.577 (451,3) |

Los porcentajes entre parentesis recogen la mejora frente a REAP50 segun el autor. El modelo sin podar a 2 bits mantiene ventajas en HumanEval, HumanEval+ y MBPP, pero cae por debajo en MBPP+ y genera de media bastantes mas tokens.

## Requisitos de hardware

- VRAM estimada: 13,09 GiB con contexto de 16K y unos 14,7 GiB con 128K, siempre que la tabla PLE se derive a CPU o SSD con `-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on`. El archivo en disco pesa 27,6 GB en el repositorio.
- GPU recomendadas: NVIDIA L4 (usada en los benchmarks), tarjetas de 16 GB o mas; tiene sentido en RTX 4090, A10, L40S o superiores si se quiere margen extra de contexto.
- Cabe en GPU consumer: si, en tarjetas de 16 GB como RTX 4080 o RTX 4060 Ti de 16 GB, siempre con la tabla PLE fuera de la GPU; no cabe en GPUs de 8 o 12 GB con este esquema.
- Opciones de despliegue: llama.cpp (llama-server con `-hf`), compatible con endpoints; no se informa de soporte en vLLM, TGI, Ollama u otros motores.
- Comando de referencia: `llama-server -hf brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF:Q5_K_M -ngl 99 -c 131072 -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`.
- Latencia y throughput: no disponibles mas alla del recuento de tokens generados en MBPP (media de 318,0 tokens por problema, frente a 346,2 de REAP50).

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | Licencia | Formato | Rendimiento EvalPlus (16 GB, L4) |
|---|---|---|---:|---|---|---|
| brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF | 39,40 B totales (18,92 B en GPU) | 128 (-50%) | hasta 131.072 | Apache 2.0 | GGUF Q5_K_M | HumanEval 90,2; HumanEval+ 85,4; MBPP 84,9; MBPP+ 72,0 |
| brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF | 39,40 B totales (18,92 B en GPU) | 128 (-50%) | no disponible | Apache 2.0 | GGUF Q5_K_M | HumanEval 87,8; HumanEval+ 84,8; MBPP 83,9; MBPP+ 70,6 |
| Qwen/Qwen4-35B-A3B sin podar (UD-IQ2_XS) | 39,40 B | 256 (0%) | no disponible | Apache 2.0 | GGUF UD-IQ2_XS | HumanEval 92,7; HumanEval+ 88,4; MBPP 85,2; MBPP+ 67,7 |

Tambien existen las variantes del mismo autor REAP40 y REAP25 en el mismo repositorio de GitHub y en el Hub, aunque sin datos de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- La poda del 50% de los expertos enrutados es una modificacion no oficial del modelo base: el comportamiento fuera del dominio de codigo y agentes no esta evaluado y puede degradarse de forma desproporcionada.
- El modelo sin podar a 2 bits obtiene puntuaciones mas altas en HumanEval, HumanEval+ y MBPP que PQEP50; la ventaja de PQEP50 se concentra en MBPP+ y en el menor consumo de tokens generados.
- El recuento de parametros de la interfaz de Hugging Face (39,40 B) incluye la tabla PLE que no reside en GPU; interpretar mal ese dato puede llevar a sobredimensionar los requisitos de VRAM si no se aplica el offload indicado.
- Riesgo de alucinacion de codigo: es un modelo de lenguaje generativo, sin garantias de correccion; debe validarse en produccion con tests.
- Idiomas soportados no documentados en el Hub: no se puede afirmar comportamiento multilingue fiable fuera del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor no ofrece garantias sobre el rendimiento tras la poda en tareas fuera de las evaluadas.
- El autor informa de que hubo ciertas bajas criticas de expertos durante la poda (1,56% en la primera etapa), por lo que existen patrones de entrada que pueden enrutarse a expertos eliminados y degradar la salida.
- La cuantizacion Q5_K_M y el esquema con la tabla PLE en CPU requieren llama.cpp con soporte de `per_layer_token_embd` y `--lazy-mode`; versiones antiguas no funcionaran correctamente.
- Sin resultados de benchmarks en tareas distintas de EvalPlus ni datos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante REAP50: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF
- Variante REAP40: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Variante REAP25: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Dataset de saliencia y PQEP: https://huggingface.co/datasets/brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency
- Codigo, notebooks y diario de laboratorio: https://github.com/kishorsharma/qwen-coding-model
