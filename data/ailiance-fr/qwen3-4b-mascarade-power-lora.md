# Ailiance-fr/qwen3-4b-mascarade-power-lora

## Resumen

`Ailiance-fr/qwen3-4b-mascarade-power-lora` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Ailiance-fr. El adaptador está orientado a tareas de diseño y verificación de electrónica de potencia, en concreto a la generación de esquemáticos y contenido técnico evaluado mediante el conjunto de datos `emc-dsp-power` y el arnés `ailiance-bench` (fase 1, parser funcional KiCad).

El modelo se distribuye como repositorio de transformers (0,2 GB) con pesos en safetensors y metadatos de PEFT/TRL, lo que permite cargarlo con la librería `transformers` sobre el checkpoint base. Su relevancia actual es limitada: el propio autor lo describe como un ensayo exploratorio, con 0 descargas y 0 likes, y la model card indica explícitamente que los resultados del adaptador están pendientes de validación completa y que los scores de referencia corresponden al modelo base, no al ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4B en el modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-4B-Instruct-2507, un modelo transformer denso de 4.000 millones de parámetros de la familia Qwen3. El ajuste fino se realizó mediante SFT con TRL 1.4.0, Transformers 5.8.0, PyTorch 2.11.0, Datasets 4.8.5 y Tokenizers 0.22.2. El repositorio está etiquetado como `generated_from_trainer` y `endpoints_compatible`, y contiene únicamente los pesos del adaptador (tamaño total del repo: 0,2 GB).

No se aporta información sobre el número de tokens de entrenamiento, la composición del dataset, la configuración del LoRA (rango, alpha, módulos objetivo) ni si se aplicaron técnicas de RLHF o DPO. La model card incluye una frase en francés de carácter ambiguo ("Essai exploratoire...") que sugiere que el autor considera el trabajo un experimento preliminar y que las mediciones no están cerradas. Tampoco se documenta ninguna innovación técnica propia del adaptador más allá del ajuste supervisado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Generación de contenido técnico especializado en electrónica de potencia, con énfasis en esquemáticos KiCad evaluados por `bench_kicad_functional` sobre el conjunto `emc-dsp-power`.
- Soporte de tool calling y function calling heredado del modelo base (el base reporta 61,9 en BFCL-v3; el adaptador no tiene medición propia).
- Capacidades de agente y razonamiento multi-paso heredadas del base (TAU1-Retail 48,7; TAU1-Airline 32,0; TAU2-Retail 40,4 en el base).
- Capacidades multilingües heredadas del base (MultiIF 69,0; MMLU-ProX 61,6; INCLUDE 60,1; PolyMATH 31,1 en el base), sin idiomas declarados en los metadatos del adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido propias del adaptador.

## Casos de uso

- Generación asistida de esquemáticos KiCad en dominios de electrónica de potencia: el adaptador está evaluado sobre `emc-dsp-power` y produce salidas parseables por `bench_kicad_functional` (sección de esquemático con nodos de masa y recuento de componentes), lo que permite integrarlo en un flujo de revisión de diseños.
- Soporte a diseño de fuentes conmutadas y filtros EMC: el entrenamiento apunta a los dominios `power`, `emc` y `dsp`, por lo que se usaría como asistente para proponer topologías, valores de componentes y anotaciones de esquema.
- Despliegue como alias de dominio en un gateway Ollama: la model card menciona la compilación a Modelfile de Ollama servido bajo alias `ailiance-<domain>` (kicad, spice, stm32, emc, embedded, platformio, freecad, dsp, iot, power), pensado para consultas acotadas por dominio.
- Evaluación comparativa de adaptadores LoRA: al incluir métricas de Jaccard frente al base por dominio, sirve como caso de estudio para medir olvido catastrófico en ajustes de dominio sobre modelos de 4B.
- Prototipado de asistentes técnicos en electrónica: con 0,2 GB de adaptador se puede montar un servidor de inferencia ligero sobre el checkpoint base en una GPU de gama media, útil para pruebas internas.
- Investigación sobre SFT con TRL: el repositorio documenta versiones exactas de librerías y un arnés reproducible (`ailiance/ailiance-bench`), lo que permite replicar el pipeline de entrenamiento y evaluación.

## Benchmarks y rendimiento

Resultados propios del adaptador (greedy decoding, `ailiance-bench` Phase 7):

| Dataset | n | Composite score | Duración |
|---|---:|---:|---:|
| `emc-dsp-power` | 10 | 0,677 | 1435,0 s |

Verificación de olvido entre dominios (Phase 9, seed=101, Jaccard vs Qwen3-4B-Instruct-2507 base):

| Dominio eval | LoRA Jaccard | Δ vs base |
|---|---:|---:|
| `kicad` | 0,093 | +0,006 |
| `spice` | 0,016 | +0,011 |
| `stm32` | 0,046 | -0,004 |
| `emc` | 0,073 | +0,007 |
| `embedded` | 0,085 | +0,011 |
| `platformio` | 0,059 | +0,017 |
| `freecad` | 0,026 | +0,005 |
| `dsp` | 0,099 | -0,002 |
| `iot` | 0,050 | -0,018 |
| `power` | 0,069 | +0,001 |

Δ en dominio: 0,001. Δ medio fuera de dominio: 0,004.

Scores oficiales del modelo base Qwen3-4B-Instruct-2507 (no del adaptador):

