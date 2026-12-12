# maternion/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso perteneciente a la serie MiniCPM5, desarrollado por OpenBMB. Con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivo (on-device), es decir, en telefonos y ordenadores personales, manteniendo los datos privados del usuario en local. La version aqui documentada es una cuantizacion GGUF dinamica publicada por el usuario maternion, pensada para su uso con llama.cpp.

El modelo resuelve el problema de desplegar capacidades de agente y razonamiento de nivel competitivo en hardware con recursos limitados. Segun la model card, alcanza 52 tokens/s de decodificacion en un iPhone 18 Pro Max sin restricciones de memoria, y 30 tokens/s con un consumo de unos 3 GB de memoria. Ademas, se presenta como el LLM de mejor rendimiento por debajo de 20B parametros en el indice AA-Index, y reporta un nivel de razonamiento matematico de medalla de oro en competiciones como la CMO 2026 e IMO 2026.

Esta ficha se centra en la distribucion GGUF cuantizada, que ofrece tamanos desde 5,33 GB (2,84 bpw) hasta 15,93 GB (8,50 bpw), con precision mixta por tensor y metricas de divergencia KL y acuerdo top-1 frente al modelo BF16. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.500 millones (A2.5B) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_XL, IQ4_XS, IQ4_NL, Q4_K_M, Q4_K_XL, Q5_K_S, Q5_K_M, Q6_K, Q6_K_XL, Q8_K_XL (precision mixta por tensor) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos dispersa con aproximadamente 15B parametros totales y unos 2,5B activos por token, lo que reduce el coste computacional de inferencia manteniendo una alta densidad de capacidad. La model card menciona que introduce un entrenamiento nativo de prefetch-routing, construido sobre LES 1.0, que mejora la precision de prediccion de expertos en aproximadamente un 11% de media, lo que resulta clave para la velocidad de decodificacion en dispositivo.

El entrenamiento utiliza un conjunto de datos propio de OpenBMB (UltraData), que incluye corpus web (Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3), datos de matematicas y codigo (UltraData-Math, UltraData-Code) y datos de ajuste supervisado y de refuerzo orientados a agentes (UltraData-SFT-2605, UltraData-SFT-Agent-2609, UltraData-RL-2609). La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset. Se referencia el informe tecnico MiniCPM (arXiv:2506.07900) y un segundo paper (arXiv:2602.09003) para mas detalles.

La distribucion GGUF documentada aqui aplica una asignacion de precision mixta por tensor, donde la etiqueta de clase del fichero indica el tamano aproximado pero no los tipos ggml exactos internos. Por ejemplo, el fichero IQ4_NL-5.04bpw no contiene tensores iq4_nl, ya que a 4,5 bpw el tipo q4_k supera a iq4_nl en todos los tensores medidos. La build Q8_K_XL usa bf16 en atencion, expertos compartidos y bloque denso, y q8_0/q6_k en expertos enrutados, con una KLD media inferior a la mitad de un Q8_0 estandar.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la CMO 2026 (123/126) y puntuacion de 32 en autoevaluacion de la IMO 2026 (supera el corte de oro de 29).
- Capacidades de agente de codigo y de trabajo general (work-agent y coding-agent).
- Soporte de tool calling / function calling (etiqueta tool-calling).
- Compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Capacidades multilingues en ingles y chino.
- Orientado a contexto largo (etiqueta long-context; longitud exacta no disponible).
- Inferencia en dispositivo (on-device) y en el borde (edge-ai) con requisitos de memoria reducidos.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse con arneses como Codex o Claude Code para asistir en tareas de programacion directamente en el portatil del desarrollador, manteniendo el codigo y los datos privados sin salir del dispositivo.
- Asistentes personales en movil: con un consumo de unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, permite desplegar un asistente conversacional multi-turno que no envia datos a la nube.
- Razonamiento matematico y tutoria: su nivel de competicion (oro en CMO 2026) lo hace adecuado para resolver problemas matematicos paso a paso y para generar explicaciones didacticas en un entorno educativo.
- Automatizacion de flujos con tool calling: puede orquestar llamadas a funciones y APIs en pipelines de agente multi-paso, por ejemplo para gestionar tareas administrativas o consultas a bases de datos internas.
- Procesamiento de documentos largos: gracias a su orientacion a contexto largo, sirve para resumir y extraer informacion de documentos extensos en local, sin depender de servicios externos.
- Despliegue en el borde (edge): en dispositivos con recursos limitados, las cuantizaciones de menor tamano (IQ2_S de 5,33 GB o IQ3_M de 7,61 GB) permiten ejecutar el modelo en hardware de gama media con llama.cpp.
- Prototipado rapido y evaluacion: la variedad de cuantizaciones con metricas KLD y acuerdo top-1 publicadas facilita elegir el equilibrio tamano/calidad adecuado para cada escenario de produccion.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados cualitativos y de rendimiento, sin tablas numericas completas de benchmarks estandar como MMLU o HumanEval:

