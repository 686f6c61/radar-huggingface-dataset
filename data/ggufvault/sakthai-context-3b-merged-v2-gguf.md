# ggufvault/sakthai-context-3b-merged-v2-GGUF

## Resumen

`sakthai-context-3b-merged-v2-GGUF` es la distribucion cuantizada en formato GGUF del modelo `Nanthasit/sakthai-context-3b-merged-v2`, un fine-tuning de `Qwen/Qwen2.5-3B-Instruct` orientado a tool calling y function calling. Lo publica el usuario `ggufvault`, que actua unicamente como cuantizador: la autoria del modelo base corresponde a Nanthasit (House of Sak). El modelo tiene 3.085.938.688 parametros (3,09B) y una ventana de contexto de 32.768 tokens, con arquitectura Qwen2ForCausalLM y licencia Apache 2.0.

Su relevancia practica reside en que empaqueta un modelo de 3B especializado en seleccion de herramientas y generacion de argumentos en JSON dentro de un formato ejecutable localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. El repositorio ofrece cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) y remite a un repositorio hermano con cuantizaciones iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`).

El modelo esta etiquetado exclusivamente para ingles (`language: en`) y su plantilla de chat es ChatML heredada de Qwen2.5, con soporte de bloque `<tools>` y etiquetas `<tool_call>`. El repositorio ocupa 10,2 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base esta en safetensors via transformers |
| Modelo base | Nanthasit/sakthai-context-3b-merged-v2 |
| Linaje upstream | Qwen/Qwen2.5-3B-Instruct |
| Plantilla de chat | ChatML (2.506 caracteres, compatible con `--jinja`) |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.05 |
| Tamano del repositorio | 10,2 GB |
| Runtime compatible | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 (`Qwen2ForCausalLM`) con 3,09B de parametros, derivado de `Qwen/Qwen2.5-3B-Instruct` y posteriormente ajustado y fusionado (merged) por Nanthasit para especializarlo en seleccion de herramientas y generacion de llamadas a funciones. La ventana de contexto declarada es de 32.768 tokens y la plantilla de chat es ChatML, con un bloque XML `<tools>` para inyectar firmas de funciones y etiquetas `<tool_call>` para emitir las llamadas en JSON.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en el fine-tuning. La unica informacion de calibracion disponible corresponde al proceso de cuantizacion, no al entrenamiento: `ggufvault` uso el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de estratificar chat multi-turno, tool calling, razonamiento matematico tipo chain-of-thought y codigo. Esta mezcla de calibracion es relevante porque determina que las cuantizaciones de baja precision degraden menos en tareas de function calling y codigo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Tool calling y function calling: el modelo recibe firmas de funciones dentro de `<tools>` y emite llamadas en JSON dentro de `<tool_call>`.
- Seleccion de herramientas con deteccion de irrelevancia: segun los datos del autor, distingue correctamente cuando no debe invocar ninguna herramienta (100% en el subconjunto `irrelevance_no_tools` de 50 casos).
- Llamadas en paralelo: soporta la categoria `parallel` del BFCL v3, con 126/150 aciertos de seleccion.
- Razonamiento multi-paso orientado a agentes, segun la etiqueta `agent` del repositorio.
- Generacion de codigo y resolucion de problemas matematicos basicos, inferida del dataset de calibracion (gsm8k y Python code instructions); no hay benchmarks publicados que lo confirmen en este repositorio.
- Capacidad multilingue limitada al ingles declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes locales de automatizacion de escritorio: el modelo cabe en GPUs de consumo y puede ejecutarse con Ollama o llama.cpp para decidir que herramienta del sistema invocar (abrir ficheros, ejecutar comandos, consultar APIs locales) con un contexto de 32K tokens suficiente para historiales de conversacion largos.
- Asistentes de atencion al cliente con integracion de APIs: la plantilla ChatML con bloque `<tools>` permite pasar el catalogo de funciones (consultar pedido, crear ticket, comprobar stock) y obtener llamadas JSON parseables directamente, con la ventaja de que el modelo esta entrenado para abstenerse cuando la consulta es irrelevante.
- Enrutado de consultas en pipelines RAG: usar el modelo como clasificador de intencion y selector de herramienta antes de invocar un recuperador o una API externa, aprovechando su buen rendimiento en `irrelevance_tools` (82,7%) e `irrelevance_no_tools` (100%).
- Prototipado de agentes en entornos sin GPU: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp o en portatiles con GPU integrada, lo que facilita ciclos de desarrollo rapidos antes de escalar a un modelo mayor.
- Generacion asistida de codigo en editores locales: integrable en LM Studio, Jan u Open WebUI para autocompletado y explicacion de fragmentos, apoyandose en la calibracion sobre `python_code_instructions_18k_alpaca`.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, sirve como banco de pruebas para medir la perdida de precision en tareas de tool calling al bajar de bits por peso.
- Backend de function calling en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales, a diferencia de modelos con licencias custom.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base antes de la cuantizacion y fueron copiados por el autor de la model card de `Nanthasit/sakthai-context-3b-merged-v2`. No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de este repositorio.

| Benchmark | Metrica | Tamano | Scorer / subset | Ejecucion |
|---|---|---|---|---|
| sakthai-bench-v2 | seleccion de herramientas, argumentos, irrelevancia, 41 herramientas held-out | 500 | multiset-selection-v2 | 2026-12-18, Kaggle Tesla T4 float16 |
| BFCL v3 | function calling externo (AST no-live + irrelevancia) | 1.240 | AST match | 2026-12-18, Kaggle Tesla T4 float16 |

Resultados agregados declarados: evaluacion `sakthai-bench 88,4%` y `BFCL 93,4/70,4` (el desglose de las dos cifras no se detalla en la informacion disponible).

Desglose por categoria del BFCL v3:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7%) | 48/150 (32,0%) |
| parallel | 126/150 (84,0%) | 51/150 (34,0%) |
| irrelevance_tools | 124/150 (82,7%) | — |
| irrelevance_no_tools | 50/50 (100,0%) | — |
| held-out tools | 35/41 (85,4%) | — |

La brecha entre seleccion de herramienta (82-100%) y generacion correcta de argumentos (32-34%) es el dato mas relevante para produccion: el modelo identifica bien que funcion llamar, pero falla con frecuencia al construir los argumentos exactos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB en Q8_0, 2,6 GB en Q6_K, 2,3 GB en Q5_K_M y 2,0 GB en Q4_K_M, mas overhead de contexto KV cache (a 32K tokens el cache puede anadir entre 1 y 2 GB segun configuracion).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090 y A100/H100 lo ejecutan con holgura y permiten contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 4-8 GB (GTX 1650 4GB, RTX 3050 8GB, portatiles con GPU integrada de 8 GB compartida) usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye la plantilla Jinja embebida en `tokenizer.chat_template` y es compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En CPU moderna con Q4_K_M se espera un rendimiento de decenas de tokens por segundo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2-GGUF | 3,09B | 32.768 | tool calling / function calling | Apache 2.0 | GGUF en HF (llama.cpp, Ollama, LM Studio) |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | instrucciones generales | Apache 2.0 | safetensors y GGUF de terceros |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | instrucciones generales y tool calling | Llama 3.2 Community License | safetensors y GGUF |
| Hermes-2-Pro / modelos 3B orientados a function calling | ~3B | variable | tool calling | variable (Apache 2.0 o similar) | GGUF de terceros |

La ventaja diferencial de este modelo frente a Qwen2.5-3B-Instruct es el ajuste especifico en seleccion de herramientas y deteccion de irrelevancia, medido en sakthai-bench-v2 y BFCL v3. Frente a Llama 3.2 3B, ofrece licencia Apache 2.0 (mas permisiva que la Llama Community License) y cuantizaciones calibradas especificamente con mezcla de chat, tool calling, codigo y CoT. La desventaja principal es el soporte exclusivo de ingles y la ausencia de benchmarks independientes que validen las cifras declaradas por el autor.

## Limitaciones y advertencias

- Solo ingles: el modelo declara `language: en`; no hay garantia de comportamiento correcto en castellano u otros idiomas.
- Generacion de argumentos debil: en BFCL v3 solo acierta el 32,0% en argumentos simples y el 34,0% en paralelos, lo que obliga a validar y sanear el JSON de las llamadas antes de ejecutarlas.
- Riesgo de alucinacion en nombres de funciones y parametros: aunque la seleccion es buena, el modelo puede inventar argumentos o campos no presentes en la firma.
- Benchmarks autoinformados: las cifras de sakthai-bench-v2 y BFCL v3 provienen del autor del modelo base y no han sido replicadas de forma independiente; ademas, las evaluaciones se hicieron en float16 sobre Tesla T4, no sobre las cuantizaciones GGUF de este repositorio.
- Sin datos de entrenamiento: se desconoce el volumen y la composicion del dataset de ajuste, lo que dificulta evaluar sesgos y cobertura.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad que haya validado las cuantizaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y el aviso de cambios respecto al modelo base.
- Dependencia de la plantilla ChatML: usar una plantilla distinta degrada el rendimiento en tool calling, ya que el formato `<tools>`/`<tool_call>` esta aprendido en el ajuste.
- Contexto de 32K: suficiente para la mayoria de casos de agentes, pero insuficiente para tareas de documento largo o repositorios completos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Linaje upstream (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de evaluacion sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard (BFCL): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
