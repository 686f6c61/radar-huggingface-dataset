# dryson/zet-2.2-flash

## Resumen

zet-2.2-flash es un modelo de generacion de codigo especializado en escenas 3D y Three.js, desarrollado por el usuario dryson y publicado en Hugging Face. Se presenta como una evolucion de zet-2.1-pro, afinada mediante supervised fine-tuning (SFT) sobre codigo de activos 3D ya probado, y se distribuye como checkpoint fusionado completo en formato safetensors (shards) listo para cargar directamente, con un peso aproximado de 9,08 GB en bf16.

El modelo se apoya en la familia arquitectonica qwen3_5 (tag `qwen3_5`, pipeline `image-text-to-text`), lo que sugiere una base multimodal de Qwen 3.5, aunque la model card no detalla parametros totales, longitud de contexto ni composicion del entrenamiento. Su propuesta de valor es concreta: generar codigo Three.js y activos GLB de forma directa, sin bucles de razonamiento (etiquetas think), con una perdida de validacion que bajo de 1,31 a 0,18 durante el ajuste.

Es relevante para desarrolladores que necesitan generar escenas 3D interactivas, HTML autocontenido con Three.js y activos low-poly para juegos, un nicho poco cubierto por modelos generalistas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada en la model card es Apache-2.0, aunque el campo de licencia de Hugging Face figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en qwen3_5 (transformer multimodal image-text-to-text, segun tags); detalles no disponibles |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; se incluye carpeta `lora/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 segun la model card (campo de licencia en HF: no disponible); aplican licencias upstream |
| Formato de pesos | safetensors (shards, checkpoint fusionado bf16 de ~9,08 GB); se incluye `lora/` |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de zet-2.1-pro y se somete a supervised fine-tuning con prompt masking: la perdida se calcula unicamente sobre el codigo Three.js/GLB generado, no sobre el prompt. El ajuste se realizo sobre codigo de activos 3D probado, y la perdida de validacion en held-out bajo de 1,31 a 0,18. Se menciona tambien un entrenamiento orientado a evitar bucles de repeticion en las etiquetas think, de modo que el modelo emita codigo directamente.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La arquitectura subyacente se etiqueta como qwen3_5 y el pipeline como image-text-to-text, lo que apunta a un modelo base multimodal, pero no se detallan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El checkpoint se publica fusionado (merged) en bf16, con la carpeta `lora/` incluida por separado.

## Capacidades

- Generacion de codigo Three.js: escenas 3D autocontenidas en HTML + Three.js.
- Exportacion a GLB y generacion de activos low-poly para juegos.
- Generacion de codigo directa, sin bucles de razonamiento (etiquetas think).
- Pipeline declarado image-text-to-text, lo que sugiere entrada de imagen ademas de texto (no detallado en la model card).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales adicionales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de escenas 3D web: el modelo produce HTML autocontenido con Three.js, adecuado para prototipar visores 3D o demos interactivas sin escribir el codigo a mano.
- Creacion de activos low-poly para juegos: genera codigo que construye mallas low-poly y exporta GLB, util en pipelines de prototipado rapido de assets.
- Exportacion automatizada a GLB: integrable en scripts que convierten descripciones textuales en archivos GLB listos para motores como Unity o Godot.
- Prototipado de escenas para visualizacion de datos 3D: permite generar rapidamente escenas con geometria y camaras configurables para demos tecnicas.
- Asistente de codigo especializado en Three.js: util como modelo de autocompletado o generacion en editores para desarrolladores web que trabajan con WebGL.
- Generacion de demos educativas de graficos 3D: produce ejemplos autocontenidos para ensenar conceptos de Three.js y geometria 3D.
- Integracion via API compatible con endpoints: al estar marcado como `endpoints_compatible`, puede desplegarse detras de una API para generar codigo 3D bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de validacion en held-out, que paso de 1,31 a 0,18 durante el fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bf16 pesa ~9,08 GB, por lo que se necesita al menos ~10-12 GB de VRAM para cargarlo en bf16 (estimacion basada en el tamano del checkpoint; el numero de parametros no esta verificado).
- GPU recomendadas: no disponible en la informacion; por tamano, cabria en GPUs consumer de gama alta (p. ej. RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: probablemente si en GPUs con 16 GB o mas en bf16; con cuantizacion a 8 o 4 bits cabria en GPUs de 8-12 GB (no confirmado, no se publican cuantizaciones).
- Opciones de despliegue: transformers (uso mostrado en la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo se posiciona frente a modelos generalistas de generacion de codigo (por ejemplo, la familia Qwen-Coder) y frente a modelos multimodales de la familia Qwen 3.5, pero no hay datos verificables para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zet-2.2-flash | no disponible | no disponible | Apache-2.0 (segun model card) | Hugging Face, 0 descargas |
| Alternativas de codigo generalistas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado; al ser un modelo afinado para codigo 3D, puede generar APIs o propiedades de Three.js inexistentes.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la model card declara Apache-2.0, pero el campo de licencia de Hugging Face figura como no disponible y se indica que aplican licencias upstream; conviene verificar la licencia del modelo base qwen3_5 antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio (18,5 GB, que incluye el checkpoint fusionado y la carpeta `lora/`).
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- No se publican benchmarks ni datos de entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluacion rigurosa.
- El pipeline declarado es text-generation pero los tags incluyen image-text-to-text; la naturaleza multimodal exacta no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/zet-2.2-flash
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
