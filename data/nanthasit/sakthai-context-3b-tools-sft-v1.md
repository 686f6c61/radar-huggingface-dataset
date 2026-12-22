# Nanthasit/sakthai-context-3b-tools-sft-v1

## Resumen

SakThai Context 3B Tools SFT v1 es un adaptador LoRA (PEFT) publicado por Nanthasit sobre el modelo base Qwen/Qwen2.5-3B-Instruct, especializado en function calling, seleccion de herramientas y uso agente en escenarios bilingues ingles-tailandes. El adaptador ocupa unos 240 MB en formato safetensors (r=32) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo aborda un problema concreto: mejorar la capacidad de un modelo de 3B parametros para elegir correctamente la herramienta adecuada, construir argumentos validos y gestionar conversaciones multi-turno con herramientas, manteniendo un rendimiento competitivo en un tamano que cabe en GPU de consumo. Segun los datos declarados por el autor, alcanza un 89,0 % de acierto en seleccion de herramientas en SakThai Bench v2 y un 89,8 % en seleccion Non-Live AST de BFCL v3, con un rendimiento especialmente solido en seleccion simple (96,7 %) y multi-turno (92,7 %).

Su relevancia actual radica en que demuestra que un ajuste LoRA ligero sobre un modelo de 3B puede competir en tareas de tool calling con modelos mucho mayores, y lo hace con soporte nativo para tailandes, un idioma poco cubierto en el ecosistema de function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (r=32) |
| Parametros totales | 3B (modelo base) + adaptador LoRA (~240 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | bf16 para el adaptador; cuantizacion del base segun soporte de Qwen2.5 (GGUF, AWQ, GPTQ via herramientas externas) |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 entrenado mediante SFT (supervised fine-tuning) sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El adaptador se carga con la libreria PEFT y se puede fusionar con el base para servir pesos completos en BF16, o combinar con otros adaptadores mediante multi-LoRA en vLLM.

El entrenamiento se realizo sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (actualizado a v1.4.0 segun la model card), disenado especificamente para ciclos de seleccion de herramientas, construccion de argumentos y gestion de irrelevancia. La model card menciona que el adaptador es "Zero-Leak", es decir, entrenado sin fuga de datos de evaluacion. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor indica SFT como metodo principal. El adaptador esta pensado para despliegue con vLLM (incluyendo multi-LoRA) y para integracion con el ecosistema PEFT.

## Capacidades

- Generacion de texto conversacional en ingles y tailandes.
- Function calling y seleccion de herramientas: identifica la herramienta correcta entre un conjunto de definiciones, incluyendo herramientas no vistas durante el entrenamiento (held-out).
- Construccion de argumentos: genera argumentos para llamadas a funciones, con un 36,7 % de acierto estricto y un 52,3 % de acierto parcial en SakThai Bench v2.
- Llamadas en paralelo: soporta seleccion multiple y llamadas paralelas (78 % de seleccion en bench-v2, 84 % en BFCL v3).
- Razonamiento multi-turno con herramientas: 92,7 % de seleccion en escenarios multi-turno.
- Deteccion de irrelevancia: identifica cuando no se debe llamar a ninguna herramienta (100 % sin herramientas proporcionadas, 88,7 % con herramientas proporcionadas en bench-v2).
- Uso agente: disenado para flujos agenticos de varios pasos con tool calling.
- Capacidades heredadas del base Qwen2.5-3B-Instruct: generacion de codigo, matematicas basicas y comprension general, aunque el ajuste se centra en tool use.

## Casos de uso

- Asistentes de atencion al cliente bilingues (EN/TH): el modelo gestiona conversaciones multi-turno con herramientas de consulta de pedidos, devoluciones o estado de cuenta, aprovechando su 92,7 % de acierto en seleccion multi-turno y su soporte nativo de tailandes.
- Agentes de automatizacion de back-office: integrado en pipelines que deben elegir entre APIs internas (facturacion, CRM, inventario) y construir argumentos, con deteccion de irrelevancia para evitar llamadas innecesarias.
- Chatbots de comercio electronico en Tailandia: atender consultas de producto y ejecutar acciones (buscar stock, calcular envio) en tailandes e ingles sin necesidad de un modelo mayor.
- Despliegue en edge o entornos con recursos limitados: al ser un adaptador LoRA sobre 3B, se puede servir en una unica GPU de consumo con cuantizacion, adecuado para prototipos y MVPs.
- Routing de herramientas en sistemas multi-agente: usar el modelo como "selector" que decide que herramienta o sub-agente invocar antes de pasar el control a un modelo mayor, reduciendo coste.
- Evaluacion y benchmarking de function calling en tailandes: util como referencia para medir calidad de tool calling en un idioma poco cubierto, con metricas publicadas en BFCL v3 y SakThai Bench v2.
- Integracion en vLLM con multi-LoRA: servir varios adaptadores SakThai (0.5B, 1.5B, 3B) en el mismo servidor y enrutar peticiones segun el caso de uso.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500 filas) | Overall Selection | 89,0 % |
| SakThai Bench v2 | Overall Args (Strict) | 36,7 % |
| SakThai Bench v2 | Partial Args | 52,3 % |
| SakThai Bench v2 | Held-Out Tools Selection | 85,4 % |
| SakThai Bench v2 | Multi-Turn Selection | 92,7 % |
| SakThai Bench v2 | Simple Selection | 96,7 % |
| SakThai Bench v2 | Simple Args | 36,0 % |
| SakThai Bench v2 | Parallel Selection | 78,0 % |
| SakThai Bench v2 | Parallel Args | 37,3 % |
| SakThai Bench v2 | Irrelevance (Tools Provided) | 88,7 % |
| SakThai Bench v2 | Irrelevance (No Tools) | 100,0 % |
| BFCL v3 Non-Live AST + Irrelevance (1.240 filas) | Non-Live AST Selection (Macro 4) | 89,8 % |
| BFCL v3 | Non-Live AST Exact (Macro 4) | 68,8 % |
| BFCL v3 | Overall Selection (Micro 5) | 85,4 % |
| BFCL v3 | Overall AST (Micro 5) | 69,5 % |
| BFCL v3 | Simple Selection | 99,0 % |
| BFCL v3 | Simple AST | 84,5 % |
| BFCL v3 | Multiple Selection | 98,0 % |
| BFCL v3 | Multiple AST | 84,5 % |
| BFCL v3 | Parallel Selection | 84,0 % |
| BFCL v3 | Parallel AST | 56,0 % |
| BFCL v3 | Parallel Multiple Selection | 78,0 % |
| BFCL v3 | Parallel Multiple AST | 50,0 % |
| BFCL v3 | Irrelevance | 59,6 % |