| Metrica | Resultado |
|---|---|
| AA-Index | 11 (primero entre modelos < 20B) |
| Comparacion con Qwen3.6-35B-A3B | Supera en capacidad global con menos de la mitad de parametros totales |
| CMO 2026 (final oficial) | 123/126, medalla de oro |
| IMO 2026 (autoevaluacion) | 32 (corte de oro: 29) |
| Decodificacion en iPhone 18 Pro Max (sin limite de memoria) | 52 tokens/s |
| Decodificacion en iPhone 18 Pro Max (~3 GB de memoria) | 30 tokens/s |

Para las cuantizaciones GGUF se publican metricas de divergencia KL media y acuerdo top-1 frente al modelo BF16 sobre wikitext-2 (100 fragmentos, contexto 512):

| Fichero | Tamano (GB) | bpw | KLD |
|---|---:|---:|---:|
| IQ2_S | 5,33 | 2,84 | 0,224746 |
| IQ2_M | 5,94 | 3,17 | 0,153115 |
| IQ3_XXS | 6,56 | 3,50 | 0,096432 |
| IQ3_S | 7,04 | 3,75 | 0,074170 |
| IQ3_M | 7,61 | 4,06 | 0,052397 |
| Q3_K_XL | 8,12 | 4,33 | 0,036510 |
| IQ4_XS | 8,63 | 4,60 | 0,027499 |
| IQ4_NL | 9,45 | 5,04 | 0,019198 |
| Q4_K_M | 9,95 | 5,31 | 0,015724 |
| Q4_K_XL | 10,53 | 5,62 | 0,012513 |
| Q5_K_S | 11,25 | 6,00 | 0,009387 |
| Q5_K_M | 11,69 | 6,24 | 0,008361 |
| Q6_K | 12,36 | 6,59 | 0,006854 |
| Q6_K_XL | 13,16 | 7,02 | 0,005023 |
| Q8_K_XL | 15,93 | 8,50 | 0,003188 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,33 GB (IQ2_S) y 15,93 GB (Q8_K_XL) para los pesos; anadir memoria para el contexto KV. La model card indica unos 3 GB de memoria en un escenario concreto de iPhone 18 Pro Max, lo que sugiere un consumo adicional contenido.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, las cuantizaciones pequenas (IQ2_S a IQ3_M, 5,33-7,61 GB) caben en GPUs de consumo de 8-12 GB; las grandes (Q6_K_XL, Q8_K_XL, 13,16-15,93 GB) requieren 16-24 GB o mas.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion; las de menor tamano encajan en tarjetas de 8 GB, y las de mayor calidad en 16-24 GB (por ejemplo, RTX 4090).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extension los runners compatibles como Ollama o servidores basados en llama.cpp. El modelo base admite otros motores (vLLM, TGI) en formato safetensors, aunque no se detalla en la informacion disponible.
- Latencia y throughput estimados: 52 tokens/s y 30 tokens/s en iPhone 18 Pro Max segun la model card; no se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | ~15B | ~2,5B | no disponible | Apache 2.0 | Objeto de esta ficha; primero en AA-Index < 20B |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun la model card |
| Otros modelos < 20B | no disponible | no disponible | no disponible | no disponible | MiniCPM5 lidera el AA-Index en esta categoria |

La informacion disponible solo permite una comparacion directa y cualitativa con Qwen3.6-35B-A3B. No se dispone de datos para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y podria ser limitado.
- Longitud de contexto: aunque se etiqueta como long-context, no se especifica la ventana exacta, lo que impide planificar su uso en escenarios de contexto muy largo.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de veracidad; como todo LLM, es susceptible de generar informacion incorrecta.
- Sesgos: no se detallan sesgos conocidos ni procesos de mitigacion en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (UltraData) si se requiere un analisis legal exhaustivo.
- Cuantizaciones: las de muy baja precision (IQ2_S, IQ2_M) presentan una KLD alta (0,22 y 0,15) y pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Compatibilidad: la distribucion GGUF esta pensada para llama.cpp; el rendimiento en otros motores no esta garantizado.
- Datos de benchmarks: la model card no publica resultados en benchmarks estandar, lo que dificulta la comparacion objetiva con otros modelos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/maternion/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe tecnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Paper adicional: https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
