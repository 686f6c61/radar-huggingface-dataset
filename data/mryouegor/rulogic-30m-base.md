# mryouegor/RuLogic-30M-Base

## Resumen

RuLogic-30M-Base es un modelo de lenguaje de tipo base (preentrenado desde cero, sin ajuste supervisado posterior) desarrollado por el usuario mryouegor bajo el paraguas del proyecto RuLogic-30M. Con 30.292.352 parámetros reales (unos 60 MB en BF16 en formato safetensors), está especializado en ruso y orientado a tareas de matemáticas y lógica, con un entrenamiento declarado de 1.200 millones de pasos sobre 944 millones de tokens rusos únicos y un 0 % de contenido de programación.

El modelo se presenta como la versión base de la familia RuLogic-30M, cuya iteración conversacional y de razonamiento (v2.1 AUTO) se publica por separado. Su relevancia radica en ser un experimento de preentrenamiento from scratch de escala muy reducida, pensado para explorar hasta dónde llega un modelo de 30M de parámetros en tareas de razonamiento en ruso, y en servir de punto de partida para ajustes posteriores (SFT) dentro del mismo proyecto.

La información disponible es escasa: la model card se limita a datos de preentrenamiento, pérdida de validación y dos resultados parciales del benchmark MERA. No se detallan la arquitectura interna, la composición exacta del dataset ni los hiperparámetros de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla la configuración interna; no disponible) |
| Parámetros totales | 30.292.352 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16 según la model card) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura más allá de tratarse de un modelo base preentrenado desde cero. Por el tamaño (30,29M de parámetros) y la nomenclatura habitual en modelos pequeños de este tipo, se trata presumiblemente de un transformer decoder-only, pero no se confirman número de capas, dimensión oculta, cabezas de atención ni función de activación. Tampoco se indica la longitud de contexto nativa.

El preentrenamiento se declara sobre 1.200 millones de pasos con 944 millones de tokens rusos únicos, compuestos por el subconjunto de mayor calidad (top 2 %) de `epfml/FineWeb2-HQ`, la Wikipedia en ruso y textos rusos de matemáticas y lógica, con un 0 % de código de programación. No se mencionan fases de RLHF, DPO ni SFT (es explícitamente un modelo previo a SFT). La pérdida de validación reportada es de 2,0185, equivalente a una perplejidad de validación de 7,53.

## Capacidades

- Generación de texto en ruso a partir de continuación de prompt (modelo base, sin formato de instrucciones).
- Razonamiento matemático y lógico básico, según los resultados parciales en MERA (MathLogicQA y SimpleAr).
- Capacidad multilingüe limitada al ruso; no se declaran otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Al ser un modelo base, no está ajustado para diálogo ni para seguir instrucciones.

## Casos de uso

- Investigación sobre preentrenamiento a pequeña escala: sirve como referencia reproducible para estudiar el efecto del tamaño del dataset (944M de tokens) y de la composición (sin código) en un modelo de 30M de parámetros en ruso.
- Punto de partida para SFT: al ser la versión base de la familia RuLogic-30M, es el checkpoint adecuado para aplicar ajuste supervisado orientado a matemáticas o lógica en ruso.
- Evaluación comparativa de modelos pequeños en ruso: permite medir líneas base frente a alternativas como ruGPT2-125M en tareas de MERA.
- Generación de texto ruso con restricciones de recursos: su tamaño (unos 60 MB en BF16) permite ejecución en CPU y en dispositivos de muy baja memoria.
- Experimentos de destilación o poda: su reducido tamaño lo hace útil como estudiante en pipelines de destilación desde modelos mayores en ruso.
- Docencia y divulgación: ejemplo manejable de entrenamiento from scratch y de evaluación zero-shot y few-shot en benchmarks rusos.

## Benchmarks y rendimiento

| Benchmark | Configuración | RuLogic-30M-Base | ruGPT2-125M |
|---|---|---|---|
| MERA / MathLogicQA | zero-shot (base) | 28,5 % | 24,0 % |
| MERA / SimpleAr | 3-shot (base) | 2,5 % | 0,0 % |
| Pérdida de validación (preentrenamiento) | — | 2,0185 (ppl 7,53) | No disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (unos 60 MB de pesos más memoria de activaciones y KV cache, esta última dependiente de una longitud de contexto no documentada).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también viable en CPU.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, RTX 3050, RTX 4060 y superiores; incluso en iGPU y en Raspberry Pi con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: PyTorch nativo (pesos safetensors); para otros runners sería necesaria una conversión previa a GGUF para llama.cpp u Ollama. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RuLogic-30M-Base | 30,29M | No disponible | Ruso, matemáticas y lógica, base | MIT | Hugging Face |
| ruGPT2-125M | 125M | No disponible en esta ficha | Ruso, generación de texto | No disponible en esta ficha | Hugging Face |
| RuLogic-30M (v2.1 AUTO) | ~30M | No disponible | Ruso, chat y razonamiento (SFT) | MIT (según proyecto) | Hugging Face |

La comparación directa con ruGPT2-125M solo está respaldada por los dos resultados de MERA recogidos en la model card; no hay datos suficientes para comparar contexto, throughput ni otros benchmarks.

## Limitaciones y advertencias

- Modelo base sin SFT: no sigue instrucciones ni mantiene formato conversacional; su uso directo produce continuaciones de texto.
- Tamaño muy reducido (30M de parámetros): alta probabilidad de incoherencias, repeticiones y alucinaciones en generaciones largas.
- Entrenado exclusivamente en ruso: el rendimiento en castellano u otros idiomas no está soportado ni evaluado.
- Sin datos de código en el preentrenamiento (0 % declarado): no es adecuado para tareas de programación.
- Resultados de benchmarks muy limitados (dos tareas de MERA) y con valores absolutos bajos (2,5 % en SimpleAr 3-shot), lo que limita las conclusiones sobre su calidad real.
- No se documentan sesgos, filtros de seguridad ni evaluación de toxicidad; se desconoce el comportamiento en dominios sensibles.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar el LICENSE del repositorio antes de desplegar.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/mryouegor/RuLogic-30M-Base
- Modelo conversacional v2.1 AUTO: https://huggingface.co/mryouegor/RuLogic-30M
- Repositorio GitHub del proyecto: https://github.com/JaverHEyGG/RuLogic-30M
- Dataset de preentrenamiento citado: https://huggingface.co/datasets/epfml/FineWeb2-HQ
