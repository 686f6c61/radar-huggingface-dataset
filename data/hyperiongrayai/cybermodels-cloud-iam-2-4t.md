# HyperionGrayAI/cybermodels-cloud-iam-2.4t

## Resumen

HyperionGrayAI/cybermodels-cloud-iam-2.4t (v0.4) es un adaptador LoRA de especialización en seguridad defensiva y conocimiento técnico de IAM en la nube, desarrollado por Hyperion Gray. No es un modelo completo, sino un PEFT entrenado sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, orientado a políticas de mínimo privilegio, federación OIDC/STS, IMDSv2, prevención de confused-deputy y guardrails de almacenamiento.

El adaptador se entrenó con una técnica denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptación rank-8 dispersa sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluación. El repositorio incluye el adaptador en safetensors, la configuración PEFT, un índice SQLite FTS5 de referencia offline, los resultados de evaluación held-out y metadatos de procedencia.

Su relevancia radica en ser un ejemplo de especialización vertical de bajo coste computacional (entrenamiento sin GPU) para dominios técnicos acotados, con evaluación explícita de fuga de datos y trazabilidad del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `hyperiongray/qwennifer-flash-2.4t`; adaptación rank-8 dispersa en `lm_head` |
| Parametros totales | no disponible (adaptador LoRA; no se indica el número de parámetros del adaptador ni del base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con adaptación dispersa sobre la capa `lm_head`, entrenado mediante PEFT sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. El entrenamiento emplea una técnica propietaria descrita como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimización sin memoria de gradiente tipo MeZO con promediado nativo y aceleración pTPU con instrucciones VNNI, lo que permite ajustar el modelo sin GPUs dedicadas.

El alcance temático está restringido a seguridad defensiva y ingeniería de sistemas: IAM en la nube, higiene de credenciales, federación OIDC/STS, IMDSv2, prevención de confused-deputy y guardrails de almacenamiento. El repositorio incluye un índice SQLite FTS5 de referencia offline (`references.sqlite`) y se reporta ausencia de fuga de pasajes entre los splits de entrenamiento y held-out. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto especializada en seguridad defensiva y conocimiento técnico de IAM en la nube.
- Respuesta a preguntas sobre políticas de mínimo privilegio, federación OIDC/STS, IMDSv2, confused-deputy y guardrails de almacenamiento.
- Soporte de recuperación aumentada (RAG) con índice FTS5 offline incluido en el repositorio.
- Capacidad de evaluación cerrada (sin recuperación) y con recuperación (RAG), según los resultados reportados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Auditoría de políticas IAM: el adaptador puede revisar documentos de políticas de mínimo privilegio y señalar permisos excesivos, usando el índice FTS5 incluido para fundamentar las recomendaciones en referencias locales.
- Asistente de respuesta a incidentes de credenciales: ayuda a redactar procedimientos de rotación y revocación de claves, con foco en federación OIDC/STS y buenas prácticas de higiene de credenciales.
- Revisión de configuraciones de metadatos de instancia: el modelo puede orientar sobre el despliegue y verificación de IMDSv2 en entornos cloud.
- Formación interna de equipos de seguridad: genera explicaciones técnicas sobre confused-deputy y guardrails de almacenamiento para material de onboarding.
- Integración en pipelines de análisis estático de infraestructura como código: el adaptador puede complementar reglas deterministas con explicaciones en lenguaje natural sobre los hallazgos de IAM.
- Base para evaluación comparativa de especialización vertical: sirve como referencia para medir la ganancia de un LoRA rank-8 frente al modelo base en tareas cerradas y con RAG, usando los scores held-out incluidos.
- Despliegue en entornos sin GPU: al haberse entrenado con MeZO sin GPU y ser un adaptador pequeño, es adecuado para escenarios con recursos de cómputo limitados.

## Benchmarks y rendimiento

Evaluación held-out reportada por el autor (sin fuga de pasajes entre train y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 265 | 32,45 % | 35,47 % | 4,084 | 3,810 |
| Con recuperación FTS5 (`test-rag`) | 613 | 68,19 % | 69,00 % | 2,017 | 1,881 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT y se carga sobre el modelo base; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el entrenamiento se realizó sin GPU (MeZO + pTPU VNNI), pero la inferencia requiere cargar el modelo base.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de seguridad defensiva sobre modelos base de gran tamaño).

## Limitaciones y advertencias

- El alcance está restringido a seguridad defensiva e IAM en la nube; el modelo no está pensado para tareas generales y puede degradar su rendimiento fuera de ese dominio.
- Solo soporta inglés.
- Es un adaptador LoRA: requiere el modelo base `hyperiongray/qwennifer-flash-2.4t` para funcionar; no es un modelo autónomo.
- Riesgo de alucinación en recomendaciones de configuración de seguridad; las respuestas deben verificarse contra documentación oficial y el índice FTS5 incluido.
- Los resultados de evaluación son modestos en modo cerrado (35,47 % Top-1) y dependen fuertemente de la recuperación FTS5 (69,00 % Top-1 con RAG), lo que sugiere que el uso en producción debe ir acompañado de recuperación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- No se documentan sesgos conocidos ni límites de contexto específicos.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-cloud-iam-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
