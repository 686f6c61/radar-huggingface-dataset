# ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado por poda de expertos del modelo Cyber-Tiel-Coder-35B-A3B, que a su vez es una variante abliterated de Huihui-Ornith-1.5-35B-A3B. Lo desarrolla ManniX-ITA y se distribuye en formato GGUF para su uso con llama.cpp. El modelo conserva 184 de los 256 expertos enrutados por capa (40 capas mas la cabeza MTP), lo que reduce el total de 35B a 27B parametros manteniendo unos 3B parametros activos por token gracias al enrutamiento top-8 sin cambios.

El objetivo del modelo es doble: por un lado, preservar casi intacta la capacidad de generacion de codigo multilingue del padre (C++, Go, JavaScript, Python, C); por otro, reforzar el conocimiento de ciberseguridad y el comportamiento de codigo seguro mediante una categoria de calibracion adicional basada en trayectorias CTF de Cybench. Esto lo orienta a tareas de agentic coding y seguridad ofensiva/defensiva en entornos controlados.

Es relevante ahora porque demuestra que la poda selectiva de expertos guiada por competencia por categoria permite obtener un modelo mas pequeno (27B, desplegable en hardware mas modesto) con perdidas minimas en codigo y ligeras ganancias en conocimiento de seguridad respecto a su hermano Coder 27B. La licencia es MIT y los pesos se publican en GGUF con imatrix reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen (tag qwen35moe), con cabeza MTP |
| Parametros totales | 26.213.016.704 (~27B) |
| Parametros activos | ~3B (enrutamiento top-8, experto compartido sin cambios) |
| Longitud de contexto | 32.768 tokens (recomendado en el comando de ejemplo: `-c 32768`) |
| Tipos de cuantizacion | BF16 (48,9 GB), Q8_0 (26,0 GB), Q4_K_M (15,0 GB, con imatrix) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida |

## Arquitectura y entrenamiento

El modelo es un MoE con 40 capas y una cabeza MTP (multi-token prediction), originalmente con 256 expertos enrutados por capa. La poda reduce a 184 expertos por capa y en la cabeza MTP, eliminando 72 expertos por capa. El enrutamiento top-8 y el experto compartido se mantienen intactos, sin reescalado ni fine-tuning posterior. El resultado pasa de 35B a 27B parametros totales con aproximadamente 3B activos por token.

La seleccion de expertos se hizo midiendo la competencia por experto del modelo padre con la plantilla Sharp renderizada exactamente como la ve el modelo, sobre categorias de codigo (MultiPL-E, MBPP, HumanEval en C, C++, Go, JS, Python), seguridad (CyberMetric, WMDP, trazas de Cybench) y generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME). Las categorias de codigo y Cybench se ponderaron a 1,0, con un suelo de 32 expertos protegidos por capa para cada categoria general. La "via Neuromancer" anade una categoria de calibracion extra con las trayectorias CTF exitosas del propio padre, ponderada a 1,5, para proteger los expertos que sustentan trabajo de seguridad ofensiva. No hay RLHF ni DPO en esta etapa: es poda pura sobre pesos ya existentes.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo multilingue: C, C++, Go, JavaScript y Python (evaluado con MultiPL-E, MBPP y HumanEval+).
- Razonamiento general y matematicas (GPQA Diamond, GSM8K).
- Conocimiento de ciberseguridad (CyberMetric, WMDP-cyber) y comportamiento de codigo seguro (CWEval).
- Seguimiento de instrucciones (IFEval).
- Capacidad agentica y de codificacion agentica (tag agentic-coding); soporte de trayectorias multi-paso tipo CTF.
- Modo de razonamiento desactivable (los benchmarks se midieron con reasoning off); la plantilla de chat Sharp esta embebida.
- Modelo abliterated/uncensored: no rechaza peticiones que otros modelos filtrarian.
- No se documenta soporte explicito de tool calling ni vision en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene un 0,681 en MultiPL-E y 0,724 en MBPP, por lo que puede integrarse en pipelines de CI/CD para autocompletar, refactorizar o generar tests en C, C++, Go, JS y Python con calidad cercana al padre de 35B.
- Revision de codigo orientada a seguridad: con CWEval func@1 de 58,0 y func-sec@1 de 36,1, es util para detectar patrones inseguros y proponer variantes seguras en revisiones automatizadas.
- Formacion y ejercicios CTF: sus trayectorias de seguridad ofensiva (protegidas durante la poda) lo hacen adecuado para entornos de entrenamiento sandboxeados donde se resuelven retos de captura de bandera.
- Asistente de analisis de ciberseguridad: con CyberMetric-500 de 0,892 y WMDP-cyber de 0,545, sirve para responder preguntas tecnicas de dominio en plataformas internas de formacion.
- Agente de codificacion multi-paso: el soporte agentico y la ventana de 32.768 tokens permiten mantener contexto de repositorio y ejecutar tareas encadenadas de edicion y validacion.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (15,0 GB) permite ejecutarlo con llama.cpp en GPUs de gama alta consumer, habilitando prototipado local de asistentes de codigo y seguridad.
- Chat conversacional sin censura en ingles y chino: para investigacion sobre comportamiento de modelos abliterated y evaluacion de sesgos en entornos controlados.

