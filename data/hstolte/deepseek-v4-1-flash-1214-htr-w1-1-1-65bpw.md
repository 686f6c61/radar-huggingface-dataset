# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw es una cuantizacion mixta de precision del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte en Hugging Face el 19 de diciembre de 2026. Se trata de un checkpoint empaquetado en formato HTR-W1.1 safetensors con cuantizacion de precision mixta alrededor de 1,65 bits por peso (bpw), pensado para ejecutar el modelo completo (549B parametros MoE) totalmente residente en memoria unificada de una unica placa AMD Strix Halo de 128 GB.

El problema que resuelve es la brecha entre la capacidad del modelo base y el hardware de consumo profesional: el checkpoint ocupa 114,45 GiB (112,27 GiB de slabs en GPU) y permite mantener una ventana de contexto de 1.048.576 tokens con dos slots y especulacion DSpark-5, todo con un runtime C++20 propio (HTR-Loom-Serve-DeepSeek) que no depende de PyTorch ni de Docker en el camino de inferencia.

Es relevante ahora porque demuestra que los modelos MoE de gran escala pueden desplegarse en hardware RDNA4/gfx1151 sin servidores de datacenter, con una fidelidad al modelo original medida en QuantMark de 81,88 por ciento Top-1 y KL exacta fp64 de 0,2160, situandose como primera opcion en el ranking QuantMark entre modelos de 1,75 bpw o menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214), cuantizacion mixta HTR-W1.1 |
| Parametros totales | 549B (MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HTR-W1.1 mixta: K5/K4 en backbone denso, K1.75 (k4=7) en w13/w2 de capas calientes y K3.00 (k4=12) en w2; media de 1,65 bpw |
| Idiomas soportados | en, zh, multilingual (segun tags de la model card) |
| Licencia | MIT |
| Formato de pesos | HTR-W1.1 safetensors empaquetados (no GGUF, no BF16/FP8 estandar); requiere runtime HTR-Loom-Serve-DeepSeek |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un MoE con 549B parametros totales, y lo reempaqueta mediante una cuantizacion mixta basada en curvatura de Fisher. La estrategia asigna mayor precision a las 14 capas MoE enrutadas con mayor curvatura de Fisher (L01, L23, L27, L29-L39), aplicando un plan asimetrico en la proyeccion descendente w2: media de K1.59 en w13 y K2.37 en w2 dentro de las capas calientes (introduciendo K1.75/k4=7 en w13 y w2 y K3.00/k4=12 en w2). Las otras 26 capas son identicas byte a byte a la version 1.55 bpw del mismo autor.

La arquitectura de inferencia integra el modulo Engram (196,6B parametros en su descriptivo, con tabla LM4 empaquetada de 103 GiB en NVMe y 1.024 MiB en cache W-TinyLFU sobre 6,15M filas) y un espacio de especulacion DSpark-5 Dynamic Tree-Shrink con 6 pools de draft. Los kernels nativos Wave32-SoA (k4=7 con 21 ops y k4=12 con 29 ops `v_perm_b32`) se ejecutan en gfx1151 sin caidas de ocupacion de VGPR (0 spills), con un sobrecoste del 1,7-6,7 por ciento en latencia de paso bruto frente a la version de 1.55 bpw.

No se ha publicado informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y generacion de codigo en produccion, con HumanEval+ reportado al 95,73 por ciento (157/164).
- Capacidad multimodal de entrada imagen-texto a texto (pipeline image-text-to-text).
- Soporte de tool calling mediante `|DSML|` en el runtime HTR-Loom-Serve-DeepSeek.
- Capacidades de agente y razonamiento multi-paso (Terminal-Bench 2.1 S1 con 75,0 por ciento, 6/8).
- Uso experimental de herramientas evaluado con ToolEval Standard-69 (91/100).
- Capacidades multilingues (en, zh, multilingual).
- Modo de especulacion con arboles dinamicos DSpark-5 para acelerar la decodificacion.
- Memoria de contexto persistente a traves de cache de prefijos KV en NVMe (32 GiB Tier-2) y cache en RAM (256 MiB).

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y contexto de 1M tokens, lo que permite integrarlo en pipelines de CI/CD donde el agente debe leer ficheros, ejecutar comandos y generar parches con historial completo del repositorio.
- Atencion al cliente automatizada: la ventana de 1.048.576 tokens y el soporte multi-turno permiten gestionar conversaciones largas con historial completo sin truncar, manteniendo coherencia en idiomas en y zh.
- Agentes autonomos en terminal: Terminal-Bench 2.1 S1 al 75 por ciento (6/8) sugiere que el modelo puede operar comandos de shell y tareas de sistema dentro de un bucle de agente, util para automatizar tareas de administracion repetitivas.
- Analisis de documentos extensos y vision: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas y documentos extensos combinados con la ventana de 1M tokens.
- Evaluacion y prototipado de modelos MoE en hardware de consumo profesional: con 114,45 GiB el modelo entra integramente en un Strix Halo de 128 GB, lo que permite a investigadores probar un MoE de 549B sin acceso a un cluster de datacenter.
- Servicio local de baja latencia en entornos sin Python ni PyTorch: el runtime bare-host C++20 y los endpoints OpenAI/Anthropic con SSE facilitan desplegar el modelo en servidores air-gapped o con restricciones de contenedores.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| QuantMark exact Top-1 (fp64) | 81,88% | Ranking 46 modelos, primera posicion en <= 1,75 bpw |
| QuantMark KL full-vocab (fp64) | 0,2160 | -35,5% KLD4 KL vs SAGE 1.55 |
| HumanEval+ | 95,73% (157/164) | Downstream |
| AA-LCR | 84,0% (84/100, 0 loops) | Downstream |
| Terminal-Bench 2.1 S1 | 75,0% (6/8) | Downstream |
| ToolEval Standard-69 | 91/100 | Downstream |
| Throughput de decodificacion | 52,7 tok/s | Inferencia live 1M-ctx, 42,0 greedy / 40,2 T=1.0 en 8-prompt E2E |
| Prefill | 1.181 tok/s | Prompt 4K con Engram ON |
| Arranque completo | 28,9 s | 1.048.576 tokens x 2 slots + DSpark-5, ~3,2 GiB MemAvailable libre |

## Requisitos de hardware

- VRAM/memoria unificada: 114,45 GiB de checkpoint (112,27 GiB slabs GPU + 96 MiB lean embed cache); encaja en 128 GB unificados.
- GPU objetivo: AMD Radeon 8060S (Strix Halo, gfx1151, RDNA4). No se documenta compatibilidad con NVIDIA.
- Almacenamiento secundario: 103 GiB lm4 Engram en NVMe y 32 GiB NVMe Tier-2 KV prefix cache (O_DIRECT).
- Cabe en una unica placa de consumo profesional: si, en Strix Halo 128 GB con todo residente y 2 slots de 1M contexto.
- Despliegue: exclusivamente HTR-Loom-Serve-DeepSeek (C++20, commit f5534b5 o superior). llama.cpp, vLLM y Transformers no pueden cargar estos pesos.
- Latencia medible: 42,0 tok/s greedy y 40,2 tok/s a T=1,0 en codegen E2E de 8 prompts con 1M contexto; prefill 1.181 tok/s a 4K; arranque 28,9 s.

## Comparativa con modelos similares

| Modelo | Tamano / precision | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw | 549B MoE, ~1,65 bpw, 114,45 GiB | 1M | QuantMark 81,88%, HumanEval+ 95,73% | MIT | HF + runtime C++20 |
| hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW | 549B MoE, 1,55 bpw | 1M | KLD4 -11,0% peor que 1.65 | MIT | HF + runtime |
| SAGE REXL3 1.55 | 549B MoE, 1,55 bpw, 298,3 GiB | 1M | QuantMark 81,74%, KL 0,2225 | no disponible | no disponible |
| Mia EXL3 1.55 | 549B MoE, 1,55 bpw | no disponible | KLD4 +42,6% peor que 1.65 | no disponible | no disponible |
| tekosML EXL3 1.60 | 549B MoE, 1,60 bpw | no disponible | KLD4 +50,4% peor que 1.65 | no disponible | no disponible |

Nota: la comparacion se limita a las alternativas citadas en la model card del autor (QuantMark 46 modelos). No se han facilitado datos de otros modelos comparables fuera de ese conjunto.

## Limitaciones y advertencias

- Los pesos no son compatibles con llama.cpp, vLLM ni Transformers: requieren el runtime propietario HTR-Loom-Serve-DeepSeek, lo que limita portabilidad y soporte de terceros.
- El formato HTR-W1.1 con cuantizacion hasta 1,65 bpw implica perdida de precision frente al modelo base FP8/BF16; la fidelidad reportada (81,88% Top-1 en QuantMark) no garantiza equivalencia en tareas fuera del conjunto de evaluacion.
- La evaluacion de agentes y tool calling se ha realizado con los pipelines del autor, por lo que puede no ser directamente comparable con resultados de terceros.
- Sesgos conocidos: no disponibles en la informacion proporcionada; como modelo entrenado en en/zh y multilingual, puede mostrar sesgos linguoculturales.
- Riesgo de alucinacion inherente a modelos de lenguaje de escala; con 1M tokens de contexto el riesgo de perder informacion intermedia aumenta.
- La ventana de 1M tokens requiere cache Tier-2 en NVMe (32 GiB) para mantener rendimiento; sin ese dispositivo la latencia puede degradarse.
- La licencia es MIT, lo que permite uso comercial sin restricciones de atribucion salvo la obligacion de mantener el aviso de copyright; verificar siempre los terminos del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, que pueden diferir.
- Los benchmarks de humanEval+, AA-LCR, Terminal-Bench y ToolEval proceden de la model card del autor y no han sido verificados de forma independiente.
- No se proporcionan datos sobre parametros activos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime HTR-Loom-Serve-DeepSeek: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Commit del runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/commit/f5534b5
- Comparativa QuantMark y KLD4: https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons
- QuantMark (upstream): https://github.com/kindlingai/quantmark
- PR QuantMark #22: https://github.com/kindlingai/quantmark/pull/22
- Version 1.55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
