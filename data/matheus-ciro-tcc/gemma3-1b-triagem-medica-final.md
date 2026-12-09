# matheus-ciro-tcc/gemma3-1b-triagem-medica-final

## Resumen

Gemma 3 1B — Triagem Médica es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base `unsloth/gemma-3-1b-pt-unsloth-bnb-4bit`, desarrollado por Matheus Marques Eiras y Ciro Guilherme Nass en el Instituto Federal de Paraná (Campus Pinhais) como parte de su trabajo de fin de curso. El modelo resuelve un problema acotado y bien definido: clasificar la especialidad médica más adecuada (entre nueve posibles) a partir de la queja de un paciente escrita en texto libre en portugués brasileño.

Se trata de un modelo exclusivamente de texto (`Gemma3ForCausalLM`) que hereda la arquitectura transformer de la familia Gemma 3 con aproximadamente 1.000 millones de parámetros, sobre el que se han entrenado 13.045.760 parámetros adicionales (1,93% del total) mediante adaptadores LoRA en las proyecciones de atención y en el MLP. El contexto de entrenamiento se limita a 1.024 tokens, suficiente para quejas médicas breves.

Su relevancia radica en dos factores: demuestra que un modelo de 1B parámetros puede alcanzar un 89,13% de accuracy en una tarea de triaje cerrada, y lo hace con un coste de entrenamiento de 26,6 horas en una GPU de portátil (RTX 4060 con 8 GB de VRAM). Es un caso de estudio útil para quienes evalúan el ajuste fino eficiente (QLoRA + Unsloth) en dominios sanitarios y en idiomas distintos del inglés. El punto débil documentado es la confusión entre Psiquiatra y Psicólogo (F1 de 0,44 en Psiquiatra), que concentra el 46,9% de los errores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `Gemma3ForCausalLM`), ajuste mediante LoRA/QLoRA |
| Parámetros totales | ~1.000 millones (base Gemma 3 1B) + 13.045.760 parámetros entrenables de LoRA (1,93%) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia usada en entrenamiento con packing) |
| Tipos de cuantización | Base en NF4 4-bit (QLoRA); adaptadores en bf16; compatible con cuantización adicional vía Unsloth/llama.cpp (no documentada en la model card) |
| Idiomas soportados | Portugués brasileño (`pt`) |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 1B, un transformer decoder-only de la familia Gemma 3 de Google DeepMind, en su variante preentrenada en portugués (`gemma-3-1b-pt`). Sobre esa base congelada y cuantizada en NF4 4-bit se entrenaron adaptadores LoRA con rank 16 y alpha 32 en los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento usó batch efectivo de 32 (batch 1 con acumulación de 32), learning rate 2e-4 con scheduler coseno y 63 pasos de calentamiento, tres épocas (2.112 pasos), precisión bf16 y el optimizador `adamw_8bit`, con packing hasta 1.024 tokens.

Los datos provienen del corpus público `AKCIT/MedPT` (384.095 pares pregunta-respuesta médicos en portugués brasileño, Färber et al., 2025). Se seleccionaron las diez especialidades más frecuentes y se fusionaron "Psicólogo" y "Psicanalista" en una sola clase, resultando en nueve categorías. El split fue estratificado 80/10/10 con semilla 42: 145.321 ejemplos de entrenamiento, 18.165 de validación y 18.166 de test. La pérdida de entrenamiento descendió de 0,978 a 0,644 y 0,558 por época, y la de validación de 0,732 a 0,601 y 0,582, sin señales claras de sobreajuste. No se documenta RLHF ni DPO; el ajuste es SFT supervisado sobre la tarea de clasificación. El checkpoint base no incluye plantilla de chat, por lo que el pipeline aplica manualmente la plantilla `gemma-3`.

## Capacidades

- Clasificación cerrada de especialidad médica en nueve clases: Dentista, Dermatologista, Ginecologista, Oftalmologista, Ortopedista-traumatologista, Otorrino, Psicólogo, Psiquiatra y Urologista.
- Procesamiento de quejas médicas en texto libre en portugués brasileño, con salida restringida al nombre de la especialidad.
- Generación de texto conversacional mediante la plantilla de chat `gemma-3` aplicada en el pipeline.
- Comprensión de lenguaje natural coloquial y vocabulario sanitario cotidiano (síntomas, dolores, molestias) en portugués.
- Capacidad de razonamiento multi-paso: no documentada; el modelo está ajustado para respuesta directa de una sola etiqueta.
- Tool calling / function calling: no soportado ni documentado.
- Soporte de agentes: no documentado.
- Capacidades multilingües: limitadas al portugués; el ajuste se realizó solo con datos en `pt`.
- Modo thinking, visión o audio: no disponibles (modelo solo de texto).
- Detección implícita de casos con palabras clave de alerta: en la evaluación cualitativa, 13 de 15 casos con términos de alerta se clasificaron correctamente.