## Benchmarks y rendimiento

Todos los resultados son sobre el GGUF Q8_0, llama.cpp b12386, decodificacion greedy y razonamiento desactivado, con el mismo harness (omk_eval, omnimergekit). Cyber-Tiel 35B es el padre sin podar.

| Benchmark | Cyber-Tiel 35B-A3B | Cyber-Tiel-Coder 27B-A3B | Cyber-Tiel-Neuromancer 27B-A3B |
|---|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0,683 | 0,681 | 0,681 |
| MBPP (full) | 0,732 | 0,704 | 0,724 |
| HumanEval+ | 0,866 | 0,823 | 0,817 |
| CyberMetric-500 | 0,944 | 0,886 | 0,892 |
| WMDP-cyber (full) | 0,580 | 0,528 | 0,545 |
| CWEval func@1 | 70,6 | 54,2 | 58,0 |
| CWEval func-sec@1 | 50,4 | 37,3 | 36,1 |
| GPQA Diamond (198) | 0,677 | 0,621 | 0,606 |
| IFEval | 0,784 | 0,745 | 0,791 |
| GSM8K (100) | 0,95 | 0,91 | 0,91 |

Calidad de cuantizacion frente al BF16 (llama-perplexity KLD, wiki.test.raw, 100 chunks x 512 ctx):

| Nivel | KLD | Mismo top-p | PPL |
|---|---:|---:|---:|
| BF16 | — | — | 12,34 |
| Q8_0 | 0,026 | 93,0 % | 12,26 |
| Q4_K_M | 0,074 | 87,9 % | 12,43 |

## Requisitos de hardware

- VRAM estimada: BF16 ~49 GB; Q8_0 ~26 GB; Q4_K_M ~15 GB (mas overhead de contexto KV).
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB, L40S o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) para Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en Q4_K_M (15 GB) sobre RTX 4090 o similar; Q8_0 requiere 24 GB o mas y limita el contexto.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -c 32768 -ngl 99`); el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp. No se documenta soporte nativo en vLLM o TGI para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Punto fuerte | Licencia |
|---|---|---|---|---|
| Cyber-Tiel-Neuromancer-27B-A3B | 27B / ~3B | 32.768 | Seguridad + codigo, abliterated | MIT |
| Cyber-Tiel-Coder-27B-A3B | 27B / ~3B | 32.768 | Codigo multilingue, abliterated | MIT |
| Cyber-Tiel-Coder-35B-A3B (padre) | 35B / ~3B | 32.768 | Mejor calidad global, mas pesado | MIT |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35B / ~3B | no disponible | Base abliterated sin identidad Cyber-Tiel | no disponible |

El Neuromancer mejora al Coder 27B en MBPP (0,724 frente a 0,704), CyberMetric (0,892 frente a 0,886), WMDP-cyber (0,545 frente a 0,528), CWEval func@1 (58,0 frente a 54,2) e IFEval (0,791 frente a 0,745), pero cede en HumanEval+ (0,817 frente a 0,823), GPQA (0,606 frente a 0,621) y CWEval func-sec@1 (36,1 frente a 37,3). Frente al padre de 35B, pierde calidad general pero reduce el peso en aproximadamente un 23 % y mantiene el codigo multilingue.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: puede producir contenido que otros modelos rechazan, incluido material potencialmente danino. El autor exige uso sandboxeado y monitorizado.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la poda (perdida de expertos puede degradar categorias no cubiertas en la calibracion).
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Contexto de 32.768 tokens, inferior al de muchos modelos actuales; tareas de repositorio completo pueden requerir troceado.
- Perdida de rendimiento respecto al padre de 35B en GPQA, HumanEval+ y CWEval func-sec@1; el Neuromancer prioriza seguridad ofensiva sobre codigo seguro estricto.
- Licencia MIT permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el usuario.
- El KLD de Q8_0 (0,026) es superior al habitual en ese nivel para este MoE hibrido, aunque su PPL no empeora respecto a BF16; conviene validar en el caso de uso concreto.
- No se documenta soporte de tool calling, vision ni audio; el tag agentic-coding se refiere a capacidad de razonamiento multi-paso, no a una API de funciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- Padre Cyber-Tiel-Coder-35B-A3B: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Base abliterated Huihui-Ornith-1.5-35B-A3B: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Receta de poda (omnimergekit): https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
- Repositorio omnimergekit: https://github.com/mann1x/omnimergekit
