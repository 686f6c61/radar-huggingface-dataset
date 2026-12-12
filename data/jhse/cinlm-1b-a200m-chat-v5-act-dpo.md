# jhse/CinLM-1B-A200M-Chat-V5-ACT-DPO

## Resumen

CinLM-1B-A200M-Chat-V5-ACT-DPO es un modelo de lenguaje de 1.008 millones de parámetros totales (204 millones activos por token) desarrollado por jhse como experimento de entrenamiento desde cero de un modelo de portugués brasileño. El modelo se preentrenó sobre 2.000 millones de tokens utilizando una única GPU en la nube más un portátil, y este checkpoint concreto corresponde a la fase de ajuste conversacional tras el SFT.

La arquitectura combina atención híbrida (15 capas de ventana deslizante de 256 tokens y 5 capas de atención causal global), memoria condicional Engram mediante tablas hash de n-gramas en las capas 1 y 7, y una mezcla de expertos dispersa ReLU² con un experto compartido y 16 expertos enrutados con top-2. El modelo tiene 20 capas, `d_model=768`, 12 cabezas de consulta y 2 de clave/valor (GQA), con una longitud de contexto de 2.048 tokens.

Este checkpoint aplica un ajuste fino selectivo por expertos (LoRA sobre 4 de los 16 expertos enrutados por capa) seguido de ACT-DPO on-policy, actualizando en conjunto el 0,94% de los pesos. Su relevancia radica en el enfoque de interpretabilidad mecánica: el código fuente incluye herramientas para inspeccionar e intervenir sobre los componentes internos (atención híbrida, Engram, MoE) durante la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención deslizante/global, memoria Engram y MoE ReLU² dispersa |
| Parámetros totales | 1.008.261.120 |
| Parámetros activos | 203.976.448 por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Portugués (pt, pt-br) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~2 GB) |

## Arquitectura y entrenamiento

El backbone consta de 20 capas con `d_model=768`, 12 cabezas de consulta y 2 cabezas de clave/valor (GQA), RoPE con `theta=100000` y QK-RMSNorm. La atención es híbrida: 15 capas usan ventana deslizante de 256 tokens y 5 capas emplean atención causal global. La memoria condicional Engram se implementa como tablas hash de n-gramas en las capas 1 y 7, con 33,58 millones de parámetros de tabla y una puerta de contexto escalar aprendida. La capa MoE dispersa ReLU² incluye un experto compartido y 16 expertos enrutados con enrutamiento top-2 y equilibrio por sesgo sin pérdida auxiliar.

El preentrenamiento se realizó sobre 2.000 millones de tokens usando los datasets Polygl0t/gigaverbo-v2, gigaverbo-v2-synth, gigaverbo-v2-sft y HuggingFaceFW/fineweb-edu. La fase de post-entrenamiento partió del checkpoint `CinLM-1B-SFT` en el paso 2000, aplicó LoRA selectivo por expertos sobre 4 de los 16 expertos enrutados por capa (0,65% de los pesos) y después ACT-DPO on-policy con 84 pares verificados (0,29% de los pesos). En total se actualizó el 0,94% de los pesos del modelo.

## Capacidades

