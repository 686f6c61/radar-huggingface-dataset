# boedo-de-castrejon/boedo-local-tema-1-gguf

## Resumen

Boedo Local · Tema 1 es un asistente conversacional local especializado en Boedo de Castrejón, un pueblo, y no un modelo de lenguaje generalista. El repositorio identificado como `boedo-de-castrejon/boedo-local-tema-1-gguf` no contiene un GGUF propio: la model card indica explicitamente que el ZIP distribuido incluye el programa, las fichas documentales y la documentación, pero no pesos nuevos. El motor de generación es Qwen3-4B-Instruct-2507 en cuantización Q4_K_M, descargado por separado a través de LM Studio y sin modificaciones en sus pesos.

El modelo base declarado en los metadatos es BSC-LT/salamandra-2b-instruct, con 2.253.490.176 parámetros reales en safetensors, mientras que la model card describe un flujo de ejecución sobre Qwen3-4B. Esta discrepancia entre los metadatos del repositorio y el procedimiento documentado debe tenerse en cuenta al evaluar el artefacto.

El proyecto se enmarca en el Proyecto Eloísa y la etiqueta boedo-data, con licencia Apache 2.0 y soporte exclusivo para español. Su relevancia es limitada fuera del dominio del pueblo: se trata de una prueba de concepto de asistente documental local con recuperación de fichas, orientada a Windows y a LM Studio, que ilustra un patrón de despliegue de RAG ligero sobre un modelo pequeño cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base; no se detalla en la informacion disponible) |
| Parametros totales | 2.253.490.176 (safetensors del repositorio); el motor documentado es Qwen3-4B-Instruct-2507 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF del motor Qwen3-4B-Instruct-2507, descargado aparte) |
| Idiomas soportados | es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en el repositorio; GGUF para el motor Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el volumen de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF, DPO u otras) del artefacto publicado. Los metadatos apuntan a BSC-LT/salamandra-2b-instruct como modelo base, un modelo de 2.250 millones de parámetros orientado a lenguas ibéricas, pero la model card describe un flujo de ejecución sobre Qwen3-4B-Instruct-2507 en Q4_K_M, sin modificar sus pesos.

La innovación técnica del proyecto no reside en el modelo, sino en el envoltorio: un script en Python (`boedo.py`) que se conecta al servidor local de LM Studio en el puerto 1234, carga las fichas del Proyecto Eloísa y responde con datos concretos sobre identidad, localización y nombre del pueblo. Las referencias documentales se conservan por separado del texto generado, lo que sugiere un esquema de recuperación con citas desacopladas.

## Capacidades

- Generación de texto conversacional en español sobre el dominio restringido de Boedo de Castrejón.
- Respuesta a preguntas de identidad, localización y toponimia del pueblo a partir de fichas documentales.
- Recuperación documental con referencias conservadas aparte del texto generado.
- Ejecución local en Windows mediante LM Studio, sin dependencia de servicios en la nube.
- Interfaz de línea de comandos con comandos de sesión, como `/salir`.
- Modo alternativo sin instalación: buscador documental en Hugging Face Spaces.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Consulta vecinal sobre el pueblo: un residente o visitante pregunta por la carretera de acceso desde Cantoral y el asistente responde a partir de las fichas, adecuado por el alcance acotado del dominio.
- Punto de información turística local: despliegue en un portátil con LM Studio para responder preguntas frecuentes sobre ubicación e identidad del municipio sin conexión a internet.
- Demostración de RAG ligero: el ZIP incluye pruebas y límites documentados, lo que permite usar el proyecto como ejemplo didáctico de recuperación sobre corpus pequeño con un modelo de 4B cuantizado.
- Archivo toponímico consultable: respuesta a preguntas sobre el cambio de nombre de Boedo, con las referencias separadas para verificación manual.
- Evaluación de asistentes de dominio cerrado: medición de la tasa de respuestas correctas y de rechazo fuera de ámbito en un corpus controlado de fichas.
- Prototipo de asistente municipal offline: base para extender el patrón a otros temas del pueblo añadiendo fichas al mismo envoltorio.
- Integración en flujos de LM Studio: uso del servidor local en el puerto 1234 para conectar el asistente a otras herramientas del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas del dominio, y solo menciona pruebas realizadas en Windows con LM Studio Bionic y Qwen, cuyos resultados y límites se incluyen en el ZIP sin cifras públicas.

## Requisitos de hardware

- VRAM estimada: el motor Qwen3-4B-Instruct-2507 en Q4_K_M ocupa del orden de 2,5 GB de pesos; con overhead de contexto, se recomienda un mínimo de 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más, como RTX 3060, RTX 4060 o RTX 4070; en el extremo alto, A100 o H100 no aportan ventaja para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas de gama media con 6-8 GB de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: LM Studio con servidor local en el puerto 1234, invocado mediante `py -3 boedo.py --model qwen_qwen3-4b-instruct-2507`; el ecosistema GGUF permite además llama.cpp u Ollama, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de las fichas recuperadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boedo Local · Tema 1 | 2,25 B (metadatos); motor Qwen3-4B | no disponible | Asistente documental de dominio cerrado | Apache 2.0 | Hugging Face, ZIP para LM Studio |
| BSC-LT/salamandra-2b-instruct | 2 B | no disponible | Instrucción generalista en lenguas ibéricas | no disponible en esta ficha | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4 B | no disponible | Instrucción generalista | no disponible en esta ficha | Hugging Face, GGUF en bartowski |

La comparación directa es limitada: Boedo Local no es un modelo entrenado, sino un envoltorio y un corpus de fichas sobre un motor existente. Frente a Salamandra-2B-Instruct y Qwen3-4B-Instruct-2507, su ventaja es la precisión en el dominio del pueblo y la conservación de referencias; su desventaja es la ausencia de capacidades generalistas y de métricas publicadas.

## Limitaciones y advertencias

- No es una IA generalista: solo cubre identidad, localización y nombre del pueblo, no todos los temas de Boedo.
- Discrepancia entre metadatos y model card: los safetensors declaran 2,25 B parámetros de Salamandra-2B, pero la ejecución documentada usa Qwen3-4B-Instruct-2507; conviene verificar qué artefacto se está evaluando.
- El repositorio no contiene un GGUF nuevo pese al sufijo `-gguf` en el identificador; el ZIP incluye programa, fichas y documentación.
- Riesgo de alucinación fuera del corpus de fichas: al ser un modelo pequeño y sin datos de alineación publicados, las respuestas fuera de ámbito pueden ser inventadas.
- Cobertura lingüística exclusiva en español; no se documentan otros idiomas.
- Dependencia de LM Studio y del puerto local 1234, con instrucciones específicas para Windows y Python 3.
- Licencia Apache 2.0 favorable al uso comercial, pero el motor Qwen3-4B se rige por su propia licencia, que debe revisarse por separado.
- Sin métricas públicas de calidad, sesgo ni robustez; las pruebas incluidas en el ZIP no se han publicado como resultados.
- Versión de prueba 2.5, sin garantía de estabilidad ni de soporte a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-gguf
- Descarga del ZIP para LM Studio: https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-gguf/resolve/main/Boedo_Local_Tema_1_para_LM_Studio.zip?download=true
- Buscador documental de Boedo (Space): https://huggingface.co/spaces/boedo-de-castrejon/boedo-data-tema-1
- Motor Qwen3-4B-Instruct-2507 en Q4_K_M: https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF/blob/main/Qwen_Qwen3-4B-Instruct-2507-Q4_K_M.gguf
- Modelo base declarado: https://huggingface.co/BSC-LT/salamandra-2b-instruct
