# HilbertRaum/Qwen3.5-27B-UD-Q4_K_XL-GGUF

## Resumen

Qwen3.5-27B-UD-Q4_K_XL-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.5-27B, desarrollado por el equipo Qwen de Alibaba. El archivo ha sido generado por Unsloth (metodo de cuantizacion dinamica "UD", Unsloth Dynamic) y este repositorio concreto es una copia de respaldo publicada por HilbertRaum, una aplicacion de escritorio de codigo abierto que ejecuta modelos de IA de forma totalmente offline en el ordenador del usuario. HilbertRaum no modifica el archivo: lo replica para garantizar que la version exacta validada por su aplicacion permanezca disponible.

El modelo base es un transformer de 27.000 millones de parametros de la familia Qwen3.5, disenado para generacion de texto y razonamiento. Esta ficha se centra en la variante cuantizada Q4_K_XL, que ocupa 17,6 GB en disco y esta pensada para inferencia local con llama.cpp. La relevancia practica del artefacto radica en que permite ejecutar un modelo de 27B en hardware de consumo de gama alta (a partir de 19 GB de VRAM o 24 GB de RAM), algo imposible con los pesos en precision completa.

La informacion disponible sobre el modelo base es limitada: este repositorio solo documenta el proceso de cuantizacion, los requisitos de hardware y una evaluacion de calidad propia de HilbertRaum. Los datos de arquitectura, entrenamiento y benchmarks oficiales del Qwen3.5-27B no se incluyen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.5-27B; detalles no disponibles) |
| Parametros totales | 27 000 millones (27B, segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible para el modelo base; el ejemplo de uso de llama.cpp emplea `-c 8192` |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic, cuantizacion de 4 bits) |
| Idiomas soportados | no disponible (la evaluacion de HilbertRaum cubre aleman e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-27B-UD-Q4_K_XL.gguf`, 17,6 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-27B en los datos proporcionados: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos ni el numero de capas o dimensiones ocultas. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

Lo unico documentado es el proceso de cuantizacion: Unsloth genero el archivo mediante su metodo dinamico UD (Unsloth Dynamic) en variante Q4_K_XL, que asigna precision de forma no uniforme segun la sensibilidad de cada capa, buscando preservar la calidad frente a una cuantizacion Q4_K_M estandar. El archivo resultante tiene 17,6 GB y un SHA-256 verificable (`13cb6228344898afa50d963c02ae0d991ae25094eea8837db8d0e452e91c5888`), lo que permite comprobar la integridad de la copia. La revision del repositorio original de Unsloth es `3221f178a6`.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`; el modelo esta orientado a producir respuestas en lenguaje natural.
- Razonamiento y respuesta general: la evaluacion de HilbertRaum (92,7 sobre 100 en calidad de respuesta) sugiere buen desempeno en tareas de comprension y generacion.
- Multilingue: evaluado con puntuaciones de 93,2 en aleman y 94,5 en ingles en el benchmark de HilbertRaum; el conjunto exacto de idiomas del modelo base no esta disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local offline: el formato GGUF permite inferencia en CPU y GPU sin conexion mediante llama.cpp.

## Casos de uso

- Asistente local de escritorio: integrado en la aplicacion HilbertRaum, el modelo responde consultas del usuario sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad (documentos internos, datos personales).
- Generacion de texto en aleman e ingles: con puntuaciones de calidad superiores a 93 en ambos idiomas en el benchmark de HilbertRaum, es apto para redaccion, resumen y reescritura en esos dos idiomas.
- Prototipado de aplicaciones NLP sin coste de API: al ejecutarse con llama.cpp en una GPU de 19 GB o con 24 GB de RAM, permite desarrollar y probar flujos de generacion de texto en estaciones de trabajo sin depender de servicios externos.
- Despliegue en servidor ligero: `llama-server` expone el modelo mediante una API compatible con OpenAI, lo que facilita sustituir un backend remoto por una instancia local en pipelines existentes.
- Investigacion y evaluacion de cuantizaciones: el archivo, con SHA-256 publicado, sirve como referencia reproducible para comparar la calidad de Q4_K_XL frente a otras cuantizaciones del mismo modelo base.
- Procesamiento por lotes offline: tareas de clasificacion, extraccion o generacion masiva de texto en equipos sin acceso a internet, usando llama.cpp en modo servidor con contexto configurable (por ejemplo, 8192 tokens).

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del benchmark propio de HilbertRaum, que evalua calidad de respuesta (no velocidad) con siete tareas en aleman e ingles, 5.700 peticiones por modelo y llama.cpp como motor de inferencia. Se compararon 29 archivos de modelo; el autor advierte que hay una sola ejecucion por modelo y que diferencias de uno o dos puntos no constituyen un ranking fiable.

| Metrica | Resultado |
|---|---|
| Calidad global (0-100) | 92,7 |
| Aleman | 93,2 |
| Ingles | 94,5 |
| Posicion entre 29 archivos | 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni para el modelo base ni para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: 19 GB para ejecucion completa en GPU con los ajustes de inicio de la aplicacion HilbertRaum.
- RAM: 24 GB como minimo, 32 GB para una experiencia holgada (cifras de la aplicacion).
- GPU recomendadas: no se listan modelos concretos; por capacidad de memoria, encajan tarjetas con 24 GB o mas (RTX 3090, RTX 4090, A100, H100). Una GPU de 19-20 GB (por ejemplo, RTX 4090 con 24 GB) es suficiente; tarjetas de 16 GB no alcanzan el umbral indicado.
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM; en configuraciones de 16 GB requeriria descarga parcial a RAM (no documentado por el autor).
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3.5-27B-UD-Q4_K_XL.gguf --jinja -c 8192`) y la aplicacion HilbertRaum, que descarga y verifica el archivo por SHA-256.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni especificaciones del Qwen3.5-27B base ni de alternativas de la misma categoria). Como referencia estructural, esta cuantizacion Q4_K_XL puede contrastarse con otras variantes del mismo modelo base publicadas por Unsloth (por ejemplo, Q4_K_M o Q5_K_M), pero sus cifras de tamano, calidad y requisitos no estan disponibles en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.5-27B-UD-Q4_K_XL (este) | 27B | no disponible | Apache 2.0 | GGUF, 17,6 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: al ser una variante Q4 (4 bits), la fidelidad respecto a los pesos originales en BF16/FP16 no es exacta; el benchmark del autor mide calidad de respuesta, no equivalencia con el modelo completo.
- Datos de evaluacion limitados: una sola ejecucion por modelo y solo dos idiomas (aleman e ingles); no hay evidencia publicada sobre otros idiomas ni sobre tareas de codigo o matematicas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos: no disponibles; no se ha publicado informacion sobre sesgos del modelo base ni de esta variante.
- Contexto: el ejemplo oficial usa 8192 tokens, pero la ventana maxima real del modelo base no esta documentada aqui; configurar valores superiores sin verificar puede degradar la calidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-27B por si anade condiciones adicionales (no verificable con los datos disponibles).
- Repositorio de respaldo: este repositorio tiene 0 descargas y 0 likes y no es la fuente primaria; el archivo original procede de unsloth/Qwen3.5-27B-GGUF. Se recomienda verificar el SHA-256 antes de usarlo en produccion.
- Soporte de tool calling, agentes y modo thinking: sin confirmar para esta variante; no asumir estas capacidades sin probarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HilbertRaum/Qwen3.5-27B-UD-Q4_K_XL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio original de la cuantizacion (Unsloth): https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
