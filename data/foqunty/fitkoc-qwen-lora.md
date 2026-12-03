# foqunty/fitkoc-qwen-lora

## Resumen

FitCoach es un adaptador LoRA entrenado por Sedat Çoban sobre el modelo base Qwen3-4B-Instruct-2507 de Unsloth. Su propósito es convertir un modelo generalista de 4B parámetros en un asistente conversacional especializado en fitness y nutrición en turco coloquial, capaz de invocar cuatro herramientas (búsqueda de ejercicios, generación de programas de entrenamiento, cálculo de calorías y planes de comida) mediante function calling estructurado.

El modelo resuelve un problema muy concreto: hacer que un LLM pequeño emita llamadas a herramientas con esquemas JSON correctos en turco, un idioma con poca representación en los conjuntos de instrucciones de tool calling. El autor reporta que el modelo base acierta la herramienta en 3 de 8 escenarios equilibrados, mientras que FitCoach lo hace en 8 de 8, a costa de un aumento notable de llamadas innecesarias (32 sobre 79 turnos de texto frente a 5 del base).

La relevancia del proyecto es metodológica más que de rendimiento bruto: documenta con detalle el proceso de fine-tuning con Unsloth en una GPU T4 gratuita de Colab, publica el dataset, los scripts de evaluación y una comparación honesta de ganancias y costes, incluyendo un conjunto de test escrito a mano y un scorer corregido tras cuatro revisiones externas. No es un modelo de propósito general ni compite en benchmarks estándar; es un caso de estudio de especialización vertical con LoRA sobre un modelo de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No especificados en el repo LoRA; existe una versión GGUF publicada aparte (foqunty/fitkoc-qwen-gguf) para Ollama |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros. El fine-tuning se realiza con LoRA mediante Unsloth, lo que permite ejecutar el entrenamiento en una GPU T4 gratuita de Colab. El adaptador se distribuye como pesos PEFT en safetensors y ocupa 0,4 GB en el repositorio.

El entrenamiento se apoya en un dataset propio, foqunty/fitkoc-tool-calling-tr, con conversaciones que incluyen llamadas a cuatro herramientas con esquemas fijos: egzersiz_ara (búsqueda de ejercicios sobre una base de 83 ejercicios), antrenman_programi_olustur (programas semanales de 1 a 7 días), kalori_hesapla (cálculo Mifflin-St Jeor con factor de actividad y macros) y beslenme_plani_olustur (planes de 2 a 6 comidas con restricciones dietéticas y alergias). El modelo se entrena con un system prompt fijo y los cuatro esquemas de herramientas, y el autor verifica que las 217 de 217 llamadas del conjunto de entrenamiento reproducen su resultado registrado con el código real de las herramientas. Existe una versión v4 del dataset (361 conversaciones) construida pero no entrenada, que añade 84 conversaciones con preguntas de aclaración cuando falta información.

## Capacidades

- Generación de texto conversacional en turco coloquial, con registro informal ("kanka").
- Function calling / tool calling estructurado con cuatro herramientas de dominio fitness y nutrición.
- Emisión de llamadas con argumentos tipados (cadenas, enteros, enums como actividad y objetivo).
- Planificación de entrenamientos semanales según días disponibles, equipamiento y nivel.
- Cálculo de calorías diarias y macros a partir de sexo, edad, altura, peso, actividad y objetivo.
- Generación de planes de comida con restricciones veganas, vegetarianas y alergias.
- Razonamiento multi-paso encadenado: cálculo de calorías, uso del resultado y generación del plan en turnos sucesivos (mejorado en el dataset v4, no entrenado).
- Capacidades multilingües limitadas al turco; no se documenta soporte de otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de fitness conversacional en turco: el modelo mantiene diálogos multi-turno, recoge los datos del usuario (sexo, edad, altura, peso, actividad, objetivo) y emite la llamada a kalori_hesapla con los seis argumentos requeridos. Es adecuado porque el fine-tuning específico reduce los fallos de esquema en turco frente al base.
- Generación de rutinas de gimnasio personalizadas: a partir de días disponibles, equipamiento y nivel, invoca antrenman_programi_olustur y devuelve un programa semanal. Útil en apps de entrenamiento que necesitan estructura de planificación sin lógica de negocio codificada a mano.
- Búsqueda de ejercicios por grupo muscular: egzersiz_ara permite consultar los 83 ejercicios de la base por músculo, equipamiento o nivel, integrándose en interfaces de exploración de catálogo.
- Planificación nutricional con restricciones: beslenme_plani_olustur genera menús de 2 a 6 comidas respetando dietas veganas o vegetarianas y alergias declaradas, con verificación de todas las restricciones en el menú final.
- Backend de chatbot para apps de salud y bienestar en turco: el adaptador se puede servir con Ollama (GGUF) o PEFT sobre el base, y el autor publica una app de referencia con validaciones adicionales en código (detección de valores inventados y alergias omitidas).
- Investigación sobre tool calling en idiomas de bajos recursos: el proyecto sirve como caso reproducible de especialización con LoRA en una T4, con dataset, scripts de evaluación y análisis de costes publicados.
- Prototipado de agentes de dominio vertical: el patrón modelo → llamada a herramienta → código real → respuesta se documenta en scripts ejecutables (demo_toolcall.py) que sirven de plantilla para otros dominios.

