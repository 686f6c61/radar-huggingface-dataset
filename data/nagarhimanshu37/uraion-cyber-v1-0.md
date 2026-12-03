# nagarhimanshu37/Uraion-Cyber-V1.0

## Resumen

Uraion Cyber V1.0 es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 35.951.822.704 parámetros totales, afinado a partir de Qwen/Qwen3.6-35B-A3B por Uraion Labs. Está especializado en seguridad defensiva: dado un fragmento de código, localiza la vulnerabilidad, la confirma ejecutándola en un entorno aislado, genera un parche y verifica que el parche es correcto. También está diseñado para reconocer código sano y no inventar fallos donde no los hay, una capacidad crítica en revisión de seguridad.

El modelo se distribuye con licencia MIT, pesos en safetensors (BF16, 16 shards, ~72 GB) y una colección de builds GGUF para llama.cpp. Su ventana de contexto declarada es de 256k tokens, lo que permite auditar módulos completos o repositorios de tamaño medio en una sola pasada. Está pensado para despliegue autoalojado con vLLM o SGLang.

La relevancia actual radica en que combina tres cosas poco habituales en un mismo checkpoint: razonamiento multi-paso con tool calling (BFCL 92,0), generación de código fuerte (HumanEval 96,3) y un rendimiento medido específicamente en tareas de seguridad ejecutadas, no solo en benchmarks genéricos. El autor declara que supera a su modelo base en tareas de seguridad retenidas (90,2% frente a 79,7%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), afinado sobre Qwen3.6-35B-A3B |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (la nomenclatura 35B-A3B sugiere ~3B activos, sin cifra oficial en la informacion) |
| Longitud de contexto | 256k tokens (segun tags `256k-context` y `long-context`) |
| Tipos de cuantizacion | BF16 y FP8 en safetensors; 41 builds GGUF para llama.cpp |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, ~72 GB), GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen3.6-35B-A3B, que emplea una arquitectura de mezcla de expertos con aproximadamente 36 mil millones de parámetros totales y unos 3 mil millones activos por token (de ahí la denominación A3B). El pipeline declarado es `image-text-to-text` en los tags de Hugging Face, aunque la model card y el `pipeline_tag` principal lo presentan como `text-generation`; no se detalla en la información disponible si se conservan capacidades multimodales tras el afinado.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card describe gates de release propios: el modelo se evalúa sobre tareas de seguridad ejecutadas en sandbox, con suites retenidas y frescas, y se exige que el modelo distinga código vulnerable de código sano. Se menciona soporte de modo de razonamiento con etiquetas think y chain-of-thought, y compatibilidad con tool calling y function calling para episodios de agente multi-paso.

## Capacidades

- Detección y localización de vulnerabilidades en código (pass@1 de 97,4% en localización sobre la suite retenida declarada).
- Confirmación de fallos mediante ejecución en sandbox, no solo análisis estático.
- Generación y verificación de parches (85,3% en la suite retenida).
- Clasificación de código sano como sano, con tasa de verdaderos negativos del 75,4% en retenida y 86,7% en fresca.
- Generación de código general: HumanEval 96,3% pass@1 y HumanEval+ 90,9%.
- Tool calling y function calling: BFCL 92,0% de precisión global.
- Razonamiento multi-paso y comportamiento agéntico: 95,0% en episodios retenidos y 95,5% en frescos.
- Modo de razonamiento con etiquetas think y cadena de pensamiento.
- Seguimiento de instrucciones: 78,6% prompt-level strict y 83,7% instruction-level strict en IFEval.
- Contexto largo de 256k tokens para auditar módulos o repositorios extensos.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Auditoría de código en CI/CD: integrar el modelo en un pipeline que reciba los diffs de un pull request y devuelva hallazgos con localización, confirmación y parche propuesto, usando el contexto de 256k para cubrir módulos completos.
- Triaje de alertas de SAST: enviar los avisos de herramientas estáticas al modelo para que confirme o descarte cada uno ejecutando el caso en sandbox, reduciendo falsos positivos gracias a su tasa de verdaderos negativos del 86,7% en la suite fresca.
- Generación de parches de seguridad: para una vulnerabilidad confirmada, pedir al modelo un parche mínimo y su verificación, aprovechando el 85,3% de acierto declarado en tareas de parcheo.
- Agente de investigación de vulnerabilidades: orquestar el modelo con herramientas de análisis, ejecución y consulta de CVE en episodios multi-paso, apoyándose en su 95% de finalización de episodios agénticos.
- Revisión de código asistida en el IDE: desplegado con vLLM o llama.cpp en infraestructura interna, ofrecer explicaciones de riesgo y sugerencias de reparación sin enviar código propietario a terceros.
- Formación y CTF defensivo: usar el modelo para explicar fallos en retos de seguridad y proponer mitigaciones, con la ventaja de que distingue código sano de vulnerable y no fuerza hallazgos inexistentes.
- DevSecOps autoalojado: servir el modelo en BF16 o FP8 en clúster propio para equipos que no pueden usar APIs externas por requisitos de cumplimiento, con licencia MIT que facilita la integración comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo; no verificados de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| Uraion Held-Out Security Suite (758 items) | pass@1 global | 89,8 (681/758) |
| Uraion Held-Out Security Suite | confirmar fallo | 95,6 (258/270) |
| Uraion Held-Out Security Suite | parchear fallo | 85,3 (180/211) |
| Uraion Held-Out Security Suite | localizar fallo | 97,4 (151/155) |
| Uraion Held-Out Security Suite | codigo sano como sano (tn_rate) | 75,4 (92/122) |
| Uraion Fresh Security Suite (387 items) | pass@1 global | 91,0 (352/387) |
| Uraion Fresh Security Suite | codigo sano como sano (tn_rate) | 86,7 (52/60) |
| Uraion Security Agent Episodes (400) | episodios retenidos | 95,0 (190/200) |
| Uraion Security Agent Episodes | episodios frescos | 95,5 (191/200) |
| BFCL | precision global | 92,0 (368/400) |
| HumanEval | pass@1 | 96,3 (158/164) |
| HumanEval+ | pass@1 | 90,9 (149/164) |
| IFEval | prompt-level strict | 78,6 (425/541) |
| IFEval | instruction-level strict | 83,7 (698/834) |

