# HilbertRaum/Qwen3-4B-Q4_K_M-GGUF

## Resumen

Qwen3-4B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen3-4B desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta, publicada por HilbertRaum, es una copia sin modificar del archivo original alojado en Qwen/Qwen3-4B-GGUF, distribuida para garantizar la disponibilidad del binario exacto que la aplicación de escritorio HilbertRaum ha validado. El modelo base cuenta con 4.022.468.096 parámetros y pertenece a la familia Qwen3, orientada a generación de texto conversacional y razonamiento.

La relevancia de esta variante radica en su formato y tamaño: con cuantización Q4_K_M ocupa 2,5 GB y está pensado para ejecutarse íntegramente en local mediante llama.cpp, incluso en portátiles modestos. HilbertRaum lo emplea como modelo por defecto en su configuración preestablecida y como respaldo para equipos con recursos limitados, con requisitos declarados de 8 GB de RAM mínimos (16 GB recomendados) y 5 GB de VRAM para ejecución completa en GPU.

Al tratarse de una redistribución de un archivo de terceros, no introduce cambios en pesos, tokenizador ni comportamiento respecto al GGUF oficial de Qwen. La licencia Apache 2.0 facilita su uso comercial y su integración en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3); detalles específicos de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de uso de llama.cpp emplea `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (única incluida en este repositorio) |
| Idiomas soportados | No disponibles en la información proporcionada; el benchmark de HilbertRaum evalúa alemán e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-4B-Q4_K_M.gguf`, 2,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer de 4.022 millones de parámetros. La información disponible no detalla el número de capas, la configuración de atención ni la composición del dataset de entrenamiento, ni confirma si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas internas del modelo base en la documentación proporcionada.

Esta ficha concreta no modifica el modelo: es una copia bit a bit del archivo oficial de Qwen, verificable mediante el SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`. La única transformación respecto al modelo original es la cuantización Q4_K_M realizada por el equipo Qwen, que reduce la precisión de los pesos para disminuir el tamaño y los requisitos de memoria a costa de una pérdida de calidad no cuantificada en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat, según la etiqueta `conversational` del repositorio.
- Ejecución local offline mediante llama.cpp, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints según la etiqueta `endpoints_compatible`.
- Soporte de plantillas de chat mediante el flag `--jinja` de llama-server, tal como indica el ejemplo de uso.
- Benchmark propio de HilbertRaum con siete tareas en alemán e inglés, lo que sugiere competencia multilingüe en al menos esos dos idiomas.
- Capacidades específicas de razonamiento, código, matemáticas, tool calling, agentes o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de escritorio totalmente offline: el modelo se ejecuta con llama.cpp en el equipo del usuario y mantiene conversaciones multi-turno sin enviar datos a servidores externos, lo que encaja con el enfoque de privacidad de HilbertRaum.
- Respaldo en portátiles de gama baja: con 8 GB de RAM mínimos declarados, puede desplegarse en equipos modestos donde modelos mayores no caben, sirviendo como modelo de contingencia cuando falla uno más grande.
- Prototipado rápido de aplicaciones de chat: su tamaño de 2,5 GB permite descargarlo y probarlo en minutos, con verificación de integridad mediante SHA-256, lo que agiliza la validación de ideas antes de escalar a modelos mayores.
- Evaluación comparativa de calidad en alemán e inglés: el benchmark de HilbertRaum (puntuación 76,2 global; 74,5 en alemán; 78,7 en inglés sobre 29 modelos) permite situarlo como referencia en pruebas de calidad lingüística para esos idiomas.
- Despliegue en entornos con GPU de consumo: con 5 GB de VRAM necesarios para ejecución completa en tarjeta, puede correr en GPUs de gama media para inferencia local de baja latencia.
- Integración en pipelines de llama.cpp: mediante `llama-server` con plantilla jinja y contexto configurable, puede exponerse como API local para aplicaciones que requieran generación de texto sin conexión.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del benchmark propio de HilbertRaum, que evalúa calidad de respuesta (no velocidad) con siete tareas en alemán e inglés, 5.700 peticiones por modelo y una sola ejecución por modelo, sobre un total de 29 archivos comparados.

| Metrica | Valor |
|---|---|
| Calidad global (0 a 100) | 76,2 |
| Calidad en alemán | 74,5 |
| Calidad en inglés | 78,7 |
| Posición entre 29 modelos | 23 |

El propio autor advierte que, con una sola ejecución por modelo, diferencias de uno o dos puntos no constituyen un ranking fiable. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM mínima: 8 GB; RAM recomendada: 16 GB (cifras declaradas por la aplicación HilbertRaum).
- VRAM para ejecución completa en GPU: 5 GB con la configuración de inicio de la aplicación.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 5 GB de VRAM disponibles debería permitir la ejecución completa según los datos del autor.
- Cabe en GPU de consumo: sí, según el requisito de 5 GB de VRAM (compatible con tarjetas de gama media con 6-8 GB o más).
- Opciones de despliegue: llama.cpp (`llama-server`), aplicación de escritorio HilbertRaum. Otros motores como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (benchmark HilbertRaum) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-4B Q4_K_M (esta ficha) | 4,02 B | No disponible | 76,2 (puesto 23 de 29) | Apache 2.0 | GGUF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no identifica los otros 28 modelos del benchmark ni ofrece datos de alternativas concretas de la misma categoría, por lo que no es posible completar una comparativa con parámetros, contexto y licencia de modelos rivales.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original; la magnitud de esa degradación no se cuantifica en la información disponible.
- El benchmark del autor se basa en una sola ejecución por modelo, por lo que las diferencias de uno o dos puntos no son estadísticamente significativas.
- No se detallan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas más allá de que el benchmark cubre alemán e inglés.
- La longitud de contexto efectiva no está documentada; el ejemplo oficial usa 8192 tokens, pero no se confirma el máximo soportado.
- Es una redistribución de un archivo de terceros: cualquier actualización o corrección debe buscarse en el repositorio original de Qwen, no en esta copia.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen3-4B por si añaden términos adicionales no reflejados en esta ficha.
- El repositorio registra cero descargas y cero likes, y las fechas de creación y actualización son posteriores a la fecha actual, lo que sugiere que la información de la plataforma puede ser incompleta o inconsistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HilbertRaum/Qwen3-4B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Aplicación HilbertRaum: https://hilbertraum.ai
- Metodología y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
