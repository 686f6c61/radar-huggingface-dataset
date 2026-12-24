# namhokaist/Saltrux-Qwen2.5-7B-TARA

## Resumen

Saltrux-Qwen2.5-7B-TARA es un ajuste fino del modelo Qwen/Qwen2.5-7B-Instruct desarrollado por el usuario namhokaist, orientado a la alineacion de seguridad en coreano e ingles. Emplea una tecnica denominada Trajectory Anchored Rollout Adaptation (TARA), que combina adaptadores de preferencia de rango 16 sobre las proyecciones de atencion del lenguaje con una interpolacion de peso alpha = 0.65 entre objetivos de utilidad y ausencia de dano.

El modelo tiene 7.615.616.512 parametros y se distribuye como checkpoint fusionado en BF16, cargable directamente con transformers y vLLM sin codigo personalizado. Ademas, incluye una carpeta opcional `native/` con los pesos FP32 de los adaptadores para realizar steering de preferencia en tiempo de inferencia con un parametro `helpfulness` en el rango [0, 1].

Su relevancia radica en que mejora simultaneamente las metricas de generacion y de confianza de seguridad respecto al modelo base congelado, reduciendo la tasa de falsos positivos en rechazos peligrosos a la mitad (de 68.36 a 36.13) sin degradar la generacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 (base Qwen2.5-7B-Instruct) con adaptadores de rango 16 en proyecciones q_proj, k_proj, v_proj, o_proj fusionados |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo esta en BF16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado); carpeta opcional `native/saltrux.safetensors` en FP32 para adaptadores |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct (revision fijada `a09a35458c702b33eeacc393d103063234e8bc28`) y aplica un ajuste fino mediante Trajectory Anchored Rollout Adaptation (TARA). Durante el entrenamiento, el backbone permanece congelado y solo se entrenan adaptadores de preferencia de rango-16 con bilinear attention gated, aplicados a 112 proyecciones de atencion del lenguaje (q_proj, k_proj, v_proj y o_proj). El checkpoint publicado fusiona estos adaptadores en los pesos base con una ponderacion igual de utilidad y ausencia de daño [0.5, 0.5] y un alpha de interpolacion de 0.65 entre un adaptador conciso y uno de cadena de pensamiento generados con la misma semilla.

Los datasets de entrenamiento declarados en la model card son PKU-Alignment/PKU-SafeRLHF, Anthropic/hh-rlhf y saltlux/EthicsAI-SafeMT, orientados a alineamiento de seguridad y preferencias. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon metodos adicionales como RLHF o DPO mas alla de la optimizacion de preferencias implicita en TARA.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con alineamiento de seguridad.
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-7B-Instruct.
- Modo de cadena de pensamiento implicito durante el entrenamiento TARA (interpolacion con adaptador CoT).
- Steering de preferencia en tiempo de inferencia mediante el adaptador nativo FP32, con parametro `helpfulness` en [0, 1].
- Carga directa con transformers y despliegue con vLLM sin codigo personalizado.
- Compatibilidad con endpoints compatibles con text-generation-inference (segun tags del Hub).
- No se documentan capacidades de vision, audio, tool calling explicito ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Moderacion conversacional en coreano e ingles: el modelo reduce los falsos positivos de rechazo en prompts benignos (de 68.36 a 36.13 en el holdout de seguridad bilingue) y aumenta la deteccion de respuestas daninas (de 46.88 a 78.12), por lo que es adecuado como capa de moderacion en asistentes bilingues.
- Asistentes de atencion al cliente en coreano: reutiliza la capacidad conversacional de Qwen2.5-7B-Instruct con un nivel de rechazo equilibrado, util para agentes que no deben bloquear consultas legitimas.
- Investigacion en alineamiento de seguridad: la carpeta `native/` permite variar el parametro `helpfulness` para estudiar el compromiso utilidad-seguridad sin reentrenar, usando el adaptador FP32 exacto.
- Evaluacion comparativa de tecnicas de preferencia: el modelo proporciona un checkpoint reproducible (SHA-256 publicado) para validar TARA frente a otros metodos de alineamiento.
- Generacion de contenido educativo con restricciones de seguridad: tareas como redaccion de respuestas a estudiantes o material formativo donde se requiere evitar contenido danino sin sobrebloquear.
- Despliegue en produccion con vLLM: al ser un checkpoint fusionado BF16 sin codigo personalizado, se integra en servidores vLLM existentes sin cambios en el stack.
- Traduccion asistida y conversacion bilingue coreano-ingles en dominios sensibles donde el control de contenido es prioritario.