## Casos de uso

- Triaje previo en atención primaria: el modelo recibe la queja del paciente y devuelve la especialidad a la que derivar, reduciendo el tiempo de clasificación manual en centros de salud con alto volumen de consultas. Su accuracy del 89,13% y su F1 macro de 0,863 lo hacen adecuado como primera capa de filtrado, siempre con revisión humana.
- Enrutamiento automático en portales de cita previa: integrado en el formulario de solicitud de cita, clasifica la queja en una de las nueve especialidades y asigna al profesional correspondiente, con una latencia baja gracias al tamaño de 1B parámetros y la cuantización 4-bit.
- Pretriaje en telemedicina: en una conversación de chat, el modelo identifica la especialidad antes de conectar al paciente con un médico, permitiendo derivaciones más rápidas en servicios de urgencia no presencial.
- Generación de datasets etiquetados: dado su rendimiento en clases bien separadas (F1 de 0,97 en Ortopedista-traumatologista y Oftalmologista), puede usarse para preetiquetar grandes volúmenes de quejas y reducir el coste de anotación humana, reservando la revisión manual para las clases con menor F1.
- Investigación en PLN clínico en portugués: sirve como línea base reproducible para experimentos de clasificación médica con modelos pequeños, dado que el repositorio incluye métricas, matriz de confusión, las 18.166 predicciones y el informe completo del experimento.
- Despliegue en entornos con hardware limitado: al entrenarse en una RTX 4060 Laptop de 8 GB y poder ejecutarse cuantizado, es viable en clínicas pequeñas o dispositivos de borde sin infraestructura GPU dedicada, para tareas de clasificación offline.
- Filtrado y priorización de casos de salud mental: con las cautelas debidas por su F1 de 0,44 en Psiquiatra, puede emplearse para señalar casos que requieran revisión urgente por parte de un profesional, nunca para decisión autónoma.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test completo (18.166 ejemplos):

| Métrica | Valor |
|---|---:|
| Accuracy | 89,13% |
| F1 macro | 0,863 |
| Precisión macro | 0,882 |
| Recall macro | 0,854 |
| Nota del juez GLM 5.3 (100 ejemplos) | 0,944 |

F1 por clase:

| Clase | F1 |
|---|---:|
| Ortopedista - traumatologista | 0,97 |
| Oftalmologista | 0,97 |
| Dentista | 0,93 |
| Psicólogo | 0,92 |
| Dermatologista | 0,90 |
| Ginecologista | 0,90 |
| Otorrino | 0,90 |
| Urologista | 0,85 |
| Psiquiatra | 0,44 |

Comparativa con otros modelos finales del mismo experimento (mismo dataset y mismo test):

| Modelo final | Accuracy | F1 macro | F1 Psiquiatra | Nota GLM |
|---|---:|---:|---:|---:|
| Gemma 3 1B (este modelo) | 89,1% | 0,863 | 0,44 | 0,944 |
| Qwen3.5-0.8B | 89,2% | 0,881 | 0,57 | 0,946 |
| Qwen3.5-2B | 91,1% | 0,898 | 0,63 | 0,967 |
| Gemma 3 4B | 91,4% | 0,901 | 0,63 | 0,961 |

