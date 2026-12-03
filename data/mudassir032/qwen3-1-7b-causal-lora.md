# mudassir032/qwen3-1.7b-causal-lora

## Resumen

Qwen3-1.7B Causal Reasoning LoRA es un adaptador LoRA de PEFT desarrollado por Mudassir Junejo sobre el modelo base `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`, una versión cuantizada a 4 bits de Qwen3-1.7B. El adaptador está entrenado mediante supervised fine-tuning (SFT) para responder preguntas de razonamiento causal con un formato fijo que termina en `Answer: Yes` o `Answer: No`, abordando la distinción entre correlación y causalidad y las preguntas sobre intervenciones sobre variables.

El modelo resuelve una tarea acotada y concreta: clasificar preguntas causales binarias inspiradas en los conjuntos de datos CLadder (niveles de asociación, intervención y contrafactual) y Corr2Cause (si una afirmación causal se deduce de las correlaciones enunciadas). No es un modelo de razonamiento causal general ni un sistema de producción: el propio autor lo describe como un pequeño experimento de investigación.

Su relevancia actual es doble. Por un lado, demuestra un flujo de trabajo reproducible de ajuste fino eficiente con Unsloth y TRL sobre hardware de gama T4, con un adaptador de apenas 0,1 GB. Por otro, sirve como referencia de cómo un modelo pequeño de 1.7B parámetros puede mejorar sustancialmente en una tarea estrecha mediante SFT ligero, aunque con las limitaciones propias de su tamaño y de un entrenamiento de una sola época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B; adaptador en capas de atención y MLP (solo capas de lenguaje) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 1.7B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó secuencias de hasta 1.800 tokens y el ejemplo de uso fija `max_seq_length=2048` |
| Tipos de cuantizacion | Modelo base cargado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 para el adaptador; verificar las licencias de los datasets de entrenamiento |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en formato Unsloth cuantizado a 4 bits |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste fino emplea LoRA con rango 16, alpha 16 y dropout 0, insertado en las capas de atención y MLP (solo capas de lenguaje). El entrenamiento se realizó con TRL `SFTTrainer` y Unsloth, con una sola época, learning rate 2e-4 con schedule coseno, weight decay 0.01, batch de 2 por dispositivo con 8 pasos de acumulación de gradientes, optimizador AdamW de 8 bits y precisión fp16 sobre hardware tipo T4. La longitud máxima de secuencia fue de 1.800 tokens y la semilla 3407. El modo de razonamiento (thinking) quedó desactivado en la plantilla de entrenamiento.

Los datos de entrenamiento combinan y mezclan CLadder (`causalnlp/CLadder`), con preguntas causales en los niveles de asociación, intervención y contrafactual, y Corr2Cause (`causalnlp/corr2cause`), submuestreado, que plantea decidir si una afirmación causal se sigue de las correlaciones indicadas. Se usaron hasta 7.500 filas, con un split de test fijo de 2.000 ejemplos por fuente y eliminación de cualquier pregunta de entrenamiento presente en el test. Se descartaron filas de más de 1.800 tokens. Cada ejemplo sigue un formato de chat con system prompt fijo, la pregunta y una respuesta breve del asistente que termina en `Answer: Yes` o `Answer: No`; la pérdida se calculó únicamente sobre la respuesta del asistente. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat.
- Clasificación binaria de preguntas causales: responde con `Answer: Yes` o `Answer: No` al final de una respuesta breve.
- Distinción entre correlación y causalidad en preguntas tipo Corr2Cause.
- Razonamiento sobre intervenciones y niveles contrafactuales en el estilo de CLadder.
- Respuesta con una cadena de razonamiento breve antes de la etiqueta final, aunque el autor advierte que no es una cadena de razonamiento fiable.
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agente, multi-step reasoning robusto, visión ni audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Clasificación de preguntas causales en investigación: usar el adaptador para etiquetar rápidamente pares pregunta-respuesta de estilo CLadder y Corr2Cause como positivos o negativos, aprovechando el formato de salida parseable (`Answer: Yes`/`Answer: No`).
- Evaluación comparativa de adaptadores LoRA: servir como referencia reproducible de un pipeline Unsloth + TRL sobre T4 para medir la ganancia de un SFT ligero frente al modelo base.
- Filtrado de datasets de causalidad: procesar grandes lotes de afirmaciones causales y descartar las que el modelo clasifique de forma consistente, con revisión humana posterior.
- Prototipado educativo: demostrar en un cuaderno o demo interactiva la diferencia entre asociación, intervención y contrafactual con un modelo pequeño que cabe en GPU de consumo.
- Generación de pares de entrenamiento sintéticos: usar las respuestas del adaptador como señal débil para preetiquetar ejemplos antes de una anotación humana en proyectos de razonamiento causal.
- Pruebas de robustez de parsers: validar pipelines que extraen la última línea `Answer: ...` en entornos de evaluación automática de modelos de razonamiento.

