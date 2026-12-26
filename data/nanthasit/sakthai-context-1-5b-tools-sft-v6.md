# Nanthasit/sakthai-context-1.5b-tools-sft-v6

## Resumen

SakThai Context 1.5B Tools SFT v6 es un adaptador LoRA (PEFT) para llamada a herramientas (tool calling) desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Resuelve el problema de la selección y generación de llamadas a funciones en inglés con un modelo compacto de 1.5B parámetros, ajustado mediante QLoRA de 4 bits (NF4, rango 16) sobre el conjunto de datos Nanthasit/sakthai-cycle-suite-v1 (versión 1.6.0).

Este ajuste se centra en dos frentes: la selección correcta de la herramienta ante funciones del dominio que parecen atractivas pero no deben invocarse (pista de irrelevancia, 600 filas repetidas dos veces) y la abstención correcta cuando no procede llamar a ninguna herramienta (pista no-tool repetida dos veces). La relevancia inmediata es que el modelo declara una puntuación de selección de herramientas de 88,8 % en SakThai Bench v2 y un 57,81 % de precisión AST en BFCL v3 Non-Live, con un tamaño de adaptador de 0,1 GB que cabe en GPU de consumo.

No obstante, la propia model card marca este adaptador como obsoleto y recomendado en su lugar por la versión v7 de la misma familia, además de advertir que la puntuación de irrelevancia en BFCL v3 (70,42 %) puede estar inflada por contaminación del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1,5B (modelo base) + adaptador LoRA; dimensiones del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct); el entrenamiento se realizó con seq 1024 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, no pesos fusionados); librería PeFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con cuantización QLoRA de 4 bits NF4 sobre Qwen/Qwen2.5-1.5B-Instruct, entrenado con la librería TRL (SFT). Los detalles declarados del entrenamiento son: GPU Kaggle T4 única, precisión fp16, batch size de 1 con 16 pasos de acumulación, longitud de secuencia 1024, 2 épocas, learning rate 2e-4 y entrenamiento paralelo por 2. La duración total fue de 3 horas y 9 minutos, con una pérdida de entrenamiento de 0,727, precisión de tokens de evaluación de 0,909, 0 valores NaN y 0 fugas de datos declaradas (leak-checked).

