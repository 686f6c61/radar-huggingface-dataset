# Nanthasit/sakthai-context-0.5b-merged-v3

## Resumen

SakThai Context 0.5B Merged (v3) es un modelo de generacion de texto de 0,49 mil millones de parametros derivado de Qwen2.5-0.5B-Instruct, afinado por el autor independiente Nanthasit (Beer) dentro de la familia SakThai. Su objetivo es el soporte de tool calling y function calling en tailandes e ingles, orientado a agentes conversacionales ligeros con prompts de sistema bilingues y definiciones de herramientas estructuradas.

El ajuste se realizo mediante QLoRA de 4 bits (NF4) con rsLoRA sobre todas las capas lineales, y los adaptadores se fusionaron posteriormente en los pesos base, de modo que el modelo se distribuye como un checkpoint autonomo sin necesidad de runtime PEFT. El entrenamiento utilizo el dataset Nanthasit/sakthai-combined-v12, con 7.437 dialogos multi-turno de function calling, y el autor reporta una perdida de validacion de 0,0930 y una precision media de token del 97,53 %.

Es relevante ahora porque ocupa un nicho muy concreto: modelos sub-1 GB de VRAM para microservicios de baja latencia, bucles de agentes locales y entornos edge, con soporte nativo de tailandes. No obstante, la propia model card lo marca como obsoleto (deprecated) y recomienda migrar a versiones posteriores de la familia (v4 en 0,5B y v1 en 3B) tras obtener solo un 0,3 % en el benchmark estricto sakthai-bench-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only, 24 capas, 14 cabezas de atencion, dimension oculta 896) |
| Parametros totales | 494.032.768 (aproximadamente 0,49B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32k segun la model card; entrenado con secuencias densas multi-turno de 512 tokens |
| Tipos de cuantizacion | No disponible de forma explicita; la model card menciona compatibilidad con GGUF y ONNX, y el entrenamiento uso NF4 de 4 bits |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, aproximadamente 988 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 24 capas con 14 cabezas de atencion y dimension oculta de 896. Sobre esa base se aplico un ajuste supervisado (SFT) con QLoRA de 4 bits en formato NF4 y rsLoRA con rango r=16 y alpha=32 sobre todas las capas lineales. Los adaptadores resultantes se fusionaron en los pesos base, produciendo un checkpoint standalone de precision completa (BF16) que no requiere PEFT en inferencia.

El dataset de entrenamiento es Nanthasit/sakthai-combined-v12, compuesto por 7.437 dialogos de function calling multi-turno. La model card reporta una perdida de validacion de 0,0930 y una precision media de token del 97,53 %. El formato de conversacion es ChatML, con soporte para plantillas de chat que incluyen definiciones de herramientas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles con formato ChatML.
- Tool calling y function calling estructurado: acepta definiciones de herramientas en JSON Schema y genera llamadas con argumentos.
- Multiples declaraciones de funciones en una misma conversacion y contexto multi-turno.
- Razonamiento multi-paso orientado a agentes, segun la model card ("multi-step conversation context").
- Prompts de sistema bilingues tailandes/ingles.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno con definiciones de herramientas para consultar pedidos o catalogo, aprovechando su ventana de hasta 32k tokens y su entrenamiento especifico en dialogos de function calling.
- Agentes de busqueda de productos: con una herramienta como `search_products` (query y max_price), el modelo genera llamadas estructuradas a partir de peticiones en lenguaje natural en tailandes, como se muestra en el ejemplo de la model card.
- Microservicios de baja latencia: al ocupar menos de 1 GB de VRAM, es adecuado para despliegues serverless en CPU o GPU con requisitos de coste minimos.
- Bucles de agentes en edge y robotica: su huella reducida permite ejecutarlo en dispositivos locales donde no cabe un modelo de 3B o superior.
- Enrutamiento de intenciones y extraccion de parametros: puede convertir una consulta de usuario en una llamada JSON a una API interna, integrandose en pipelines de backend.
- Prototipado de asistentes bilingues tailandes/ingles: util para validar flujos de tool calling antes de escalar a modelos mayores de la misma familia.
- Generacion de respuestas en sistemas de chat con prompts de sistema personalizados: el formato ChatML y el soporte de plantillas de chat facilitan la integracion con transformers y TGI.

## Benchmarks y rendimiento

La model card indica que, en benchmarks verificados de diciembre de 2026 en BF16, esta version obsoleta obtuvo un 0,3 % en sakthai-bench-v2 en modo estricto. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Benchmark | Resultado | Notas |
|---|---|---|
| sakthai-bench-v2 (strict) | 0,3 % | Segun la model card, en BF16, diciembre de 2026 |
| Perdida de validacion | 0,0930 | Reportada por el autor |
| Precision media de token | 97,53 % | Reportada por el autor |

Para comparar, la model card cita los resultados de las versiones recomendadas: sakthai-context-3b-merged-v1 con 89,0 % en bench-v2 sel, 89,8 % en BFCL v3 sel y 68,8 % en BFCL AST; y sakthai-context-0.5b-merged-v4 con 83,2 % en bench-v2 sel, 79,4 % en BFCL v3 sel y 48,1 % en BFCL AST.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (pesos de aproximadamente 988 MB); en cuantizacion de 4 bits el consumo seria inferior, aunque no se proporcionan cifras exactas.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre, como RTX 3060, RTX 4090 o superiores; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en dispositivos edge.
- Opciones de despliegue: vLLM, TGI (Text Generation Inference), Ollama, llama.cpp (GGUF), ONNX y runtimes moviles/edge, segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v3 (este modelo) | 0,49B | Hasta 32k | 0,3 % sakthai-bench-v2 strict | Apache 2.0 | Hugging Face |
| SakThai Context 0.5B Merged v4 | 0,5B | No disponible | 83,2 % bench-v2 sel / 79,4 % BFCL v3 sel / 48,1 % BFCL AST | Apache 2.0 (segun la familia) | Hugging Face |
| SakThai Context 3B Merged v1 | 3B | No disponible | 89,0 % bench-v2 sel / 89,8 % BFCL v3 sel / 68,8 % BFCL AST | Apache 2.0 (segun la familia) | Hugging Face |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | 32k (Qwen2.5) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo obsoleto: la model card lo marca como deprecated y recomienda usar sakthai-context-0.5b-merged-v4 o sakthai-context-3b-merged-v1 para produccion.
- Rendimiento muy bajo en el benchmark estricto: 0,3 % en sakthai-bench-v2 strict, lo que sugiere una fiabilidad pobre en tool calling en condiciones estrictas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el bajo resultado en benchmark estricto indica riesgo de generar llamadas a herramientas mal formadas o incorrectas.
- Cobertura de idiomas limitada a tailandes e ingles; no se garantiza comportamiento en otros idiomas.
- Aunque la ventana se declara de hasta 32k, el entrenamiento se realizo con secuencias de 512 tokens, por lo que el rendimiento en contextos largos puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- El modelo se distribuye como checkpoint fusionado; no se documentan adaptadores PEFT para esta version concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Adaptador LoRA de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Version recomendada 0.5B (v4): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Version recomendada 3B (v1): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Dataset de la generacion zero-leak: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Ultima version 0.5B (adapter): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Ultima version 0.5B (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