## Requisitos de hardware

- VRAM estimada en BF16: unos 72 GB de pesos, por lo que se necesitan al menos 80 GB de VRAM para inferencia sin cuantizar con margen para KV cache.
- VRAM estimada en FP8: aproximadamente 36 GB de pesos, viable en una GPU de 48 GB o en dos de 24 GB.
- VRAM estimada en GGUF Q4: en torno a 20-22 GB, apto para GPUs consumer de 24 GB como la RTX 4090.
- GPUs recomendadas: H100 80 GB o A100 80 GB para BF16; L40S 48 GB o dos RTX 4090 para FP8; RTX 4090 o RTX 3090 para cuantizaciones GGUF de 4-5 bits.
- Cabe en GPU consumer: sí, en formato GGUF cuantizado; en BF16 no.
- Opciones de despliegue: vLLM y SGLang (soportados de forma explícita en los tags), llama.cpp y Ollama mediante los builds GGUF publicados, y Transformers para integración directa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion Cyber V1.0 | 35,9B totales (MoE) | 256k | Seguridad defensiva y agentes | MIT | Hugging Face, safetensors y GGUF |
| Qwen3.6-35B-A3B (base) | 35B totales (MoE) | no disponible | Propósito general | no disponible | Hugging Face |
| Alternativas especializadas en seguridad de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor declara comparaciones directas con el modelo base en sus suites: 90,2% frente a 79,7% en tareas de seguridad retenidas, 95,2% frente a 86,8% en episodios de agente y 75,4% frente a 45,1% en reconocimiento de código sano. No se dispone de datos de benchmarks frente a otros modelos especializados en seguridad en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; las suites de seguridad son propias y no estándar.
- El modelo solo declara inglés como idioma soportado, lo que limita su uso en entornos hispanohablantes sin evaluación adicional.
- El pipeline `image-text-to-text` de los tags no está documentado en la model card; no se debe asumir capacidad de visión sin validarla.
- Riesgo de alucinación en la confirmación de vulnerabilidades: la tasa de verdaderos negativos del 75,4% en la suite retenida implica que aproximadamente uno de cada cuatro fragmentos sanos podría clasificarse incorrectamente.
- El modelo está orientado a seguridad defensiva; no se documentan salvaguardas frente a usos ofensivos.
- La ejecución en sandbox es parte del flujo recomendado; desplegarlo sin aislamiento para ejecutar código generado o analizado introduce riesgo operativo.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen y de los datasets de entrenamiento no documentados.
- El tamaño del repo (71,9 GB) y la ventana de 256k implican requisitos de memoria y de gestión de KV cache considerables en producción.
- No se detallan los datos de entrenamiento ni posibles sesgos heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nagarhimanshu37/Uraion-Cyber-V1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GGUF citado en la model card: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0-GGUF
- Preview citado en la model card: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview
- Licencia: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0/blob/main/LICENSE
- Sitio de Uraion Labs: https://uraionlabs.com/
- BFCL: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- HumanEval: https://github.com/openai/human-eval
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
- IFEval: https://github.com/google-research/google-research/tree/master/instruction_following_eval