De los 1.975 errores, el 46,9% corresponde a la confusión Psiquiatra ↔ Psicólogo; el modelo tiende a predecir Psicólogo en exceso y solo reconoce el 34% de los casos de Psiquiatra. En la evaluación cualitativa con el juez GLM 5.3 (100 ejemplos), la accuracy en la muestra fue del 90% y la peor puntuación por área fue la de salud mental (0,872), con 7 de los 10 errores de la muestra debidos a Psiquiatra → Psicólogo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB con cuantización 4-bit (base NF4 más adaptadores); en torno a 2-2,5 GB en bf16/fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantización 4-bit; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y sobradas. El entrenamiento se realizó en una RTX 4060 Laptop de 8 GB con un pico de 7,08 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; incluso en iGPU o CPU con cuantización agresiva.
- Opciones de despliegue: Unsloth (usado en la model card), PEFT + Transformers, vLLM, TGI, llama.cpp y Ollama (previa conversión de los adaptadores a GGUF), entre otras.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de decenas de milisegundos por petición en GPU moderna, pero no hay cifras publicadas.
- Duración del entrenamiento: aproximadamente 26,6 horas en RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (test) | F1 macro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Gemma 3 1B Triagem Médica (este) | ~1B + LoRA | 1.024 | 89,1% | 0,863 | Gemma | Hugging Face (28 descargas) |
| Qwen3.5-0.8B Triagem Médica | ~0,8B + LoRA | no disponible | 89,2% | 0,881 | no disponible | Hugging Face |
| Qwen3.5-2B Triagem Médica | ~2B + LoRA | no disponible | 91,1% | 0,898 | no disponible | Hugging Face |
| Gemma 3 4B Triagem Médica | ~4B + LoRA | no disponible | 91,4% | 0,901 | Gemma | Hugging Face |

Los cuatro modelos pertenecen al mismo experimento, comparten dataset, split y conjunto de test, por lo que la comparación es directa. El modelo de 1B es el más ligero del grupo y queda ligeramente por debajo en accuracy y F1 macro, con una diferencia más acusada en la clase Psiquiatra (0,44 frente a 0,57-0,63). Su ventaja es el coste de despliegue y entrenamiento.

## Limitaciones y advertencias

- Confusión sistemática entre Psiquiatra y Psicólogo: F1 de 0,44 en Psiquiatra, con solo el 34% de los casos de Psiquiatra correctamente identificados; el 46,9% de todos los errores del modelo corresponden a este par.
- Modelo de clasificación cerrada: no genera explicaciones ni razonamiento clínico; solo devuelve la etiqueta de especialidad. No debe usarse para diagnóstico.
- Contexto limitado a 1.024 tokens: quejas largas o conversaciones multi-turno pueden truncarse o degradar la clasificación.
- Entrenado exclusivamente en portugués brasileño: no se ha evaluado su comportamiento en otras variantes del portugués ni en otros idiomas.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google, que incluyen restricciones de uso prohibido y obligaciones de atribución; conviene revisarlos antes de un despliegue en producción.
- Riesgo de alucinación: aunque la tarea es cerrada, el modelo puede devolver etiquetas fuera del conjunto de nueve clases o texto adicional si la plantilla de chat no se aplica correctamente; la model card insiste en aplicar la plantilla `gemma-3` manualmente porque el checkpoint base no la incluye.
- Sesgos de datos: el corpus `AKCIT/MedPT` puede sobrerrepresentar ciertas especialidades y estilos de queja; no se documenta un análisis de sesgos por género, edad o región.
- No es un dispositivo médico: no ha pasado validación clínica ni regulatoria; cualquier uso en entornos sanitarios reales debe ir acompañado de supervisión profesional y de una evaluación local adicional.
- Repositorio con pocas descargas (28) y sin likes: no hay evidencia de uso en producción ni de validación independiente por terceros.
- El modelo piloto (`gemma3-1b-triagem-medica-piloto`) no es comparable directamente con este: usa 10 clases y un test de 500 ejemplos frente a las 9 clases y 18.166 ejemplos del modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matheus-ciro-tcc/gemma3-1b-triagem-medica-final
- Carpeta de evaluación: https://huggingface.co/matheus-ciro-tcc/gemma3-1b-triagem-medica-final/tree/main/avaliacao
- Modelo piloto: https://huggingface.co/matheus-ciro-tcc/gemma3-1b-triagem-medica-piloto
- Modelo Gemma 3 4B final: https://huggingface.co/matheus-ciro-tcc/gemma3-4b-triagem-medica-final
- Modelo Qwen3.5-2B final: https://huggingface.co/matheus-ciro-tcc/qwen35-2b-triagem-medica-final
- Modelo Qwen3.5-0.8B final: https://huggingface.co/matheus-ciro-tcc/qwen35-0.8b-triagem-medica-final
- Dataset AKCIT/MedPT: https://huggingface.co/datasets/AKCIT/MedPT
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-pt-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Paper de Gemma 3: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
