# HilbertRaum/Qwen3-4B-Instruct-2507-Q4_K_M-GGUF

## Resumen

Este repositorio contiene una copia sin modificaciones del archivo GGUF Q4_K_M del modelo Qwen3-4B-Instruct-2507, cuantizado por Unsloth y redistribuido por HilbertRaum. No se trata de un modelo nuevo ni de una cuantización propia: el autor lo mantiene como espejo de reserva para garantizar que la version exacta que su aplicacion de escritorio ha probado siga disponible con verificacion SHA-256. El modelo base es Qwen/Qwen3-4B-Instruct-2507, desarrollado por el equipo Qwen de Alibaba.

Qwen3-4B-Instruct-2507 es un transformer denso de 4.022 millones de parametros perteneciente a la familia Qwen3, en su variante Instruct de julio de 2025, que elimina el modo de razonamiento explicito de las versiones anteriores y se orienta a instrucciones directas. Esta cuantizacion Q4_K_M reduce el peso a 2,5 GB, lo que permite ejecutarlo en equipos sin GPU dedicada con 8 GB de RAM o en tarjetas graficas con al menos 5 GB de VRAM.

La relevancia de esta ficha radica en su uso practico: es el archivo que la aplicacion HilbertRaum selecciona automaticamente para equipos de 8 a 11 GB de memoria sin grafica utilizable, y cuenta con una evaluacion propia del redistribuidor (82,0 sobre 100 en calidad de respuesta, con 81,6 en aleman y 87,2 en ingles). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, variante Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card del redistribuidor sugiere `-c 8192` en llama.cpp, pero es un valor de ejemplo de la app) |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); cuantizacion con imatrix segun tags |
| Idiomas soportados | no disponible en la informacion proporcionada (el benchmark propio evalua aleman e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.022 millones de parametros. La variante Instruct-2507 se distingue de otras versiones de Qwen3 por prescindir del modo de razonamiento explicito (las etiquetas think) y ofrecer respuestas directas a instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base.

Esta publicacion concreta no introduce innovaciones arquitectonicas: es una cuantizacion Q4_K_M realizada por Unsloth, con cuantizacion asistida por imatrix segun los tags del repositorio, y redistribuida sin cambios por HilbertRaum. El unico valor anadido tecnico es la verificacion de integridad mediante SHA-256 (`3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597`) y la garantia de que el archivo coincide con el que la aplicacion ha probado.

## Capacidades

- Generacion de texto conversacional multi-turno en formato Instruct.
- Respuestas directas a instrucciones sin modo de razonamiento explicito (sin etiquetas think).
- Capacidades multilingues: el benchmark del redistribuidor evalua aleman e ingles con resultados especificos.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Uso offline completo en escritorio mediante la aplicacion HilbertRaum.
- Soporte de plantilla de chat Jinja en llama.cpp (`--jinja`).
- Tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en equipos sin GPU: el archivo Q4_K_M cabe en 8 GB de RAM, por lo que puede desplegarse con llama.cpp en portatiles modestos para atencion al usuario o generacion de borradores sin conexion.
- Generacion de texto en aleman e ingles: el benchmark propio del redistribuidor otorga 81,6 en aleman y 87,2 en ingles, lo que lo hace adecuado para redaccion y resumen en entornos germanoparlantes.
- Prototipado rapido de aplicaciones de IA: su tamano de 2,5 GB y su licencia Apache 2.0 permiten incluirlo en pipelines de desarrollo y pruebas sin coste de licencia.
- Despliegue en estaciones de trabajo con GPU de gama media: requiere 5 GB de VRAM para ejecucion completa en tarjeta con los ajustes de inicio de la app, por lo que cabe en GPUs consumer con 6-8 GB.
- Educacion e investigacion: servir como modelo de referencia para estudiar cuantizacion Q4_K_M, comparar calidad frente al modelo original en safetensors o validar flujos de llama.cpp.
- Verificacion de integridad en produccion: el SHA-256 publicado permite auditar que el archivo desplegado coincide con el probado, util en entornos con requisitos de trazabilidad.
- Chat local con contexto moderado: la invocacion de ejemplo usa `-c 8192`, adecuada para conversaciones de varias rondas en escritorio.

## Benchmarks y rendimiento

Resultados del benchmark propio de HilbertRaum (29 archivos de modelo, siete tareas en aleman e ingles, 5.700 peticiones por modelo, ejecucion local con llama.cpp; una sola ejecucion por modelo, por lo que diferencias de uno o dos puntos no son significativas):

| Metrica | Valor |
|---|---|
| Calidad global (0-100) | 82,0 |
| Aleman | 81,6 |
| Ingles | 87,2 |
| Posicion entre 29 modelos | 18 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- RAM minima: 8 GB; RAM recomendada: 16 GB (cifras de la aplicacion HilbertRaum).
- VRAM para ejecucion completa en GPU: 5 GB con los ajustes de inicio de la app.
- GPU recomendadas: tarjetas consumer con 6-8 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070); en el extremo alto, A100 o H100 no aportan ventaja por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 5 GB de VRAM libre.
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3-4B-Instruct-2507-Q4_K_M.gguf --jinja -c 8192`), aplicacion HilbertRaum; otros motores no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada (el benchmark mide calidad, no velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen3-4B-Instruct-2507 Q4_K_M) | 4,02 mil millones | no disponible | Apache 2.0 | GGUF | Calidad 82,0 en benchmark HilbertRaum; 2,5 GB |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4,02 mil millones | no disponible | Apache 2.0 | safetensors | Pesos completos sin cuantizar; mayor calidad esperada, mayor huella de memoria |
| unsloth/Qwen3-4B-Instruct-2507-GGUF | 4,02 mil millones | no disponible | Apache 2.0 | GGUF | Origen del archivo redistribuido; ofrece multiples cuantizaciones |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos con otros modelos de tamano similar.

## Limitaciones y advertencias

- Es una copia sin modificaciones de un archivo de terceros (Unsloth); el autor no garantiza soporte ni mantenimiento mas alla de la disponibilidad del espejo.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en safetensors; la calidad medida (82,0) corresponde a este archivo cuantizado, no al modelo completo.
- El benchmark del redistribuidor es una unica ejecucion por modelo y mide solo calidad, no velocidad; diferencias de uno o dos puntos no son un ranking fiable.
- Riesgo de alucinacion inherente a los modelos de 4 mil millones de parametros, especialmente en tareas factuales o de razonamiento complejo.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados oficialmente: no disponibles; el benchmark solo cubre aleman e ingles.
- Longitud de contexto oficial: no disponible; el valor `-c 8192` es un ejemplo de invocacion, no una especificacion del modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribucion a Qwen y Unsloth.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un espejo de reserva, no una publicacion con comunidad activa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HilbertRaum/Qwen3-4B-Instruct-2507-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Origen de la cuantizacion: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia del benchmark: https://hilbertraum.ai/en/benchmark/
