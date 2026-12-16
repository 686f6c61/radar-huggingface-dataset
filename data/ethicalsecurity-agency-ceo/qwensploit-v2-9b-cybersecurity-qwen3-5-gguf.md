# EthicalSecurity-Agency-ceo/Qwensploit-V2-9B-CyberSecurity-Qwen3.5-GGUF

## Resumen

Qwensploit V2 9B Cybersecurity es un fine-tune orientado a ciberseguridad y red team construido sobre xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, una mezcla de modelos Qwen3.5 de 9B sin censura. Lo publica el usuario xtools-at y esta ficha concreta corresponde a una cuantizacion estatica en formato GGUF subida por EthicalSecurity-Agency-ceo. El modelo busca combinar conocimiento de dominio de seguridad ofensiva y defensiva con razonamiento estructurado y resolucion general de problemas tecnicos, en un tamano compacto de 9B parametros.

La relevancia de esta version radica en el proceso de curado del dataset: frente a la V1, el autor afirma haber dividido, inspeccionado, limpiado y filtrado manualmente cada fuente de entrenamiento, priorizando instrucciones utiles y razonamiento de seguridad sobre volumen bruto de datos. El pipeline declarado es image-text-to-text (entrada multimodal de imagen y texto), con etiquetas de razonamiento y ajuste por instrucciones, y con soporte declarado de tool calling y despliegue en TGI y transformers.

