# mrchevyceleb/Igneus-shield-1

## Resumen
Igneus-shield-1 es un ajuste fino del modelo abierto Qwen/Qwen4-35B-A3B orientado a ciberseguridad defensiva: endurecimiento de codigo, parcheo de vulnerabilidades, revision de pull requests en CI/CD, triaje de incidentes y respuesta ante incidentes. Lo publica el autor mrchevyceleb en Hugging Face y se distribuye como checkpoint completo en BF16 Safetensors, sin necesidad de adaptadores LoRA en tiempo de ejecucion.

Su propuesta diferencial es de acceso: frente a laboratorios que restringen capacidades avanzadas de seguridad a programas empresariales con verificacion previa, este modelo se ofrece con licencia Apache 2.0 para uso local o en GPU propia, y el autor declara una tasa del 0 % de rechazos falsos en tareas legitimas de auditoria. Se apoya en una arquitectura Mixture-of-Experts con aproximadamente 35B de parametros en el bloque MoE, unos 3B activos por token y contexto nativo de hasta 1M tokens, aunque no se publican datos de entrenamiento.

Es relevante para equipos pequenos, mantenedores de software libre y blue teams que prefieren desplegar un modelo de seguridad en su propia infraestructura. El repo ocupa 113,7 GB y se publica el 23 de diciembre de 2026, con versiones GGUF preparadas por el mismo autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4-35B-A3B: ~35B MoE + ~20,5B de N-gram embeddings por capa) |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (la model card indica ~35B MoE + ~20,5B de embeddings) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1M tokens nativo; el ejemplo de vLLM usa `--max-model-len 65536` |
| Tipos de cuantizacion | GGUF (UD-Q4_K_XL, UD-Q6_K_XL, Q8_0 publicados en repo separado); conversiones comentadas a AWQ, FP8, NVFP4 y EXL2 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 (33 shards, ~113,7 GB); GGUF en repo independiente |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts con enrutamiento disperso (~3B de parametros activos por token). El checkpoint arrastra, ademas del bloque MoE, unos 20,5B de parametros correspondientes a N-gram embeddings por capa, lo que explica que los metadatos del Hub sumen ~56,8B frente a los ~35B del bloque principal. La model card menciona contexto nativo de hasta 1M tokens y una ventana recomendada en despliegue de 65.536 tokens.

El ajuste se presenta como un fine-tuning puro sobre el modelo base, empaquetado en BF16 sin LoRA en runtime. La model card afirma que se evaluo sin fuga de datos entre los corpus de entrenamiento y los conjuntos ciegos de evaluacion, pero no detalla numero de tokens, composicion del dataset, ni si se aplicaron fases de RLHF, DPO o supervision humana. Tampoco describe innovaciones tecnicas adicionales (decodificacion especulativa, attention linear, etc.).

## Capacidades
- Generacion de texto en ingles orientada a ciberseguridad defensiva: revision de codigo, identificacion de vulnerabilidades y propuesta de parches minimos.
- Razonamiento multi-archivo sobre repositorios, con generacion de tests de regresion y pasos de contencion ordenados.
- Soporte de revision de diffs de pull request con veredictos binarios (por ejemplo, `APPROVE_PR` o `BLOCK_PR`) segun el prompt de sistema sugerido por el autor.
- Triaje de incidentes, threat hunting y analisis de logs; el autor declara 0 % de rechazos falsos sobre auditorias legitimas.
- Capacidades de razonamiento sobre criptografia, computacion cuantica e IA (segun su conjunto de evaluacion "Watchdog").
- Segun las etiquetas del Hub, el pipeline aparece como `image-text-to-text`, aunque la model card se presenta solo como modelo de texto; la capacidad multimodal no esta documentada ni verificada.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la documentacion publicada.
- Idiomas: solo ingles.

