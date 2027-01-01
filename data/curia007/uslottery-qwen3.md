# curia007/uslottery-qwen3

## Resumen

US Lottery Qwen3 es un paquete de artefactos publicado por el usuario curia007 sobre el modelo base `mlx-community/Qwen3-4B-4bit`. No es un checkpoint causal-LM independiente de Transformers: contiene metadatos de Hugging Face, gramáticas GBNF por juego de lotería y, tras ejecutar el entrenamiento, un adaptador LoRA de MLX para el base cuantizado a 4 bits. Su propósito declarado es generar y validar billetes de lotería estadounidense en formato JSON legal mediante decodificación restringida por gramática.

El paquete está orientado a Apple Silicon y a la librería `mlx-lm`. El flujo de uso previsto exporta un bundle con el checkpoint base, la configuración, el tokenizador y las gramáticas, entrena un adaptador con ejemplos SFT cronológicos construidos a partir de sorteos históricos y, posteriormente, genera billetes JSON que se comprueban contra las reglas del juego seleccionado.

Es relevante como ejemplo de especialización de bajo coste sobre un modelo pequeño (Qwen3 de 4B en 4 bits) combinando LoRA y decodificación restringida. El propio autor advierte de que los sorteos son aleatorios y que el modelo no puede predecir números ganadores ni mejorar las probabilidades: su uso es exclusivamente de entretenimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) sobre MLX, con adaptador LoRA opcional; el paquete no es un checkpoint Transformers independiente |
| Parámetros totales | 4B en el modelo base (`mlx-community/Qwen3-4B-4bit`); parámetros del adaptador LoRA no disponibles |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (base `Qwen3-4B-4bit` en formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX; incluye gramáticas GBNF; el bundle puede o no incluir los pesos base según la exportación (`--bundle-base`) |

Otros datos del repositorio: tamaño de 2,5 GB, 112 descargas, 1 like, creado el 29 de diciembre de 2026 y actualizado el mismo día. La librería declarada es `mlx` y el pipeline es `text-generation`.

## Arquitectura y entrenamiento

El componente generativo es Qwen3-4B, un transformer denso de 4.000 millones de parámetros, utilizado aquí en su variante cuantizada a 4 bits para MLX. Sobre esa base se entrena un adaptador LoRA con `mlx-lm[train]` a partir de ejemplos SFT construidos cronológicamente: cada ejemplo empareja el contexto histórico de sorteos con el siguiente sorteo observado en la secuencia JSONL. El adaptador y el conjunto de datos generado son artefactos locales y no se incluyen por defecto en el repositorio.

La innovación destacable no está en el entrenamiento sino en el control de la salida: el paquete incluye gramáticas GBNF por juego (por ejemplo, `powerball`) para forzar que la generación sea un billete JSON válido según las reglas del juego. Dado que `mlx-lm` no aplica GBNF durante la decodificación, la salida se valida contra las reglas del juego seleccionado y se rechaza si es inválida. No se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de texto estructurado en JSON.
- Generación de billetes de lotería en JSON para juegos estadounidenses, con validación contra las reglas del juego.
- Decodificación restringida por gramática mediante gramáticas GBNF por juego, utilizable en runtimes compatibles (no en `mlx-lm`).
- Entrenamiento de adaptadores LoRA sobre el base cuantizado mediante `mlx-lm[train]`.
- Exportación de bundles con checkpoint base, configuración, tokenizador y gramáticas (`--bundle-base`).
- Capacidades heredadas de Qwen3-4B (razonamiento, código, multilingüismo) no documentadas en la información disponible para este paquete.

## Casos de uso

- Generación de billetes de lotería para entretenimiento: ejecutando `python main.py model --generate --game powerball` tras el entrenamiento, el modelo produce un billete JSON que se valida contra las reglas del juego y se descarta si no las cumple.
- Prototipado de decodificación restringida: las gramáticas GBNF por juego sirven para probar salidas estructuradas en runtimes compatibles con gramáticas, sin necesidad de un modelo mayor.
- Experimentos de ajuste fino de bajo coste: el flujo `--train` permite reproducir un pipeline completo de SFT con LoRA sobre un base de 4B en 4 bits en Apple Silicon.
- Integración en aplicaciones de ocio locales: el bundle exportado con `--bundle-base` permite ejecutar de forma local en Mac un generador de combinaciones con salida JSON validada.
- Investigación sobre sesgos y alucinación en modelos pequeños: el caso de la lotería es un escenario controlado para medir cómo un modelo ajustado sobre secuencias históricas puede dar la impresión de patrones donde solo hay aleatoriedad.
- Evaluación de pipelines MLX: sirve como ejemplo reproducible de exportación, entrenamiento y generación con `mlx-lm` para equipos que quieran validar su cadena de herramientas en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon con memoria unificada; el repositorio ocupa 2,5 GB y la descarga inicial del modelo base es de varios gigabytes.
- VRAM equivalente estimada: no disponible de forma explícita; el base de 4B en 4 bits más el adaptador LoRA ocupa del orden de pocos gigabytes, aunque el dato exacto no está documentado.
- GPU recomendadas: Apple Silicon (requisito del runtime MLX). No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer Apple Silicon con memoria unificada suficiente; el requisito concreto de memoria para entrenar no está cuantificado en la información disponible.
- Opciones de despliegue: `mlx-lm` y runtimes compatibles con gramáticas GBNF. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curia007/uslottery-qwen3 | 4B (base Qwen3-4B-4bit) + LoRA | No disponible | Generación de billetes JSON con gramáticas GBNF en MLX | Apache 2.0 | Hugging Face (112 descargas) |
| mlx-community/Qwen3-4B-4bit | 4B | No disponible en la información | Base cuantizada a 4 bits para MLX | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3-4B (original) | 4B | No disponible en la información | Modelo generalista de texto y razonamiento | Apache 2.0 | Hugging Face |

La comparativa se limita al base declarado; no se dispone de datos de rendimiento para comparar con alternativas especializadas en generación estructurada de lotería.

## Limitaciones y advertencias

- Los sorteos de lotería son aleatorios: el modelo no puede predecir números ganadores ni mejorar las probabilidades. Las sugerencias son solo para entretenimiento.
- Las reglas inferidas para juegos menos comunes proceden de registros recientes y deben comprobarse contra las reglas oficiales del juego.
- Un export sin pesos incluidos no es un checkpoint causal-LM independiente de Transformers; requiere el base `mlx-community/Qwen3-4B-4bit`.
- `mlx-lm` no aplica GBNF durante la decodificación, por lo que la salida puede ser inválida y se rechaza en lugar de corregirse.
- Dependencia de Apple Silicon y de `mlx-lm[train]`, con requisitos de memoria unificada no cuantificados.
- El adaptador y el dataset generado no se incluyen por defecto en el repositorio; hay que entrenarlos localmente.
- No se documentan idiomas soportados, longitud de contexto ni evaluación de sesgos o tasa de alucinación.
- Licencia Apache 2.0: permite uso comercial, pero el aviso del autor restringe el uso a fines de entretenimiento y desaconseja cualquier interpretación predictiva.

## Enlaces

- Hugging Face: https://huggingface.co/curia007/uslottery-qwen3
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