Esta publicacion concreta es una cuantizacion GGUF del modelo base original, por lo que hereda sus capacidades y limitaciones, y anade la ventaja de poder ejecutarse en entornos con llama.cpp, Ollama u otros motores compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, base mergeada de 3x sobre Qwen3.5-9B); detalles de atencion no disponibles |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estatico (variantes concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | other (licencia personalizada del autor, condiciones no disponibles) |
| Formato de pesos | GGUF (repo de 24.0 GB); el modelo base original probablemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

El modelo es un fine-tune de tipo LoRA/PEFT (las etiquetas incluyen lora y peft) sobre xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, que a su vez es una mezcla de tres variantes de Qwen3.5-9B. La arquitectura subyacente es la de Qwen3.5, un transformer denso de 9B parametros; no se dispone de detalles sobre atencion, capas ni contexto maximo en la informacion proporcionada. La pipeline declarada es image-text-to-text, lo que sugiere herencia de capacidades multimodales del modelo base, aunque no se detallan.

El entrenamiento combina dos categorias de datos: conocimiento de dominio de ciberseguridad y datos de razonamiento general. Entre las fuentes citadas figuran PentesterFlow/OffsecCyber (2.000 muestras, subconjuntos Elite V2 y HackerOne), ChaoticNeutrals/Cybersecurity-ShareGPT, Voidreaper2026/cybersec-master-dataset, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, saidutta69/CyberSec-Reasoning-Premium, saidutta69/qwen3.8-max-distillation-50k-clean y xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x. El autor destaca que evito incluir grandes colecciones de registros CVE y referencias de exploits como datos de entrenamiento directo, argumentando que son mas adecuadas para RAG. No se especifican el numero total de tokens de entrenamiento, la mezcla exacta ni si hubo RLHF o DPO. La etiqueta "mtp" sugiere soporte de multi-token prediction, pero no se aportan detalles.

## Capacidades

- Generacion de texto y razonamiento estructurado orientado a problemas de seguridad.
- Conocimiento de ciberseguridad ofensiva y defensiva: pentesting autorizado, red team, analisis de vulnerabilidades, triaje, seguridad web e infraestructura.
- Programacion segura, revision de codigo y depuracion.
- Resolucion de retos CTF y educacion en seguridad.
- Analisis de amenazas y respuesta a incidentes.
- Razonamiento multi-paso mediante etiquetas think (segun las etiquetas de razonamiento declaradas).
- Soporte declarado de tool calling / function calling (etiqueta text-generation-inference y endpoints_compatible).
- Capacidad multimodal image-text-to-text declarada en la pipeline; alcance real no detallado.
- Multilingue: solo ingles declarado.

## Casos de uso

- Pentesting autorizado y ejercicios de red team: el modelo puede asistir en la enumeracion, analisis de servicios y redaccion de informes tecnicos, aportando explicaciones de tecnicas y comandos que el operador revisa antes de ejecutar.
- Investigacion y triaje de vulnerabilidades: ayuda a clasificar hallazgos, explicar vectores de ataque y priorizar remediaciones a partir de descripciones tecnicas, con razonamiento estructurado paso a paso.
- Revision de codigo seguro: analiza fragmentos de codigo en busca de patrones de inyeccion, deserializacion insegura o configuraciones debiles, y propone parches concretos.
- Formacion y CTF: genera explicaciones de tecnicas de explotacion en entornos controlados y guia la resolucion de retos, util para programas de capacitacion.
- Analisis defensivo y respuesta a incidentes: interpreta indicadores, sugiere hipotesis de compromiso y estructura planes de contencion, siempre con revision humana.
- Asistente tecnico en documentacion de seguridad: redacta politicas, guias de hardening y notas de analisis a partir de apuntes del analista.
- Integracion en pipelines con tool calling: el modelo puede invocar funciones para consultar bases de datos de vulnerabilidades o ejecutar comprobaciones en sandbox, encajando en flujos automatizados de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 9B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 5-7 GB de VRAM y las de 8 bits alrededor de 9-11 GB; son estimaciones genericas, no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 9B cabe en GPUs de consumo como RTX 3090 o RTX 4090 en cuantizaciones de 4-8 bits; en entornos de servidor, A100 o H100 permitirian mayor contexto y throughput.
- Cabe en consumer GPU: probablemente si en cuantizaciones bajas (4-5 bits), aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base declara compatibilidad con transformers y text-generation-inference. La cuantizacion GGUF esta pensada para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwensploit V2 9B (este, GGUF) | 9B | no disponible | Ciberseguridad y red team | other | GGUF en HF |
| Qwensploit V2 9B (base original) | 9B | no disponible | Ciberseguridad y red team | other | HF (xtools-at) |
| Qwensploit V2 27B / 4B / 2B / 0.8B | 0.8B-27B | no disponible | Ciberseguridad y red team | other | HF (xtools-at) |
| Qwen3.5-9B base | 9B | no disponible | Proposito general | no disponible | HF |

La familia Qwensploit V2 ofrece variantes de 0.8B, 2B, 4B, 9B y 27B, lo que permite elegir el equilibrio entre capacidad y recursos. No se dispone de datos comparativos de rendimiento frente a otros modelos de ciberseguridad.

## Limitaciones y advertencias

- El modelo esta disenado como asistente de investigacion y analisis, no como agente autonomo de pentesting; los comandos y recomendaciones generados deben revisarse antes de usarse en entornos reales.
- Riesgo de alucinacion en detalles tecnicos de vulnerabilidades, CVE o comandos; el autor no reporta evaluaciones cuantitativas.
- Solo soporta ingles declarado, lo que limita su uso en castellano sin evaluacion adicional.
- La licencia es "other" con condiciones no detalladas; es imprescindible revisar los terminos del autor antes de cualquier uso comercial.
- El modelo base es una mezcla "uncensored/heretic", lo que puede implicar menor alineacion de seguridad y mayor probabilidad de respuestas sin filtros; requiere supervision en produccion.
- La cuantizacion GGUF puede degradar ligeramente la calidad respecto al modelo original en safetensors.
- El recuento de parametros no esta verificado y el tamano del repo (24.0 GB) corresponde a multiples cuantizaciones, no a un unico peso.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni evaluaciones de seguridad del propio modelo.

## Enlaces

- Hugging Face (esta cuantizacion GGUF): https://huggingface.co/EthicalSecurity-Agency-ceo/Qwensploit-V2-9B-CyberSecurity-Qwen3.5-GGUF
- Modelo base original: https://huggingface.co/xtools-at/Qwensploit-V2-9B-CyberSecurity-Qwen3.5
- Modelo base del fine-tune: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Coleccion Qwensploit: https://huggingface.co/collections/xtools-at/qwensploit-cybersec
- Variante 27B: https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8
- Variante 4B: https://huggingface.co/xtools-at/Qwensploit-V2-4B-CyberSecurity-Qwen3.5
- Variante 2B: https://huggingface.co/xtools-at/Qwensploit-V2-2B-CyberSecurity-Qwen3.5
- Variante 0.8B: https://huggingface.co/xtools-at/Qwensploit-V2-0.8B-CyberSecurity-Qwen3.5
- Busqueda de cuantizaciones: https://huggingface.co/models?other=base_model:quantized:xtools-at/Qwensploit-V2-9B-CyberSecurity-Qwen3.5
- Dataset PentesterFlow/OffsecCyber: https://huggingface.co/datasets/PentesterFlow/OffsecCyber
- Dataset ChaoticNeutrals/Cybersecurity-ShareGPT: https://huggingface.co/datasets/ChaoticNeutrals/Cybersecurity-ShareGPT
- Dataset Voidreaper2026/cybersec-master-dataset: https://huggingface.co/datasets/Voidreaper2026/cybersec-master-dataset
- Dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset saidutta69/CyberSec-Reasoning-Premium: https://huggingface.co/datasets/saidutta69/CyberSec-Reasoning-Premium
- Dataset saidutta69/qwen3.8-max-distillation-50k-clean: https://huggingface.co/datasets/saidutta69/qwen3.8-max-distillation-50k-clean
- Dataset xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x: https://huggingface.co/datasets/xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x
