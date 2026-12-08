# akshitgupta9162/gst-qwen3-4b-sft

## Resumen

gst-qwen3-4b-sft es un adaptador LoRA desarrollado por akshitgupta9162 para el modelo base Qwen/Qwen3-4B-Instruct-2507, entrenado mediante supervisión fina (SFT) con la herramienta Halo sobre episodios de llamadas a herramientas en entornos de cumplimiento del GST (impuesto sobre bienes y servicios) de la India. El adaptador se presentó a la competición White Circle Halo (pista de post-entrenamiento ft-hf) y su objetivo es que un modelo pequeño de 4.000 millones de parámetros aprenda a ejecutar tareas de presentación de declaraciones, conciliación de crédito fiscal y consultas normativas mediante el uso estructurado de herramientas.

La relevancia del modelo reside en su enfoque: en lugar de intentar resolver el dominio fiscal con conocimiento paramétrico, se entrena al modelo para invocar herramientas de un entorno simulado (gst-env) que evalúa cada tarea con código contra un solucionador de referencia. Esto convierte al adaptador en un caso de estudio de tool-use especializado y verificable, con resultados medidos por tiers que muestran mejoras muy desiguales según la tarea.

El adaptador se distribuye como pesos PEFT en safetensors (0,5 GB), con licencia Apache 2.0, y requiere servirse junto al modelo base Qwen3-4B-Instruct-2507. No se han publicado datos sobre idiomas soportados ni sobre la composición exacta del dataset de entrenamiento más allá de su carácter sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y se sirve sobre el base, que admite las cuantizaciones habituales |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Rango LoRA | 64, aplicado a todas las proyecciones de atención y MLP |
| Libreria | PEFT |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento consistió en un SFT con LoRA de rango 64 aplicado a todas las proyecciones de atención y MLP, durante una época, sobre siete datasets denominados `*-sft` correspondientes a siete entornos de cumplimiento GST (gst-env). Los datos son episodios de tool-call generados por un experto scriptado y son totalmente sintéticos, sin datos reales de contribuyentes.

La innovación metodológica es el uso del toolkit Halo para el entrenamiento y la evaluación: cada tarea se califica en código contra un solucionador de referencia, lo que permite medir tasas de éxito objetivas por tier en lugar de métricas de similitud textual. El entrenamiento se ejecutó en una única GPU H200 mediante el script `scripts/training/sft.py` con la receta `examples/gst/recipes/qwen3-4b-sft.yaml`. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso orientado a tareas.
- Uso de herramientas (tool calling / function calling) en formato compatible con el parser hermes de vLLM.
- Ejecución de flujos de trabajo sobre entornos simulados de cumplimiento GST: presentación (GSTR-3B), ciclo mensual, comprobación previa a presentación, importación desde portal/Tally, GSTR-1 y conciliación de crédito fiscal (ITC).
- Respuesta a preguntas normativas sobre reglas del GST dentro de la distribución de entrenamiento (tier gst_law_qa).
- Capacidades multilingües: no disponibles; el entrenamiento se centra en el dominio GST indio y no se documentan idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) específicas del adaptador.

## Casos de uso

- Automatización de conciliación de crédito fiscal (ITC): el adaptador alcanza una tasa de éxito de 0,912 en el tier gst_recon, por lo que es adecuado para orquestar la comparación entre libros de compras y formularios GSTR-2A/2B mediante llamadas a herramientas, con revisión humana posterior.
- Generación asistida de GSTR-1: con 0,225 de tasa de éxito en gst_gstr1, puede emplearse como primer borrador de la declaración de ventas dentro de un pipeline que valide cada línea contra el solucionador antes de la presentación.
- Asistente de ciclo mensual de cumplimiento: el tier gst_cycle obtiene 0,128, suficiente para prototipar un agente que encadene comprobaciones mensuales y derive los casos fallidos a un humano.
- Contestación de consultas normativas: el tier gst_law_qa alcanza 1,000 sobre las plantillas vistas en entrenamiento, útil para un chatbot interno de referencia de reglas del GST con preguntas de estructura similar a las de entrenamiento.
- Investigación en post-entrenamiento con verificación por código: sirve como referencia reproducible para estudiar cómo un LoRA de rango 64 sobre un modelo de 4B transfiere capacidades de tool-use a dominios con recompensa verificable.
- Evaluación de agentes en entornos simulados: el adaptador y el fork de Halo permiten montar un banco de pruebas de tool-use fiscal con Docker y una GPU, comparando el modelo base (0,001 de pass rate medio) con el adaptador (0,211).

