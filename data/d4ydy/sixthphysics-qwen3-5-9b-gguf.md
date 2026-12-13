# d4ydy/sixthphysics-qwen3.5-9b-GGUF

## Resumen

SixthPhysics-Qwen3.5-9B-GGUF es una compilación cuantizada en formato GGUF del modelo SixthPhysics-Qwen3.5-9B, un ajuste fino supervisado (SFT) mediante LoRA sobre Qwen/Qwen3.5-9B. Lo desarrolla el proyecto independiente SixthPhysics (d4ydy) y está especializado en la generación de preguntas de física preuniversitaria siguiendo un arnés neuro-simbólico de dos turnos. El modelo cubre simultáneamente tres especificaciones: IB Physics (primera evaluación 2025, SL y HL), UK A-Level Physics (DfE/AQA 7408, Year 12 y Year 13) y NCUK International Foundation Year Physics (IFYPH005).

El problema que resuelve es la generación automática de ítems de evaluación de física con verificación simbólica y renderizado SVG, orientada a una aplicación de práctica en vivo (sixthphysics.co.uk). El modelo emite JSON limpio en dos turnos: el primero propone un escenario (`propose_scenario`) y el segundo redacta el paquete completo de la pregunta (`author_package`). Está entrenado para funcionar con el prefijo de pensamiento vacío, de modo que la inferencia debe realizarse con el modo de razonamiento desactivado para obtener la salida JSON directa.

El modelo base Qwen3.5-9B tiene 8.953.803.264 parámetros y una torre de visión que se congela durante el ajuste; el export GGUF contiene únicamente el backbone de texto. La licencia es Apache 2.0 y el idioma declarado es inglés. Es relevante para desarrolladores que necesiten un modelo local pequeño (cabe en GPU de 8 GB en Q4_K_M) especializado en un dominio educativo concreto y con un arnés de generación verificable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste LoRA fusionado; torre de visión congelada, export de texto |
| Parámetros totales | 8.953.803.264 (~8,95 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en el Modelfile y en los ejemplos) |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); LoRA en bf16 disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de ~8,95 B de parámetros con torre de visión. El ajuste se realizó mediante LoRA SFT (`round1_sft_core`, checkpoint `ckpt-1.0ep`) fusionado limpiamente en el modelo base; la torre de visión se mantuvo congelada y el export GGUF contiene solo el backbone de texto para inferencia local en CPU y GPU de consumo. El adaptador LoRA en bf16 se publica por separado en d4ydy/sixthphysics-qwen3.5-9b-lora.

El entrenamiento se apoya en el dataset d4ydy/sixthphysics-bench-and-bank, de datos sintéticos generados de forma independiente (el autor declara explícitamente que no se usaron exámenes oficiales con copyright de IBO, AQA, Pearson Edexcel, Cambridge OCR, Cambridge International, WJEC/Eduqas ni NCUK). La innovación técnica destacable es el arnés neuro-simbólico de dos turnos: el modelo fue ajustado con el prefijo de pensamiento vacío de Qwen3.5 (etiquetas think vacías) para que ambos turnos emitan JSON crudo de inmediato, lo que exige desactivar el razonamiento en inferencia. Se menciona además una auditoría de legibilidad CEFR y una evaluación con intervalos de confianza Wilson al 95 % sobre el modelo campeón en bf16.

## Capacidades

- Generación de texto especializada en física preuniversitaria (IB, A-Level, NCUK) con salida JSON estructurada en dos turnos.
- Generación de preguntas de evaluación en formatos MCQ y estructurado, con verificación simbólica por solver en el arnés externo.
- Soporte de tool use / function calling a través del arnés neuro-simbólico que orquesta los dos turnos.
- Razonamiento multi-paso dentro del pipeline de generación (propuesta de escenario y autoría del paquete).
- Salida compatible con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo en clientes que hablan el protocolo OpenAI.
- Capacidad multilingüe limitada al inglés según la model card.
- Renderizado SVG de las preguntas generadas (gestionado por el arnés, no por el modelo en sí).
- Modo de pensamiento desactivable: el modelo está ajustado para funcionar mejor con el razonamiento apagado.

## Casos de uso

