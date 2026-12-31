# ahmchaws/norwegian-decisions-548m

## Resumen

Norwegian Decisions 548m es un modelo de clasificación zero-shot para texto e imágenes en noruego, publicado en el Hub bajo el identificador `ahmchaws/norwegian-decisions-548m`. Está construido a partir de Borealis Open 12B de la National Library of Norway, con los pesos congelados y cuantizados en Q4_K_M, y expone una interfaz de "decisiones": el usuario formula una pregunta y un conjunto de opciones, y el modelo devuelve la opción elegida junto con una confianza calibrada y una ruta de enrutamiento (`auto` o `review`).

El problema que resuelve es el enrutamiento y la clasificación fiable en flujos de producción en noruego: atención al cliente, triaje documental, moderación o verificación sobre capturas de pantalla. Al separar automáticamente los casos de alta confianza de los que deben revisar personas, permite automatizar con una tasa de error controlada, con umbral configurable (por defecto 0,91).

Es relevante ahora porque combina tres cosas poco habituales: cobertura de bokmål, nynorsk y noruego genérico junto con inglés, entrada multimodal (texto de hasta 20.000 caracteres e imágenes), y ejecución completamente local sobre llama.cpp, sin dependencia de servicios en la nube. Según los metadatos del Hub, el repositorio ocupa 8,2 GB y el campo de parámetros totales indica 11.766.034.176, cifra coherente con el modelo base de 12B y no con un modelo de 548M, por lo que hay una discrepancia entre el nombre y los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (deriva de Borealis Open 12B, etiquetado como gemma3 en las etiquetas del Hub) |
| Parámetros totales | 11.766.034.176 según metadatos del Hub (el nombre del repositorio indica 548m) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible; la entrada de texto acepta hasta 20.000 caracteres |
| Tipos de cuantización | Q4_K_M (GGUF, 8 GB); ruta de cuantización heredada del modelo base |
| Idiomas soportados | Bokmål (nb), Nynorsk (nn), noruego genérico (no), inglés (en) |
| Licencia | Gemma Terms of Use (uso comercial permitido según la model card) |
| Formato de pesos | GGUF (llama.cpp); el paquete Python `norwegian_decisions` gestiona la descarga y el servidor |

## Arquitectura y entrenamiento

La model card describe un enfoque de reutilización congelada: los pesos de Borealis Open 12B no se modifican, solo se cuantizan a Q4_K_M. El componente propio no es un reentrenamiento del modelo de base, sino una capa de inferencia probabilística sobre el modelo de lenguaje.

El mecanismo se explica en tres pasos: primero Borealis Open 12B lee el texto y la imagen; después cada opción recibe una letra y se lee la probabilidad que el modelo asigna a cada letra, repitiendo el proceso con dos órdenes distintos de opciones para eliminar la dependencia del orden; por último las probabilidades se calibran de modo que una confianza de 0,9 se corresponda con una tasa de acierto aproximada de 9 de cada 10. La model card no documenta detalles de dataset de entrenamiento, número de tokens, composición ni procesos de RLHF o DPO: la información disponible indica explícitamente que no hubo cambio de pesos.

## Capacidades

- Clasificación zero-shot de texto y de imágenes: preguntas de elección (2 a 26 opciones), sí/no y escala de puntuación.
- Salida estructurada con `answer`, `confidence` (0-1), `route` (`auto` o `review`), `route_reason`, `prediction_set` y `probabilities`.
- Preguntas de puntuación con `expected_score` como media ponderada por probabilidades.
- Enrutamiento con abstención: los casos por debajo del umbral se derivan a revisión humana.
- Entrada multimodal: solo imagen, texto más imagen, o varias imágenes (hasta unas 25).
- Procesamiento por lotes (`decide_batch`) con imágenes.
- Servidor compatible con la API de decisiones de OpenAI (`/v1/decisions`) con preguntas de tipo `predicate`, `choice` y `score`.
- Ejecución local con llama.cpp, en GPU o en CPU, sin salida de datos a terceros.
- Multilingüe limitado a bokmål, nynorsk, noruego genérico e inglés.
- Modo reducido en Ollama (`hf.co/ahmchaws/norwegian-decisions-12b`) que responde con el nombre de la opción, sin confianza ni enrutamiento.

## Casos de uso