## Benchmarks y rendimiento

Resultados de precisión en los splits de test retenidos, con el mismo prompt y parser para el modelo base y el ajustado, según la model card:

| Conjunto de test | Modelo base | + LoRA (este adaptador) |
|---|---|---|
| CLadder (50) | 46,0% | 72,0% |
| Corr2Cause (50) | 62,0% | 92,0% |

Nota: la model card incluye la frase "Replace the XX.X values with your measured numbers", lo que sugiere que la tabla puede contener valores de plantilla no verificados. Además, las muestras de test son pequeñas (50 ejemplos por conjunto), por lo que la incertidumbre de estas cifras es alta. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base cuantizado a 4 bits ronda los 1-2 GB de pesos; con contexto de 2.048 tokens y overhead de activaciones, la inferencia completa cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: T4 (hardware usado en el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también es viable en CPU con llama.cpp si se convierte el modelo base a GGUF, aunque el adaptador se distribuye en formato PEFT.
- Opciones de despliegue: Unsloth (`FastModel.from_pretrained` con `load_in_4bit=True`), Transformers + PEFT, vLLM (requiere fusionar el adaptador o cargarlo como LoRA), TGI y llama.cpp/Ollama tras conversión.
- Latencia y throughput: no disponibles en la información proporcionada; con 1.7B parámetros y 4 bits se espera una latencia baja en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Causal LoRA (este) | 1.7B (base) + adaptador LoRA | No disponible (entrenado a 1.800) | Clasificación causal binaria | Apache 2.0 | Hugging Face (45 descargas) |
| Qwen3-1.7B base | 1.7B | No disponible | Generación general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA similares sobre Qwen3-1.7B | 1.7B (base) | Variable | Tareas específicas | Variable | Hugging Face |

No se dispone de información sobre alternativas comparables específicas de razonamiento causal en la misma categoría de tamaño; los datos de la comparativa se limitan al modelo base y a la categoría genérica de adaptadores LoRA.

## Limitaciones y advertencias

- Entrenado durante una sola época sobre una mezcla pequeña, por lo que las ganancias pueden ser modestas y poco generalizables.
- Ambos conjuntos de entrenamiento son plantillados: el modelo puede aprender su fraseo en lugar de razonamiento causal general; el rendimiento ante preguntas formuladas de otra manera no está probado.
- Las etiquetas de Corr2Cause están desbalanceadas, por lo que conviene revisar la precisión por clase y no solo la exactitud global.
- El modelo genera solo una respuesta breve sin cadena de razonamiento fiable; no debe usarse como análisis causal.
- Con 1.7B parámetros no cabe esperar razonamiento multi-paso sólido.
- Fuera de alcance: decisiones médicas, legales, financieras o de políticas públicas; el modelo puede equivocarse con seguridad.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0 para el adaptador, pero deben verificarse las licencias de los datasets CLadder y Corr2Cause antes de reutilizar los datos.
- Los valores de la tabla de evaluación podrían ser de plantilla y no mediciones verificadas; las muestras de test son de 50 ejemplos por conjunto.
- El autor lo describe explícitamente como un experimento de investigación, no como un modelo de producción.

## Enlaces

- Hugging Face: https://huggingface.co/mudassir032/qwen3-1.7b-causal-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Dataset CLadder: https://huggingface.co/datasets/causalnlp/CLadder
- Dataset Corr2Cause: https://huggingface.co/datasets/causalnlp/corr2cause
- Unsloth: https://github.com/unslothai/unsloth
- TRL (SFTTrainer): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
