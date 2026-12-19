# hirundo-io/activationguard-glm-5.3-pi-cyber

## Resumen

ActivationGuard GLM-5.3 PI-Cyber es un modelo guardrail derivado de `zai-org/GLM-5.3` mediante fine-tuning, publicado por hirundo-io. Su propósito es detectar y bloquear dos clases de riesgo en entradas y salidas de modelos: ataques de prompt injection y solicitudes orientadas a ciberabuso (cyber-misuse). No es un modelo generativo de propósito general, sino un clasificador/guarda de seguridad que se integra como capa de filtrado en pipelines de inferencia.

El modelo se distribuye con acceso restringido (gated) en Hugging Face y con una licencia propia, `hirundo-activationguard-guard-license`, distinta de la del modelo base. El repositorio ocupa 0,2 GB, un tamaño coherente con un checkpoint de cabecera de clasificación o adaptador sobre el modelo base, no con los pesos completos de GLM-5.3. La información pública disponible no detalla la arquitectura exacta de la cabecera ni el proceso de entrenamiento.

Su relevancia radica en que la seguridad de aplicaciones con LLM se ha convertido en un requisito de producción: los guardrails dedicados permiten separar la política de seguridad del modelo principal, auditar decisiones de bloqueo y ejecutar la comprobación con latencia baja antes de invocar al modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de `zai-org/GLM-5.3`; el repo de 0,2 GB sugiere cabecera o adaptador, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | hirundo-activationguard-guard-license (acceso gated) |
| Formato de pesos | no disponible (repo de 0,2 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `zai-org/GLM-5.3` y se especializa mediante fine-tuning en dos tareas de seguridad: detección de prompt injection (etiqueta `prompt-injection`) y detección de uso cibermalicioso (etiqueta `cyber-misuse`). Los tags del repositorio incluyen `activationguard`, `guardrail`, `safety`, además de `vllm` y `sglang`, lo que indica que el artefacto está pensado para servirse con esos motores de inferencia.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión específica para calibración de falsos positivos. Tampoco se detalla si la señal de decisión se obtiene de una cabecera de clasificación sobre representaciones internas (coherente con el nombre "ActivationGuard") o de una generación estructurada; esta última posibilidad no puede confirmarse con los datos disponibles.

## Capacidades

- Detección de prompt injection: clasificación de entradas que intentan manipular instrucciones del sistema o del desarrollador.
- Detección de ciber-misuse: identificación de peticiones orientadas a actividades ofensivas o abuso de sistemas.
- Integración como guardrail en pipelines de inferencia: los tags `vllm` y `sglang` apuntan a despliegue junto a motores de serving de alto rendimiento.
- Filtrado previo y posterior a la generación: el modelo puede colocarse antes del LLM principal (bloqueo de entrada) o después (revisión de salida), aunque la información disponible no especifica el modo de uso recomendado.
- Generación de texto libre, razonamiento, código, matemáticas o visión: no disponible; el modelo está orientado a clasificación de seguridad, no a generación abierta.
- Soporte de tool calling y agentes multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.

## Casos de uso

- Protección de asistentes conversacionales: el guardrail se ejecuta sobre cada turno del usuario antes de pasarlo al modelo principal, bloqueando intentos de anulación de instrucciones del sistema y reduciendo la superficie de ataque en despliegues multi-turno.
- Moderación de prompts en plataformas de desarrollo: en un gateway de API que sirve varios modelos, ActivationGuard actúa como filtro común de entrada para detectar intentos de jailbreak y peticiones de contenido ciberofensivo antes de enrutar la consulta.
- Revisión de salidas en aplicaciones de ciberseguridad: en herramientas de análisis de vulnerabilidades o SOC asistido por IA, el modelo puede verificar que la respuesta generada no derive en instrucciones de explotación no autorizadas.
- Cumplimiento y auditoría: al ser un modelo separado del generador, permite registrar decisiones de bloqueo con etiquetas explícitas (`prompt-injection`, `cyber-misuse`) y construir trazas auditables para políticas internas de uso aceptable.
- Filtrado en pipelines de agentes autónomos: antes de que un agente ejecute una herramienta, el guardrail inspecciona el plan o la instrucción intermedia para detectar manipulación inyectada a través de contenido recuperado (RAG, correo, páginas web).
- Evaluación de robustez de otros modelos: el guardrail puede usarse como juez auxiliar en suites de red-teaming para etiquetar automáticamente intentos de inyección en corpus de prueba, gracias a su despliegue en vLLM o SGLang.
- Defensa en profundidad en entornos con acceso restringido: su distribución gated y su licencia propia encajan en organizaciones que necesitan controlar la redistribución del artefacto de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere que el artefacto desplegable es pequeño, pero no se indica si requiere cargar el modelo base GLM-5.3 completo para funcionar.
- GPU recomendadas: no disponibles. Los tags `vllm` y `sglang` indican compatibilidad con motores de serving en GPU, sin modelos concretos especificados.
- Encaje en GPU de consumo: no disponible; depende de si la inferencia exige el modelo base o solo el adaptador/cabecera.
- Opciones de despliegue: vLLM y SGLang (según los tags del repositorio). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActivationGuard GLM-5.3 PI-Cyber | no disponible | no disponible | Guardrail de prompt injection y cyber-misuse | hirundo-activationguard-guard-license | Gated en Hugging Face |
| Llama Guard (familia) | no disponible en esta ficha | no disponible | Guardrail de seguridad general | Licencia Llama | Pública en Hugging Face |
| ShieldGemma (familia) | no disponible en esta ficha | no disponible | Guardrail de contenido dañino | Licencia Gemma | Pública en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a categoría, enfoque y condiciones de acceso.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia propia: `hirundo-activationguard-guard-license` no es una licencia estándar de código abierto; deben revisarse las condiciones de uso comercial y redistribución antes de integrarlo en producción.
- Sesgos conocidos: no disponibles; no se documenta la composición del dataset de entrenamiento ni posibles sesgos por idioma o dominio.
- Riesgo de falsos positivos y negativos: no se publican métricas de precisión, recall ni tasas de error, por lo que la calibración del umbral de bloqueo debe validarse con datos propios.
- Cobertura de idiomas: no declarada; no puede asumirse buen rendimiento fuera de los idiomas presentes en el entrenamiento.
- Longitud de contexto: no disponible; los prompts muy largos o con inyección fragmentada podrían quedar fuera de la ventana efectiva.
- Dependencia del modelo base: si la inferencia requiere GLM-5.3 completo, el coste de despliegue y la latencia serán los del modelo base, no los de un clasificador ligero.
- No sustituye a una política de seguridad completa: un guardrail basado en modelo puede ser evadido con ataques adversariales; debe combinarse con validación de entradas, permisos mínimos y monitorización.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-glm-5.3-pi-cyber
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
