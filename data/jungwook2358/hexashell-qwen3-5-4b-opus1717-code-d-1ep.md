# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-D-1ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Code-D-1ep es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 y orientado a robótica. Su función concreta es la de un "generador de plantillas de código": a partir de una instrucción en lenguaje natural, produce una llamada a herramienta en Python en la que cada valor escalar espacial se sustituye por un marcador `<NUM>` y se anota con etiquetas semánticas `<SEM>kind|intent|target|relation</SEM>` que describen tipo, intención, objetivo y relación de cada grupo de coordenadas.

El modelo no ejecuta la acción ni resuelve los valores numéricos: forma parte de un pipeline de dos etapas junto a su modelo hermano Point-D-1ep, que es el encargado de rellenar los huecos numéricos. El interés actual de esta ficha radica en que documenta una técnica de descomposición simbólica de acciones robóticas sobre un modelo de 4.539.265.536 parámetros, con licencia Apache 2.0 y formato transformers/safetensors, aunque con un ecosistema muy incipiente (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; encoder de visión y merger congelados durante el ajuste fino |
| Parametros totales | 4.539.265.536 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se distribuyen en BF16, por lo que caben cuantizaciones estándar de transformers (no verificadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 9,1 GB, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con torre de visión, y aplica un ajuste fino supervisado manteniendo congelados el encoder visual y el merger. El corpus de entrenamiento proviene de la colección original LIBERO: 1.717 pares de tarea y semilla exitosos, con 13.183 ejemplos por época y 412 actualizaciones de optimizador en 1 época, con batch global de 32 (último batch parcial). El repositorio incluye el modelo final en BF16 y su procesador, y el autor indica que debe usarse la misma revisión para ambos.

La innovación técnica es el protocolo de anotación semántica: el modelo reescribe una llamada a herramienta sustituyendo cada escalar espacial por `<NUM>` y prefijando cada grupo con una etiqueta `<SEM>kind|intent|target|relation</SEM>`, donde `kind` puede ser pixel, region, range, position, offset o angle, e `intent` se elige entre verbos como locate, inspect, probe, check, approach, align, grasp, lift, carry, place, retreat, contact, push, pull, rotate o move. Los campos desconocidos se marcan con `?`. El autor advierte que el corpus incluye 66 episodios con índices de estado inicial 25 o 26, lo que debe tenerse en cuenta al interpretar comparaciones.

## Capacidades

- Generación de plantillas de código Python con marcadores `<NUM>` y etiquetas semánticas `<SEM>` para acciones robóticas.
- Comprensión de instrucciones en lenguaje natural combinadas con entrada de imagen (pipeline image-text-to-text).
- Descomposición de una acción en grupos coherentes de escalares (un punto o vector por grupo) con tipo, intención, objetivo y relación.
- Distinción explícita entre acciones como levantar un objeto sostenido y retirar el gripper.
- Soporte de marcas de incertidumbre (`?`) para campos no especificados.
- Capacidad conversacional declarada en los tags del Hub.
- No se documenta tool calling genérico, modo thinking, audio ni capacidades multilingües verificadas.

## Casos de uso

- Generación de plantillas de acción para manipulación robótica: el modelo recibe una instrucción como "coge la taza roja" y emite una llamada Python con `<NUM>` en lugar de coordenadas y etiquetas `<SEM>pixel|locate|red cup|?</SEM>` delante del grupo, lista para que el modelo Point-D-1ep rellene los valores.
- Pipeline de dos etapas en simulación LIBERO: combinado con HexaShell-Qwen3.5-4B-Opus1717-Point-D-1ep, permite separar la planificación semántica de la estimación numérica, facilitando la validación intermedia antes de ejecutar en el simulador.
- Auditoría de instrucciones robóticas: las etiquetas `<SEM>` permiten inspeccionar qué intención, objetivo y relación ha inferido el modelo antes de que se resuelvan los números, útil para depurar errores de planificación.
- Investigación en descomposición simbólica de acciones: el formato kind|intent|target|relation sirve como esquema reproducible para estudiar cómo un VLM de 4B estructura comandos espaciales.
- Generación de código de control en entornos de laboratorio: las plantillas pueden integrarse en scripts de control de brazo robótico tras sustituir los `<NUM>` y validar en simulación.
- Detección de ambigüedad en instrucciones: el uso de `?` y la exigencia de especificar el marco de referencia permiten marcar instrucciones incompletas antes de ejecutar movimientos físicos.
- Fine-tuning posterior: el modelo puede servir como punto de partida para nuevos ajustes SFT sobre corpus LIBERO ampliados, dado que la licencia Apache 2.0 permite uso comercial y modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y del encoder visual; en cuantización de 8 bits rondaría 5-6 GB y en 4 bits unos 3-4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en BF16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB con cuantización de 8 o 4 bits; en 8 GB solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers (librería declarada por el autor); vLLM, TGI, llama.cpp u Ollama no están verificados para esta arquitectura qwen3_5 en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Code-D-1ep | 4.539.265.536 | No disponible | Plantillas de código robótico con etiquetas semánticas | Apache 2.0 | Hub de Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | VLM generalista image-text-to-text | Apache 2.0 | Hub de Hugging Face |
| HexaShell-Qwen3.5-4B-Opus1717-Point-D-1ep | No disponible | No disponible | Relleno numérico de los `<NUM>` del pipeline | No disponible | Hub de Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- El modelo no produce valores numéricos: requiere emparejarse con Point-D-1ep y validar la plantilla sustituida en el simulador antes de cualquier ejecución física.
- El autor advierte explícitamente de que el corpus incluye 66 episodios con índices de estado inicial 25 o 26, lo que puede sesgar comparaciones en tareas y entornos concretos.
- Riesgo de alucinación en las etiquetas semánticas: al generar intención, objetivo y relación en inglés conciso, puede inventar objetos o relaciones no presentes en la imagen o instrucción.
- El protocolo exige descartar todas las etiquetas `<SEM>` antes de ejecutar el código; ignorar esta regla produciría código inválido.
- No hay información sobre idiomas soportados; las instrucciones de rol están en inglés y se recomienda usarlas en ese idioma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad de términos.
- Ecosistema incipiente: 0 descargas y 0 likes, sin benchmarks publicados ni verificación de terceros; no se recomienda para producción sin evaluación propia.
- No se documentan sesgos conocidos ni longitud de contexto; ambos aspectos deben medirse antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-D-1ep
- Modelo hermano Point-D-1ep: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-D-1ep
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
