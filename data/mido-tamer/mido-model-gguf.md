# mido-tamer/mido-model-gguf

## Resumen

MIDO es un modelo de lenguaje de 3.085.938.688 parámetros derivado de Qwen2.5-3B-Instruct mediante un ajuste fino con LoRA, fusionado posteriormente y cuantizado a Q4_K_M en formato GGUF. Lo publica el usuario de Hugging Face mido-tamer bajo el identificador `mido-tamer/mido-model-gguf`, y está diseñado como asistente especializado en ciberseguridad educativa (conceptos, defensa, código seguro y razonamiento de tipo CTF), con la restricción explícita de no generar código de explotación.

El modelo está orientado al árabe egipcio, aunque comprende árabe estándar moderno (MSA), y responde mejor cuando se le proporciona un pasaje de referencia breve en el prompt. Su interés práctico radica en que es un ejemplo de ajuste fino pequeño y desplegable en CPU mediante llama.cpp o en navegador con wllama, lo que lo hace accesible para entornos sin GPU. No se han publicado datos de entrenamiento, adaptadores ni claves; el repositorio contiene únicamente el archivo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct, ajuste fino con LoRA y fusión posterior) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Árabe egipcio (comprende árabe estándar moderno) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`mido-Q4_K_M.gguf`, 1.929.908.480 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.086 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA (Low-Rank Adaptation), los adaptadores se fusionaron con los pesos base y el resultado se cuantizó a Q4_K_M en formato GGUF. El tamaño del repositorio (1,9 GB) coincide con el del archivo cuantizado, lo que confirma que solo se publica la versión cuantizada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales. La model card indica explícitamente que no se publican datos de entrenamiento, pesos de adaptadores ni claves. El alcance declarado es ciberseguridad educativa y las preguntas fuera de tema se redirigen.

## Capacidades

- Generación de texto en árabe egipcio, con comprensión de árabe estándar moderno.
- Explicación de conceptos de ciberseguridad, defensa y código seguro.
- Razonamiento de tipo CTF (capture the flag) orientado a conceptos y defensa.
- Respuestas mejoradas cuando se incluye un pasaje de referencia breve en el prompt.
- Redirección de consultas fuera del dominio de ciberseguridad.
- No genera código de explotación (restricción de alcance declarada).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Formación en ciberseguridad en árabe egipcio: el modelo puede explicar conceptos como cifrado, hashing o seguridad en redes a estudiantes que trabajan en ese idioma, con la ventaja de responder en registro coloquial egipcio y comprender MSA.
- Asistente de código seguro: puede revisar fragmentos de código y sugerir prácticas defensivas, siempre que se le proporcione el contexto necesario en el prompt, dado su enfoque declarado en código seguro.
- Apoyo a ejercicios CTF educativos: sirve para razonar sobre enfoques de resolución desde la perspectiva de la defensa, sin producir código de explotación.
- Despliegue en entornos sin GPU: al estar cuantizado a Q4_K_M y pesar 1,9 GB, puede ejecutarse en CPU con llama.cpp, lo que lo hace adecuado para aulas, laboratorios o portátiles modestos.
- Integración en navegador: mediante wllama puede ejecutarse íntegramente en el navegador, útil para demos educativas sin infraestructura de servidor.
- Chat de apoyo con pasajes de referencia: en escenarios donde se dispone de documentación técnica, el modelo responde mejor si se le incluye un fragmento de referencia, lo que permite construir asistentes de consulta sobre material propio.
- Prototipado rápido de asistentes especializados: como ejemplo reproducible de ajuste fino con LoRA sobre una base pequeña, puede servir de plantilla para experimentos similares en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 1,9 GB; con overhead de contexto y runtime, el consumo de memoria se sitúa aproximadamente entre 2,5 y 3,5 GB, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 4 GB de VRAM podría ejecutarlo, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque no se han publicado pruebas.
- Opciones de despliegue: llama.cpp (CPU o GPU), wllama (navegador). No se documenta compatibilidad con vLLM, TGI, Ollama u otros servidores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIDO (Q4_K_M) | 3.086 M | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3.086 M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Pesos originales en Hugging Face |
| Alternativas de 3B ajustadas en árabe | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a la base declarada (Qwen2.5-3B-Instruct), de la que MIDO hereda arquitectura y tamaño. No se dispone de datos de benchmarks ni de licencia para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar ajustado sobre árabe egipcio, el comportamiento en otros registros o dialectos puede degradarse.
- Riesgo de alucinación: no se ha evaluado; como modelo de 3B parámetros, la precisión factual en dominios técnicos puede ser limitada.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el idioma principal es árabe egipcio y el modelo responde mejor con un pasaje de referencia en el prompt.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Alcance restringido: el modelo redirige preguntas fuera de ciberseguridad y no genera código de explotación; esto puede limitar su utilidad en otros dominios.
- Reproducibilidad: no se publican datos de entrenamiento, adaptadores ni claves, lo que impide reproducir el ajuste fino.
- Caveat para producción: no hay benchmarks, ni mediciones de latencia, ni documentación de compatibilidad con servidores de inferencia; debe validarse antes de un despliegue real.
- Nota sobre la búsqueda web: los resultados de búsqueda encontrados corresponden a la marca de relojes MIDO y a una feria de óptica, sin relación con este modelo; no aportan información técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mido-tamer/mido-model-gguf
- Demo Space: https://huggingface.co/spaces/mido-tamer/mido-chat
