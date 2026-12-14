# Experimentlab/olmo2-7b-silicon-rtl-eda

## Resumen

Vigyan-7B-Silicon-RTL-EDA es un adaptador LoRA de especialización de dominio construido sobre el modelo de pesos abiertos OLMo-2-1124-7B de AllenAI. Lo desarrolla ExperimentLab (India) y está orientado a tareas de automatización de diseño electrónico (EDA): generación de Verilog y SystemVerilog sintetizable, aserciones de verificación formal (SVA, IEEE 1800) y scripts TCL para herramientas de síntesis de código abierto como Yosys y OpenROAD.

El modelo no es un preentrenamiento desde cero ni un ajuste completo: se distribuye como adaptador PEFT en safetensors (0,2 GB de repositorio), lo que implica que el usuario debe descargar por separado el modelo base OLMo-2-1124-7B (7.000 millones de parámetros, transformer denso) y cargar el adaptador encima con la librería `peft`. Esta arquitectura de distribución reduce el coste de almacenamiento pero mantiene intactos los requisitos de VRAM del modelo base.

Su relevancia es doble. Por un lado, cubre un nicho poco atendido por los modelos generalistas: código HDL con semántica de hardware (FSMs, pipelines, FIFOs asíncronas, cruces de dominio de reloj) y aserciones formales, donde los LLM genéricos fallan con frecuencia. Por otro, su licencia EULA comercial de ExperimentLab restringe el uso en producción sin contrato, lo que condiciona por completo su adopción empresarial. El modelo solo declara soporte de inglés y no publica resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (OLMo-2-1124-7B) con adaptador LoRA (PEFT) |
| Parámetros totales | 7.000 millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base OLMo-2-1124-7B; no confirmada en la model card) |
| Tipos de cuantización | El autor menciona ingeniería en GGUF y QLoRA, pero no se publican artefactos cuantizados en el repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | ExperimentLab Commercial Enterprise EULA (licencia "other"); uso académico y personal gratuito, uso comercial sujeto a licencia de pago |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Librería | peft |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | text-generation |
| Descargas / likes | 41 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre OLMo-2-1124-7B, un transformer denso decoder-only de AllenAI con 7.000 millones de parámetros y pesos completamente abiertos. La model card no detalla la configuración del LoRA (rango, alpha, módulos objetivo), el número de tokens de entrenamiento ni la composición exacta del dataset de especialización. Sí enumera las áreas cubiertas: generación de Verilog y SystemVerilog sintetizable (FSMs, pipelines, ALUs, FIFOs asíncronas), aserciones SVA para verificación formal (seguridad en cruces de dominio de reloj, transiciones de un solo bit en código Gray, cumplimiento de protocolos de bus) y scripting TCL para Yosys y OpenROAD.

El autor indica que la infraestructura de posentrenamiento de ExperimentLab incluye técnicas de CPT (continued pre-training), DPO y QLoRA, aunque no especifica cuáles se aplicaron a este adaptador concreto ni en qué proporción. No se documentan innovaciones arquitectónicas propias: el valor del modelo reside en la especialización del corpus, no en cambios estructurales. Tampoco se publica información sobre el proceso de RLHF ni sobre evaluación de la calidad del ajuste.

## Capacidades

