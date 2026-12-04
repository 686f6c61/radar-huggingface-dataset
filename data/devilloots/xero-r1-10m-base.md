# devilloots/xero-r1-10m-base

## Resumen

xero-r1-10m-base es un modelo de lenguaje de escala minima (5,24 millones de parametros, 10 MB en FP16) desarrollado por el usuario devilloots bajo el paraguas de la familia xero-r1. Se presenta como un modelo base orientado a razonamiento, entrenado desde cero sobre 20 millones de tokens con una mezcla de Cosmopedia (45 %), FineWeb-Edu (35 %) y OpenWebMath (20 %), y con un tokenizador BPE disenado para producir tokens de un solo digito.

Su relevancia no reside en la competicion con modelos frontier, sino en su valor como banco de pruebas: permite experimentar con tecnicas de razonamiento, tokenizacion y curricula de datos en un presupuesto de computo trivial, ejecutable en CPU o en cualquier GPU consumer. Es, en la practica, un modelo de investigacion y educacion mas que un componente de produccion.

La informacion publicada es muy escasa: la model card se limita a una linea descriptiva y no hay pipeline declarado, ni resultados de benchmarks, ni detalles de arquitectura mas alla de lo implicito en la etiqueta de modelo transformer. El repositorio ocupa 0,0 GB segun Hugging Face, coherente con el tamano de 10 MB indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida de la familia xero-r1; no detallada en la model card) |
| Parametros totales | 5,24 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; al ser un modelo de 10 MB, la cuantizacion es poco relevante) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; presumiblemente safetensors o binarios PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Por la nomenclatura (xero-r1, tiny-llm) y el tamano (5,24 M de parametros), se trata casi con certeza de un transformer decoder-only de dimensiones muy reducidas (del orden de 4-8 capas y 128-256 dimensiones ocultas), aunque estos valores no estan confirmados en la informacion disponible. El modelo se distribuye como base, sin etapa de instruccion ni alineacion.

El dato tecnico mas distintivo es el entrenamiento: 20 millones de tokens con una composicion explicita de 45 % Cosmopedia (texto sintetico estilo libro de texto), 35 % FineWeb-Edu (contenido web filtrado por valor educativo) y 20 % OpenWebMath (matematicas). Esta mezcla esta claramente orientada a razonamiento y contenido educativo. Ademas, el autor menciona tokenizacion BPE de un solo digito ("single-digit BPE tokenization"), un diseno pensado para que los numeros se descompongan en tokens individuales, lo que facilita tareas aritmeticas y de razonamiento paso a paso. No se documenta el uso de RLHF, DPO ni ninguna fase de post-entrenamiento.

## Capacidades

- Generacion de texto en ingles a partir de continuacion de prompt, propio de un modelo base sin ajuste de instrucciones.
- Razonamiento basico y aritmetica elemental, favorecidos por la mezcla de datos (OpenWebMath) y la tokenizacion digito a digito.
- Continuacion de texto educativo y estilo libro de texto, por el peso de Cosmopedia en el corpus.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso orquestado.
- Multilingue: no, solo ingles segun la etiqueta de idioma.
- Sin vision, audio ni modo thinking documentado.

## Casos de uso

- Docencia y divulgacion de LLM: permite mostrar el ciclo completo de entrenamiento e inferencia de un modelo de lenguaje en un portatil, sin GPU dedicada, gracias a sus 10 MB de pesos.
- Pruebas de tokenizacion numerica: util para estudiar como afecta la tokenizacion de un solo digito a la aritmetica y al razonamiento paso a paso en modelos pequenos.
- Investigacion en curricula de datos: la mezcla 45/35/20 es reproducible y sirve como linea base para experimentos de ablacion sobre composicion del corpus.
- Generacion de texto educativo de dominio acotado: continuacion de explicaciones sencillas en ingles sobre temas de matematicas o ciencia basica, siempre con revision humana.
- Benchmark de infraestructura: modelo de juguete para validar pipelines de entrenamiento, tokenizadores, formatos de pesos y scripts de evaluacion antes de escalar a modelos mayores.
- Prototipado de interfaces de inferencia: al caber en CPU, permite desarrollar demos y wrappers (API, CLI, web) sin coste de hardware.
- Pruebas de robustez y alucinacion a escala minima: util para comparar tecnicas de deteccion de errores en modelos de muy baja capacidad como control experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos FP16 ocupan unos 10 MB, por lo que cabe en memoria de CPU y en cualquier GPU con mas de 1 GB.
- GPU recomendadas: ninguna en particular; funciona en CPU, iGPU y cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.).
- Cabe en GPU consumer: si, en todas, incluidas las integradas.
- Opciones de despliegue: llama.cpp, Ollama y frameworks PyTorch estandar son viables si los pesos se convierten a GGUF; vLLM y TGI son tecnicamente posibles pero desproporcionados para este tamano. La compatibilidad concreta no esta confirmada en la model card.
- Latencia y throughput: no disponibles. Por el tamano, se espera inferencia en milisegundos por token en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| xero-r1-10m-base | 5,24 M | no disponible | Razonamiento, corpus educativo | Apache 2.0 |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 tokens | Modelo pequeno generalista | Apache 2.0 |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Modelo pequeno generalista | Apache 2.0 |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | Modelo pequeno multilingue | Apache 2.0 |

La comparacion es asimetrica: xero-r1-10m-base es entre 25 y 200 veces mas pequeno que las alternativas citadas y no publica resultados que permitan medir su rendimiento relativo. Su ventaja es el coste de ejecucion y su valor didactico; su desventaja, la ausencia de benchmarks y de documentacion tecnica.

## Limitaciones y advertencias

- Capacidad muy limitada: con 5,24 M de parametros y 20 M de tokens de entrenamiento, la coherencia mas alla de frases cortas sera baja y la tasa de alucinacion alta.
- Es un modelo base, no ajustado a instrucciones: no sigue ordenes de forma fiable y requiere prompting por continuacion.
- Solo ingles; no hay soporte multilingue declarado.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones multi-turno o documentos largos.
- Sesgos: al entrenar sobre FineWeb-Edu y Cosmopedia, hereda los sesgos de esos corpus, sin filtrado adicional documentado.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y de evaluacion hace desaconsejable su uso en produccion real.
- Documentacion insuficiente: sin detalles de arquitectura, tokenizador ni formato de pesos, la integracion requiere inspeccion manual del repositorio.
- Fecha de creacion inusual (2026-11-30) en los metadatos de Hugging Face; conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devilloots/xero-r1-10m-base
- Cosmopedia (dataset de entrenamiento): https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- FineWeb-Edu (dataset de entrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebMath (dataset de entrenamiento): https://huggingface.co/datasets/open-web-math/open-web-math
