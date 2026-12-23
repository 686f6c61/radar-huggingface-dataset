# mecha-ml/Prot-V1

## Resumen

Prot-V1 es un modelo de lenguaje de 4.000 millones de parámetros especializado en ingeniería de prompts, desarrollado por MechaML (fundador: Amr Tweg). Su función principal es transformar ideas brutas y poco estructuradas en prompts precisos y estructurados con rol, objetivo, restricciones y formato de salida, listos para alimentar cualquier LLM o flujo de agentes. Es un modelo bilingüe árabe-inglés con fidelidad de idioma y pureza de escritura declaradas al 100 %.

El modelo se distribuye cuantizado a 4 bits con el esquema propietario LQ-15 de MechaML, pasando de 8,04 GB en precisión original a 2,11 GB (compresión de 3,8×), en un formato de pesos `.pro` que se ejecuta mediante el runtime nativo en C++20 `mechaml`, sin dependencia de PyTorch. El repositorio ocupa 2,3 GB.

Su relevancia actual radica en dos factores: la especialización vertical en una tarea concreta (optimización de prompts) frente a modelos generalistas, y un enfoque local-first que permite ejecutar el modelo en hardware modesto sin pila de Python ni GPU dedicada. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer de 4B según el autor; detalles de capas y atención no publicados) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LQ-15 4-bit (esquema propietario de MechaML); pesos distribuidos ya cuantizados |
| Idiomas soportados | Árabe e inglés (bilingüe) |
| Licencia | MIT |
| Formato de pesos | `.pro` (formato propietario del runtime mechaml); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de 4B parámetros. El autor indica que el modelo fue comprimido mediante MechaML LQ-15, una cuantización de 4 bits propietaria que reduce el tamaño de 8,04 GB a 2,11 GB. No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica destacable es el runtime `mechaml`, escrito en C++20, que ejecuta el modelo de forma nativa y local sin PyTorch. El modelo soporta un modo de razonamiento controlable ("thinking" activado o desactivado) que permite alternar entre generación instantánea y planificación paso a paso del prompt. La API de streaming devuelve texto, tokens por segundo y latencia de prefill.

## Capacidades

- Ingeniería de prompts en árabe e inglés: convierte ideas breves en prompts estructurados con rol, objetivo, restricciones y formato de salida.
- Fidelidad de idioma: mantiene el idioma de entrada (árabe a árabe, inglés a inglés) con una tasa declarada del 100 %.
- Pureza de escritura: evita mezclar sistemas de escritura en la salida (100 % declarado).
- Formato estructurado: genera secciones y especificaciones de formato de salida (100 % en la evaluación preliminar).
- Modo de razonamiento controlable: modo instantáneo (thinking desactivado) y planificación paso a paso (thinking activado).
- Ejecución local sin PyTorch mediante el runtime nativo mechaml en C++20.
- Generación en streaming con métricas de rendimiento (tokens por segundo y latencia de prefill).
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Optimización de prompts en producción: el modelo recibe una idea breve del usuario y devuelve un prompt estructurado con rol, objetivo, restricciones y formato, que se envía después a un LLM generalista. Es adecuado porque su evaluación preliminar muestra un 100 % en formato estructurado y fidelidad de idioma.
- Asistentes en árabe para mercados regionales: aplicaciones que atienden a usuarios arabófonos pueden generar prompts en árabe sin contaminación de inglés, gracias a la fidelidad de idioma declarada del 100 %.
- Pipelines de agentes: como etapa previa a un agente, Prot-V1 normaliza las instrucciones del usuario en un prompt canónico con restricciones explícitas, reduciendo la ambigüedad antes de la ejecución.
- Despliegue en entornos sin GPU: al ejecutarse con el runtime nativo en C++20 y ocupar 2,11 GB, puede correr en portátiles o servidores de CPU sin pila de Python ni CUDA.
- Herramientas de desarrollo integradas: un plugin de IDE o CLI que convierte una descripción informal de una tarea en un prompt reproducible para el modelo de código del equipo.
- Prototipado rápido de aplicaciones LLM: equipos que iteran sobre prompts pueden usar Prot-V1 localmente para generar y comparar variantes estructuradas antes de fijar la versión de producción.
- Generación de plantillas de prompts bilingües: creación de bibliotecas de prompts en árabe e inglés con formato consistente para equipos multilingües.

## Benchmarks y rendimiento

Evaluación preliminar Quick Eval (n=12), según el autor. No es un benchmark estandarizado de leaderboard.

| Dimensión | Puntuación (%) |
|---|---|
| Rúbrica global de ingeniería de prompts | 85,4 |
| Formato estructurado | 100,0 |
| Fidelidad de idioma (AR/EN) | 100,0 |
| Pureza de escritura | 100,0 |
| Especificación de formato de salida | 91,7 |
| Definición de rol y persona | 83,3 |
| Objetivo claro | 75,0 |
| Restricciones y directrices | 75,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,11 GB en el formato cuantizado LQ-15 4-bit distribuido; el runtime nativo en C++20 permite ejecución en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 3 GB o más de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060 o superiores; también en CPU.
- Opciones de despliegue: runtime nativo `mechaml` (C++20, instalable con `pip install mechaml`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.pro` es propietario.
- Latencia y throughput: no disponibles; la API de streaming expone tokens por segundo y latencia de prefill, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en ingeniería de prompts bilingües árabe-inglés con cuantización propietaria. Los modelos generalistas de 3-4B parámetros (por ejemplo, familias tipo Llama 3.2 3B o Qwen2.5 3B) podrían realizar tareas de reescritura de prompts, pero no se han encontrado comparativas publicadas con Prot-V1. Datos de comparación: no disponible.

## Limitaciones y advertencias

- Evaluación preliminar con n=12: las puntuaciones de benchmarks no son un leaderboard estandarizado y la muestra es muy pequeña.
- Riesgo de alucinación: el propio autor advierte de que, como modelo compacto de 4 bits, puede producir detalles imperfectos o inventados; recomienda revisar los prompts generados en flujos críticos.
- Longitud de contexto no documentada: no se puede planificar su uso con entradas largas sin verificación previa.
- Idiomas limitados a árabe e inglés; no hay soporte documentado para castellano ni otros idiomas.
- Formato de pesos propietario (`.pro`): no es compatible con el ecosistema estándar (safetensors, GGUF) ni con servidores de inferencia habituales, lo que limita la portabilidad.
- Licencia MIT: permite uso comercial, pero el runtime y el esquema de cuantización LQ-15 son propietarios de MechaML; conviene revisar los términos del runtime antes de producción.
- Sin datos de entrenamiento publicados: no se puede evaluar la composición del dataset ni posibles sesgos heredados.
- No se documentan capacidades de tool calling ni de agentes; su uso en flujos de agentes se limita a la generación de prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mecha-ml/Prot-V1
- Demo Space: https://huggingface.co/spaces/amrtweg/Prot-V1
- SDK Python: `pip install mechaml`
