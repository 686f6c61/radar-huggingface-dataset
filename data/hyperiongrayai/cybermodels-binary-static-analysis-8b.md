# HyperionGrayAI/cybermodels-binary-static-analysis-8b

## Resumen

HyperionGrayAI/cybermodels-binary-static-analysis-8b es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, desarrollado por Hyperion Gray como parte de su familia Cybermodels v0.4. Está especializado en análisis estático defensivo de binarios y verificación de mitigaciones de explotación: inspección de ELF/PE, flujos de trabajo con radare2, comprobación de endurecimiento (PIE, RELRO, NX, CFI, canarios) y triaje aislado de malware con enfoque defensivo.

El adaptador se entrenó con una técnica que el autor denomina GPUless native averaged MeZO + pTPU VNNI, con adaptación sparse de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El repositorio incluye el adaptador en safetensors, un índice SQLite FTS5 de referencia offline y un LoRA en formato GGUF v3 para llama.cpp.

Es relevante porque demuestra un patrón de especialización de bajo coste (LoRA de rango bajo entrenado sin GPU dedicada) sobre un modelo de 8B con licencia Apache 2.0, orientado a un dominio técnico concreto y con evaluación pública de held-out. El modelo base Qwen3-8B aporta la ventana de contexto y las capacidades generales; el adaptador añade conocimiento de dominio en seguridad defensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA PEFT de rango 8 sparse sobre `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors y GGUF v3 LoRA; no se detallan cuantizaciones del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`), `adapter_config.json`, GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado a Qwen/Qwen3-8B, un transformer de 8B parámetros. El adaptador aplica una adaptación sparse de rango 8 sobre la capa `lm_head`, lo que concentra la especialización en la proyección de salida hacia el vocabulario. Según la model card, el entrenamiento se realizó con GPUless native averaged MeZO (Zero-Order optimization) combinado con pTPU VNNI, una técnica de optimización de orden cero que evita el cálculo de gradientes completos y reduce los requisitos de memoria durante el ajuste.

El autor declara explícitamente que no hubo fuga de pasajes entre los splits de entrenamiento y held-out ("zero passage leakage"), lo que refuerza la validez de la evaluación publicada. El repositorio incluye además un índice SQLite FTS5 de referencia offline (`references.sqlite`) para recuperación aumentada (RAG) y un `release.json` con procedencia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto especializada en seguridad defensiva y conocimiento técnico de sistemas.
- Análisis estático de binarios ELF y PE.
- Flujos de trabajo con radare2 (inspección, desensamblado, análisis de símbolos).
- Verificación de mitigaciones de endurecimiento de binarios: PIE, RELRO, NX, CFI y canarios de pila.
- Triaje aislado de malware con enfoque estrictamente defensivo.
- Integración con recuperación aumentada mediante el índice FTS5 incluido (`references.sqlite`).
- Capacidades generales heredadas de Qwen3-8B (razonamiento, código, matemáticas, tool calling, agentes), aunque la model card no las detalla ni las evalúa para el adaptador.
- Soporte multilingüe: limitado al inglés según la metadata del modelo.

## Casos de uso

- Triaje de binarios sospechosos en un SOC: el modelo puede guiar la inspección estática de muestras ELF/PE, enumerar secciones y símbolos y proponer comandos de radare2, apoyándose en el índice FTS5 para recuperar referencias técnicas antes de responder.
- Auditoría de endurecimiento en pipelines de build: permite verificar automáticamente si un binario compilado tiene PIE, RELRO, NX, CFI y canarios activos, y explicar el impacto de cada mitigación ausente en un informe de release.
- Análisis forense de malware aislado: en un entorno sin red y sin ejecución, el modelo ayuda a interpretar cadenas, imports y cabeceras de una muestra y a clasificar su comportamiento probable de forma defensiva.
- Asistente de documentación de seguridad interna: genera explicaciones técnicas de hallazgos de análisis estático para equipos de desarrollo que no son especialistas en seguridad, usando el índice de referencias para fundamentar las respuestas.
- Formación de analistas junior: el modelo sirve como tutor interactivo sobre flujos de radare2 y criterios de verificación de mitigaciones, con respuestas ancladas en el corpus de referencia incluido.
- Evaluación de cadena de suministro de software: integrado en un pipeline de CI, el adaptador puede revisar artefactos binarios de terceros y señalar configuraciones de compilación inseguras antes de su despliegue.
- Clasificación y enriquecimiento de alertas: como componente de un sistema RAG con el índice FTS5, ayuda a priorizar alertas de análisis binario y a redactar resúmenes técnicos para el analista.

## Benchmarks y rendimiento

La model card publica una evaluación held-out con dos condiciones (sin recuperación y con recuperación FTS5), comparando el modelo base y el adaptador LoRA:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2272 | 42,03 % | 41,81 % | 3,630 | 3,530 |
| Con recuperación FTS5 (`test-rag`) | 2847 | 87,39 % | 88,02 % | 0,944 | 0,862 |

Observaciones: sin recuperación, el adaptador no mejora la precisión Top-1 del base (41,81 % frente a 42,03 %), aunque sí reduce la NLL (3,530 frente a 3,630). Con recuperación FTS5, el adaptador mejora ligeramente la precisión (88,02 % frente a 87,39 %) y reduce la NLL (0,862 frente a 0,944). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre Qwen3-8B, los requisitos de memoria vienen determinados por el modelo base y su cuantización, no por el adaptador.
- GPU recomendadas: no disponible. El autor destaca que el entrenamiento se realizó sin GPU (GPUless MeZO + pTPU VNNI), pero no especifica hardware de inferencia.
- Cabe en GPU de consumo: no disponible; depende de la cuantización elegida para Qwen3-8B.
- Opciones de despliegue: el repositorio incluye un LoRA en GGUF v3 (`adapter.gguf`) para llama.cpp, además del adaptador PEFT en safetensors para cargar con la librería `peft` sobre el modelo base. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros adaptadores o modelos especializados en seguridad defensiva. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-8B (modelo base, licencia Apache 2.0, 8B parámetros, contexto y cuantizaciones definidos por el modelo base), pero no se han encontrado datos de benchmarks comparativos con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-binary-static-analysis-8b (LoRA sobre Qwen3-8B) | No disponible (adaptador rango 8) | No disponible | Top-1 88,02 % con RAG FTS5 (held-out propio) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en inglés y en un dominio técnico acotado, el comportamiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: la evaluación sin recuperación muestra una precisión Top-1 de 41,81 %, lo que indica que el adaptador por sí solo no garantiza respuestas correctas; el uso con el índice FTS5 es la condición recomendada (88,02 %).
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés; no se especifica la longitud de contexto efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen/Qwen3-8B.
- Alcance estrictamente defensivo: la model card declara que el modelo cubre solo seguridad defensiva e ingeniería de sistemas; no está orientado a usos ofensivos.
- Caveats para producción: el repositorio tiene un tamaño de 0,0 GB y el recuento de parámetros no está verificado; las métricas publicadas provienen de una evaluación held-out propia del autor, no de benchmarks independientes. No se detallan requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe medirse directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-binary-static-analysis-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
