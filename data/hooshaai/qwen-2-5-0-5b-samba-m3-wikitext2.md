# Hooshaai/qwen-2.5-0.5b-samba-m3-wikitext2

## Resumen

`qwen-2.5-0.5b-samba-m3-wikitext2` es un checkpoint experimental publicado por Hoosha AI (colectivo de investigación open source, sin relación con la aplicación comercial hoosha.ai) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente 18 de sus 24 capas de atención por el módulo `samba_m3` del registro `ATTENTION_REGISTRY` de NeuralOps. El módulo combina atención local de ventana deslizante con un componente Mamba espectral, siguiendo un patrón híbrido 3:1 que conserva 6 capas de atención cuadrática completa como anclas en los índices [3, 7, 11, 15, 19, 23].

El objetivo del proyecto es explorar arquitecturas de atención subcuadrática sobre un transformer ya entrenado mediante destilación de conocimiento en dos etapas, no ofrecer un modelo listo para producción. Tras la cirugía, la perplejidad en WikiText-2 se dispara a 2553,41 y la destilación en 49 pasos la reduce a 219,15, un valor que sigue siendo muy superior al de un Qwen2.5-0.5B intacto, lo que refleja el carácter de prueba de concepto del checkpoint.

Es relevante ahora porque documenta de forma transparente una técnica emergente (transplante de bloques de atención con adaptadores y recuperación por destilación por capas) y publica todas las métricas intermedias, algo poco habitual en checkpoints experimentales. El repositorio ocupa 0,2 GB y solo contiene los pesos de atención (`attention_weights.safetensors`, 143,49 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con atención subcuadrática `samba_m3` (atención local de ventana deslizante + Mamba espectral), patrón `hybrid_3_1` |
| Parametros totales | No disponible explícitamente; el modelo base Qwen2.5-0.5B tiene ~0,49B (494M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento de destilación usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16/safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 143,49 MB) + `config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal con 24 capas, 14 cabezas de consulta, 2 cabezas KV (GQA), `head_dim=64` y `hidden_size=896`. Sobre esa base se aplica una cirugía de atención: 18 de las 24 capas se sustituyen por bloques `SAMBAM3Block` mediante el adaptador `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato de proyección de salida única (`o_proj`). Las 6 capas restantes mantienen atención cuadrática completa como anclas. El módulo `samba_m3` declara soporte causal, bidireccional, cross-attention y GQA nativo, con operador de atención personalizado.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) ejecuta 15 pasos en 55,5 s con pérdida MSE y coseno por capas (peso 0,25) y `lm_head` desactivado. La etapa 2 (destilación de representaciones multicapa) ejecuta 34 pasos en 127 s con MSE y coseno por capas (peso 0,50). En total, 49 pasos en 182,9 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15.875 MB en autocast FP16 y parámetros maestros en FP32. La perplejidad causal previa a la destilación era 2553,41 y la final 219,15 (delta de -2334,26).

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación de un solo turno básica (pipeline `text-generation`, tag `conversational`).
- El módulo `samba_m3` soporta atención causal, bidireccional y cross-attention a nivel de bloque, aunque el checkpoint se publica para uso causal.
- Soporte nativo de GQA en el módulo de atención.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como banco de pruebas para evaluar cómo se degrada y recupera un transformer al sustituir capas de atención por bloques híbridos atención-Mamba, comparando la perplejidad antes y después de la destilación.
- Reproducción de experimentos de cirugía de atención: el código de carga (`apply_qwen_attention_surgery` con `pattern="hybrid_3_1"`) permite replicar el transplante sobre Qwen2.5-0.5B y medir el efecto de distintas configuraciones de patrón.
- Estudio de destilación por capas: las métricas de las dos etapas (MSE y coseno por capa, pesos 0,25 y 0,50) permiten analizar qué capas contribuyen más a la recuperación de perplejidad.
- Docencia y divulgación: es un ejemplo pequeño (0,5B) y barato de ejecutar (pico de 15,9 GB en FP16) para explicar adaptadores de atención, GQA y destilación de representaciones.
- Evaluación de la librería NeuralOps: el checkpoint valida el flujo `load_surgeried_model` y el registro `ATTENTION_REGISTRY` como infraestructura modular de atención.
- Prototipado de modelos híbridos en entornos con recursos limitados: al ser un modelo de 0,5B, se puede cargar en una GPU de consumo con suficiente VRAM para experimentar con arquitecturas alternativas antes de escalar.
- No es adecuado para atención al cliente, generación de código en producción ni tareas que requieran calidad lingüística: la perplejidad de 219,15 en WikiText-2 indica una degradación severa frente al modelo base.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-samba-m3-wikitext2 | wikitext-2-raw-v1 (validation) | Perplejidad | 219,15 | No |
| qwen-2.5-0.5b-samba-m3-wikitext2 (pre-destilacion, Stage 0) | wikitext-2-raw-v1 | Perplejidad | 2553,41 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica declarada es la perplejidad en WikiText-2, marcada como no verificada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó un pico de 15.875 MB en FP16 con parámetros maestros en FP32; para inferencia en FP16 se estima un consumo mucho menor (del orden de 1-2 GB para un modelo de 0,5B), aunque no se publica una cifra específica.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para inferencia en FP16; para reproducir el entrenamiento de destilación se necesita una GPU con ≥16 GB (el pico documentado es 15.875 MB).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares con ≥4 GB de VRAM, siempre que se use la librería NeuralOps para aplicar la cirugía de atención.
- Opciones de despliegue: la carga documentada es mediante `neuralops.hub.load_surgeried_model` o el flujo manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser pesos de atención parciales (no un modelo completo) no se pueden usar directamente con esos servidores.
- Latencia y throughput: no disponibles. El único dato de tiempo es el entrenamiento (182,9 s para 49 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-samba-m3-wikitext2 | ~0,5B | No disponible | 219,15 | MIT | Hugging Face (pesos de atención parciales) |
| Qwen/Qwen2.5-0.5B (base) | ~0,49B | 32.768 tokens (según documentación de Qwen2.5) | No disponible en esta ficha | Apache 2.0 (según Qwen2.5) | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT | Hugging Face (organización Hooshaai) |

La comparativa directa con el modelo base no es posible con los datos proporcionados, ya que no se incluye la perplejidad de Qwen2.5-0.5B intacto en WikiText-2. No se dispone de información sobre otros modelos comparables de atención subcuadrática del mismo tamaño.

## Limitaciones y advertencias

- Calidad severamente degradada: la perplejidad de 219,15 en WikiText-2 es muy alta para un modelo de 0,5B y sugiere que la destilación de 49 pasos no ha recuperado el rendimiento del modelo base; no debe usarse en producción.
- Pesos parciales: el repositorio solo contiene `attention_weights.safetensors` (143,49 MB), no el modelo completo; es obligatorio cargar Qwen2.5-0.5B y aplicar la cirugía de atención antes de cargar los pesos.
- Dependencia de la librería NeuralOps: la carga requiere `neuralops` y el script `apply_qwen_attention_surgery`, lo que limita la portabilidad a otros ecosistemas (vLLM, llama.cpp, Ollama).
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Sesgos conocidos: no se documentan, pero al estar entrenado únicamente en WikiText-2 (texto enciclopédico de Wikipedia) es probable que el modelo presente sesgos del corpus y una distribución muy limitada de estilos.
- Riesgo de alucinación: alto, dado el bajo rendimiento en perplejidad y el entrenamiento limitado a un corpus enciclopédico.
- Restricciones de licencia: MIT permite uso comercial, pero la calidad del checkpoint lo hace inadecuado para producción.
- Métricas no verificadas: la perplejidad de 219,15 está marcada como `verified: false` en el model-index.
- Entrenamiento muy corto: 49 pasos totales con `seq_len=512`; no hay garantía de que el modelo generalice más allá de WikiText-2.
- Divulgación de uso de IA: la model card indica que la documentación y el formato se asistieron con IA (`AIP-2`), aunque el diseño experimental y la evaluación fueron humanos.
- Fecha de creación futura: el repositorio figura creado el 2026-11-11 y actualizado el 2026-12-19, lo que puede indicar metadatos erróneos o un entorno de pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-samba-m3-wikitext2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
