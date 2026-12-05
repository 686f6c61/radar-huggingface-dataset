# AISYNCWEB/industrial-maintenance-copilot

## Resumen

Industrial Maintenance Copilot es un ajuste fino (fine-tuning) del modelo Qwen 2.5 1.5B Instruct, desarrollado por AISYNCWEB (autor Guilherme / AILHERME) dentro de la denominada Unified Industry 4.0 AI Suite. El modelo está especializado en diagnóstico de alarmas en planta industrial, generación de procedimientos operacionales estándar (POP/SOP) con protocolos de seguridad LOTO y producción de payloads JSON estructurados para sistemas CMMS (gestión de mantenimiento asistida por ordenador).

Se trata de un Small Language Model (SLM) de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), derivado del transformer denso Qwen2.5-1.5B-Instruct, entrenado mediante QLoRA de 4 bits con Unsloth sobre una GPU T4 de Google Colab y exportado a GGUF Q4_K_M. Su propuesta de valor es la ejecución 100 % offline en tablets de planta y PC industriales, con una huella de RAM inferior a 2 GB y coste de inferencia en nube nulo.

Es relevante ahora porque cubre un nicho concreto de la industria 4.0: asistentes de mantenimiento en el borde (edge) que no pueden depender de conectividad ni de APIs externas por motivos de seguridad, latencia y confidencialidad de datos de planta. El modelo está publicado con licencia Apache 2.0 y soporta portugués e inglés, aunque el formato de respuesta estructurada que impone está redactado en portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32 768 tokens, dato no confirmado para este fine-tuning) |
| Tipos de cuantizacion | GGUF Q4_K_M (publicada); el modelo base permite otras cuantizaciones GGUF |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,0 GB); compatible con Ollama |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | QLoRA de 4 bits con Unsloth |
| Hardware de entrenamiento | Google Colab, GPU T4 |
| Huella de RAM declarada | Inferior a 2 GB |
| Descargas en Hugging Face | 87 |
| Fecha de creacion | 2026-11-16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer denso de Qwen2.5-1.5B-Instruct, con atención de múltiples cabezas estándar y sin mecanismos de mezcla de expertos. El ajuste se realizó mediante QLoRA de 4 bits usando la librería Unsloth sobre una única GPU T4 de Google Colab, lo que indica un entrenamiento ligero y de bajo coste orientado a un dominio vertical muy acotado (diagnóstico de alarmas industriales y mantenimiento).

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO posteriores al ajuste supervisado. La innovación principal no es arquitectónica sino de formato: el modelo está condicionado para emitir una respuesta estrictamente estructurada en cuatro bloques (diagnóstico y causa raíz, nivel de criticidad, procedimiento operacional estándar con pasos numerados y seguridad LOTO, y un bloque JSON CMMS con campos `equipment_id`, `alarm_code`, `severity`, `required_tools` y `estimated_downtime_minutes`). Esta rigidez de salida facilita el parseo automático en pipelines industriales.

## Capacidades

