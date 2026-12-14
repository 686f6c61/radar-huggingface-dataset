# inlee/tiny-coder-qwen2.5-coder-1.5b-lora

## Resumen

tiny-coder-qwen2.5-coder-1.5b-lora es un adaptador LoRA (PEFT) publicado por el usuario inlee sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. Se trata de un experimento educativo desarrollado en el marco del curso "LLM 엔지니어링" (ingeniería de LLM), orientado a entrenar un agente de código denominado tiny-coder capaz de emitir llamadas a herramientas. El adaptador se entrenó únicamente sobre las matrices de proyección q, k, v, o, gate, up y down, manteniendo congelados los embeddings.

El modelo tiene un propósito estrictamente formativo: el propio autor advierte de que no está pensado para corregir errores reales en producción. Los resultados medidos son nulos: la probabilidad de emitir una etiqueta tool_call tras la frase de activación es 0.000 tanto antes como después del entrenamiento, y la evaluación sobre 8 problemas de tiny-coder arroja 0/8 aciertos. Su interés radica, por tanto, en documentar un flujo completo de ajuste con LoRA, evaluación y reproducción, no en su rendimiento.

Al estar construido sobre Qwen2.5-Coder-1.5B-Instruct, hereda las capacidades del modelo base (generación de código, tool calling, contexto de 32 768 tokens) y se distribuye bajo licencia Apache-2.0, con soporte para coreano e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-1.5B-Instruct |
| Parámetros totales | No disponible (adaptador LoRA con r=16 sobre 7 módulos; el modelo base tiene 1.500 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32 768 tokens) |
| Tipos de cuantización | No disponible (el adaptador se entrenó en bfloat16; la cuantización depende del modelo base) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r = 16, alpha = 32, dropout 0.05 |
| Módulos con LoRA | q, k, v, o, gate, up, down (7 módulos) |
| Dataset de entrenamiento | inlee/tiny-coder-course (20 trayectorias correctas) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros especializado en código. El ajuste LoRA se limita a los módulos de atención (q, k, v, o) y a los módulos feed-forward (gate, up, down), con rango 16, alpha 32 y dropout 0,05. Los embeddings permanecen congelados durante todo el entrenamiento.

El entrenamiento se realizó con AdamW (learning rate 0,0002, weight decay 0), calentamiento del 10 % seguido de decaimiento coseno, tamaño de lote 1, recorte de gradiente de 1,0, 3 épocas y semilla 0. El conjunto de datos consta de 20 trayectorias correctas (data/trajectories.jsonl) y la pérdida se calculó únicamente sobre los turnos del asistente: 6 204 de 30 930 tokens. El entrenamiento se ejecutó en dispositivo mps durante 434 segundos, en precisión bfloat16. La decodificación empleada en la evaluación es voraz (do_sample=False) con un máximo de 256 tokens por respuesta.

## Capacidades

- Generación de texto y código heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Soporte de tool calling / function calling a nivel de arquitectura del modelo base, aunque el adaptador no logra activarlo en la práctica (probabilidad medida de 0.000 de emitir la etiqueta tool_call).
- Soporte de agentes y razonamiento multi-paso teóricamente disponible por el modelo base, pero no demostrado por este adaptador.
- Capacidades multilingües limitadas a coreano e inglés según la model card.
- Capacidad especial: ninguna adicional; el adaptador no introduce modo de razonamiento, visión ni audio.
- En la evaluación con 8 problemas de tiny-coder: 0/8 aciertos, 8 respuestas sin llamada, 8 llamadas realizadas de las cuales 0 contienen etiqueta tool_call, 0 contienen bloque de código y 8 no contienen nada.

## Casos de uso