- Generación de bancos de preguntas de física para IB HL/SL: el modelo produce escenarios y paquetes JSON verificables por solver, adecuados para alimentar una plataforma de práctica como sixthphysics.co.uk.
- Creación de ítems de A-Level (Year 12 y Year 13) con la convención correcta de g = 9,81 m s^-2: útil para docentes que necesitan material alineado con AQA 7408.
- Material para NCUK IFY Physics (semestres 1 y 2): el modelo conoce la convención de g = 9,81 m s^-2 y los dominios de mecánica y circuitos.
- Práctica adaptativa en local: al caber en una GPU de 8 GB en Q4_K_M, permite desplegar un generador de preguntas en un portátil o MacBook sin depender de la nube.
- Integración en pipelines educativos con salida JSON: la emisión directa de JSON sin etiquetas think facilita el parseo automático y la validación con un solver simbólico.
- Evaluación comparativa de modelos pequeños en dominio educativo: el dataset y benchmark publicados permiten reproducir la evaluación del autor sobre el modelo campeón en bf16.
- Prototipado de asistentes de estudio con tool calling: el arnés de dos turnos sirve como plantilla para orquestar generación y verificación en otros dominios científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de una sección de benchmarks del modelo campeón en bf16 (con intervalos de confianza Wilson al 95 %, re-puntuaciones con gate endurecido y auditoría de legibilidad CEFR), pero el contenido numérico no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada (contexto 8K): Q4_K_M ~7,5 GB; Q6_K ~9,5 GB; Q8_0 ~11,5 GB.
- GPU recomendadas: Q4_K_M en GPU de 8 GB; Q6_K en GPU de 10–12 GB; Q8_0 en GPU de 12–16 GB. En Apple Silicon, Q4_K_M en MacBook de 16 GB, Q6_K en 16 GB de memoria unificada y Q8_0 en 16+ GB de RAM.
- Cabe en GPU de consumo: sí, en Q4_K_M con 8 GB de VRAM; Q6_K y Q8_0 requieren 10–16 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/d4ydy/sixthphysics-qwen3.5-9b-GGUF:Q4_K_M`), llama.cpp (`llama-server` con `--jinja --reasoning off`), LM Studio (servidor local en `http://127.0.0.1:1234/v1`) y cualquier backend compatible con la API OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SixthPhysics-Qwen3.5-9B-GGUF | ~8,95 B | 8192 (recomendado) | Física IB/A-Level/NCUK, JSON de dos turnos | Apache 2.0 | GGUF en HF, Ollama, LM Studio |
| Qwen/Qwen3.5-9B (base) | ~8,95 B | no disponible | Propósito general | no disponible | HF |
| d4ydy/sixthphysics-qwen3.5-9b-lora | ~8,95 B (adaptador) | no disponible | Mismo dominio, formato LoRA bf16 | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado para un arnés de dos turnos concreto; fuera de ese flujo su comportamiento puede degradarse.
- Requiere desactivar el razonamiento (`--reasoning off`, `think: false`) para obtener JSON limpio; con el modo de pensamiento activo la salida puede no ser parseable.
- Idioma limitado al inglés; no se declara soporte de castellano ni de otras lenguas.
- Riesgo de alucinación en contenido físico: el propio arnés incorpora verificación por solver, lo que sugiere que la salida del modelo no es fiable sin validación simbólica.
- Contexto recomendado de 8192 tokens; no se documenta la ventana máxima real del modelo base.
- El proyecto es independiente y no está afiliado a IBO, AQA, Pearson Edexcel, Cambridge OCR, Cambridge International, WJEC/Eduqas ni NCUK; no debe presentarse como material oficial.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar la nota de independencia y las marcas registradas de los organismos educativos citados.
- Solo se publican tres cuantizaciones GGUF; no hay versiones de menor precisión (Q2, Q3) ni pesos en safetensors del modelo fusionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-GGUF
- Adaptador LoRA bf16: https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-lora
- Dataset y benchmark: https://huggingface.co/datasets/d4ydy/sixthphysics-bench-and-bank
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicación de práctica: https://sixthphysics.co.uk
- Código fuente: https://github.com/sixthphysics/sixthphysics
- Contacto legal: legal@sixthphysics.co.uk
