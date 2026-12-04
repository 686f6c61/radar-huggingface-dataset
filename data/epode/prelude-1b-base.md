# Epode/Prelude-1B-Base

## Resumen

Prelude-1B-Base (anteriormente L20-1B-20B-Base) es un modelo de lenguaje causal en inglés de 1.100.048.384 parámetros desarrollado por Epode. Se trata de un experimento de preentrenamiento desde inicialización aleatoria realizado íntegramente en una única GPU NVIDIA L20, sin partir de ningún checkpoint preentrenado de terceros, y con un tokenizador también entrenado desde cero. El modelo consumió 20.000 millones de tokens de predicción a lo largo de 19.148 pasos de optimizador.

Es un modelo base de completado, no un modelo instruido ni de chat, y no forma parte de la familia MoE de Epode (Note 0.5B, Verse 1B, Canto 3.3B, Saga 7B). Su relevancia es fundamentalmente metodológica: demuestra qué rendimiento se puede alcanzar en la escala de 1B de parámetros con un presupuesto de cómputo muy reducido (1,32 × 10²⁰ FLOPs según la métrica 6ND) y hardware de gama de estación de trabajo.

La arquitectura es un transformer denso estilo Llama (LlamaForCausalLM) con 22 capas, tamaño oculto de 2.048, atención GQA con 32 cabezas de consulta y 4 de clave/valor, y una longitud de contexto de 2.048 tokens. El modelo está pensado como pieza de referencia para estudiar eficiencia de cómputo y como base para experimentos posteriores, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal, LlamaForCausalLM |
| Parametros totales | 1.100.048.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; la model card menciona carga en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint final en FP32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con 22 capas, hidden size de 2.048, 32 cabezas de atención y 4 cabezas KV (GQA), MLP con tamaño intermedio de 5.632, vocabulario de 32.000 tokens con BPE a nivel de byte, codificación posicional RoPE con theta 10.000 y sin weight tying entre embedding y cabeza de salida. El contexto máximo es de 2.048 tokens, coherente con la longitud de secuencia usada en entrenamiento.

El entrenamiento partió de inicialización aleatoria y completó 19.148 pasos de optimizador sobre 19.999.703.040 tokens de predicción, con precisión mixta BF16, PyTorch SDPA compilado, AdamW fusionado, longitud de secuencia 2.048 y micro-batch de 6, todo en una única NVIDIA L20. No se usó ningún checkpoint preentrenado de terceros para inicializar el modelo ni el tokenizador. La model card no detalla la composición del corpus más allá de indicar que es en inglés, ni menciona fases de RLHF, DPO o ajuste por instrucciones, coherente con su naturaleza de modelo base.

Como referencia comparativa, la model card describe un sucesor denso de 1,12B parámetros (d_model 2.048, 20 capas, GQA 16/4, atención con compuertas, tokenizador de 65.536 tokens compartido con la familia MoE) entrenado en diciembre de 2026 sobre 14,3B tokens en 2× NVIDIA B300 con un currículo warmup–stable–decay y una mezcla multilingüe (aproximadamente un tercio de web inglesa ponderada por educación —FineWeb-Edu, DCLM, Nemotron-CC—, más chino, código, matemáticas y texto de referencia, deduplicado y descontaminado con n-gramas de 13 contra las suites de evaluación). Ese sucesor no tiene pesos publicados; se menciona solo como contexto de la línea de trabajo.

## Capacidades

- Generación de texto y completado de secuencias en inglés, en modo base (sin formato de instrucciones ni diálogo).
- Modelado de lenguaje autorregresivo con contexto de 2.048 tokens.
- Razonamiento básico de sentido común en inglés, con resultados por encima del azar en tareas de opción múltiple de conocimiento común.
- Capacidad incipiente de código: la model card reporta resultados medidos en HumanEval y MBPP, aunque muy bajos en términos absolutos.
- Capacidad incipiente de matemáticas: resultados medidos en GSM8K, también muy bajos.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso estructurado.
- Sin capacidades de visión ni audio.
- Sin modo de razonamiento explícito ni etiquetas think.
- Multilingüe: no; entrenado únicamente en inglés.

## Casos de uso

- Investigación sobre eficiencia de cómputo: sirve como punto de referencia reproducible de qué calidad se obtiene con 1,32 × 10²⁰ FLOPs en la escala de 1B, útil para calibrar curvas de escalado y comparar recetas de entrenamiento con presupuestos ajustados.
- Reproducción de pipelines de preentrenamiento en una sola GPU: el modelo documenta pasos, tokens, precisión mixta y configuración de hardware, por lo que es una base práctica para validar infraestructura de entrenamiento en una NVIDIA L20 antes de escalar.
- Estudio de tokenizadores entrenados desde cero: al incluir un tokenizador BPE de 32.000 tokens también entrenado desde cero, permite analizar el efecto de decisiones de tokenización en modelos pequeños.
- Generación de texto de relleno y prototipado de interfaces: para demos internas de completado de texto donde no se requiere calidad de producción, el modelo cabe en una GPU de consumo y responde con latencia baja.
- Base para ajuste fino supervisado experimental: al ser un modelo base limpio y sin dependencias de terceros, sirve como punto de partida para experimentos de SFT o LoRA a pequeña escala en dominios acotados en inglés.
- Evaluación comparativa de arneses de benchmark: la model card reporta mediciones con lm-eval en dos versiones (0.4.9 y 0.4.13), lo que lo convierte en un caso útil para estudiar la sensibilidad de los resultados a la versión del arnés y a la normalización de datos.
- Docencia y divulgación: ejemplo completo y trazable de un preentrenamiento from scratch a escala 1B, con arquitectura, hiperparámetros y resultados publicados.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-eval 0.4.13 en BF16, comparados con el sucesor denso de Epode (sin pesos publicados) y con Qwen2.5-0.5B como referencia:

