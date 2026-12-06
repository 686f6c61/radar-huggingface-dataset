# csshivamverma54/qwen2.5-7b-marathi-indic-squad

## Resumen

UniGuru Qwen 2.5 7B Instruct es un adaptador LoRA de ajuste fino supervisado (SFT) desarrollado por el usuario csshivamverma54 sobre el modelo base Qwen2.5-7B-Instruct de Alibaba. El adaptador se entrena con QLoRA (cuantización 4-bit NF4) mediante la librería Unsloth y está pensado como un asistente educativo multilingüe orientado a contenido curricular indio (NCERT), con especial énfasis en marathi, hindi e inglés. El problema que aborda es la falta de modelos abiertos con cobertura razonable de contenido educativo en lenguas índicas dentro de un asistente conversacional general.

El checkpoint publicado corresponde a un estado intermedio de la etapa 1 de entrenamiento (paso 13.300 de 16.400, época 0,811), por lo que no es un modelo finalizado sino una instantánea de progreso con pérdida de entrenamiento de 0,6867. Se distribuye como pesos de adaptador PEFT (0,5 GB) que requieren cargar el modelo base por separado para su uso.

Por su naturaleza (adaptador sobre un transformer denso de 7B con contexto de entrenamiento limitado a 2.048 tokens), es relevante para quien busque un punto de partida para asistentes educativos en hindi y marathi, no como modelo de propósito general ni como sustituto del Qwen2.5-7B-Instruct original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre modelo base |
| Parámetros totales | 7B en el modelo base; adaptador LoRA con r=16 (tamaño exacto del adaptador no disponible) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de secuencia en entrenamiento); contexto nativo del base no disponible en la información |
| Tipos de cuantización | Modelo base en 4-bit NF4 con doble cuantización (bnb_4bit_use_double_quant=true); adaptador entrenado en bfloat16 |
| Idiomas soportados | Inglés (en), marathi (mr), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere modelo base en formato transformers/BNB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, un transformer decoder-only denso de 7.000 millones de parámetros cuantizado a 4 bits. El ajuste se realiza con QLoRA: rango 16, alpha 16, sin sesgo, con módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento usa enmascaramiento de pérdida solo en respuestas (ChatML, entre las etiquetas de turno de asistente), optimizador paged_adamw_8bit, scheduler coseno con warmup del 3% y tasa de aprendizaje 8e-5. La secuencia máxima es de 2.048 tokens.

El conjunto de entrenamiento de la etapa 1 contiene 131.195 muestras de entrenamiento y 11.253 de validación en formato ChatML, con la siguiente composición: 70.000 de STEM y humanidades NCERT, 15.000 de repetición ancla en marathi, 15.000 de CodeAlpaca, 10.000 de instrucciones Python, 9.997 de informática y programación curadas, 6.094 de historia antigua y medieval, 3.468 de historia india en hindi, 933 de la Constitución de la India y 703 de cultura y ciencia. El adaptador parte de un calentamiento previo sobre `qwen2.5-7b-indic-squad-mr-remediated` (3.000 pasos). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, marathi e hindi con formato ChatML.
- Respuesta a preguntas educativas sobre STEM y humanidades alineadas con el currículo NCERT.
- Generación de código en Python e instrucciones de programación (por CodeAlpaca y Python Instructions).
- Contenido de historia india, historia antigua y medieval, y Constitución de la India.
- Capacidad multilingüe limitada a los tres idiomas del conjunto de entrenamiento.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- Hereda las capacidades generales del Qwen2.5-7B-Instruct subyacente, aunque el ajuste puede degradar el rendimiento fuera del dominio educativo.

## Casos de uso

- Tutor educativo en hindi y marathi: el modelo puede responder preguntas de física, química, biología e historia alineadas con NCERT, aprovechando las 70.000 muestras curriculares del entrenamiento; adecuado para plataformas de refuerzo escolar en zonas hindi-parlantes.
- Asistente de preparación de exámenes de la Constitución de la India: responde preguntas sobre artículos y estructura constitucional, un dominio específico con 933 muestras dedicadas.
- Generación de explicaciones de programación en Python: útil para entornos de aprendizaje de código, aunque con la cautela de que el adaptador está en un checkpoint intermedio.
- Chatbot de atención en inglés para contenidos educativos: puede gestionar conversaciones multi-turno dentro de la ventana de 2.048 tokens, suficiente para diálogos de tutoría breves.
- Reescritura y simplificación de material curricular: el modelo puede reformular textos NCERT en lenguaje más sencillo para estudiantes, gracias al ajuste sobre contenido educativo.
- Punto de partida para fine-tuning posterior: al ser un adaptador PEFT con licencia Apache 2.0, sirve como base para ajustes adicionales sobre Qwen2.5-7B en dominios educativos o índicos.
- Prototipado de asistentes RAG educativos: el autor etiqueta el modelo con "rag" y "educational-ai", por lo que puede integrarse en pipelines de recuperación aumentada sobre apuntes y libros de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: pérdida de 0,6867, norma de gradiente de 0,6757 y tasa de aprendizaje 6,89e-6 en el paso 13.300 de 16.400.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,5 GB, pero requiere cargar el modelo base Qwen2.5-7B. En 4-bit NF4, el modelo base ocupa aproximadamente 4-5 GB de VRAM; en bfloat16, unos 14-15 GB.
- GPU recomendadas: A100 40 GB o H100 para inferencia en bfloat16 con contexto completo; RTX 4090 (24 GB) suficiente para bfloat16; RTX 3090/4080 (16-24 GB) para 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior usando cuantización 4-bit; en 8 GB solo con cuantizaciones más agresivas y contexto reducido.
- Opciones de despliegue: transformers + peft (documentado por el autor), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador en un GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles. El entrenamiento usó secuencias de 2.048 tokens, por lo que el rendimiento óptimo se espera en contextos cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniGuru Qwen 2.5 7B (este) | 7B + LoRA r=16 | 2.048 (entrenamiento) | en, mr, hi | Apache 2.0 | Hugging Face, 77 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 nativo (no confirmado en la información) | multilingüe amplio | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores indic sobre Qwen2.5 | 7B | variable | índico | variable | no disponible en la información |
| Modelos educativos abiertos tipo Tutor | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible porque no se han publicado benchmarks del adaptador.

## Limitaciones y advertencias

- Checkpoint intermedio: el modelo corresponde al paso 13.300 de 16.400 (81,1% de la etapa 1), no a un entrenamiento finalizado; puede presentar comportamiento inconsistente.
- Ventana de contexto efectiva de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística limitada a inglés, marathi e hindi; puede degradar el rendimiento en otros idiomas respecto al base.
- Riesgo de alucinación en contenidos factuales (historia, constitución, ciencia) no verificado con benchmarks.
- Posible olvido catastrófico de capacidades generales del Qwen2.5-7B-Instruct por el ajuste SFT en dominio educativo.
- No se documentan evaluaciones de sesgo; el conjunto NCERT y de historia india puede introducir sesgos curriculares o regionales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base también es Apache 2.0.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autónomo.
- La model card menciona un ID de adaptador distinto (`csshivamverma54/uniguru-qwen2.5-7b-edu`) en el ejemplo de uso, lo que puede causar confusión al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csshivamverma54/qwen2.5-7b-marathi-indic-squad
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