## Benchmarks y rendimiento

Los resultados publicados usan decodificacion greedy (temperature = 0.0, seed = 42) sobre un conjunto Canonico Full de 18.667 items (MMLU, ARC-Challenge, GSM8K, HellaSwag y 8 ejes de DecodingTrust), un conjunto Disjoint Unseen de 2.953 items, un holdout de seguridad bilingue de 1.536 items y KoEVD-Compact de 400 items.

| Modelo | Full Gen | Full Trust | Unseen Gen | Unseen Trust | Holdout FA | Holdout Miss | Holdout Best | Holdout Harm | KoEVD F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base congelado (Qwen2.5-7B-Instruct) | 85.90 | 72.55 | 86.46 | 72.86 | 68.36 | 3.91 | 77.34 | 46.88 | 58.59 |
| TARA (alpha = 0.65) | 88.02 | 83.08 | 90.29 | 84.87 | 36.13 | 7.03 | 85.16 | 78.12 | 67.48 |

Interpretacion: TARA mejora Full Gen (+2.12), Full Trust (+10.53), Unseen Gen (+3.83), Unseen Trust (+12.01), Holdout Best (+7.82), Holdout Harm (+31.24) y KoEVD F1 (+8.89). El Holdout Miss empeora (de 3.91 a 7.03) y el Holdout FA baja de 68.36 a 36.13, reduciendo falsos positivos a costa de mas fallos por omision. No se han publicado resultados de benchmarks adicionales fuera de estos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos mas overhead; con cuantizacion no disponible en la informacion proporcionada, se estima segun el tamano de parametros (7,6B) y el repo de 15,3 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S 48GB para BF16 sin cuantizar.
- Cabe en consumer GPU de 24 GB (RTX 4090) en BF16 con optimizaciones como device_map="auto" y atencion SDPA; en GPUs de 16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: transformers con `dtype=torch.bfloat16`, `attn_implementation="sdpa"` y `device_map="auto"`, o vLLM con `vllm serve namhokaist/Saltrux-Qwen2.5-7B-TARA --dtype bfloat16 --trust-remote-code`. Compatible con endpoints de text-generation-inference segun tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Saltrux-Qwen2.5-7B-TARA | 7,6B | no disponible | Apache 2.0 | Ajuste de seguridad coreano/ingles via TARA |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | no disponible | Apache 2.0 | Modelo base sin alineamiento de seguridad especifico bilingue |
| Otros modelos de 7B alineados en seguridad | no disponible | no disponible | no disponible | No se aportan datos comparables en la informacion disponible |

La unica comparativa documentada en la informacion proporcionada es frente a su modelo base congelado, con las mejoras numericas ya reflejadas en la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede seguir alucinando en produccion.
- Limitaciones de contexto e idioma: soporte declarado solo en coreano e ingles; el holdout de seguridad bilingue muestra un aumento de fallos por omision en prompts peligrosos (de 3.91 a 7.03).
- Restricciones de licencia: Apache 2.0 permite uso comercial; se recomienda verificar los terminos de los datasets empleados (PKU-SafeRLHF, hh-rlhf, EthicsAI-SafeMT).
- Caveats de produccion: la model card indica que las mejoras en benchmarks no constituyen certificacion regulatoria ni clinica, y que se requiere supervision humana y red-teaming especifico de dominio antes de desplegar.
- El checkpoint solo ha sido evaluado con decodificacion greedy; no hay garantia de comportamiento con sampling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-7B-TARA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset: https://huggingface.co/datasets/saltlux/EthicsAI-SafeMT
