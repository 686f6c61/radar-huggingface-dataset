# KRxEspork-JiWu/JiWu-SysAgent-18.5b-DUS

## Resumen

JiWu-SysAgent-18.5b-DUS es un modelo de lenguaje publicado en Hugging Face por el usuario KRxEspork-JiWu, aparentemente derivado por fine-tuning del modelo JiWu-SysAgent-9b-DUS (del que hereda la arquitectura base y la licencia Apache 2.0). El nombre sugiere un enfoque hacia tareas de agente de sistema (sysagent), con un tamano declarado de 18.5 mil millones de parametros y una orientacion linguistica clara hacia el chino tradicional y el contexto de Taiwan.

La informacion publica disponible es muy limitada: la model card no aporta detalles sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks. El repositorio esta marcado como restringido (gated), por lo que el acceso a los pesos requiere aceptar condiciones en Hugging Face, y en el momento de redactar esta ficha no registra descargas ni interacciones.

Por tanto, esta ficha se construye a partir de los metadatos disponibles (tags, modelo base, licencia, idioma) y de inferencias razonables a partir del nombre y el tamano, senalando explicitamente cuando un dato no esta confirmado. Es relevante para desarrolladores que trabajen en entornos de habla china tradicional y necesiten evaluar un modelo de ~18B con posible orientacion a agentes, pero debe tratarse con cautela por la ausencia de documentacion tecnica y de validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer decoder-only, derivado del modelo base de 9B; no confirmado) |
| Parametros totales | 18.5B (segun nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato transformers; se asume compatibilidad con cuantizacion estandar, no confirmado) |
| Idiomas soportados | zh (chino; tag oficial), con mencion explicita a Traditional-Chinese y Taiwan |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria transformers; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos disponibles. El tag `base_model:KRxEspork-JiWu/JiWu-SysAgent-9b-DUS` y la anotacion `finetune` indican que se trata de un fine-tuning del modelo de 9B del mismo autor, lo que sugiere una arquitectura transformer decoder-only heredada, escalada o expandida hasta los 18.5B declarados. No hay confirmacion de si se trata de un modelo denso, MoE o de una expansion por upcycling.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de chino tradicional frente a otros idiomas), ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT supervisado. El prefijo "SysAgent" en el nombre sugiere un entrenamiento orientado a tareas de agente y uso de herramientas del sistema, pero no hay documentacion que lo verifique. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, modos de razonamiento) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto en chino, con enfasis declarado en chino tradicional y variantes de Taiwan.
- Posible orientacion a tareas de agente de sistema (por el nombre "SysAgent"), sin documentacion que lo confirme.
- Soporte de tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al tag `zh`; no se declaran otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Razonamiento matematico y generacion de codigo: no documentado.

## Casos de uso

- Asistencia conversacional en chino tradicional: el modelo puede emplearse en chatbots orientados a usuarios de Taiwan, aprovechando su especializacion linguistica declarada, aunque la falta de datos sobre contexto limita la planificacion de conversaciones largas.
- Prototipado de agentes de sistema: dado el nombre "SysAgent", es candidato para experimentar con automatizacion de tareas de sistema (ejecucion de comandos, gestion de ficheros) en entornos controlados, siempre que se valide su comportamiento real.
- Generacion de contenido editorial en chino tradicional: redaccion de textos, resumenes y adaptaciones linguisticas para el mercado taiwanes.
- Fine-tuning posterior sobre dominios verticales: al estar bajo Apache 2.0 y disponible via transformers, puede servir como base para ajustes especificos en chino tradicional.
- Investigacion sobre alineacion linguistica regional: util para estudiar como un modelo de ~18B se comporta en variantes del chino frente a modelos multilingues genericos.
- Evaluacion comparativa interna: como modelo de referencia en pipelines de evaluacion de modelos en chino tradicional, siempre que se documenten sus limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no confirmada oficialmente; para un modelo denso de ~18.5B en FP16 se requieren aproximadamente 37 GB, en INT8 unos 19 GB y en INT4 unos 10-11 GB (estimacion orientativa, no verificada).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para INT8; RTX 3090/4090 para cuantizaciones INT4.
- Cabe en GPU de consumo: probablemente si en cuantizacion INT4 en GPUs de 12-24 GB, sujeto a verificacion.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiWu-SysAgent-18.5b-DUS | 18.5B | no disponible | zh | Apache 2.0 | Gated en HF |
| JiWu-SysAgent-9b-DUS (modelo base) | 9B | no disponible | zh | Apache 2.0 | HF |
| Qwen2.5-14B | 14B | 128K (segun model card publica) | multilingue | Apache 2.0 | HF |
| Yi-1.5-9B | 9B | 4K-32K (segun variante) | zh/en | Apache 2.0 | HF |

La comparativa con modelos de la misma categoria no puede completarse con datos de rendimiento porque no hay benchmarks publicados para este modelo. Las alternativas indicadas son referencias conocidas del ecosistema chino, pero sus cifras deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos de entrenamiento ni evaluacion, lo que impide garantizar su comportamiento en produccion.
- Riesgo elevado de alucinacion no cuantificado: sin benchmarks ni evaluaciones, no se puede estimar la fiabilidad factual.
- Sesgos desconocidos: al no documentarse el corpus, no se pueden identificar sesgos linguisticos, culturales o politicos, especialmente relevantes en el contexto de Taiwan.
- Cobertura idiomatica restringida: el tag oficial solo declara `zh`; su rendimiento en otros idiomas es incierto.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar despliegues automatizados o en CI/CD.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar si el modelo base impone condiciones adicionales.
- Repositorio sin traccion (0 descargas, 0 likes): sin validacion por parte de la comunidad, lo que aumenta el riesgo de pesos defectuosos o comportamiento inesperado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-18.5b-DUS
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-9b-DUS
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