## Benchmarks y rendimiento

Tasa media de éxito (pass rate) sobre los seis tiers retenidos, temperatura 0,7, tres ejecuciones de muestreo sobre semillas no usadas en entrenamiento (300 tareas de filing, 200 en el resto de tiers):

| Tier | Modelo base | gst-qwen3-4b-sft |
|---|---:|---:|
| gst_filing (GSTR-3B) | 0,001 | 0,000 |
| gst_cycle (ciclo mensual) | 0,000 | 0,128 |
| gst_prefile (comprobación previa) | 0,000 | 0,000 |
| gst_import (importación portal/Tally) | 0,000 | 0,000 |
| gst_gstr1 (GSTR-1) | 0,000 | 0,225 |
| gst_recon (conciliación ITC) | 0,003 | 0,912 |
| gst_law_qa (en distribución, fuera de la media) | 0,045 | 1,000 |
| Media de los seis tiers retenidos | 0,001 | 0,211 |

El tier gst_law_qa queda fuera de la media porque sus preguntas de evaluación cubren solo 3 de sus 9 plantillas y difieren de las de entrenamiento únicamente en fechas e importes, por lo que mide recuerdo de reglas vistas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,5 GB; el modelo base de 4B requiere aproximadamente 8-9 GB en FP16/BF16 y alrededor de 3-4 GB en cuantización de 4 bits.
- GPU recomendadas: el autor documenta entrenamiento en una H200; para inferencia basta una GPU con 16 GB o más, como RTX 4090, L40S, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en GPUs de 16 GB si se cuantiza el base.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules gst=akshitgupta9162/gst-qwen3-4b-sft` y parser de tool-call hermes; evaluación con `bash examples/gst/eval.sh /tmp/gst-eval --model Qwen/Qwen3-4B-Instruct-2507 --adapter akshitgupta9162/gst-qwen3-4b-sft` desde el fork de Halo (una GPU y Docker).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate GST (media 6 tiers) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| gst-qwen3-4b-sft | 4B + LoRA r64 | No disponible | 0,211 | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 0,001 | Apache 2.0 | Hugging Face |
| Alternativas de tool-use de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros adaptadores o modelos comparables en el dominio GST en la información proporcionada.

## Limitaciones y advertencias

- El adaptador falla por completo en tres tiers (gst_filing, gst_prefile, gst_import), con tasa 0,000; no debe usarse para presentar declaraciones reales.
- El autor advierte explícitamente que no se presente una declaración real a partir de la salida del modelo sin revisión humana.
- El tier gst_law_qa mide recuerdo de reglas vistas (3 de 9 plantillas, variaciones solo de fechas e importes), no generalización normativa.
- Los datos de entrenamiento son sintéticos y generados por un experto scriptado; pueden no cubrir la variabilidad de casos reales, errores de portal o normativa autonómica y estatal.
- Riesgo de alucinación en importes, fechas y referencias normativas fuera de la distribución entrenada.
- Sesgos conocidos: no documentados; el dominio es específico del GST indio y no se declaran idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento fiscal recae en el integrador.
- Requiere servir el modelo base junto al adaptador; no es un modelo autónomo.
- No se documentan límites de contexto propios del adaptador ni rendimiento en benchmarks generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshitgupta9162/gst-qwen3-4b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Toolkit Halo (fork con receta y script de evaluación `examples/gst/eval.sh`): no disponible como URL en la información proporcionada
- Competición White Circle Halo: no disponible como URL en la información proporcionada
