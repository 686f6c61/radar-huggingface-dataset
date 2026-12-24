# Aitherium/AitherApex-552B-PTQ1_0-Full384

## Resumen

AitherApex-552B-PTQ1_0-Full384 es una cuantización ternaria de 1 bit (PTQ1_0) del modelo MoE DeepSeek-V4.1-Flash, publicada por Aitherium en formato GGUF. Conserva el 100 % de los expertos enrutados (384/384 por capa, sin poda) y está pensada para ejecutarse repartida entre dos GPUs Blackwell de escritorio (DGX Spark GB10 de 121 GiB y RTX 5090 de 32 GiB) mediante paralelismo de pipeline con un salto TCP de 40 KiB en FP16 por token.

El artefacto ocupa 129,2 GB en el repositorio e incluye un componente Engram en NVMe de 194,56 GiB. La cuantización se generó con una técnica propia denominada Zero-Staging Sliding-Window Mesh Quantization y se almacena en GGUF tipo 150, consumido por el runtime `awzeal_deepseek_v4.cu`. El modelo está orientado a razonamiento y generación de texto en inglés y chino.

Es relevante porque propone una vía para ejecutar un MoE de 552B parámetros en hardware local de gama alta sin coste de nube, aunque con un ecosistema de runtime propietario y sin resultados de benchmarks independientes publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (base DeepSeek-V4.1-Flash) con componente Engram en NVMe |
| Parámetros totales | 552B (según denominación del repositorio) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PTQ1_0 ternaria de 1 bit (GGUF type 150); artefacto Engram de 194,56 GiB en NVMe |
| Idiomas soportados | en, zh |
| Licencia | orrl-1.0 (license: other) |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash`, un MoE con 384 expertos enrutados por capa. Aitherium mantiene los 384/384 expertos sin poda (0 % de pruning) y aplica una cuantización ternaria de 1 bit denominada PTQ1_0, almacenada en GGUF tipo 150. La construcción emplea Zero-Staging Sliding-Window Mesh Quantization, un procedimiento de cuantización por ventana deslizante sin staging intermedio.

El despliegue previsto usa paralelismo de pipeline entre dos nodos Blackwell: un DGX Spark GB10 (121 GiB) y una RTX 5090 (32 GiB), con un salto de estado oculto de 40 KiB en FP16 por token sobre TCP. Además del modelo, se requiere un artefacto Engram de 194,56 GiB en NVMe. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Razonamiento de varios pasos orientado a clústeres de escritorio, según la model card.
- Capacidad de ejecución local sin coste de nube en configuración de dos nodos Blackwell.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento local en clúster de escritorio: desplegar el modelo repartido entre un DGX Spark y una RTX 5090 permite ejecutar un MoE de 552B sin recurrir a instancias cloud, con un throughput declarado de 18,37 tok/s en batch=1.
- Investigación en cuantización ternaria: el artefacto sirve como referencia para estudiar el impacto de PTQ1_0 sin poda (384/384 expertos) frente a variantes podadas como Pruned192.
- Evaluación de paralelismo de pipeline en dos nodos: el diseño con salto TCP de 40 KiB por token es un caso práctico para medir latencia de comunicación entre GPUs Blackwell.
- Procesamiento de texto en inglés y chino: el soporte bilingüe permite tareas de generación y resumen en ambos idiomas, aunque no hay datos de calidad por idioma.
- Benchmarking de runtimes propietarios: útil para comparar `awzeal_deepseek_v4.cu` frente a llama.cpp u otras implementaciones GGUF.
- Prototipado de despliegues frontier en presupuesto cero de nube: adecuado para laboratorios con hardware Blackwell local que quieran validar flujos de razonamiento antes de migrar a la release 1214.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de la release 1214 (0,0884 KLD y 88,28 % Top-1 para MixedV3-Hadamard; 27,3–28,7 tok/s en 2× H100 y 49,8 tok/s en Graviton 5 para PTQ1_0), pero no corresponden a este checkpoint 1017.

| Métrica | Valor |
|---|---|
| Throughput batch=1 (DGX Spark + RTX 5090) | 18,37 tok/s (dato declarado por el autor) |
| KLD / Top-1 | no disponible para este checkpoint |
| MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 129,2 GB; el despliegue de referencia usa DGX Spark GB10 (121 GiB) más RTX 5090 (32 GiB), es decir, aproximadamente 153 GiB de memoria GPU combinada.
- Almacenamiento adicional: artefacto Engram de 194,56 GiB en NVMe.
- GPU recomendadas: DGX Spark GB10 + RTX 5090 (configuración de referencia). La release 1214 se ejecuta en 2× H100 o en Graviton 5.
- GPU de consumo: no cabe en una única GPU de consumo; requiere la configuración de dos nodos.
- Opciones de despliegue: runtime propietario `awzeal_deepseek_v4.cu` (GGUF type 150). Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no disponible.
- Latencia y throughput: 18,37 tok/s en batch=1 en la configuración de dos nodos Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherApex-552B-PTQ1_0-Full384 (este) | 552B MoE, 384/384 expertos | no disponible | 18,37 tok/s en 2 nodos Blackwell | orrl-1.0 | GGUF, runtime propietario |
| AitherApex-552B-PTQ1_0-Pruned192 | 552B MoE, 192 expertos | no disponible | no disponible | orrl-1.0 | GGUF, lane de 128 GB |
| AitherApex-552B-1214-PTQ1_0-Full384 | 552B MoE | no disponible | 27,3–28,7 tok/s en 2× H100 | orrl-1.0 | GGUF, release posterior |
| DeepSeek-V4.1-Flash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización ternaria de 1 bit introduce pérdida de precisión frente al modelo base en BF16; no hay métricas de KLD publicadas para este checkpoint.
- El runtime necesario (`awzeal_deepseek_v4.cu`, GGUF type 150) es propietario y no está integrado en llama.cpp estándar, lo que limita la portabilidad.
- El despliegue exige dos nodos Blackwell y un artefacto Engram de 194,56 GiB en NVMe, con un coste de infraestructura elevado.
- La licencia orrl-1.0 es "other"; no se dispone del texto de la licencia en la información proporcionada, por lo que deben revisarse las restricciones de uso comercial antes de producción.
- El soporte lingüístico se limita a inglés y chino; no hay datos de rendimiento en castellano.
- La model card indica que este repositorio es una release legacy (1017) y recomienda migrar a la release 1214.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Release 1214 PTQ1_0: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Release 1214 MixedV3-Hadamard: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Variante podada: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherZeal-35B-Engineer-v1-Mixed: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherCore Anima 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- AitherCore Anima 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- AitherBits-4B-v2-PTQ1_0: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
- Blog de Aitherium: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Omni Receipts: https://omni.a30.run/
