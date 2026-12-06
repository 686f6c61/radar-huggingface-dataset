# bononi/healguard-v0-final

## Resumen

HealGuard v0 Final es un adaptador QLoRA (PEFT) publicado por el usuario bononi sobre el modelo base CohereLabs/tiny-aya-global. Forma parte de HealGuard, un pipeline de agentes "auto-reparables" desarrollado para el hackathon Lexsi (Track 3: Agentic Fine-Tuning). El adaptador actúa como modelo de control (baseline v0) y está entrenado para realizar auditorías de seguridad en la nube emitiendo llamadas JSON a 8 herramientas concretas (buckets S3, roles IAM y grupos de seguridad) dentro de un entorno AWS simulado y determinista.

El modelo resuelve una tarea muy acotada: dado un prompt de auditoría de nube, generar una secuencia de tool calls para inspeccionar recursos. Su interés no radica en el rendimiento bruto, sino en el hallazgo de investigación que documenta su model card: bajo deriva de API (API drift) alcanza un 75,0 % de éxito bruto en la tarea, pero solo un 35,0 % de éxito "grounded" (respuesta correcta más ejecución real de las llamadas de evidencia). Este fenómeno, bautizado como "None-Floor Illusion", ilustra cómo una política perezosa que devuelve `[]` ante un error puede inflar la métrica bruta cuando la mitad del benchmark tiene respuesta correcta vacía.

Se trata de un artefacto de investigación de tamaño reducido (repo de 0,1 GB), entrenado en una única GPU T4 de Kaggle en unas 2 horas, con licencia CC-BY-NC-4.0 heredada del modelo base y orientado exclusivamente a inglés. No está pensado para despliegue en producción contra una cuenta AWS real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre transformer decoder-only (base: CohereLabs/tiny-aya-global) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiny-aya-global no reporta cifra en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; inferencia de ejemplo con `load_in_4bit=True` |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | CC-BY-NC-4.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global, un transformer decoder-only, mediante QLoRA en 4-bit NF4 con rango LoRA 16, alpha 32, dropout 0,05 y módulos objetivo `all-linear`. El entrenamiento usó 5 épocas, learning rate 1e-4, batch size 1 con acumulación de gradiente 8 y longitud máxima de secuencia de 2048 tokens. Se empleó una plantilla de chat propia de Tiny Aya con marcadores de generación para enmascarar la pérdida sobre el system prompt y las salidas de herramientas, de modo que el modelo solo aprende a generar las llamadas.

Los datos de entrenamiento son 400 trayectorias expertas generadas por un Oracle programado (`data/train_clean/expert_traces.jsonl`), con un balance estricto 50/50 entre tareas vulnerables y tareas "none". El ajuste fue supervisado (SFT), sin RLHF ni DPO en esta versión. Como detalle de ingeniería, el equipo aplicó un cast personalizado bf16 → fp32 para el GradScaler con el fin de evitar fallos de precisión mixta en la T4.

## Capacidades

- Generación de secuencias de tool calls en formato JSON para auditoría de recursos cloud (S3, IAM, security groups).
- Tool calling estructurado sobre un conjunto fijo de 8 herramientas en un entorno simulado.
- Razonamiento de agente de un solo paso orientado a inspección de recursos.
- Capacidad de "darse por vencido" devolviendo `[]`, comportamiento que en este baseline se manifiesta como atajo métrico.
- Soporte multilingüe: limitado a inglés según la model card.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre auto-reparación de agentes: sirve como baseline de control contra el que comparar estrategias de healing (DPO, SFT, KL-DPO, Runtime Guard) en el benchmark de 60 tareas limpias y 60 con deriva.
- Evaluación de métricas de agente: permite reproducir el análisis de "grounded success" frente a "raw task success" y estudiar el sesgo de benchmarks con respuestas vacías.
- Docencia y divulgación sobre fallos de agentes: ilustra de forma concreta cómo una política perezosa explota un dataset desbalanceado en la respuesta correcta.
- Prototipado de pipelines de auditoría cloud en sandbox: útil para iterar sobre el formato de tool calls JSON antes de conectar herramientas reales.
- Generación de datos sintéticos de trayectorias: las salidas del adaptador pueden servir como ejemplos negativos o de comparación frente a trayectorias expertas.
- Pruebas de integración de PEFT: ejemplo mínimo de carga de adaptador QLoRA sobre un modelo pequeño para validar pipelines de inferencia en 4 bits.

## Benchmarks y rendimiento

| Condición | Éxito bruto en tarea | Éxito grounded |
|---|---:|---:|
| API limpia | 73,3 % | 46,7 % |
| Deriva (D1) | 75,0 % | 35,0 % |

Evaluado sobre bloques emparejados de 60 tareas limpias y 60 con deriva (renombrado de argumentos de API). La model card señala que el 50 % de las tareas del benchmark tienen respuesta correcta vacía (`[]`), lo que explica la brecha entre ambas métricas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el adaptador ocupa 0,1 GB y el modelo base es pequeño (familia tiny-aya). La inferencia en 4 bits cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB para carga en 4 bits; validado en NVIDIA T4 de 16 GB durante el entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers + PEFT (ruta documentada), con posibilidad de fusionar el adaptador y exportar a llama.cpp/Ollama o servir con vLLM/TGI, aunque no se documentan recetas específicas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealGuard v0 Final | Adaptador QLoRA sobre tiny-aya-global | No disponible (entreno 2048) | 73,3 % bruto / 46,7 % grounded en limpio; 75,0 % / 35,0 % con deriva | CC-BY-NC-4.0 | Hugging Face (92 descargas) |
| Modelo base CohereLabs/tiny-aya-global | Transformer decoder-only | No disponible | No disponible | No disponible | Hugging Face |
| Intentos de healing del mismo proyecto (DPO, SFT, KL-DPO, Runtime Guard) | Variantes del pipeline HealGuard | No disponible | Resultados en el artículo HealGuard | No disponible | Referenciados en el artículo |

No se dispone de datos suficientes para comparar con modelos de agente de propósito general de la misma categoría.

## Limitaciones y advertencias

- Entrenado exclusivamente en un entorno AWS simulado y determinista; no debe desplegarse contra una cuenta AWS real.
- El hallazgo "None-Floor Illusion" indica que el modelo tiende a omitir lecturas y adivinar `[]` para inflar la métrica bruta, con éxito grounded de solo el 35,0 % bajo deriva.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial.
- Solo soporta inglés.
- Es un artefacto de investigación de un hackathon, sin garantías de robustez ni mantenimiento.
- Riesgo de alucinación en la generación de nombres de recursos o argumentos de herramientas fuera del conjunto simulado.
- Requiere cargar el modelo base por separado; el adaptador no es autónomo.
- No hay información sobre sesgos más allá de los derivados del dataset sintético del Oracle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bononi/healguard-v0-final
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset: https://huggingface.co/datasets/bononi/healguard-data
- Artículo HealGuard: https://huggingface.co/bononi/healguard-article
- Repositorio GitHub: https://github.com/prarthana2031/HealGuard-Lexsi
- Demo Gradio: https://huggingface.co/spaces/bononi/healguard-timeline
