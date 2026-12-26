# Nanthasit/sakthai-coder-1.5b

## Resumen

Sakthai-coder-1.5b es una publicacion en formato GGUF del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Cloud (Qwen), subida por el usuario Nanthasit bajo la etiqueta "House of Sak". El propio autor aclara en la model card (corregida el 25 de diciembre de 2026) que no se trata de un modelo entrenado ni afinado por SakThai: el archivo es identico byte a byte a `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` de la coleccion Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF. Por tanto, todas las caracteristicas tecnicas corresponden al modelo base de Qwen, no a un desarrollo propio del autor del repositorio.

Se trata de un transformer decoder-only de 1,777 millones de parametros orientado a generacion de codigo y conversacion tecnica, distribuido cuantizado en Q4_K_M para ejecucion local con llama.cpp. Su relevancia practica es la de un modelo pequeno de codigo que cabe en cualquier portatil con 8 GB de RAM y que permite autocompletado, explicacion de fragmentos y generacion de scripts sin GPU dedicada. El repositorio se mantiene solo por compatibilidad de enlaces y descargas: para proyectos nuevos, la model card recomienda usar directamente la pagina de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.777.088.000 (aprox. 1,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf`, 1,1 GB) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 (procedente de Qwen) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una copia cuantizada de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con 1.777.088.000 parametros en su version de pesos completos, derivado de la familia Qwen2.5-Coder de Alibaba Cloud. La cuantizacion Q4_K_M reduce los pesos a aproximadamente 1,1 GB, apta para ejecucion en CPU mediante llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada no los incluye.

La model card no documenta innovaciones tecnicas propias: el repositorio se limita a alojar el archivo GGUF generado por Qwen y a indicar el comando de arranque `llama-server -m qwen2.5-coder-1.5b-instruct-q4_k_m.gguf -c 4096 --jinja`. La plantilla Jinja (`--jinja`) es necesaria para el formato de chat y el soporte de tool calling que incorpora la familia Qwen2.5.

## Capacidades

- Generacion de texto tecnico y codigo en el contexto de la familia Qwen2.5-Coder.
- Autocompletado y explicacion de fragmentos de codigo, segun la model card ("small code completions and explanations on a laptop").
- Formato conversacional con plantilla de chat Jinja.
- Soporte de tool calling siempre que se active la plantilla correcta (`--jinja` en llama-server); la model card remite a SakThai 3B v8.1 para usos avanzados de function calling.
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado local en portatiles: con 1,1 GB en Q4_K_M puede cargarse con llama.cpp y ofrecer sugerencias de codigo en un editor sin GPU dedicada.
- Explicacion de fragmentos de codigo heredado: el modelo recibe un bloque de codigo y devuelve una descripcion en ingles; la ventana de trabajo de 4096 tokens del ejemplo cubre funciones y clases completas de tamano moderado.
- Generacion de scripts auxiliares: creacion de scripts de shell, Python o SQL para tareas puntuales de automatizacion en equipos con pocos recursos.
- Chat tecnico de soporte a desarrolladores: interacciones de un turno o varios usando la plantilla Jinja de llama-server, adecuado para entornos sin conexion a internet.
- Prototipado de pipelines de integracion de texto: por su tamano, sirve como modelo de pruebas para validar infraestructura (llama.cpp, llama-server) antes de escalar a modelos mayores.
- Documentacion y comentarios de codigo: generacion de comentarios y docstrings en ingles a partir de firmas de funciones, sin coste de API.
- Educacion y demostraciones: ejecucion de ejemplos de generacion de codigo en aulas o talleres donde no hay acceso a GPUs.

## Benchmarks y rendimiento

La informacion proporcionada incluye la etiqueta `eval-results`, pero no contiene ninguna tabla ni valor de benchmark. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q4_K_M ocupa 1,1 GB; en CPU se recomienda al menos 2-4 GB de RAM libre, y con GPU dedicada la huella completa (pesos mas KV cache) suele quedar por debajo de 2-3 GB.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3090, RTX 4060, incluso GPUs integradas o iGPUs con suficiente memoria compartida.
- Ejecucion en CPU viable y recomendada por la model card ("on a laptop").
- Opciones de despliegue: llama.cpp / llama-server (`--jinja` para chat y tool calling), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No se documentan vLLM ni TGI para este archivo concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanthasit/sakthai-coder-1.5b | 1,78 B (Q4_K_M) | no disponible | Apache 2.0 | GGUF en HF | Copia byte a byte de Qwen2.5-Coder-1.5B-Instruct GGUF |
| Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF | 1,78 B | no disponible | Apache 2.0 | GGUF en HF | Fuente original del archivo; recomendado para proyectos nuevos |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3 B aprox. | no disponible | no disponible | HF | Referenciado por el autor para tool calling |

Para modelos comparables de otros proveedores (por ejemplo, familias de 1-2 mil millones de parametros orientadas a codigo) no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo propio de SakThai: es una copia sin modificaciones de Qwen2.5-Coder-1.5B-Instruct en GGUF; las mejoras o carencias son las de Qwen, no atribuibles al autor del repositorio.
- La model card advierte de que una version anterior describia erroneamente el modelo como afinado por SakThai con datos y puntuaciones propios; esa informacion ya fue corregida.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado.
- Tamano reducido (1,78 B) con riesgo alto de alucinacion en codigo y explicaciones; se recomienda revisar la salida en produccion.
- Cuantizacion Q4_K_M: perdida de precision frente a los pesos originales en tareas sensibles.
- Apache 2.0 permite uso comercial siempre que se mantengan avisos de licencia y atribucion; no hay restricciones adicionales documentadas.
- Repositorio mantenido solo por compatibilidad de enlaces; el autor indica que no se actualizara y recomienda usar la pagina oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- GGUF oficial de origen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo recomendado por el autor para tool calling: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