- Material didáctico para cursos de ingeniería de LLM: sirve para demostrar el flujo completo de ajuste LoRA (configuración de PEFT, entrenamiento con pérdida enmascarada solo en turnos del asistente, evaluación reproducible con run_eval.py) y para ilustrar por qué un dataset de 20 trayectorias no es suficiente para inducir tool calling.
- Reproducción de experimentos: el código de entrenamiento y evaluación está publicado en inlee/tiny-coder-course, lo que permite replicar el entrenamiento en 434 segundos en un Mac con mps y comparar hiperparámetros (rango, épocas, datos) de forma controlada.
- Estudio de fallos de tool calling: el resultado de 0.000 de probabilidad de etiqueta tool_call antes y después del ajuste es un caso de referencia útil para analizar por qué el ajuste LoRA sobre pocas trayectorias no modifica el comportamiento de formato.
- Base para experimentos de ampliación del dataset: el adaptador puede servir como punto de partida para añadir más trayectorias y medir cuántas son necesarias antes de que aparezca la etiqueta tool_call.
- Docencia sobre evaluación determinista: al usar decodificación voraz con seed 0, los resultados son reproducibles, lo que facilita comparar variantes de prompt (v0) y parser (v2) en aulas o talleres.
- Integración de referencia con PEFT y Transformers: el fragmento de código de la model card muestra cómo cargar un adaptador sobre un modelo base sin fusionarlo, patrón habitual en pipelines de experimentación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la evaluación tiny-coder:

| Métrica | Antes del entrenamiento | Con el adaptador |
|---|---|---|
| Probabilidad de etiqueta tool_call tras la frase de activación | 0.000 | 0.000 |
| Aciertos en 8 problemas de tiny-coder (prompt v0, parser v2) | No disponible | 0/8 |
| Respuestas sin llamada | No disponible | 8 |
| Llamadas realizadas | No disponible | 8 |
| Llamadas con etiqueta tool_call | No disponible | 0 |
| Llamadas con bloque de código | No disponible | 0 |
| Llamadas vacías | No disponible | 8 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB en disco; el modelo base Qwen2.5-Coder-1.5B-Instruct en bfloat16 requiere aproximadamente 3 GB de VRAM, y en cuantización de 4 bits alrededor de 1 GB. El adaptador añade un coste marginal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en bfloat16; el entrenamiento del adaptador se realizó en Apple Silicon con backend mps en 434 segundos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o superiores, y también en Mac con mps.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sin fusionar), o fusión del adaptador y exportación a GGUF para llama.cpp u Ollama; vLLM y TGI son compatibles con el modelo base, aunque la información proporcionada no documenta una configuración concreta con el adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento reportado |
|---|---|---|---|---|---|
| inlee/tiny-coder-qwen2.5-coder-1.5b-lora | LoRA sobre 1.5B | No disponible en el adaptador (32 768 en el base) | Apache-2.0 | Adaptador educativo de tool calling | 0/8 en tiny-coder; 0.000 de etiqueta tool_call |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32 768 | Apache-2.0 | Modelo base de código con tool calling | No disponible en la información proporcionada |
| Adaptadores LoRA de código de la comunidad (por ejemplo, variantes sobre Qwen2.5-Coder) | Variable | Variable | Variable | Ajuste fino de tareas de código | No disponible |

La única comparación directa disponible es con el modelo base, del que este adaptador hereda arquitectura, contexto y licencia sin aportar mejoras medibles en la tarea objetivo.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es educativo y que no está destinado a corregir errores reales.
- No logra activar el formato de tool calling: la probabilidad medida de emitir la etiqueta tool_call es 0.000 antes y después del entrenamiento.
- Rendimiento nulo en la evaluación tiny-coder: 0/8 aciertos, con 8 de 8 llamadas vacías.
- El conjunto de entrenamiento es muy reducido (20 trayectorias, 6 204 tokens de pérdida sobre turnos del asistente), lo que limita la generalización.
- El adaptador no modifica los embeddings, por lo que no puede aprender nuevos tokens o formatos fuera de la distribución del modelo base.
- Idiomas limitados a coreano e inglés según la model card; el comportamiento en castellano no está documentado.
- Riesgo de alucinación heredado del modelo base, no mitigado por un ajuste tan pequeño.
- Aunque la licencia Apache-2.0 permite uso comercial, el propósito declarado es formativo y no hay evidencia de calidad para producción.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) del adaptador.
- La evaluación se realizó con decodificación voraz y un máximo de 256 tokens; otros ajustes de decodificación no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inlee/tiny-coder-qwen2.5-coder-1.5b-lora
- Dataset y código del curso: https://huggingface.co/datasets/inlee/tiny-coder-course
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