## Benchmarks y rendimiento

Los resultados publicados por el autor no son benchmarks estándar (MMLU, HumanEval, GSM8K) sino evaluaciones propias sobre dos conjuntos: 8 escenarios equilibrados con información completa y 79 turnos de texto escritos a mano.

| Metrica | Base Qwen3-4B-Instruct | FitCoach (LoRA) |
|---|---|---|
| Herramienta correcta (8 escenarios completos) | 3/8 | 8/8 |
| Criterio estricto "request met" (11 casos) | 2/11 | 6/11 |
| Llamadas innecesarias (79 turnos de texto) | 5/79 | 32/79 |
| Precisión de argumentos (lenient) | 42,9% | 42,9% |
| Herramienta correcta (test escrito a mano) | 71,4% | 57,1% |

El autor señala que la mejora en la emisión de llamadas con información completa viene acompañada de un aumento de llamadas innecesarias (más de seis veces) y de un descenso en la precisión de la herramienta correcta en el test manual. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parámetros; en FP16 requiere aproximadamente 8 GB, en cuantización de 4 bits alrededor de 3-4 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizó en una T4 de Colab; para inferencia es suficiente una GPU consumer con 8 GB o más.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; el autor demuestra la ejecución en un Apple M4 vía Ollama.
- Opciones de despliegue: Ollama con el GGUF publicado (foqunty/fitkoc-qwen-gguf), PEFT sobre el base con transformers, y scripts propios de evaluación y demo. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FitCoach (este) | 4B + LoRA | No disponible | Especializado, 8/8 en escenarios completos | Apache 2.0 | Hugging Face (LoRA y GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Generalista, 3/8 en escenarios completos | Apache 2.0 | Hugging Face |
| Otros modelos de 4B con tool calling | No disponible | No disponible | No evaluado en turco en esta información | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el proyecto no demuestra mejor coaching general: las 79 respuestas de texto del test siguen pendientes de evaluación humana (0/79 juzgadas).
- Aumento significativo de llamadas innecesarias: 32 sobre 79 turnos de texto frente a 5 del base, en su mayoría por inventar información que el usuario no ha proporcionado.
- Descenso en la precisión de la herramienta correcta en el test manual (de 71,4% a 57,1%) y ausencia de mejora en la precisión de argumentos (42,9% en ambos).
- Riesgo de alucinación de valores: el autor implementa comprobaciones en la app para detectar valores inventados y alergias omitidas, lo que indica que el modelo por sí solo no las evita de forma fiable.
- El modelo está entrenado con un system prompt fijo y cuatro esquemas de herramientas; usarlo con otros prompts o herramientas puede degradar el comportamiento.
- Soporte limitado al turco; no se documenta rendimiento en otros idiomas.
- La app de demostración se ejecuta en un portátil mediante túnel de Cloudflare, con disponibilidad intermitente y dirección cambiante.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios términos que deben respetarse.
- La versión v4 del dataset está construida pero no entrenada; las mejoras anunciadas (reducción de llamadas innecesarias) no están verificadas en pesos.

## Enlaces

- Modelo LoRA en Hugging Face: https://huggingface.co/foqunty/fitkoc-qwen-lora
- Dataset: https://huggingface.co/datasets/foqunty/fitkoc-tool-calling-tr
- GGUF para Ollama: https://huggingface.co/foqunty/fitkoc-qwen-gguf
- Repositorio de fine-tuning: https://github.com/foqunty/fitkoc-finetune
- App de referencia: https://github.com/foqunty/fitkoc-app
- Notebook de entrenamiento: https://colab.research.google.com/github/foqunty/fitkoc-finetune/blob/main/notebooks/fitkoc_finetune_unsloth.ipynb
- Dataset v4: https://github.com/foqunty/fitkoc-finetune/blob/main/data/sentetik_v4.jsonl
- Estadísticas del dataset v4: https://github.com/foqunty/fitkoc-finetune/blob/main/results/v4_data_stats.json
- Página de portafolio del autor: https://foqunty.github.io/#/fine-tune
- Demo en vivo: https://pin-hopefully-rankings-sage.trycloudflare.com
