# ggufvault/sakthai-context-3b-merged-v2-i1-GGUF

## Resumen

`sakthai-context-3b-merged-v2-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS` e `IQ3_M`) del modelo `Nanthasit/sakthai-context-3b-merged-v2`, publicado por el usuario `ggufvault`. El modelo subyacente es un fine-tune de 3.085.938.688 parametros derivado de la linea de Qwen2.5-3B-Instruct, con arquitectura `Qwen2ForCausalLM` y una ventana de contexto maxima de 32.768 tokens.

El proposito principal del modelo es la llamada a herramientas y funciones en flujos de agentes. La model card declara soporte explicito de tool calling y function calling mediante el formato ChatML con etiquetas XML `tool_call`, y reporta resultados en BFCL v3 (93,4/70,4) y en el benchmark propio sakthai-bench-v2 (88,4 %). Es relevante ahora porque ofrece un modelo de 3B con contexto de 32K y enfoque en agentes en cuantizaciones de baja precision, pensadas para despliegue local en equipos de consumo con llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

La ficha describe la edicion i1-GGUF con calibracion iMatrix; las versiones K-quant estaticas (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se distribuyen en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); tensor de salida/embeddings protegidos en Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien en el repo base en transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen2ForCausalLM`, un transformer decoder-only con mecanismo de atencion clasico y RoPE, tal como corresponde a la familia Qwen2.5. El checkpoint es un merge (`merged`) del modelo base `Nanthasit/sakthai-context-3b-merged-v2`, que a su vez procede de `Qwen/Qwen2.5-3B-Instruct`. El contexto maximo modelado es de 32.768 tokens y la plantilla de chat es ChatML (2.506 caracteres, con soporte de `--jinja` en llama.cpp).

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si se aplico RLHF o DPO sobre el modelo base; estos datos figuran como no disponibles. Si se detalla el proceso de cuantizacion: se emplea el metodo iMatrix con corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca preservar calidad en chat multiturno, tool calling, razonamiento matematico (CoT) y codigo tras la cuantizacion. El perfil de cuantizacion se etiqueta como `sota_protect` con proteccion en tensores de salida/embeddings en Q8_0, y la configuracion de generacion por defecto del modelo fuente es `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Llamada a herramientas y funciones (`tool calling` / `function calling`) bajo el formato de etiquetas `tool_call` con JSON de nombre y argumentos.
- Seleccion de herramientas y gestion de irrelevancia: el modelo distingue cuando debe llamar a una funcion y cuando no debe hacerlo, segun los resultados de sakthai-bench-v2 y BFCL v3.
- Razonamiento de multiples pasos orientado a agentes, con train de pensamiento implicito segun la calibracion (CoT) y sin etiquetas think literales en la model card.
- Generacion de codigo y resolucion de problemas matematicos basicos, heredados del modelo base Qwen2.5-3B-Instruct y reforzados en la calibracion con `gsm8k` y `python_code_instructions`.
- Capacidad conversacional multiturno con una ventana de 32.768 tokens.
- Despliegue local en runtime compatibles con GGUF (`llama.cpp`, Ollama, LM Studio, Jan, Open WebUI).
- Sin capacidades multimodales (vision o audio) descritas: solo texto.

## Casos de uso

- Automatizacion de atencion al cliente con asistente de agentes: el modelo puede mantener conversaciones multiturno con contexto de hasta 32K tokens y decidir cuando usar una herramienta (consulta de pedidos, devoluciones), lo que reduce el numero de idas y vueltas al orquestador.
- Ejecucion local de agentes personales y copilotos de escritorio: al estar en GGUF y cuantizado a IQ4/IQ3, se puede ejecutar en Ollama o LM Studio en portatiles con GPU de consumo, sin depender de APIs externas.
- Orquestacion de APIs mediante function calling: el modelo emite llamadas JSON bajo etiquetas `tool_call`, de modo que un orquestador puede parsear nombre y argumentos y ejecutar la accion correspondiente en servicios internos.
- Asistentes de IDE y generacion de codigo en local: la cuantizacion se calibro con instrucciones de codigo Python y el modelo base esta orientado a generacion de codigo, lo que permite usarlo en entornos sin conexion.
- Enrutamiento y clasificacion de consultas con deteccion de irrelevancia: con resultados del 100 % en `irrelevance_no_tools` y 82,7 % en `irrelevance_tools` en el benchmark declarado, el modelo puede decidir si una consulta requiere una herramienta o debe responderse directamente.
- Evaluacion y prototipado de pipelines de agentes en entornos academicos: el modelo cabe en una GPU Tesla T4 (referencia usada en los benchmarks reportados) y permite reproducir experimentos de tool calling sin costes elevados.
- Despliegue embebido en herramientas de escritorio (Open WebUI, Jan) para tareas de asistente personal y consulta de documentos con contexto largo.

