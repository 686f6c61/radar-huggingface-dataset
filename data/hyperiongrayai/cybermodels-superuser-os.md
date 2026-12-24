# HyperionGrayAI/cybermodels-superuser-os

## Resumen

HyperionGrayAI/cybermodels-superuser-os es un adaptador LoRA de la serie Cybermodels de Hyperion Gray (v0.4), especializado en administración y resolución de problemas de sistemas operativos con un enfoque estrictamente defensivo. Se construye sobre el modelo base Qwen/Qwen3-Coder-Next y está pensado para responder preguntas técnicas extraídas de las Q&A más votadas de SuperUser sobre administración avanzada de Linux, Windows y macOS, herramientas de shell, sistemas de ficheros y redes.

El adaptador se entrenó mediante una técnica propietaria denominada GPUless native averaged MeZO combinada con pTPU VNNI, con una adaptación dispersa de rango 4 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. El repositorio incluye además un índice de referencia SQLite FTS5 offline, un fichero de evaluación con las puntuaciones exactas en el conjunto retenido y metadatos de procedencia (`release.json`).

Su relevancia radica en el enfoque: despliegue ligero de conocimiento especializado en seguridad defensiva y administración de sistemas, con recuperación FTS5 opcional que eleva la precisión Top-1 del 54,49 % al 91,77 % en las preguntas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; rango 4 disperso sobre `lm_head` |
| Parametros totales | no disponible (adaptador; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT que se aplica sobre Qwen/Qwen3-Coder-Next. La adaptación se restringe a una variante dispersa de rango 4 sobre `lm_head`, por lo que el coste adicional de parámetros es mínimo. El entrenamiento empleó una metodología denominada GPUless native averaged MeZO (zero-order optimization sin GPU) junto con pTPU VNNI, un esquema asociado a las etiquetas `gpuless` y `ptpu`.

El corpus de entrenamiento procede de preguntas y respuestas de SuperUser centradas en administración avanzada de sistemas operativos: Linux, Windows y macOS, utilidades de shell, sistemas de ficheros y redes. El autor afirma que el entrenamiento se realizó sin fuga de pasajes entre las particiones de entrenamiento y retención, lo que permite interpretar las métricas de evaluación como una medida real de generalización. No se indica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto técnico en inglés sobre administración de sistemas operativos.
- Respuesta a preguntas de troubleshooting en Linux, Windows y macOS.
- Conocimiento sobre herramientas de shell, sistemas de ficheros y redes orientadas a entornos de administración.
- Enfoque estrictamente defensivo: no se ha entrenado para generación de contenido ofensivo.
- Integración opcional con un índice de recuperación FTS5 offline (`references.sqlite`) para respuestas con grounding documental.
- Aplicación de las etiquetas think del modelo base (heredadas de Qwen).
- No se menciona soporte de tool calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de administración de sistemas en mesa de ayuda interna: el adaptador responde consultas sobre diagnóstico de fallos en Linux, Windows y macOS, aprovechando el modelo base Qwen3-Coder-Next como base generativa.
- Documentación técnica interna con recuperación FTS5: combinando el índice `references.sqlite` con el adaptador se obtiene un sistema de preguntas y respuestas con grounding sobre la base de conocimiento, con 91,77 % de Top-1 en la evaluación del autor.
- Auditoría y verificación defensiva de configuraciones: consultas sobre ficheros de configuración, permisos, cortafuegos y servicios, orientadas a reforzar entornos de producción.
- Formación de administradores junior: respuestas sobre procedimientos habituales de administración (shell, ficheros, red) con trazabilidad documental gracias al índice adjunto.
- Generación de runbooks y checklists técnicos: el adaptador puede apoyar en la redacción de procedimientos a partir de preguntas frecuentes de SuperUser, siempre con revisión humana.
- Prototipado ligero en entornos sin GPU: la metodología GPUless del autor y el tamaño reducido del adaptador permiten evaluaciones en CPU o en hardware mínimo si el modelo base se sirve en otra parte del pipeline.
- Clasificación y etiquetado de incidencias: clasificar tickets o entradas técnicas según dominio (red, ficheros, shell, sistema operativo) como paso previo a enrutar a especialistas.

## Benchmarks y rendimiento

Evaluación del autor sobre el conjunto retenido (sin fuga de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1380 | 54.06% | 54.49% | 2.532 | 2.522 |
| Con recuperacion FTS5 (`test-rag`) | 1811 | 91.44% | 91.77% | 0.485 | 0.475 |

La mejora del adaptador sobre el modelo base es marginal (+0,43 y +0,33 puntos porcentuales en Top-1), lo que sugiere que gran parte del rendimiento procede del modelo base y del índice de recuperación. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador en sí es de tamaño despreciable (repo de 0.0 GB), por lo que el requisito real depende del modelo base Qwen/Qwen3-Coder-Next.
- GPU recomendadas: no disponible para el adaptador; depende del despliegue del modelo base.
- Cabe en GPU de consumo: no disponible. El autor destaca que el entrenamiento fue GPUless, pero no detalla requisitos de inferencia.
- Opciones de despliegue: PEFT con Transformers; el índice `references.sqlite` requiere SQLite con FTS5. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos de la misma categoría en la información disponible. El autor referencia su propio catálogo (Cybermodels v0.4) como familia, pero no se proporcionan datos de otros miembros para comparar.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se detalla cobertura multilingüe.
- La ganancia del adaptador frente al modelo base en la evalación del autor es muy pequeña (0,33–0,43 pp en Top-1); el rendimiento real depende en gran medida del modelo base y del uso de recuperación FTS5.
- La evaluación se realizó sobre un conjunto propio del autor con solo 1380/1811 tokens; no hay benchmarks externos que confirmen los resultados.
- No se documenta longitud de contexto, cuantizaciones válidas ni requisitos de hardware, lo que complica planificar despliegues.
- Licencia Apache-2.0 en el adaptador; el modelo base Qwen/Qwen3-Coder-Next tiene su propia licencia que debe verificarse antes de uso comercial.
- Riesgo de alucinación heredado del modelo base y del dominio técnico: conviene validar recomendaciones críticas con fuentes humanas.
- Enfoque declarado defensivo: no se garantiza que el adaptador no responda a consultas ofensivas si el modelo base las permite; no hay filtros de seguridad documentados.
- El repositorio es de publicación reciente (21-22 de diciembre de 2026) y cuenta con pocas descargas (26); la validación por la comunidad es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-superuser-os
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset Cybermodels v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
