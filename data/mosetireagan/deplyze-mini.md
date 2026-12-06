# mosetireagan/deplyze-mini

## Resumen

Deplyze-Mini es un modelo de lenguaje compacto y especializado, desarrollado por el equipo Deplyze Core ML (organización Deployxa), orientado al razonamiento sobre dependencias de software y seguridad de la cadena de suministro. Se construye mediante un ajuste fino con LoRA sobre el modelo base Qwen2.5-0.5B-Instruct, por lo que hereda su arquitectura transformer causal y añade un adaptador de aproximadamente 4,2 millones de parámetros sobre los 0,49 mil millones del modelo base.

El problema que aborda es concreto: los asistentes generalistas tienden a inventar identificadores de vulnerabilidades (CVE, GHSA) o a interpretar la ausencia de evidencia como señal de seguridad. Deplyze-Mini se diseña para interpretar hallazgos estructurados producidos por escáneres deterministas (Deplyze, OSV, lockfiles, registros de paquetes) y emitir decisiones de compuerta tipadas (`ALLOW`, `WARN`, `BLOCK`, `REVIEW`), explicaciones fundamentadas en evidencia y pasos de remediación accionables.

Su relevancia actual reside en la creciente exposición a ataques en la cadena de suministro de software y en la necesidad de automatizar políticas de compuerta en pipelines CI/CD sin introducir alucinaciones. Con un tamaño reducido (0,5B), un contexto declarado de 2048 a 4096 tokens y licencia Apache 2.0, está pensado para despliegues ligeros dentro de herramientas de análisis de composición de software (SCA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-0.5B-Instruct) con adaptador LoRA/PEFT |
| Parametros totales | ~0,49 mil millones (base) + ~4,2 millones (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 a 4096 tokens |
| Tipos de cuantizacion | bfloat16, int8, int4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA/PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer causal decoder-only, y se ajusta mediante Parameter-Efficient Fine-Tuning con LoRA sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Los hiperparámetros declarados son rango r = 16, alpha = 32 y dropout de 0,05. La model card indica que la configuración es extensible a variantes de 1,5B y 3B del mismo modelo base.

Los datos de entrenamiento combinan fuentes abiertas y generación sintética: la base de vulnerabilidades OSV normalizada para npm, PyPI, Go, Maven, Cargo y NuGet (CC-BY 4.0); la GitHub Advisory Database con métricas CVSS, versiones afectadas y rangos parcheados (CC-BY 4.0); la lista de licencias SPDX (CC0-1.0); y un generador determinista de escenarios que produce árboles de dependencias multinivel, permutaciones de versiones, candidatos de typosquatting e inyecciones de prompt adversariales. El autor declara una separación de fugas del 0,0 % entre entrenamiento y evaluación mediante hashing de huellas.

La innovación destacable no es arquitectónica sino de diseño de comportamiento: el modelo se entrena con axiomas de seguridad defensiva explícitos (desconocido no equivale a seguro, sospechoso no equivale a malicioso, popular no equivale a seguro) y con un límite estricto de metadatos no confiables, aislando descripciones de paquetes, READMEs y scripts para resistir inyección de prompt.

## Capacidades

- Generación de decisiones de compuerta tipadas (`ALLOW`, `WARN`, `BLOCK`, `REVIEW`) con puntuaciones de confianza basadas en la completitud de la evidencia.
- Explicación y triaje de vulnerabilidades: traducción de avisos CVE/GHSA a explicaciones accionables sin fabricar contexto ausente.
- Razonamiento sobre compatibilidad SemVer y riesgo de cambios disruptivos entre saltos de versión.
- Auditoría de cadena de suministro: detección de anomalías en scripts de ciclo de vida (`postinstall`), paquetes recién publicados y señales de typosquatting.
- Cumplimiento de licencias: verificación de licencias de paquetes frente a políticas del proyecto y restricciones de copyleft recíproco.
- Distinción entre scripts de compilación estándar y patrones de exfiltración peligrosos.
- Resistencia a inyección de prompt mediante aislamiento de metadatos no confiables.
- No soporta tool calling general, agentes autónomos ni razonamiento multilingüe; el idioma de trabajo es únicamente inglés.

## Casos de uso

- Compuertas automáticas en CI/CD: el modelo recibe el informe estructurado de un escáner SCA y emite un veredicto tipado con confianza, permitiendo bloquear fusiones o despliegues de forma determinista y auditable dentro del pipeline.
- Triaje de vulnerabilidades en tickets: convierte un aviso CVE/GHSA crudo en una explicación para el desarrollador, indicando versiones afectadas y parcheadas, sin inventar datos cuando el feed no está disponible.
- Planificación de actualizaciones de dependencias: evalúa el riesgo de ruptura de un salto de versión mayor y recomienda la versión objetivo parcheada, útil en herramientas de renovación automatizada.
- Auditoría de scripts de instalación: analiza el contenido de `postinstall` y otros scripts de ciclo de vida para distinguir compilaciones legítimas de intentos de exfiltración, con revisión en cuarentena ante señales sospechosas.
- Revisión de cumplimiento de licencias: contrasta la licencia declarada de cada paquete con la política del proyecto y señala conflictos de copyleft recíproco antes de la incorporación.
- Detección de typosquatting en revisiones de dependencias: con señales de antigüedad del paquete, popularidad y similitud de nombres, marca candidatos para revisión humana sin acusar de malicia.
- Asistente interno de seguridad para equipos de plataforma: responde consultas acotadas sobre hallazgos de dependencias cuando se le proporcionan los hechos del escáner, manteniendo el límite de metadatos no confiables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, en torno a 1 GB para los pesos del modelo base más el adaptador; en int8, aproximadamente 0,5-0,6 GB; en int4, por debajo de 0,5 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bfloat16; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para lotes grandes, A100 o H100 aportan margen, aunque el tamaño del modelo no las requiere.
- Cabe holgadamente en GPU de consumo; incluso en CPU la inferencia es viable por el tamaño reducido.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador LoRA; vLLM, TGI o llama.cpp/Ollama tras fusionar y convertir los pesos. La model card marca `inference: false` en el Hub, por lo que conviene verificar la carga del adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deplyze-Mini | ~0,49B + 4,2M LoRA | 2048-4096 | Dependencias y cadena de suministro | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,49B | 32K (según modelo base) | Propósito general | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (según modelo base) | Propósito general | Apache 2.0 | Hugging Face |

La comparación directa con alternativas especializadas en seguridad de dependencias no está disponible en la información proporcionada. Frente a su modelo base, Deplyze-Mini sacrifica generalidad y contexto (reduce la ventana a 2048-4096 tokens) a cambio de comportamiento disciplinado en el dominio y resistencia a inyección de prompt.

## Limitaciones y advertencias

- El modelo solo trabaja en inglés; no se declara soporte multilingüe.
- Ventana de contexto reducida (2048-4096 tokens) frente a los 32K del modelo base, lo que limita el tamaño de los informes de escáner que puede procesar de una vez.
- Riesgo de alucinación en identificadores de vulnerabilidad si no se le proporcionan hechos deterministas del escáner; la model card prohíbe explícitamente su uso como motor de consulta CVE.
- No debe declarar un paquete como "100 % seguro"; la ausencia de evidencia se clasifica como `UNKNOWN` y deriva en `REVIEW`.
- Prohibido su uso para ejecución autónoma no supervisada de scripts o instalación de paquetes sin supervisión humana o de políticas.
- No es un chatbot de propósito general: las preguntas de conocimiento general o de código ajenas al dominio quedan fuera de alcance.
- Sesgos: no se documentan sesgos específicos en la información disponible; el entrenamiento con datos de OSV y GitHub Advisory puede heredar sesgos de cobertura hacia ecosistemas con más avisos publicados.
- Licencia Apache 2.0, permisiva para uso comercial, modificación y redistribución; conviene verificar las licencias de los datasets subyacentes (CC-BY 4.0 y CC0-1.0) en caso de redistribución de datos derivados.
- El repositorio figura con tamaño 0.0 GB y `inference: false`, lo que puede indicar que los pesos no están cargados o requieren pasos adicionales; verificar antes de integrar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mosetireagan/deplyze-mini
- Dataset: https://huggingface.co/datasets/mosetireagan/deplyze-mini-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Autor: https://huggingface.co/mosetireagan
- Organización: https://huggingface.co/deployxa
- Deplyze (herramienta): https://deplyze.dev
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