| Benchmark (shots, metrica) | Prelude-1B | Epode 1B dense | Qwen2.5-0.5B |
|---|---:|---:|---:|
| Media de 8 tareas de sentido comun (0-shot) | 54,72 | 56,10 | 57,18 |
| Macro de 7 tareas, protocolo de la model card (0-shot) | 51,09 | 51,12 | 52,41 |
| MMLU (5-shot, acc) | 25,37 | 26,56 | 47,57 |
| CMMLU (0-shot, acc) | 25,00 | 24,87 | 49,27 |
| C-Eval valid (0-shot, acc) | 26,00 | 26,97 | 51,78 |
| GSM8K (5-shot, exact match flexible) | 1,52 | 4,32 | 34,72 |
| HumanEval (0-shot, pass@1, greedy) | 0,61 | 9,76 | 29,27 |
| MBPP (3-shot, pass@1, greedy) | 4,20 | 2,00 | 30,40 |
| MBPP con finales de línea normalizados (3-shot, pass@1) | 6,20 | 8,60 | 28,80 |
| Bits por byte, todos los dominios (menor es mejor) | 1,082 | 0,719 | 0,736 |
| Bits por byte, inglés | 0,841 | 0,815 | 0,813 |
| Bits por byte, chino | 2,109 | 1,080 | 1,098 |
| Bits por byte, matemáticas | 0,644 | 0,421 | 0,487 |

La media de 8 tareas de sentido común incluye HellaSwag, ARC-Easy, ARC-Challenge, PIQA, WinoGrande, BoolQ, OpenBookQA y SciQ, con acc_norm (WinoGrande y BoolQ con acc). La model card señala además que, en 20 prompts abiertos en inglés con decodificación greedy, Prelude-1B entra en bucle de repetición en el 90 % de los casos. Los resultados de la versión 0.4.9 del arnés que aparecen más arriba en la card difieren ligeramente (macro de 7 tareas de 51,26 frente a 51,09).

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 2,2 GB solo para pesos, más KV cache y activaciones; en la práctica, entre 3 y 4 GB para contexto completo de 2.048 tokens.
- VRAM en FP32 (formato de los pesos publicados): aproximadamente 4,4 GB solo para pesos.
- GPU recomendadas: NVIDIA L20 (hardware de entrenamiento original), A100, H100 o cualquier GPU con al menos 8 GB de VRAM para BF16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (etiqueta presente en el repo), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados en la información disponible, aunque la arquitectura Llama es compatible con dichos motores previa conversión.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: la model card recomienda cargar en BF16 en lugar de FP32 para reducir de forma sustancial el uso de memoria en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | MMLU (5-shot) | HumanEval (0-shot) | Licencia | Pesos publicados |
|---|---:|---:|---|---:|---:|---|---|
| Prelude-1B-Base | 1,10B | 2.048 | en | 25,37 | 0,61 | no disponible | sí (FP32) |
| Epode 1B dense (sucesor) | 1,12B | no disponible (tokenizador de 65.536) | multilingüe | 26,56 | 9,76 | no disponible | no |
| Qwen2.5-0.5B | 0,49B | 32.768 | multilingüe | 47,57 | 29,27 | Apache 2.0 (según información pública de Qwen) | sí |

La comparación debe leerse con cautela: Qwen2.5-0.5B se entrenó con aproximadamente 18 billones de tokens, unas 900 veces más que Prelude-1B, por lo que la brecha en conocimiento y código refleja principalmente el presupuesto de entrenamiento y no solo la arquitectura. El sucesor denso de Epode mejora a Prelude-1B en la mayoría de métricas con menos tokens, pero sus pesos no están disponibles.

## Limitaciones y advertencias

- Modelo base, no instruido: no sigue instrucciones, no mantiene formato de diálogo y no debe usarse directamente como asistente sin ajuste previo.
- Contexto muy corto: 2.048 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o bases de código.
- Solo inglés: no se ha entrenado en otros idiomas; el rendimiento en castellano será deficiente.
- Conocimiento muy limitado: MMLU, CMMLU y C-Eval están cerca del azar (25-26 %), lo que refleja un presupuesto de tokens insuficiente para memorizar conocimiento factual.
- Código y matemáticas muy débiles: HumanEval 0,61 y GSM8K 1,52 en pass@1, sin utilidad práctica para estas tareas.
- Tendencia alta a la repetición: la model card reporta bucles de repetición en el 90 % de 20 prompts abiertos con decodificación greedy; requiere muestreo con temperatura y top-p, y aun así el riesgo persiste.
- Riesgo de alucinación elevado: al ser un modelo pequeño con pocos tokens de entrenamiento, generará afirmaciones plausibles pero incorrectas con frecuencia.
- Sesgos: no documentados en la información disponible; al entrenarse sobre web inglesa, es esperable que herede sesgos de esa fuente, pero no hay análisis publicado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Pesos en FP32: el repositorio ocupa 4,4 GB; es necesario convertir a BF16 o cuantizar para un uso eficiente en memoria.
- Sin garantías de producción: no hay datos de latencia, throughput ni estabilidad en despliegue a largo plazo.
- El modelo no pertenece a la familia MoE de Epode y no comparte tokenizador ni receta con ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Epode/Prelude-1B-Base
- Página de la familia Epode: https://huggingface.co/spaces/epode-ai/README
- Gráfico de eficiencia de cómputo del sucesor: https://huggingface.co/epode-ai/Prelude-1B-Base/resolve/main/assets/epode-1b-dense-efficiency.png
- Paper relacionado sobre ordenación adaptativa de capas (LoL), con experimentos a escala 1B: https://arxiv.org/html/2611.03526v1