- Generación de código Verilog y SystemVerilog sintetizable: máquinas de estados finitos, pipelines, ALUs y lógica de FIFO asíncrona.
- Generación de aserciones de verificación formal SVA conforme a IEEE 1800, incluyendo propiedades de seguridad en CDC y transiciones Gray.
- Generación de scripts TCL para flujos de síntesis con Yosys y OpenROAD.
- Razonamiento sobre conceptos de VLSI y diseño de semiconductores (etiquetas del repositorio: semiconductor, vlsi, eda).
- Generación de texto y conversación en inglés (pipeline text-generation, tag conversational).
- Capacidad de tool calling / function calling: no documentada en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Generación de módulos RTL de referencia: el adaptador produce esqueletos de Verilog sintetizable para bloques estándar (FSM, ALU, FIFO) que el ingeniero revisa y adapta, reduciendo el tiempo de arranque en el diseño de un bloque nuevo.
- Redacción de aserciones SVA para verificación formal: dado un módulo y una especificación de protocolo, el modelo propone propiedades SVA (por ejemplo, transiciones de un solo bit en código Gray) que se incorporan a la suite de verificación y se validan con herramientas formales.
- Automatización de scripts de síntesis: generación de scripts TCL para Yosys y OpenROAD a partir de una descripción textual del flujo, útil para estandarizar pipelines de síntesis en equipos pequeños.
- Asistente de documentación técnica de hardware: explicación y comentado de módulos Verilog existentes, útil en tareas de mantenimiento de código legado de semiconductores.
- Formación universitaria en diseño digital: al permitir uso académico gratuito, sirve como asistente en cursos de VLSI y verificación, con la salvedad de que el alumno debe validar toda salida con simulación.
- Prototipado rápido de bloques de integración: generación de código de pegamento (wrappers, adaptadores de bus) en proyectos de FPGA donde la validación posterior con simulación y síntesis es obligatoria.
- Evaluación interna de proveedores de modelos de dominio: el modelo sirve como referencia para comparar la calidad de generación HDL frente a modelos generalistas en un banco de pruebas propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de HDL (por ejemplo, pass@k en generación de Verilog sintetizable o tasa de aserciones SVA correctas). Tampoco se documentan comparaciones con modelos generalistas o especializados en EDA.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 7.000 millones de parámetros, los requisitos son los del modelo base. En FP16, aproximadamente 14 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 7-8 GB; en 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en producción con lotes grandes; RTX 4090 (24 GB) para FP16 en una sola GPU; GPUs consumer de 8-12 GB solo con cuantización agresiva.
- Cabe en GPU consumer: sí, con cuantización de 4 u 8 bits en tarjetas de 8 GB o más; en FP16 requiere 16 GB o más.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM o TGI tras fusionar el adaptador con el modelo base, llama.cpp u Ollama si se convierte a GGUF (el autor menciona ingeniería GGUF pero no publica artefactos).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vigyan-7B-Silicon-RTL-EDA | 7B (base) + LoRA | No disponible | Verilog/SystemVerilog, SVA, TCL EDA | EULA comercial de ExperimentLab | Adaptador PEFT en HF |
| OLMo-2-1124-7B (base) | 7B | No confirmado en esta ficha | Generalista | Apache 2.0 (modelo base de AllenAI) | Pesos completos en HF |
| Modelos generalistas de 7B (por ejemplo, familias abiertas tipo Llama o Qwen) | 7B | 8K-128K según variante | Generalista con código | Licencias abiertas variables | Pesos completos en HF |

La comparación relevante es contra el propio modelo base: el adaptador añade especialización HDL a coste de licencia restrictiva y de un proceso de fusión adicional. No se dispone de datos de benchmarks que permitan afirmar una mejora cuantificada frente al base en tareas de Verilog.

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial, empresarial o en producción requiere una licencia de pago de ExperimentLab; el uso académico y personal es gratuito según la EULA.
- Solo inglés: no se declara soporte de otros idiomas, lo que limita su uso en equipos hispanohablantes que trabajen en castellano.
- Riesgo de alucinación en código HDL: un módulo Verilog generado puede ser sintácticamente plausible pero no sintetizable o funcionalmente incorrecto; toda salida debe validarse con simulación y síntesis antes de usarse.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la mejora frente al modelo base ni frente a alternativas.
- Dependencia del modelo base: requiere descargar OLMo-2-1124-7B por separado y fusionar el adaptador; no es un artefacto autónomo.
- Contexto no confirmado: la model card no especifica la longitud de contexto efectiva del adaptador, lo que es crítico para módulos HDL largos.
- Sesgos: no documentados por el autor; al entrenarse sobre un corpus técnico de nicho, puede reproducir patrones de estilo de un subconjunto limitado de fuentes.
- Madurez: 41 descargas y 0 likes en el momento de la consulta; ecosistema de validación muy limitado.
- Fechas del repositorio: creado en octubre de 2026 y actualizado en diciembre de 2026 según los metadatos, lo que conviene verificar antes de fijar una versión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Experimentlab/olmo2-7b-silicon-rtl-eda
- Modelo base OLMo-2-1124-7B: https://huggingface.co/allenai/OLMo-2-1124-7B
- Licencia comercial: https://experimentlab.in/licensing
- Portal de ExperimentLab: https://experimentlab.in
- Demo en Colab: https://colab.research.google.com/gist/shreyansh001boy-tech/d7e16e7f902372db11ba5b9490f28adf/colab_demo_olmo2_silicon_rtl.ipynb
- CLI tarkbench (GitHub): https://github.com/shreyansh001boy-tech/tarkbench
- Perfil GitHub del autor: https://github.com/shreyansh001boy-tech
- Dataset de evaluación tarkbench-starter-eval: https://huggingface.co/datasets/Experimentlab/tarkbench-starter-eval
- Perfil HF del autor: https://huggingface.co/shreyansh12183
- Contacto de licencias: support@experimentlab.in