- Triaje de atención al cliente: dado un mensaje en bokmål, nynorsk o inglés, el modelo asigna el departamento (tarjetas, préstamos, fraude) y devuelve `route=auto` si la confianza supera el umbral; el ejemplo de la model card con "perdí la tarjeta en el autobús" devuelve la categoría "Kort" con confianza 0,996.
- Detección de urgencia: pregunta booleana tipo "¿es urgente?" sobre tickets entrantes, usando el campo `prediction_set` para identificar casos ambiguos que no se pueden descartar.
- Moderación y clasificación de contenido: selección entre 2 y 26 categorías con probabilidades por opción, útil para etiquetar de forma consistente y auditable.
- Verificación de capturas de pantalla: entrada de imagen única o varias imágenes (antes/después) para clasificar incidencias de una aplicación, ya que el modelo admite hasta ~25 imágenes por petición junto al texto.
- Clasificación documental por lotes: uso de `decide_batch` sobre lotes de textos e imágenes para asignar tipos de documento en un repositorio interno, con enrutamiento a revisión cuando la confianza es baja.
- Escalas de severidad: preguntas de tipo `score` con opciones como "lite/noe/svært" y salida `expected_score`, útil para priorizar tickets o reclamaciones.
- Procesamiento con requisitos de confidencialidad: el modelo corre íntegramente en la máquina del usuario con llama.cpp, de modo que los datos no salen de la organización.
- Control de calidad con abstención: ajustando `model.threshold` por debajo de 0,91 se automatizan más casos a costa de más errores; ajustándolo al alza se reduce el riesgo y se envía más volumen a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta medidas de latencia: cerca de 0,06 s por pregunta en una RTX 5070 Ti y alrededor de 1 s en una CPU de 8 núcleos con textos cortos.

## Requisitos de hardware

- VRAM estimada: el formato Q4_K_M del modelo base ocupa 8 GB según la model card; el repositorio completo del Hub suma 8,2 GB.
- GPU recomendada: 12 GB o más de VRAM. El ejemplo de rendimiento se da en una RTX 5070 Ti.
- CPU: admitida con 16 GB de RAM; latencia de aproximadamente 1 s por pregunta con textos cortos en CPU de 8 núcleos. La opción `device="cpu"` fuerza ejecución sin GPU con las mismas respuestas.
- Opciones de despliegue: llama.cpp (descargado automáticamente en la primera ejecución del paquete), servidor propio de llama.cpp o vLLM mediante `server="http://..."`, endpoint local con `norwegian-decisions serve` en el puerto 8090, y Ollama en modo reducido.
- No se especifican requisitos para el modelo hermano de 4B salvo la indicación de que basta CPU.
- No hay datos publicados de throughput más allá de las latencias anteriores.

## Comparativa con modelos similares

| Modelo | Tamaño | Entrada | Ejecución local | Uso comercial |
|---|---|---|---|---|
| norwegian-decisions-548m (este) | 548m en el nombre; 11.766.034.176 parámetros según metadatos | Texto e imágenes | Sí, GPU recomendada | Sí (Gemma Terms of Use) |
| norwegian-decisions-12b | 12B | Texto e imágenes | Sí, GPU recomendada | Sí |
| norwegian-decisions-4b | 4B | Texto e imágenes | Sí, CPU suficiente | Sí |
| laya-multilingual | No disponible (la model card solo incluye el nombre en la tabla) | No disponible | No disponible | No disponible |

Los tres modelos de la familia `norwegian-decisions` comparten el mismo enfoque de decisión con confianza calibrada y enrutamiento; las diferencias principales son el tamaño y si la CPU es suficiente. No hay datos de rendimiento comparativos entre ellos en la información disponible.

## Limitaciones y advertencias

- Discrepancia entre nombre y metadatos: el repositorio se llama `norwegian-decisions-548m` mientras que los metadatos del Hub indican 11.766.034.176 parámetros y la model card describa el modelo como "Norwegian Decisions 12B" sobre Borealis Open 12B. El usuario debe verificar qué pesos se están descargando realmente antes de desplegar.
- Cobertura de idiomas limitada: bokmål, nynorsk, noruego genérico e inglés, según los metadatos. No se declara soporte para otras lenguas nórdicas ni para español.
- Riesgo de alucinación en la clasificación: las etiquetas del repositorio incluyen `zero-shot-image-classification` y `text-classification` junto a `zero-shot-classification`, y la salida es una probabilidad sobre opciones predefinidas; la confianza calibrada reduce, pero no elimina, los errores.
- La calidad depende del umbral: con el valor por defecto de 0,91 se prioriza precisión sobre cobertura; bajarlo automatiza más casos con más errores.
- Truncado de entrada: los textos que superen el límite de 20.000 caracteres se truncan y el campo `route_reason` lo marca como `truncated`, pero el modelo no advierte de otra forma.
- Las imágenes se limitan a unas 25 por petición.
- El modo Ollama no incluye confianza ni enrutamiento y es menos preciso que el paquete; la model card recomienda el endpoint cuando la respuesta importa.
- Cargar el `.gguf` directamente en otras aplicaciones de chat da como resultado el chat plano de Borealis, no el comportamiento de decisión.
- Licencia Gemma Terms of Use: la model card indica que permite uso comercial, pero el usuario debe revisar el texto completo de los términos, que incluyen restricciones adicionales propias de la familia Gemma.
- No hay resultados de benchmarks publicados, por lo que no es posible comparar rendimiento en tareas estándar (MMLU, HumanEval, GSM8K) con otros modelos.
- No se documentan datos de entrenamiento, sesgos conocidos ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-548m
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-12b
- Demo en el navegador: https://huggingface.co/spaces/ahmchaws/norwegian-decisions-12b
- Colección de modelos y demos: https://huggingface.co/collections/ahmchaws/norwegian-decisions-6b34e093fd20acd42689b426
- Modelo ligero: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