El patron es claro: la seleccion de herramientas es fuerte (89-99 % en escenarios simples y multiples), mientras que la generacion exacta de argumentos es el punto debil (36,7 % estricto en bench-v2, 68,8 % AST exacto en BFCL v3), y la deteccion de irrelevancia cae al 59,6 % en BFCL v3 frente al 88,7 % en bench-v2.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-3B-Instruct en BF16 ocupa aproximadamente 6 GB; con cuantizacion 4-bit (GGUF Q4) baja a unos 2 GB. El adaptador LoRA anade unos 240 MB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para BF16 sin problemas; RTX 3060 12 GB o incluso 8 GB con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas usando cuantizacion, y en 6-8 GB en BF16 con margen ajustado.
- Opciones de despliegue: vLLM (soporte multi-LoRA mencionado en la model card), PEFT para carga directa del adaptador, llama.cpp/Ollama tras fusionar y cuantizar el adaptador con el base, TGI tras fusion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Bench-v2 selection | Licencia | Formato |
|---|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v1 (este) | 3B + LoRA | no disponible | 68,8 % (exact) / 89,8 % (sel) | 89,0 % | Apache 2.0 | LoRA safetensors |
| sakthai-context-3b-merged-v6 | 3B | no disponible | 77,3 % | 89,4 % | Apache 2.0 | Pesos completos + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B + LoRA | no disponible | 65,6 % | 90,6 % | Apache 2.0 | LoRA safetensors |
| sakthai-context-0.5b-merged-v8 | 0,5B | no disponible | 47,6 % | 84,4 % | Apache 2.0 | Pesos completos |

Dentro de la propia familia SakThai, el modelo de 3B fusionado v6 obtiene mejor AST exacto (77,3 % frente a 68,8 %), mientras que este adaptador LoRA destaca por su ligereza (240 MB) y su integracion con multi-LoRA en vLLM. Frente a modelos generalistas de 3B como Qwen2.5-3B-Instruct sin ajuste, el adaptador mejora el comportamiento en tool calling, aunque no se dispone de cifras comparativas directas del base en la informacion proporcionada.

## Limitaciones y advertencias

- La generacion de argumentos exactos es debil: 36,7 % estricto en SakThai Bench v2 y 68,8 % AST exacto en BFCL v3. En produccion conviene validar argumentos con esquemas JSON y no confiar en la salida sin comprobacion.
- La deteccion de irrelevancia en BFCL v3 cae al 59,6 %, muy por debajo del 88,7 % en bench-v2; el modelo puede invocar herramientas cuando no deberia en dominios no vistos.
- Los resultados son declarados por el autor y no estan verificados de forma independiente; los benchmarks SakThai Bench v2 son propios del autor.
- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar de Qwen2.5-3B-Instruct, arrastra los sesgos del base.
- Riesgo de alucinacion en tool calling: puede inventar nombres de herramientas o parametros no definidos, especialmente con esquemas complejos.
- Cobertura linguistica limitada a ingles y tailandes; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen2.5-3B-Instruct antes de distribuir productos derivados.
- El adaptador requiere cargar el base Qwen2.5-3B-Instruct; no es un modelo autonomo sin fusionar.
- No se dispone de informacion sobre la longitud de contexto efectiva tras el ajuste LoRA ni sobre el impacto del adaptador en tareas generales fuera de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Version fusionada recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Adaptador 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Coleccion SakThai Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