## Benchmarks y rendimiento

Los datos reportados corresponden al modelo base `Nanthasit/sakthai-context-3b-merged-v2` antes de la cuantizacion (ejecucion en Kaggle Tesla T4, float16, 2026-12-18):

| Benchmark | Metrica | Tamano | Puntuacion |
|---|---|---|---|
| sakthai-bench-v2 | seleccion de herramientas, argumentos, irrelevancia (41 herramientas held-out) | 500 | 88,4 % (multiset-selection-v2) |
| BFCL v3 | function calling (AST no live + irrelevancia) | 1.240 | 93,4 / 70,4 (AST match) |

Desglose de sakthai-bench-v2:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7 %) | 48/150 (32,0 %) |
| parallel | 126/150 (84,0 %) | 51/150 (34,0 %) |
| irrelevance_tools | 124/150 (82,7 %) | — |
| irrelevance_no_tools | 50/50 (100,0 %) | — |
| held-out tools | 35/41 (85,4 %) | — |

No se han publicado resultados de benchmarks directamente sobre los archivos GGUF cuantizados en la informacion disponible; las cifras anteriores corresponden a la referencia en float16 del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (modelo de ~3,09B parametros, repositorio de 5,3 GB con todos los archivos): alrededor de 2,5-3,5 GB para IQ3_M, 3-4 GB para IQ4_XS e IQ4_NL, mas overhead de contexto KV cache. Con ventana completa de 32K, el KV cache puede anadir varios GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizaciones IQ4/IQ3 con contexto completo. Los benchmarks del modelo base se ejecutaron en una Tesla T4 (16 GB). GPUs de datacenter como A100, H100 o L40S sobran para este modelo.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4090 (24 GB), y en portatiles con GPU integrada de 8 GB o incluso en modo CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (soporte explicitado en la model card). Compatible con plantilla Jinja2 para `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2-i1-GGUF | 3,09B | 32.768 | Tool calling / agentes en ingles, GGUF | Apache-2.0 | Hugging Face (este repo) |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Instruct generalista, multilingue | Apache-2.0 | Hugging Face |
| Nanthasit/sakthai-context-3b-merged-v2 | 3,09B | 32.768 | Modelo base en transformers (origen del GGUF) | Apache-2.0 | Hugging Face |
| ggufvault/sakthai-context-3b-merged-v2-GGUF | 3,09B | 32.768 | Variante K-quants estaticas (Q8_0 a Q4_K_M) | Apache-2.0 | Hugging Face |

El modelo comparte base con Qwen2.5-3B-Instruct, por lo que hereda su arquitectura, contexto y licencia. La diferencia frente al original es el fine-tune orientado a tool calling y el empaquetado en GGUF iMatrix para despliegue local. No se dispone de cifras comparativas detalladas de rendimiento frente a Qwen2.5-3B-Instruct en los benchmarks publicados; no disponibles.

## Limitaciones y advertencias

- El modelo esta declarado unicamente para ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- El porcentaje de acierto en argumentos de tool calling es bajo (32-34 % en las categorias simple y parallel de sakthai-bench-v2), por lo que la generacion de argumentos puede requerir validacion y reintento en produccion.
- Riesgo de alucinacion inherente a modelos de 3B; la seleccion de herramientas puede producir llamadas erroneas o argumentos mal formados.
- Los benchmarks reportados corresponden al modelo en float16; las cuantizaciones IQ3_M e IQ4 pueden degradar el rendimiento en tool calling, especialmente en los tensores de salida/embeddings (aunque estan protegidos en Q8_0).
- Al tratarse de un merge de fine-tunes, pueden existir sesgos heredados del modelo base Qwen2.5 no evaluados en la model card.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia y terminos del modelo base en el repositorio original.
- El contexto de 32K consume VRAM adicional para el KV cache; en GPUs de 8 GB con cuantizacion IQ3_M el contexto completo puede no caber sin reduccion o sin offload a CPU.
- La model card no incluye datos de entrenamiento ni auditorias de seguridad; no se han publicado evaluaciones de sesgos o toxicidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Variante K-quants: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Upstream original: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Benchmark sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