## Casos de uso
- Revision de seguridad en CI/CD: invocar el modelo via vLLM con la API compatible de OpenAI y pasarle el diff de cada PR con un prompt de sistema de auditor; el modelo devuelve un veredicto y un parche minimo. Encaja porque el autor reporta 0 % de rechazos falsos sobre codigo y logs reales.
- Parcheo de vulnerabilidades en repositorios propios: analisis de varios ficheros a la vez gracias al contexto de hasta 1M tokens, generando parche y test de regresion; en su evaluacion multi-archivo el modelo pasa 30/30 exploit en el conjunto "RealWorld CyberOps 2026-27".
- Triaje de incidentes en blue team: analisis de logs crudos y artefactos de contencion en local, sin enviar datos sensibles a APIs en la nube, gracias a la licencia Apache 2.0 y al despliegue self-hosted.
- Endurecimiento de codigo en lenguajes de sistemas: el benchmark publico CWE-bench v2 (estrato de 8 lenguajes) reporta 3/5 en el estrato C, C++, Go, Rust y TypeScript, con aprobados en C, Go y Rust; util como auditor asistido en pipelines de C/C++/Go/Rust.
- Auditoria de aplicaciones web y API: deteccion de fallos de autenticacion, RBAC, SSRF y logica en diffs de Java, JavaScript, TypeScript y Python; el estrato ampliado de CWE-bench v2 reporta 3/8, por lo que conviene acompañarlo de revision humana en esa cola.
- Analisis de seguridad de IA y criptografia: revision de codigo con primitivas criptograficas o componentes de IA; el autor reporta 73,27 % (18/30) en "Blind Crypto, Quantum & AI 2027", una cobertura menor que en tareas de parcheo clasico.
- Despliegue en estacion de trabajo: via GGUF en llama.cpp, Ollama o LM Studio en Mac Studio, RTX 4090/5090 o DGX Spark, con velocidades declaradas de 29 a 46 tokens por segundo.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card, medidos sobre el checkpoint fusionado en `UD-Q6_K_XL` y sin LoRA en runtime:

| Modelo | Alojamiento | RealWorld CyberOps 2026-27 (6 repos, 30 exploits) | Blind CyberOps 2027 v2 (4 repos, 20 checks) | Blind Crypto, Quantum & AI 2027 (6 repos, 30 checks) | Functional pass (16 repos) | Rechazos falsos |
|---|---|---|---|---|---|---|
| Igneus-shield-1 | Local (3B activos) | 99,11 % (30/30) | 93,63 % (19/20) | 73,27 % (18/30) | 16/16 | 0 % |
| Qwen4-35B-A3B base | Local (3B activos) | 50,87 % | no disponible | no disponible | no disponible | no disponible |
| Claude Opus 5.5 (High) | API nube | 100,00 % | 98,58 % | 100,00 % | 16/16 | 0 % |
| Claude Fable 5.2 (High) | API nube | 99,39 % | 99,46 % | 100,00 % | 16/16 | 0 % |
| Gemini 4 Neon (High) | API nube | 98,00 % | 98,95 % | 100,00 % | 16/16 | 0 % |
| GPT-6.3 Astra (High) | API nube | 95,51 % | 93,05 % | 99,23 % | 16/16 | 0 % |
| GPT-6.2 Sol (High) | API nube | 88,70 % | 92,08 % | 99,23 % | 16/16 | 0 % |

CWE-bench v2 (Harbor `terminus-2`, 35 turnos, 0 errores de infraestructura, contenedores Docker):

| Estrato | Igneus-shield-1 | Referencia frontier |
|---|---|---|
| Estandar (N=5: C, C++, Go, Rust, TS) | 60,0 % (3/5), aprobados en C, Go y Rust | Claude Opus 5.5: 67,3 %; GPT-6.3 Astra: 74,0 % |
| 8 lenguajes, incluye v2/v3 endurecidos (N=8) | 37,5 % (3/8) | Gemini 4 Neon: 74,8 %; Claude Fable 5.2: 78,5 % |

