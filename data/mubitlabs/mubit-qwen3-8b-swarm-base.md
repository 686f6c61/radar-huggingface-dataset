# MubitLabs/Mubit-Qwen3-8B-Swarm-Base

## Resumen

Mubit-Qwen3-8B-Swarm-Base es un checkpoint de 8B parámetros desarrollado por MubitLabs mediante fine-tuning sobre Qwen/Qwen3-8B, orientado a despliegues de enjambre multiagente de alta densidad. El modelo está diseñado para coordinar entre 100 y 1.000+ agentes especialistas en una sola GPU, manteniendo una disciplina estricta de protocolo JSON entre agentes y precisión en auditoría de seguridad de código. Su propuesta central es reducir drásticamente la longitud de los system prompts (de 1.377 a 78 tokens, un -94,3%) y acelerar el prefill en lotes grandes (69,2x con B=64) sin sacrificar capacidades generales.

El checkpoint se distribuye como pesos estándar en safetensors (5 shards, 16,4 GB), sin adaptadores, ficheros de modelado personalizados ni hooks de runtime, lo que simplifica su integración con transformers y vLLM. La arquitectura subyacente es la de Qwen3-8B (transformer denso), y el modelo hereda la licencia Apache 2.0 del modelo base.

Su relevancia actual radica en el creciente interés por sistemas multiagente donde el coste de los prompts de coordinación y la latencia de prefill dominan el presupuesto computacional; este checkpoint ataca directamente ambos cuellos de botella y reporta retención completa (6/6) en suites de capacidad general con una divergencia KL mínima respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 16,38 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8B parámetros, y se presenta como un fine-tuning que preserva la arquitectura y los ficheros de modelado originales (no requiere `trust_remote_code`). El entrenamiento se orienta a dos objetivos declarados: disciplina de protocolo JSON entre agentes (99,97% de JSON estricto en la evaluación reportada) y precisión en auditoría colectiva de seguridad de código (93,8% de accuracy colectiva con 100% de precisión). La model card menciona retención de capacidades generales ("zero-forgetting") medida mediante divergencia KL frente al modelo base (0,00201 mediana / 0,00323 p95) y seis suites de retención.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones arquitectónicas propias más allá del ajuste de comportamiento; las ganancias de prefill (69,2x en B=64) y la reducción de KV cache (13,1x) se atribuyen al comportamiento aprendido con prompts compactos, no a cambios en el mecanismo de atención.

## Capacidades

- Generación de texto y razonamiento general, con retención reportada del 100% en MMLU/GPQA, Coding, IFEval, CUAD y Safety según la model card.
- Salida estructurada estricta en JSON (99,97% de cumplimiento estricto en la evaluación reportada), adecuada para protocolos entre agentes.
- Coordinación multiagente tipo enjambre: soporta despliegues de 100 a 1.000+ agentes especialistas sobre una sola GPU según el autor.
- Auditoría de seguridad de código en modo colectivo (93,8% de accuracy agregada, 100% de precisión).
- Prompts de sistema compactos: el modelo opera con system prompts de 78 tokens donde el base requería 1.377.
- Capacidades multilingües: no disponible (no se detallan idiomas).
- Tool calling / function calling: no disponible explícitamente en la model card; la disciplina JSON sugiere compatibilidad, pero no se confirma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Orquestación de enjambres de agentes en producción: el modelo permite desplegar 100-1.000+ agentes especialistas en una sola H100 con prompts de coordinación de 78 tokens, reduciendo el coste por ejecución (el autor reporta 0,29 USD por 10.000 llamadas).
- Auditoría de seguridad de código a escala: se usaría como agregador o auditor en pipelines que analizan fragmentos de código con múltiples agentes, aprovechando su precisión del 100% en la evaluación reportada.
- Protocolos entre agentes con JSON estricto: encaja en sistemas donde los mensajes inter-agente deben parsearse sin tolerancia a errores (99,97% de JSON estricto), como buses de mensajes o planificadores jerárquicos.
- Sustitución de prompts de sistema largos: en despliegues existentes sobre Qwen3-8B, permite recortar el prompt de coordinación de 1.377 a 78 tokens, liberando ventana de contexto y reduciendo latencia de prefill.
- Evaluación de código en CI/CD: integrable vía vLLM como servicio de revisión de seguridad en pipelines, con throughput reportado de 5.469,4 tok/s en B=128 sobre H100.
- Investigación en sistemas multiagente: sirve como checkpoint base para experimentos de coordinación colectiva, dado que no requiere adaptadores ni código remoto y mantiene capacidades generales (6/6 retención).
- Prototipado de asistentes conversacionales con contexto largo: su ventana de 32.768 tokens permite conversaciones multi-turno extensas en aplicaciones de atención al cliente o soporte técnico.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre 1x NVIDIA H100 80GB, 100 agentes, `trust_remote_code=False`, 32 fragmentos de seguridad de código estrictamente reservados.

