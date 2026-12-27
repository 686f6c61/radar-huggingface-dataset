# ENGINxa/Cento2.2-4B-023-GGUF

## Resumen

Cento2.2-4B-023-GGUF es un modelo de generacion de texto derivado de Qwen/Qwen3.5-4B mediante un ajuste fino con un adaptador LoRA (`adapter_v6_tr_cot_fix`, r=32, lora_alpha=64) que posteriormente se fusiono en fp16 y se convirtio a formato GGUF para su uso con llama.cpp. Lo publica el usuario ENGINxa en Hugging Face y se distribuye unicamente en una unica cuantizacion Q4_K_M de aproximadamente 2,55 GiB (2.741.248.992 bytes).

El proposito del ajuste parece ser dotar al modelo base de una identidad propia ("Cento/Knots") y reforzar el razonamiento en cadena en turco y en ingles, bajo el paraguas de la familia Cento. Al estar construido sobre Qwen3.5-4B, hereda la arquitectura transformer decoder-only y las capacidades del modelo base, aunque la model card no documenta especificaciones arquitectonicas propiamente dichas.

Su relevancia es limitada pero concreta: se trata de un artefacto recien publicado (creado y actualizado el 2026-12-26), con cero descargas en el momento de la consulta, pensado para inferencia local en CPU o GPU mediante llama.cpp con un consumo de memoria contenido (~2,7 GB). Es util como referencia para quienes experimentan con ajustes finos ligeros de modelos de 4B en turco y despliegue cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); detalles especificos no disponibles |
| Parametros totales | ~4.000 millones (el identificador indica 4B; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de CLI usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (un archivo `Qwen.GGUF`, 2.741.248.992 bytes) |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar (`merge_and_unload` en fp16) el modelo base Qwen/Qwen3.5-4B con un adaptador LoRA denominado `adapter_v6_tr_cot_fix`, de rango 32 y alpha 64. El sufijo "tr_cot_fix" sugiere un ajuste orientado a corregir razonamiento en cadena (chain-of-thought) en turco, aunque el autor no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF, DPO u otro ajuste por preferencias.

El proceso de conversion documentado es `convert_hf_to_gguf.py --outtype f16` seguido de `llama-quantize ... Q4_K_M`, usando el commit `358311e5fea241d3d7ab045218a7d758f88ca475` de llama.cpp. La card indica que la plantilla de chat esta incrustada en el propio archivo GGUF (opcion `-sp`). No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento explicitos con etiquetas think, mas alla de que Qwen3.5 pueda heredarlas del modelo base.

## Capacidades

- Generacion de texto en turco e ingles, con plantilla de chat integrada.
- Razonamiento basico y explicacion de conceptos de programacion: la verificacion en la card confirma que el modelo distingue correctamente `list` (mutable) de `tuple` (inmutable).
- Generacion de codigo, con resultados irregulares: en la prueba del parseo de JSONL genera `json.loads` con `try/except json.JSONDecodeError` y evita `startswith`, pero omite `import json` en el bloque final y asume una ruta de fichero `path` en lugar de una lista de lineas.
- Identidad del modelo: mantiene la identidad "Cento/Knots" sin filtrar la procedencia del modelo base.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponibles o no documentadas.
- Capacidades multilingues fuera de turco e ingles: no documentadas.

## Casos de uso

- Asistente conversacional local en turco: se cargaria el GGUF con llama-cli o llama-server y la plantilla incrustada (`-sp`) gestionaria turnos de chat con una ventana de 2048 tokens, suficiente para respuestas y conversaciones cortas en un equipo sin GPU.
- Generacion de codigo asistida en desarrollo: aplicable a tareas pequenas de scripting en Python donde el modelo puede explicar diferencias entre estructuras de datos y proponer funciones, siempre con revision humana porque la verificacion de la card detecta errores de importacion.
- Prototipado educativo de ajustes finos: sirve como ejemplo de pipeline completo LoRA → merge → GGUF → Q4_K_M para investigadores que quieran reproducir el flujo con un modelo de 4B.
- Clasificacion y limpieza de texto en turco: con 2048 tokens de contexto puede procesar fragmentos de lineas JSONL, resumenes de registros o normalizacion de campos en lotes pequenos.
- Evaluacion comparativa de cuantizaciones: al existir una unica version Q4_K_M con SHA-256 documentado, es un punto de partida reproducible para medir perdida de calidad frente al modelo base en fp16.
- Despliegue embebido en entornos con poca memoria: ~2,55 GiB de pesos permiten ejecutar el modelo en portatiles sin GPU dedicada (`-ngl 0`) para demos o pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres verificaciones cualitativas manuales con `llama-completion` en modo greedy:

| Prueba | Resultado | Observacion |
|---|---|---|
| Pregunta sobre list/tuple | Exito | Distingue mutable frente a inmutable |
| Identidad ("Kimsin?") | Exito | Mantiene identidad Cento/Knots, sin fuga del origen |
| Funcion para lineas JSONL corruptas | Parcial | Falta `import json`; espera `path` en vez de lista de lineas |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,55 GiB para los pesos Q4_K_M mas el overhead de la ventana de contexto; con `-c 2048` cabe en unos 3-4 GiB de memoria total.
- GPU recomendadas: cualquier GPU con 4 GiB o mas de VRAM; funcional sin GPU con `-ngl 0`. GPU de gama alta como A100 o H100 no aportan ventaja relevante a este tamano.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 o RTX 4090; tambien en portatiles con 8 GB de RAM y ejecucion en CPU.
- Opciones de despliegue: llama.cpp (probado por el autor con el commit indicado), llama-cli y llama-server; Ollama, vLLM o TGI no estan documentados ni validados en la card.
- Latencia y throughput: no disponibles. El autor solo reporta inferencia greedy con `llama-completion`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizaciones | Notas |
|---|---|---|---|---|---|
| Cento2.2-4B-023-GGUF | ~4B | No disponible (ejemplo con 2048) | No disponible | Solo Q4_K_M | Ajuste turco/ingles sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | ~4B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No se documentan en la fuente | Modelo base del que deriva este ajuste |
| Qwen2.5-3B / 7B (familia Qwen previa) | 3B / 7B | No verificado en esta fuente | Apache 2.0 en versiones conocidas | Multiples GGUF | Alternativas cercanas en tamano, sin datos de comparacion directa disponibles |
| Llama 3.2 3B | 3B | No verificado en esta fuente | Licencia comunitaria Llama | Multiples GGUF | Modelo comparable en rango 3-4B; sin datos comparativos publicados aqui |

No hay datos de rendimiento comparativos publicados en la informacion disponible; la unica comparativa posible se limita a parametros, formato y disponibilidad. Conviene tener en cuenta que este modelo no documenta su licencia, a diferencia de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor y verificar la licencia heredada de Qwen/Qwen3.5-4B.
- Muy poca adopcion: cero descargas y un solo like en el momento de la consulta, sin validacion de la comunidad.
- Repo minimo: una unica cuantizacion Q4_K_M, sin versiones de mayor precision, sin safetensors y sin codigo de evaluacion.
- Calidad de codigo limitada en la propia verificacion del autor: el bloque generado para parseo de JSONL no es ejecutable tal cual (`NameError` por falta de `import json`) y presenta una firma de funcion incorrecta respecto a lo que se pide.
- Contexto no documentado: aunque el modelo base Qwen3.5-4B puede tener una ventana mayor, la card solo usa 2048 tokens; usarlo con ventanas mayores sin validacion puede degradar resultados.
- Idiomas limitados: solo turco e ingles; el castellano no esta declarado como idioma de entrenamiento.
- Riesgo de alucinacion: habitual en modelos de 4B cuantizados a Q4_K_M; no hay evaluacion cuantitativa de fidelidad.
- Sesgos: no se documenta ninguna evaluacion de sesgo ni de seguridad.
- Etiquetas `think`: no se mencionan en la model card; si el modelo base las soporta, no se indica como gestionarlas en la plantilla incrustada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ENGINxa/Cento2.2-4B-023-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp (proyecto de inferencia): https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp citado por el autor: `358311e5fea241d3d7ab045218a7d758f88ca475`
- Paper, blog, demo o repositorio del ajuste "Cento": no disponibles en la informacion proporcionada
