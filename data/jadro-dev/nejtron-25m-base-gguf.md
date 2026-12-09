# jadro-dev/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base-GGUF es la version cuantizada en formato GGUF de Nejtron-25M-Base, un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre el dataset TinyStories, una coleccion de cuentos infantiles sencillos en ingles. El modelo es de tipo base: no esta alineado para conversacion ni sigue instrucciones, sino que completa texto a partir de un prompt inicial, continuando una historia hasta que emite el token de fin de secuencia.

Este repositorio no contiene pesos nuevos, sino la conversion del modelo original a GGUF mediante las herramientas `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp, lo que permite ejecutarlo en CPU y en aplicaciones construidas sobre llama.cpp como LM Studio u Ollama. Su relevancia es practica y educativa: ofrece un modelo de juguete completamente funcional, con todas las cuantizaciones que ofrece llama.cpp (desde F16 hasta 1 bit) y tamanos de archivo que van de 49,5 MB a 6,5 MB, util para experimentar con inferencia local, comparar tecnicas de cuantizacion y estudiar el comportamiento de modelos muy pequenos.

La ficha se centra en los artefactos GGUF publicados; los detalles de arquitectura y entrenamiento del modelo original no se recogen en la model card de este repositorio y se marcan como no disponibles cuando no hay informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer decoder-only, inferido del formato GGUF y del pipeline text-generation; no confirmado en la informacion) |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo original Nejtron-25M-Base fue entrenado desde cero por Jadro ML sobre el dataset TinyStories, compuesto por cuentos infantiles en ingles de sintaxis y vocabulario simples. La model card de este repositorio no detalla la arquitectura interna (numero de capas, dimension del modelo, cabezas de atencion, tipo de activacion), el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; todos estos datos se consideran no disponibles en la informacion proporcionada. El tag `arxiv:2305.07759` remite al articulo de TinyStories de Ronen Eldan y Yuanzhi Li, que describe el dataset, no necesariamente la receta de entrenamiento de este modelo.

La innovacion tecnica de este repositorio es la publicacion de la matriz completa de cuantizaciones de llama.cpp, incluidas las variantes de 1 y 2 bits. Las cuantizaciones distintas de F16 y Q8_0 se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories. La tabla de tokens se mantiene a mayor precision en todas las variantes, lo que explica que los bits por peso efectivos sean superiores a los que sugiere el nombre del tipo de cuantizacion. Segun el autor, todas las variantes hasta IQ1_S siguen produciendo historias legibles en una prueba rapida, y solo Q1_0 se rompe (repite una misma palabra de forma continua). Los archivos terminan la historia con el token `<|endoftext|>` y no anteponen un token `<s>` al prompt, reflejando el formato de entrenamiento.

## Capacidades

- Generacion de texto por continuacion: dado el inicio de una historia, el modelo escribe el resto hasta el token de fin de secuencia.
- Generacion de cuentos infantiles sencillos en ingles, coherente con el dominio de TinyStories.
- Inferencia local en CPU y en aplicaciones basadas en llama.cpp (LM Studio, Ollama y otras).
- Ejecucion con requisitos de memoria minimos gracias a los tamanos de archivo de entre 6,5 MB y 49,5 MB.
- No soporta chat ni seguimiento de instrucciones: es un modelo base, no alineado.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Experimentacion educativa con modelos de lenguaje: sirve para estudiar el ciclo completo de un modelo pequeno, desde la generacion de texto hasta la conversion a GGUF y la cuantizacion, sin necesidad de GPU.
- Comparacion de tecnicas de cuantizacion: al publicar 30 variantes del mismo modelo, permite medir de forma controlada el efecto de cada tipo de cuantizacion (F16, Q8_0, K-quants, I-quants, 1-2 bits) sobre la calidad del texto generado.
- Pruebas de integracion con llama.cpp: util para validar pipelines de inferencia, scripts de `llama-completion` y flujos de trabajo con `-no-cnv` en entornos de desarrollo antes de escalar a modelos mayores.
- Demos y prototipos de generacion de cuentos: con prompts como "Once upon a time", el modelo produce historias cortas en ingles adecuadas para ejemplos docentes o pruebas de concepto.
- Evaluacion de despliegue en hardware muy limitado: los archivos de 1-2 bits (6,5-11 MB) permiten probar inferencia en dispositivos con restricciones severas de memoria o almacenamiento.
- Benchmarking de herramientas de cuantizacion: la matriz completa de tipos sirve como caso de prueba para validar el comportamiento de `llama-quantize` y de las importance matrices en modelos de muy pocos parametros.
- Generacion de texto sintetico de dominio acotado: puede emplearse para producir cuentos sencillos en ingles en tareas de aumento de datos o pruebas de sistemas de procesamiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable. El archivo F16 ocupa 49,5 MB y el Q4_K_M 15,7 MB; el modelo cabe en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB de memoria libre; no requiere A100, H100 ni RTX 4090. Funciona en CPU sin GPU.
- Cabe en GPU consumer: si, en cualquier modelo (GTX, RTX, Radeon, integradas) e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-completion`), LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. Dado el tamano del modelo, la generacion en CPU es viable, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nejtron-25M-Base-GGUF | 24,6 M | No disponible | Ingles | Apache-2.0 | GGUF | Entrenado en TinyStories; modelo base sin alineacion |
| Nejtron-25M-Base | 24,6 M | No disponible | Ingles | Apache-2.0 | Safetensors (presumiblemente) | Modelo original del que deriva este repositorio |
| Modelos TinyStories de referencia | No disponible | No disponible | Ingles | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos confirmados del propio modelo y de su version original.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo en modo chat produce resultados incoherentes.
- Dominio muy restringido: entrenado en cuentos infantiles en ingles, no es adecuado para codigo, matematicas, razonamiento complejo ni conocimiento factual.
- Riesgo elevado de alucinacion y de texto incoherente fuera del dominio de TinyStories.
- Idioma limitado al ingles; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada; no se garantiza el manejo de prompts largos.
- Las cuantizaciones de muy baja precision (Q1_0 en particular) degradan la calidad hasta producir repeticiones; el autor indica que Q1_0 esta roto.
- La licencia Apache-2.0 permite uso comercial del modelo, pero el dataset de entrenamiento TinyStories esta bajo CDLA-Sharing-1.0, lo que debe tenerse en cuenta al redistribuir datos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento.
- No hay informacion sobre sesgos especificos; al entrenarse en cuentos infantiles, cabe esperar sesgos propios del corpus, no documentados.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/jadro-dev/Nejtron-25M-Base-GGUF
- Modelo base en Hugging Face: https://huggingface.co/jadro-dev/Nejtron-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories (Eldan y Li): https://arxiv.org/abs/2305.07759
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