El conjunto de datos es Nanthasit/sakthai-cycle-suite-v1 v1.6.0. Respecto a la versión anterior (v5), esta iteración añade la pista `irrelevance_near_miss` (600 filas con una función del dominio presente pero que no debe invocarse, repetidas dos veces) y la pista no-tool también repetida dos veces. La model card advierte que esta pista de irrelevancia incluye nombres de herramientas que coinciden con funciones de BFCL v3 (19 de sus 33 nombres de herramientas; 15 solo aparecen en las pruebas de irrelevancia de BFCL) y que 92 preguntas se parecen mucho a prompts de BFCL, lo que puede contaminar esa métrica concreta. No se indica uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Llamada a herramientas (tool calling) y selección de función con el esqueleto y argumentos esperados.
- Abstención (no-tool): el modelo puede responder en texto en lugar de invocar una función cuando ninguna es aplicable.
- Manejo de preguntas de irrelevancia con herramientas del dominio presentes pero no aplicables (pista near-miss).
- Llamadas paralelas (según la familia, el entrenamiento emplea paralelismo ×2).
- Razonamiento multi-paso: no se documenta explícitamente soporte de agentes encadenados más allá del tool calling.
- Capacidades multilingües: restringidas al inglés (en).
- Capacidad especial: ninguna declarada (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Asistentes de atención al cliente con integración de API: el modelo traduce la intención del usuario en una llamada a función (crear ticket, consultar pedido) y sabe abstenerse cuando la solicitud no corresponde a ninguna herramienta disponible, gracias al entrenamiento en la pista no-tool.
- Enrutamiento de solicitudes en pipelines internos: selecciona la función correcta entre un catálogo reducido y devuelve argumentos tipados, lo que permite integrarlo como primer eslabón antes de un orquestador.
- Automatización de RPA y flujos de back-office: generar invocaciones a funciones de negocio (agendar, facturar, consultar saldo) en entornos donde el coste de inferencia debe ser mínimo (1,5B y adaptador de 0,1 GB).
- Filtro de seguridad o guardarraíles de enrutamiento: detectar cuándo una petición parece corresponder a una herramienta del dominio pero no debe invocarse, reduciendo llamadas erróneas en producción.
- Prototipado rápido en GPU de consumo: ajustar o evaluar nuevas funciones (held-out tools) sin un desplegable pesado, gracias a que el adaptador PEFT se carga sobre el modelo base de 1,5B.
- Evaluación de metodologías de entrenamiento de tool calling en investigación: el autor publica un banco de pruebas propio (sakthai-bench-v2) y resultados contra BFCL v3 Non-Live, lo que permite replicar y comparar experimentos con un hardware modesto.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor en la model card (marcados como no verificados, `verified: false`).

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,8 % |
| SakThai Bench v2 | Overall Strict | 31,0 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 82,9 % |
| BFCL v3 Non-Live (n=1240) | Selection (macro) | 88,81 % |
| BFCL v3 Non-Live (n=1240) | AST (macro) | 57,81 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 62,02 % |
| BFCL v3 (n=1240) | Irrelevance (selection) | 70,42 % |

Metas de entrenamiento declaradas: duración 3 h 09 min, pérdida de entrenamiento 0,727, precisión de tokens en evaluación 0,909, 0 NaN y 0 fugas de datos.

La model card advierte explícitamente que la puntuación de irrelevancia de BFCL (70,42 %) probablemente está inflada por contaminación del conjunto de entrenamiento y debe leerse como cota superior; las puntuaciones de AST, bench-v2 y held-out tools no están afectadas según el autor.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 GB de VRAM (pesos) más memoria adicional para la ventana de contexto (el entrenamiento se realizó con seq 1024). En cuantización de 4 bits, la estimación ronda los 1,0-1,5 GB, si bien el autor no publica cifras específicas de inferencia.
- GPU recomendadas: el adaptador se entrenó en una GPU Kaggle T4; para inferencia, cualquier GPU con al menos 4 GB de VRAM debería ser suficiente una vez cargado el modelo base.
- GPU de consumo: sí, cabe en GPUs de consumo como RTX 3060/4060 o superiores; en configuraciones de 4 bits puede ejecutarse incluso en GPU integradas con suficiente memoria compartida.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI son compatibles con el modelo base Qwen2.5-1.5B-Instruct; el adaptador PEFT debe fusionarse previamente o cargarse mediante la librería PEFT/Transformers. La model card no detalla procedimientos de despliegue concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una tabla comparativa de la propia familia SakThai (puntuaciones declaradas por el autor):

| Modelo | Tamano / tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 (flagship) | 3B / pesos completos + GGUF | 86,5 % | 86,0 % | 30,3 % |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B / adaptador LoRA | 65,6 % | 90,6 % | — |
| sakthai-context-1.5b-tools-sft-v6 (este modelo) | 1,5B / adaptador LoRA | 57,8 % | 88,8 % | 31,0 % |
| sakthai-context-0.5b-merged-v8 (edge) | 0,5B / pesos completos | 47,6 % | 84,4 % | — |

Fuera de la familia SakThai no se han proporcionado comparativas con modelos externos en la información disponible.

## Limitaciones y advertencias

- Modelo obsoleto: la propia model card marca este adaptador como deprecado y recomienda sakthai-context-1.5b-tools-sft-v7 en su lugar. No debería usarse en producción sin justificación explícita.
- Posible contaminación de benchmarks: la puntuación de irrelevancia de BFCL (70,42 %) se declara probablemente inflada por coincidencias de nombres de herramientas y prompts con el conjunto de entrenamiento; debe tratarse como cota superior.
- Solo inglés: el modelo declara entrenamiento exclusivamente en inglés; su rendimiento en otros idiomas no está documentado.
- Únicamente adaptador: los pesos son un adaptador LoRA (PEFT) y requieren cargar el modelo base Qwen2.5-1.5B-Instruct para funcionar; no se proporcionan pesos fusionados en este repositorio.
- Riesgo de alucinación en tool calling: el autor señala que la pista near-miss buscaba corregir llamadas inventadas; la puntuación Overall Strict de 31,0 % sugiere que una fracción significativa de invocaciones no cumple estrictamente el esquema esperado.
- Sesgos: no se documentan sesgos específicos; por el tamaño del modelo base y los datos, los sesgos del modelo base Qwen2.5-1.5B-Instruct son aplicables.
- Licencia apache-2.0: permite uso comercial, pero hay que verificar el cumplimiento de la licencia del modelo base Qwen2.5-1.5B-Instruct, que no se especifica en la información disponible.
- Contexto operativo: el entrenamiento se realiza a 1024 tokens de secuencia; el comportamiento del adaptador en contextos muy superiores al de entrenamiento no está demostrado.
- Tamaño del repositorio: 0,1 GB (solo el adaptador); la model card advierte además del estado experimental ("v6 DONE") y de que las métricas no están verificadas externamente.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo recomendado (sucesor): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Tabla de clasificación SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo de la familia: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