- Generación de texto conversacional en portugués brasileño e inglés.
- Razonamiento multi-turno dentro de la ventana de contexto de 2.048 tokens.
- Inspección e intervención sobre componentes internos (atención híbrida, Engram, MoE) gracias al código fuente incluido.
- Ajuste fino selectivo por expertos mediante LoRA, que permite actualizar subconjuntos reducidos de parámetros.
- Alineación conversacional mediante ACT-DPO on-policy.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en interpretabilidad mecánica: el código permite examinar cómo contribuyen la atención híbrida, las tablas Engram y los expertos MoE a las predicciones, e intervenir sobre ellos durante la inferencia, lo que lo hace adecuado para estudiar circuitos internos y representaciones.
- Experimentación educativa con entrenamiento desde cero: sirve como referencia reproducible de un pipeline completo (preentrenamiento, SFT, LoRA selectivo y DPO) ejecutado con recursos limitados (una GPU en la nube y un portátil).
- Evaluación de atención híbrida: la combinación de 15 capas de ventana deslizante de 256 tokens y 5 capas globales permite estudiar el equilibrio entre coste computacional y alcance de contexto en tareas de lenguaje.
- Estudio de MoE dispersa con ReLU²: el enrutamiento top-2 con un experto compartido y equilibrio por sesgo sin pérdida auxiliar es un objeto de análisis para investigar estabilidad y especialización de expertos.
- Prototipado de asistentes conversacionales en portugués brasileño: con 2.048 tokens de contexto y pesos BF16 de ~2 GB, puede desplegarse localmente para pruebas de diálogo acotadas.
- Análisis de alineación con DPO de bajo coste: el uso de ACT-DPO sobre 84 pares verificados y el 0,29% de los pesos sirve como caso de estudio de alineación eficiente en parámetros.
- Chat local con API compatible con OpenAI: el repositorio incluye una interfaz web de chat local que expone una API compatible, útil para integrar el modelo en herramientas de prueba.

## Benchmarks y rendimiento

| Evaluación | SFT baseline (V0) | Este checkpoint |
|---|---:|---:|
| Macro score en 80 casos de conversación PT-BR reservados | 15,3% | 21,2% |
| Bits per byte en una muestra de 313 KB de Wikipedia en portugués (menor es mejor) | 0,8790 | 0,8782 |

El score conversacional absoluto sigue siendo bajo (21,2%), según reconoce el propio autor. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 6-8 GB de VRAM para uso cómodo con contexto completo.
- GPU recomendadas: cualquier GPU con soporte BF16, como A100, H100, RTX 4090, RTX 3090 o superiores; también GPU de gama media con suficiente VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en BF16; en cuantizaciones de menor precisión (no publicadas) cabría en GPUs con menos memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (implementación custom), y el servidor de chat local con API compatible con OpenAI incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CinLM-1B-A200M-Chat-V5-ACT-DPO | 1,01B / 204M | 2.048 | Apache 2.0 | Hugging Face |
| Modelos comparables de ~1B densos (p. ej. familia TinyLlama, Qwen2.5-1.5B) | ~1-1,5B densos | 2.048-32.768 | variable (Apache 2.0 en varios) | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento se limita al baseline SFT del propio modelo.

## Limitaciones y advertencias

- El score conversacional absoluto es bajo (21,2% en el benchmark interno de 80 casos), lo que indica calidad limitada en diálogo.
- Preentrenado solo con 2.000 millones de tokens, muy por debajo de los volúmenes habituales en modelos de este tamaño, lo que restringe su conocimiento factual y fluidez.
- Ventana de contexto de solo 2.048 tokens, insuficiente para tareas de contexto largo.
- Soporte limitado a portugués (pt-br) e inglés; no se documentan otros idiomas.
- Riesgo elevado de alucinación y errores factuales por el escaso preentrenamiento.
- No se documentan evaluaciones de sesgo; al entrenarse sobre datos web y sintéticos, es probable que herede sesgos de esas fuentes.
- Requiere `trust_remote_code=True` por la implementación custom, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en producción.
- El formato de pesos es safetensors en BF16; no se publican cuantizaciones GGUF ni otras, lo que limita el despliegue en entornos sin soporte BF16.
- Licencia Apache 2.0 permite uso comercial, pero la baja calidad del modelo desaconseja su uso en producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/jhse/CinLM-1B-A200M-Chat-V5-ACT-DPO
- Código fuente y chat web local con API compatible con OpenAI: https://github.com/Jshebb/CinLM
- Benchmark de 200 casos de conversación PT-BR: https://github.com/Jshebb/CinLM/tree/main/benchmarks/conversation_ptbr
- Informe técnico: https://github.com/Jshebb/CinLM/tree/main/paper
