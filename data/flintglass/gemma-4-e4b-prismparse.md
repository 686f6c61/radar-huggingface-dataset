# flintglass/Gemma-4-E4B-PrismParse

## Resumen

Gemma-4-E4B-PrismParse es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-e4b-it, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Se trata de un VLM (vision-language model) especializado en OCR de documentos y parsing estructurado: convierte imagenes de recibos, facturas, tablas HTML y formulas matematicas en salida estructurada (JSON, HTML, LaTeX). El modelo parte de la arquitectura Gemma 4 en su variante "E4B" (edge, 4B), con 7.941.100.832 parametros totales segun los pesos safetensors del repositorio.

El problema que aborda es concreto: los VLM genericos rinden mal en extraccion de campos estructurados a partir de documentos reales. El autor reporta mejoras sustanciales frente al modelo base en cinco benchmarks de OCR documental, con un salto especialmente marcado en CORD-v2 (recibos) e Invoices (facturas). El ajuste se realizo con LoRA SFT en BF16 sobre 16.000 imagenes de documentos, sin solapamiento con el conjunto de evaluacion.

Su relevancia practica esta en que combina un tamano contenido (apto para despliegue en edge y portatiles), licencia permisiva Apache-2.0 y pesos GGUF con proyector visual (mmproj) para llama.cpp, lo que permite ejecutar OCR estructurado en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), familia Gemma 4, clase Gemma4ForConditionalGeneration |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa --ctx-size 8192) |
| Tipos de cuantizacion | BF16 (original); GGUF Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF con mmproj BF16 (946 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de google/gemma-4-e4b-it: un encoder de vision acoplado a un modelo de lenguaje de la familia Gemma 4, empaquetado como Gemma4ForConditionalGeneration. El ajuste fino conserva de forma explicita el encoder de vision y la configuracion del procesador originales, de modo que el cambio se concentra en la alineacion del decodificador con tareas de parsing documental.

El entrenamiento consistio en un SFT con LoRA (r=32, alpha=64) en precision completa BF16 y DDP, con fusion limpia de los adaptadores en el modelo nativo BF16 (sin saltos por NaN). El corpus de entrenamiento son 16.000 imagenes de documentos "commercial-safe" y estrictamente sin fuga de datos, que cubren recibos estructurados, facturas, tablas HTML, matematicas LaTeX y VQA documental. No se mencionan fases de RLHF o DPO en la informacion disponible. La innovacion principal no es arquitectonica sino de especializacion: un adaptador ligero sobre un VLM ya multimodal que fuerza salidas estructuradas y mejora la fidelidad de transcripcion.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline image-text-to-text).
- OCR de recibos con salida JSON estructurada (lineas de pedido, subtotal, impuestos, total).
- Extraccion de campos de facturas complejas a JSON.
- Extraccion de tablas HTML (formato PubTabNet) con metrica TEDS.
- OCR de matematicas impresas y manuscritas en LaTeX.
- VQA documental (preguntas sobre el contenido de documentos).
- Conversacion multimodal multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades multilingues heredadas del modelo base (etiqueta "multilingual").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, audio o agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de recibos en contabilidad: el modelo recibe la imagen del ticket y devuelve JSON con lineas, subtotal, impuestos y total, lo que permite alimentar un ERP o un pipeline de gastos sin transcripcion manual. El salto reportado en CORD-v2 (81,29% F1) lo hace adecuado para este flujo.
- Procesamiento de facturas en cuentas por pagar: extraccion de campos de facturas complejas a JSON (69,07% F1 reportado) para validacion automatica y conciliacion.
- Extraccion de tablas de informes y PDFs escaneados: genera HTML de tablas con 85,75% TEDS en PubTabNet, util para convertir documentos financieros o cientificos en datos tabulares.
- Conversion de formulas a LaTeX: transcripcion de matematicas impresas o manuscritas (87,32% de similitud de edicion normalizada) para digitalizar apuntes, examenes o papers.
- Asistente de Q&A sobre documentos: responde preguntas sobre el contenido de una imagen de documento (88,08% ANLS en DocVQA), apropiado para busqueda interna o soporte documental.
- Despliegue en edge o portatil: con la variante GGUF Q4_K_M (5,0 GB) y el mmproj (946 MB) se puede servir con llama.cpp en hardware consumer, util para procesamiento local de documentos sensibles sin enviar datos a la nube.
- Automatizacion de back-office en local: integracion en flujos donde la privacidad impide usar APIs externas, aprovechando la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Evaluacion en BF16, temperatura 0, mismos prompts y scripts deterministas, sobre 2.244 imagenes held-out. Comparativa frente al modelo base google/gemma-4-e4b-it:

| Benchmark | Metrica | Imagenes | Base | PrismParse | Delta |
|---|---|---:|---:|---:|---:|
| Macro media (5 benchmarks) | Macro primaria | 2.244 | 48,60% | 82,30% | +33,70 pts |
| CORD-v2 (recibos a JSON) | Field F1 | 100 | 8,10% | 81,29% | +73,19 pts |
| Invoices (facturas a JSON) | Field F1 | 76 | 3,88% | 69,07% | +65,19 pts |
| PubTabNet (tablas HTML) | TEDS | 500 | 79,63% | 85,75% | +6,12 pts |
| LaTeX-OCR (matematicas) | Similitud de edicion normalizada | 568 | 72,89% | 87,32% | +14,43 pts |
| DocVQA (VQA documental) | ANLS | 1.000 | 78,51% | 88,08% | +9,57 pts |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 16 GB solo para pesos (7,94B parametros), mas overhead de activaciones y vision; se recomienda 24 GB o mas para comodidad.
- Cuantizacion GGUF: Q4_K_M 5,0 GB, Q5_K_M 5,4 GB, Q8_0 7,5 GB, mas mmproj BF16 de 946 MB.
- GPU recomendadas: A100 o H100 para BF16 y throughput alto; RTX 4090 (24 GB) para BF16 ajustado; para cuantizaciones Q4/Q5 basta una GPU consumer con 8-12 GB de VRAM.
- Cabe en GPU consumer: si, con las variantes GGUF Q4_K_M o Q5_K_M en tarjetas de 8 GB o mas (dejando margen para el mmproj y el contexto).
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp / llama-server con --jinja, y presumiblemente cualquier runtime compatible con GGUF multimodal; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismParse | 7,94B | no disponible | OCR documental especializado | Apache-2.0 | HF (safetensors + GGUF) |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | VLM generico | Apache-2.0 | HF |
| Otros VLM de OCR documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos cuantitativos disponible es contra el modelo base, recogida en la tabla de benchmarks. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un ajuste fino de terceros (Flintglass Labs), no una version oficial de Google; la calidad depende del corpus de 16.000 imagenes usado en el SFT.
- Riesgo de alucinacion en campos estructurados: aunque las metricas son altas, un 69,07% de F1 en facturas implica errores frecuentes en documentos complejos; conviene validacion posterior en produccion.
- Rendimiento inferior en facturas (69,07%) frente a recibos (81,29%): los documentos con layouts muy variados pueden degradar la extraccion.
- Idiomas: la etiqueta indica "en" y "multilingual", pero no se aportan metricas por idioma; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; el ejemplo de llama.cpp usa 8192 tokens, lo que puede limitar documentos muy extensos o multiples paginas.
- No hay informacion sobre sesgos, tool calling, modo thinking ni evaluaciones de seguridad.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias; verificar los terminos del modelo base Gemma 4.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