| Categoría | Benchmark | Qwen3-4B-Instruct-2507 |
|---|---|---:|
| Conocimiento | MMLU-Pro | 69,6 |
| Conocimiento | MMLU-Redux | 84,2 |
| Conocimiento | GPQA | 62,0 |
| Conocimiento | SuperGPQA | 42,8 |
| Razonamiento | AIME25 | 47,4 |
| Razonamiento | HMMT25 | 31,0 |
| Razonamiento | ZebraLogic | 80,2 |
| Razonamiento | LiveBench 2024-11-25 | 63,0 |
| Código | LiveCodeBench v6 | 35,1 |
| Código | MultiPL-E | 76,8 |
| Código | Aider-Polyglot | 12,9 |
| Alineación | IFEval | 83,4 |
| Alineación | Arena-Hard v2 | 43,4 |
| Alineación | Creative Writing v3 | 83,5 |
| Alineación | WritingBench | 83,4 |
| Agente | BFCL-v3 | 61,9 |
| Agente | TAU1-Retail | 48,7 |
| Agente | TAU1-Airline | 32,0 |
| Agente | TAU2-Retail | 40,4 |
| Multilingüe | MultiIF | 69,0 |
| Multilingüe | MMLU-ProX | 61,6 |
| Multilingüe | INCLUDE | 60,1 |
| Multilingüe | PolyMATH | 31,1 |

La propia model card advierte de que estos scores corresponden al modelo sin ajustar y que el adaptador puede mover cada métrica en cualquier dirección. No hay línea base en el pipeline propio del autor para el base en `emc-dsp-power`.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en FP16/BF16 para el modelo base de 4B (2 bytes por parámetro más overhead de KV cache) y en torno a 2,5-3 GB si se cuantiza a 4 bits (Q4). El adaptador añade un overhead marginal dado su tamaño (0,2 GB).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio de producción con contexto largo y batching; RTX 4090 (24 GB) como referencia de laboratorio con margen amplio en FP16.
- Cabe en GPU de consumo: sí; encaja en GPUs de 8 GB o superiores en 4 bits y en GPUs de 16-24 GB en BF16 (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- Opciones de despliegue: `transformers` con PEFT (procedimiento indicado en la model card con `pipeline` y `device="cuda"`), vLLM y TGI para servicio HTTP, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF; el autor menciona compilación a Modelfile de Ollama y servicio bajo alias por dominio.
- Latencia y throughput: no disponible. La única medición temporal publicada es la duración total de la evaluación `emc-dsp-power` (1435,0 s para n=10 con decodificación greedy), que no permite extrapolar throughput de servicio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ailiance-fr/qwen3-4b-mascarade-power-lora | 4B (base) + LoRA | no disponible | Composite 0,677 en `emc-dsp-power` (n=10) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la información proporcionada | Scores oficiales de la tabla anterior; sin baseline en `emc-dsp-power` | Apache-2.0 | Hugging Face, muy alto uso |
| Otros adaptadores LoRA de dominio sobre Qwen3-4B | 4B + LoRA | no disponible | no disponible específicamente para `emc-dsp-power` | generalmente Apache-2.0 | ecosistema Hugging Face |
| Modelos de electrónica especializados (GPT/Claude con tooling CAD) | no disponible | no disponible | no disponible | propietaria | APIs comerciales |

## Limitaciones y advertencias

- Ensayo exploratorio según el propio autor: la model card se abre describiendo el trabajo como "essai exploratoire" y reconociendo que las mediciones deben repetirse en condiciones de carga completa.
- Soporte empírico reducido: la evaluación propia se apoya en un único conjunto de 10 ejemplos (`emc-dsp-power`), insuficiente para conclusiones estadísticas robustas.
- Olvido negativo en dos dominios: Δ de Jaccard de -0,004 en `stm32` y -0,018 en `iot` respecto al modelo base, además de Jaccard absoluto muy bajo (0,016 en `spice`, 0,026 en `freecad`), lo que indica alineamiento débil con dominios fuera de potencia/EMC.
- Los scores de MMLU, GPQA, LiveCodeBench, BFCL y multilingües corresponden al modelo base, no al adaptador; no deben atribuirse al modelo ajustado.
- Riesgo de alucinación: no se han publicado medidas de fidelidad ni de tasas de alucinación; en generación de esquemáticos y valores de componentes electrónicos, un error de diseño tiene consecuencias de seguridad, por lo que se requiere revisión humana y verificación con herramientas CAD/SPICE.
- Idiomas no declarados: el ajuste puede haber desplazado la distribución lingüística del base; no hay garantía de calidad multilingüe tras el SFT.
- Licencia Apache-2.0 sin restricciones declaradas para uso comercial, pero el modelo base puede arrastrar condiciones adicionales propias de Qwen que conviene revisar antes de producción.
- Ausencia de tracción y mantenimiento: 0 descargas, 0 likes, actualizado el 2026-12-30 pero sin evidencia de una comunidad que valide fallos; la evaluación pendiente ("bench PENDING") deja sin confirmar el rendimiento en los diez dominios previstos.
- No se documenta la configuración del LoRA, por lo que no se puede reproducir el entrenamiento ni auditar el conjunto de datos utilizado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Ailiance-fr/qwen3-4b-mascarade-power-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Arnés de evaluación citado: https://github.com/ailiance/ailiance-bench