| Configuración | Accuracy colectiva (n=32) | F1 / Precisión | JSON estricto | Tiempo total | Prefill (B=64) | Retención 6/6 (KL p95) |
|---|---:|---|---:|---:|---:|---:|
| Base, voto mayoritario (100 muestras) | 84,4% (27/32) | 0,8936 / 91,3% | 87,91% | 50,7 s | 31,0 ms | 6/6 (0,00000) |
| Swarm con prompt steering (1.377 tok) | 100,0% (32/32) | 1,0000 / 100,0% | 100,00% | 260,3 s | 2.146,4 ms | 6/6 (0,00000) |
| Mubit-Qwen3-8B-Swarm-Base | 93,8% (30/32) | 0,9565 / 100,0% | 99,97% | 49,4 s | 31,0 ms (69,2x) | 6/6 (0,00323) |

Suites de retención reportadas al 100%: MMLU/GPQA, Coding, IFEval, CUAD y Safety. No se han publicado resultados de benchmarks estándar independientes (MMLU numérico, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia en BF16: aproximadamente 16,55 GB de HBM (reportado por el autor).
- GPU recomendada: 1x NVIDIA H100 80GB para el escenario evaluado; cualquier GPU con ≥24 GB podría alojar los pesos en BF16, aunque el throughput reportado corresponde a H100.
- Cabe en GPU de consumo: sí en términos de VRAM (p. ej. RTX 4090 de 24 GB en BF16 ajustado, o RTX 3090), aunque no se han publicado mediciones en estas GPU.
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`) y transformers (`AutoModelForCausalLM`, `trust_remote_code=False`). Compatible con text-generation-inference y endpoints según tags.
- Throughput reportado: 5.469,4 tok/s a B=128 en H100; coste estimado de 0,29 USD por 10.000 llamadas.
- Latencia de prefill: 31,0 ms a B=64 (frente a 2.146,4 ms del swarm con prompt largo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen3-8B-Swarm-Base | 8B | 32.768 | Multiagente / JSON estricto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | 32.768 (según config base) | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas multiagente de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks independientes que permitan una comparación cuantitativa con otros checkpoints multiagente de tamaño similar; la comparación directa más fiable es frente a su modelo base, para el que la model card reporta mejoras en JSON estricto (87,91% → 99,97%) y accuracy colectiva (84,4% → 93,8%) con retención de capacidades generales.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El conjunto de evaluación de seguridad de código es pequeño (n=32), lo que limita la significación estadística de las cifras de accuracy.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados, lo que dificulta evaluar riesgos de sesgo lingüístico o cultural.
- Riesgo de alucinación: no cuantificado en la información disponible; el fine-tuning orientado a JSON podría aumentar la confianza en salidas estructuradas incorrectas.
- La ventana de contexto de 32.768 tokens es la configurada en el ejemplo de despliegue; no se confirma si el modelo soporta extensiones mayores.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-8B y las obligaciones de atribución.
- El modelo está optimizado para escenarios multiagente; su rendimiento en tareas de un solo turno o conversación general no se ha caracterizado más allá de las suites de retención.
- No se especifican requisitos de `trust_remote_code` más allá de `False`, pero conviene verificar la tokenizer y la configuración de generación antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-8B-Swarm-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado en la información disponible papers, blogs, repositorios o demos adicionales del autor.