- Generación de texto conversacional en portugués e inglés, orientada a soporte técnico de planta.
- Diagnóstico de alarmas industriales con identificación de causa raíz.
- Clasificación de criticidad en cuatro niveles: Crítico, Alto, Medio y Bajo.
- Generación de procedimientos operacionales estándar (POP/SOP) con pasos numerados e inclusión de protocolos de seguridad LOTO (Lockout/Tagout).
- Emisión de payloads JSON estructurados para integración con sistemas CMMS.
- Formato de respuesta estrictamente estructurado en cuatro secciones fijas.
- Ejecución 100 % offline en hardware de borde.
- Compatibilidad con Ollama mediante Modelfile.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso con agentes, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Diagnóstico de alarmas en planta: el operario introduce el código de alarma y el identificador de equipo, y el modelo devuelve la causa raíz probable junto con la criticidad, permitiendo una primera respuesta sin consultar manuales.
- Generación automática de órdenes de mantenimiento en CMMS: el bloque JSON con `equipment_id`, `alarm_code`, `severity`, `required_tools` y `estimated_downtime_minutes` puede enviarse directamente a la API del sistema de gestión de mantenimiento, reduciendo la entrada manual de datos.
- Asistencia en tablets de planta sin conectividad: al ejecutarse con Ollama en local con menos de 2 GB de RAM, funciona en entornos con red aislada o air-gapped, habituales en plantas industriales por ciberseguridad OT.
- Formación de operarios: el modelo puede generar POP paso a paso con avisos de seguridad LOTO, útil como apoyo formativo en procedimientos de bloqueo y etiquetado.
- Estandarización de informes de incidencia: fuerza un formato de salida uniforme en cuatro bloques, lo que facilita auditorías y trazabilidad de intervenciones.
- Prototipado rápido de copilotos industriales: al ser un SLM de 1,5B con licencia Apache 2.0 y formato GGUF, sirve como base para validar casos de uso de IA en el borde antes de escalar a modelos mayores.
- Despliegue en PC industriales de bajo consumo: la cuantización Q4_K_M y la huella inferior a 2 GB permiten ejecutarlo en equipos sin GPU dedicada, integrándolo en herramientas internas de mantenimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de dominio industrial, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card declara una huella de RAM inferior a 2 GB con la cuantización GGUF Q4_K_M.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA T4, lo que sugiere que la inferencia es viable en GPUs de gama baja o incluso en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-3 GB de memoria libre (por ejemplo, GTX 1650, RTX 3050 en adelante), aunque el fabricante no publica requisitos mínimos oficiales.
- Opciones de despliegue: Ollama (soporte oficial documentado mediante Modelfile); llama.cpp es viable por el formato GGUF; vLLM y TGI no están confirmados para este artefacto concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Industrial Maintenance Copilot (AISYNCWEB) | 1,54B | No disponible | Apache 2.0 | Mantenimiento industrial, salida JSON CMMS | GGUF en Hugging Face, Ollama |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,54B | 32 768 tokens (según documentación de Qwen) | Apache 2.0 | Propósito general, instrucciones | Safetensors y GGUF en Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32 768 tokens (según documentación de Qwen) | Apache 2.0 (Qwen Research para algunas variantes) | Propósito general | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128 000 tokens (según documentación de Meta) | Llama 3.2 Community License | Propósito general, edge | Hugging Face |

La comparación directa de rendimiento no es posible porque el modelo no publica benchmarks. Frente al modelo base, la ventaja es la especialización de dominio y el formato estructurado; la desventaja es la posible pérdida de capacidades generales por el ajuste estrecho y la ausencia de datos de evaluación.

## Limitaciones y advertencias

- No se han publicado evaluaciones cuantitativas; se desconoce la precisión real en diagnóstico de fallos y la tasa de alucinación en códigos de alarma o procedimientos de seguridad.
- El formato de salida estructurada está redactado en portugués (`[DIAGNÓSTICO E CAUSA RAIZ]`, `[NÍVEL DE CRITICIDADE]`, etc.), lo que puede degradar la consistencia en respuestas en inglés.
- Riesgo elevado en un dominio crítico: un diagnóstico erróneo o un procedimiento LOTO incompleto puede tener consecuencias de seguridad. El modelo no debe sustituir la validación de un técnico cualificado ni los manuales oficiales del fabricante.
- El ajuste QLoRA sobre un modelo de 1,5B con recursos limitados (T4) sugiere un dataset de entrenamiento acotado; la cobertura de equipos, marcas y códigos de alarma puede ser limitada.
- Solo se declaran portugués e inglés; no hay soporte documentado de castellano.
- El repositorio tiene 87 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de entrenamiento, no documentada.
- El pipeline no está declarado en Hugging Face y la model card no detalla la longitud de contexto efectiva tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AISYNCWEB/industrial-maintenance-copilot
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Unsloth (librería de ajuste utilizada): https://github.com/unslothai/unsloth
- Ollama (runtime de despliegue): https://ollama.com
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
