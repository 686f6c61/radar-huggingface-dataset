# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1` es un adaptador PEFT/QLoRA de tipo LoRA que se aplica sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario ahmedelgebaly en el contexto de un trabajo academico (identificado en la model card como "AAST Scenario 3.2") orientado a mejorar el rendimiento en tareas de respuesta a preguntas (question answering) mediante un entrenamiento secuencial en dos fases: primero con el dataset cientifico SciQ y despues con SQuAD v1.

El adaptador no es un modelo independiente: requiere descargar el modelo base de Meta (8.000 millones de parametros, licencia Llama 3.1 Community) y cargar encima los pesos LoRA (r=16, alpha=32, dropout=0.05), que ocupan apenas 0.2 GB en el repositorio. La relevancia de esta ficha es limitada desde el punto de vista de produccion: se trata de un checkpoint experimental de una barrida de epocas (epoch sweep), con cero descargas y cero likes en el momento de la consulta, y sin benchmarks publicados mas alla de la perdida de validacion.

El interes tecnico esta en el enfoque de entrenamiento continuado (continued fine-tuning): el adaptador parte de otro adaptador previo (SciQ-QLoRA-e1) y lo afina adicionalmente sobre SQuAD, lo que ilustra una estrategia de curriculum learning aplicada a QA extractivo y generativo sobre un modelo instruct ya alineado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens, pero el adaptador se entreno con secuencias de 512) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador en si se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama 3.1 8B Instruct, un transformer decoder-only con atencion por cabezas agrupadas (GQA) y RoPE. El ajuste se realiza con QLoRA en 4-bit NF4, cargando el adaptador padre mediante `lora_model_dir` para un entrenamiento continuado en dos etapas: la primera sobre SciQ (preguntas de ciencia) y la segunda sobre `seq_sciq_then_squad.jsonl`, un fichero en formato Alpaca que combina SciQ con SQuAD. La validacion se hace contra SQuAD v1.

Los hiperparametros documentados son: LoRA r=16, alpha=32, dropout=0.05; 1 epoca en la etapa 2; 2.790 pasos de entrenamiento; longitud de secuencia 512; learning rate 2e-4 con scheduler cosine; batch efectivo de 16. El framework es Axolotl 0.17.0.dev0 con PEFT 0.19.1. La perdida de validacion final es 0.9272 (PPL 2.5275), con un minimo de 0.9230 en el paso 2.500; el autor advierte que el checkpoint final no es el de menor perdida, lo que sugiere cierto sobreajuste tardio. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la mencion a SciQ y SQuAD.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas, heredadas del modelo base Llama 3.1 8B Instruct.
- Respuesta a preguntas de dominio cientifico (SciQ) y de comprension lectora extractiva (SQuAD v1).
- Formato instruct con soporte de roles system/user/assistant del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no validado especificamente tras el ajuste).
- Capacidades multilingues del modelo base (no evaluadas en el adaptador; idiomas no documentados).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Respuesta a preguntas sobre textos cientificos: el adaptador se entreno especificamente con SciQ, por lo que puede emplearse para responder preguntas de ciencia a partir de contexto, aunque su validacion final se hizo sobre SQuAD y no sobre SciQ.
- Comprension lectora extractiva: dado un parrafo y una pregunta, el modelo puede localizar y formular la respuesta, aprovechando el ajuste sobre SQuAD v1.
- Prototipado academico de curriculum learning: sirve como referencia para reproducir experimentos de entrenamiento secuencial SciQ -> SQuAD con QLoRA.
- Base para experimentos de fine-tuning adicional: al ser un adaptador PEFT ligero (0.2 GB), es facil de cargar, combinar o continuar entrenando en un unico GPU.
- Evaluacion comparativa de checkpoints: los cinco hermanos del epoch sweep permiten estudiar el efecto del numero de epocas sobre la perdida de validacion.
- Docencia y formacion: util para demostrar el flujo completo de Axolotl + PEFT + QLoRA en un caso real de QA.
- No se recomienda como sistema de QA en produccion sin evaluacion adicional, dado que no hay benchmarks publicados ni validacion fuera de SQuAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Unicamente se documentan metricas de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD v1) | 0.9272 |
| Perplejidad de validacion final | 2.5275 |
| Perdida de validacion minima | 0.9230 (paso 2.500) |
| Pasos de entrenamiento | 2.790 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en BF16 requiere aproximadamente 16 GB; en cuantizacion 4-bit (GGUF Q4) puede bajar a unos 5-6 GB. El adaptador anade una sobrecarga minima.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4080 o superiores para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, con cuantizacion (por ejemplo RTX 3060 12 GB en Q4, o RTX 4090 en BF16).
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1) | 8B (base) + LoRA | no disponible (base 128k) | QA cientifico y extractivo via QLoRA | llama3.1 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8B | 128k | Instruct generalista | llama3.1 | Hugging Face, ampliamente usado |
| Adaptador padre SciQ-QLoRA-e1 | 8B (base) + LoRA | no disponible | QA cientifico (solo SciQ) | llama3.1 | Hugging Face |
| Hermanos del epoch sweep (e2-e5) | 8B (base) + LoRA | no disponible | Mismo escenario, distinto numero de epocas | llama3.1 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama 3.1 8B Instruct.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; el ajuste en QA no elimina la posibilidad de respuestas inventadas fuera del contexto.
- Limitaciones de contexto: el adaptador se entreno con secuencias de 512 tokens, por lo que su comportamiento con contextos largos no esta validado aunque el modelo base soporte 128k.
- Idiomas: no documentados; el ajuste se hizo presumiblemente en ingles (SciQ y SQuAD son datasets en ingles).
- Licencia: hereda la Llama 3.1 Community License, que impone restricciones de uso comercial y requiere aceptar la licencia de Meta en el modelo base.
- Sobreajuste: el autor advierte que la perdida de validacion sube tras el paso 2.500 y que el checkpoint final no es el de menor perdida.
- Madurez: cero descargas y cero likes; sin benchmarks publicados; no apto para produccion sin evaluacion propia.
- Dependencia del modelo base: requiere descargar pesos con gating de Meta.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1
- Adaptador padre (SciQ-QLoRA-e1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