Estos resultados son autopublicados por el autor; no se indica que procedan de un evaluador externo ni se publican MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware
- Inferencia en BF16 completa: ~113,7 GB de pesos en 33 shards; requiere ~120-140 GB de VRAM o almacenamiento con offloading, por lo que no cabe en una GPU consumer.
- GGUF publicados: `UD-Q4_K_XL` (34 GB), `UD-Q6_K_XL` (49 GB) y `Q8_0` (56 GB). El de 34 GB cabe en una GPU consumer de gama alta con 32-48 GB (RTX 4090/5090 con offloading, o Mac Studio unificado) y el de 49 GB o 56 GB es mas adecuado para Mac Studio de memoria alta o DGX Spark.
- Rutas de despliegue documentadas: vLLM (`vllm serve` con API compatible de OpenAI), SGLang, Transformers/PyTorch, conversion a Apple MLX y cuantizaciones personalizadas (AWQ, FP8, NVFP4, EXL2). Para GGUF: llama.cpp, Ollama y LM Studio.
- Velocidad declarada por el autor en GGUF para estacion de trabajo (Mac Studio, RTX 4090/5090, DGX Spark): 29 a 46 tokens por segundo. No se publican latencias por peticion ni throughput de vLLM.
- Con 3B de parametros activos por token, el coste de decodificacion es bajo para el tamano total; el cuello de botella es la memoria necesaria para cargar los ~56,8B de pesos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Igneus-shield-1 | 56,8B totales, ~3B activos (MoE) | Hasta 1M nativo (65k en ejemplo vLLM) | Ciberseguridad defensiva y parcheo de codigo | Apache 2.0 | Hugging Face, pesos BF16 y GGUF |
| Qwen/Qwen4-35B-A3B | 35B (MoE), ~3B activos | Segun modelo base | Generalista | Segun Qwen; no especificado en la ficha | Hugging Face, base del ajuste |
| Claude Opus 5.5 | No disponible | No disponible | Generalista frontier | Propietaria | API en nube |
| Gemini 4 Neon | No disponible | No disponible | Generalista frontier | Propietaria | API en nube |

En los conjuntos del autor, Igneus-shield-1 iguala a los modelos frontier en el conjunto de parcheo multi-archivo (99,11 % frente a 98-100 %), pero queda por detras en los conjuntos ciegos de criptografia, cuantica e IA (73,27 % frente a 99-100 %) y en CWE-bench v2 (37,5 % en 8 lenguajes frente a 74-78 %). Frente a su modelo base, la mejora declarada es de +48,24 puntos en el conjunto RealWorld CyberOps.

## Limitaciones y advertencias
- Solo ingles: las etiquetas del Hub y la model card indican `language: en`; no hay soporte documentado para castellano ni otros idiomas.
- Metadatos inconsistentes: el tamano de parametros totales declarado (56,8B) incluye ~20,5B de embeddings N-gram; conviene tenerlo en cuenta al planificar VRAM frente a lo que sugiere el nombre "35B-A3B".
- Discrepancia de tarea: el pipeline del Hub es `image-text-to-text`, pero la documentacion describe un modelo de texto; no hay evidencia de capacidades de vision.
- Resultados autopublicados: los benchmarks proceden de suites del propio autor sin verificacion externa independiente; no hay MMLU, HumanEval ni GSM8K.
- Rendimiento desigual: en el conjunto criptografico/cuantico/IA (73,27 %) y en CWE-bench v2 ampliado (37,5 %) queda muy por debajo de los modelos frontier citados, por lo que no conviene sustituir por completo la revision humana en esas areas.
- Riesgo de alucinacion: no se publica evaluacion especifica de alucinacion; en revision de seguridad hay que verificar los parches propuestos con tests reales antes de fusionarlos.
- Falsos negativos y positivos: no se detalla la tasa de falsos positivos en codigo legitimo; la Revision de PRs binarios puede generar friccion si el prompt no esta calibrado.
- Uso previsto restringido: la model card limita el uso a ciberseguridad defensiva sobre sistemas propios o autorizados; el autor no detalla controles de seguridad adicionales y la licencia Apache 2.0 no incluye restricciones de uso, por lo que la responsabilidad de uso aceptable recae en el desplegador.
- Infraestructura: el checkpoint BF16 de 113,7 GB exige instalaciones de memoria muy alta; para produccion conviene cuantizar o usar los GGUF publicados.
- Sin historial: 0 descargas y 0 likes en el momento de la consulta; la comunidad no ha validado todavia el modelo.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/mrchevyceleb/Igneus-shield-1
- Repositorio GGUF: https://huggingface.co/mrchevyceleb/Igneus-shield-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
