# HilbertRaum/Qwen3-30B-A3B-Q4_K_M-GGUF

## Resumen

Qwen3-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Con 30.532 millones de parametros totales, activa aproximadamente 3.000 millones por token, lo que le permite ofrecer una velocidad de inferencia propia de un modelo de 3B manteniendo la calidad de un modelo mucho mayor. Emplea una arquitectura transformer con atencion completa y soporta una ventana de contexto nativa de 32.768 tokens, ampliable hasta 131.072 mediante configuracion.

Esta ficha documenta concretamente la cuantizacion Q4_K_M en formato GGUF publicada por HilbertRaum, una copia sin modificar del archivo original de Qwen, verificable por SHA-256. El archivo ocupa 18,6 GB y esta pensado para ejecutarse en local con llama.cpp y la aplicacion de escritorio HilbertRaum. La relevancia de esta variante radica en que permite desplegar un MoE de 30B en hardware de consumo de gama alta (a partir de 20 GB de VRAM o 24 GB de RAM), manteniendo licencia Apache 2.0 para uso comercial.

El modelo base esta orientado a generacion de texto, razonamiento, codigo y matematicas, con soporte de tool calling y modo de razonamiento explicito mediante etiquetas think. La cuantizacion Q4_K_M reduce el peso a aproximadamente 4,5 bits por parametro con una perdida de calidad moderada, lo que la convierte en el punto de equilibrio habitual entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 30.532.122.624 (~30,5B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32.768 tokens nativos (hasta 131.072 configurables) |
| Tipos de cuantizacion | Q4_K_M (este repo); el catalogo original Qwen ofrece otras variantes GGUF |
| Idiomas soportados | No disponible en la informacion proporcionada (el benchmark de HilbertRaum evalua aleman e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `Qwen3-30B-A3B-Q4_K_M.gguf`, 18,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B es un transformer decoder-only con capas de mezcla de expertos. De los 30,5B de parametros totales, solo unos 3B se activan por token, lo que reduce el coste computacional de inferencia de forma drastica frente a un modelo denso del mismo tamano. Esta es la innovacion central: mantiene la capacidad representacional de un 30B con el coste de un 3B por paso.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La cuantizacion Q4_K_M es una conversion directa del archivo original de Qwen sin modificaciones, verificable mediante el SHA-256 `0d003f6662faee786ed5da3e31b29c978de5ae5d275c8794c606a7f3c01aa8f5`.

## Capacidades

- Generacion de texto conversacional y de formato largo.
- Razonamiento multi-paso con modo de pensamiento explicito (etiquetas think activables).
- Generacion de codigo y resolucion de problemas de programacion.
- Razonamiento matematico.
- Soporte de tool calling y function calling, integrable en flujos con `--jinja` en llama.cpp.
- Capacidad para agentes y razonamiento encadenado.
- Capacidades multilingues: el benchmark de HilbertRaum evalua aleman e ingles con resultados solidos; el conjunto completo de idiomas no esta documentado en esta ficha.
- Eficiencia de inferencia gracias a la activacion parcial de expertos (~3B activos por token).

## Casos de uso

- Asistente de escritorio offline: la aplicacion HilbertRaum descarga y verifica el archivo por SHA-256 y lo ejecuta integramente en local, sin conexion, lo que encaja en entornos con requisitos de privacidad estrictos.
- Generacion de codigo en local: con 30,5B totales y ~3B activos, permite autocompletado y refactorizacion en un portatil con 24-32 GB de RAM, sin depender de APIs externas.
- Razonamiento con cadena de pensamiento: el modo think permite resolver problemas matematicos o logicos paso a paso antes de dar la respuesta final, util en herramientas de analisis.
- Agentes con tool calling: integrable mediante llama.cpp con plantilla Jinja para que el modelo invoque funciones externas en pipelines de automatizacion.
- Atencion al cliente con contexto largo: la ventana de 32K tokens permite mantener conversaciones multi-turno con historial extenso o documentos de referencia embebidos.
- Procesamiento de documentos en alemán e inglés: el benchmark interno de HilbertRaum (78,3 en aleman, 81,3 en ingles sobre 100) respalda su uso en tareas de resumen y extraccion en ambos idiomas.
- Prototipado e investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentar con arquitecturas MoE sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion procede del benchmark propio de HilbertRaum:

| Metrica | Valor |
|---|---|
| Calidad global (0-100) | 79,5 |
| Aleman | 78,3 |
| Ingles | 81,3 |
| Posicion entre 29 archivos | 19 |

El benchmark emplea siete tareas en aleman e ingles, 5.700 peticiones por modelo, ejecutadas en local con llama.cpp. El propio autor advierte que una diferencia de uno o dos puntos no constituye una clasificacion fiable, ya que se realizo una sola ejecucion por modelo.

## Requisitos de hardware

- RAM minima: 24 GB; RAM recomendada: 32 GB.
- VRAM para ejecucion completa en GPU: a partir de 20 GB con la configuracion de inicio de la app.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100. Cabe en GPU de consumo de gama alta con 24 GB.
- Despliegue: llama.cpp (`llama-server -m Qwen3-30B-A3B-Q4_K_M.gguf --jinja -c 8192`), aplicacion HilbertRaum; otros runners compatibles con GGUF como Ollama o llama-cpp-python no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; el modelo activa ~3B parametros por token, por lo que es rapido para su tamano segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-30B-A3B Q4_K_M (esta ficha) | 30,5B | ~3B | 32K (hasta 131K) | Apache 2.0 | GGUF |
| Qwen3-30B-A3B (original) | 30,5B | ~3B | 32K (hasta 131K) | Apache 2.0 | safetensors/GGUF |
| Modelos densos de ~30B | ~30B | 30B | variable | variable | variable |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos que permitan una comparacion cuantitativa fiable. La ventaja estructural frente a un denso de 30B es el coste de inferencia (un orden de magnitud menor en parametros activos); la desventaja potencial es la mayor huella de memoria, ya que todos los expertos deben residir en RAM o VRAM aunque no se activen todos.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han documentado mitigaciones especificas en esta informacion.
- Sesgos conocidos: no documentados en la informacion disponible; deben asumirse los del modelo base.
- El benchmark de HilbertRaum solo cubre aleman e ingles; el rendimiento en castellano no esta medido.
- La cuantizacion Q4_K_M introduce perdida de calidad respecto al modelo original en precision completa; no se cuantifica esa perdida.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y es una copia de respaldo, no la fuente primaria; conviene usar el repositorio oficial de Qwen para produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, deben respetarse las condiciones del modelo base original.
- Requiere al menos 24 GB de RAM o 20 GB de VRAM; no es viable en equipos de gama media o baja.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/HilbertRaum/Qwen3-30B-A3B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia del benchmark: https://hilbertraum.ai/en/benchmark/
