# MarcelDeSutter/mini-frontier-lab-base

## Resumen

mini-frontier-lab-base es un modelo de lenguaje de tipo GPT entrenado desde cero por MarcelDeSutter como parte del capitulo 09 del curso "mini-frontier-lab". Se trata de un modelo base, no de un asistente: no ha recibido instrucciones ni ajuste por RLHF, y su unico proposito es la continuacion de texto. Con aproximadamente 478 millones de parametros totales segun los metadatos del Hub (la model card declara 435.978.240), se posiciona en la franja de modelos pequenos orientados a experimentacion y aprendizaje.

El entrenamiento se realizo sobre el dataset FineWeb-Edu, con un total de 4.359.979.008 tokens procesados en 8 GPUs, empleando el optimizador Muon con un schedule WSD (warmup-stable-decay). El resultado final reportado es de 0,848 bits por byte en validacion y una puntuacion CORE de 0,1906. El registro completo del entrenamiento se conserva en el fichero `main.json`.

Su relevancia es fundamentalmente pedagogica y de investigacion: ofrece un punto de partida reproducible y ligero para estudiar el preentrenamiento de transformers a pequena escala, con licencia MIT y pesos en safetensors. No esta pensado para uso en produccion ni como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) |
| Parametros totales | 477.973.760 (metadatos Hub); 435.978.240 (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura GPT clasica de tipo transformer decoder-only, entrenada desde cero sin destilacion ni inicializacion desde otro checkpoint. El preentrenamiento se llevo a cabo sobre FineWeb-Edu, un corpus filtrado por calidad educativa, con un presupuesto total de 4.359.979.008 tokens procesados en 8 GPUs. El optimizador empleado es Muon, con un schedule de learning rate WSD (warmup, stable, decay), una eleccion poco habitual frente a AdamW que resulta relevante para quienes estudian tecnicas de entrenamiento eficiente.

No se documenta en la informacion disponible el numero de capas, dimensiones del modelo, numero de cabezas de atencion ni la longitud de contexto durante el entrenamiento. Tampoco se indica si hubo fases de ajuste fino supervisado, DPO o RLHF; la model card afirma explicitamente que es un modelo base sin instrucciones. El resultado final de validacion es de 0,848 bits por byte y una puntuacion CORE de 0,1906, y el registro del run se conserva en `main.json`.

## Capacidades

- Continuacion de texto en ingles: el modelo predice el siguiente token y completa fragmentos, sin seguir instrucciones.
- Modelado de lenguaje puro: util para experimentos de perplexity y evaluacion de tecnicas de preentrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No dispone de modo thinking, vision, audio ni otras capacidades especiales.
- Al ser un modelo base, no esta alineado ni responde a formatos de chat.

## Casos de uso

- Investigacion sobre preentrenamiento: permite reproducir y analizar el efecto del optimizador Muon y del schedule WSD en un modelo pequeno, usando el registro `main.json` como referencia.
- Experimentos de perplexity y bits por byte: sirve como baseline ligero para comparar tecnicas de tokenizacion o de filtrado de datos sobre FineWeb-Edu.
- Docencia y cursos: encaja como ejemplo practico en el capitulo 09 del curso mini-frontier-lab para ilustrar el ciclo completo de preentrenamiento en 8 GPUs.
- Generacion de texto de relleno o continuacion creativa en ingles: puede completar parrafos en tareas donde no se requiere instruccion explicita.
- Fine-tuning supervisado posterior: al ser un modelo base con licencia MIT, es un punto de partida adecuado para experimentos de SFT o DPO a pequena escala.
- Pruebas de infraestructura de despliegue: su tamano reducido permite validar pipelines de inferencia (carga de safetensors, servidores ligeros) sin coste elevado de GPU.
- Estudio de sesgos en corpus educativos: al entrenarse solo con FineWeb-Edu, facilita analisis acotados sobre las caracteristicas de ese corpus.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Bits por byte (validacion) | 0,848 |
| CORE | 0,1906 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,9 GB solo para pesos (coincide con el tamano del repo).
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos, mas overhead de activaciones y cache KV.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs con 4 GB de VRAM en cuantizacion de 8 bits.
- Despliegue posible con llama.cpp, Ollama o servidores ligeros de Hugging Face Transformers; no se documenta soporte especifico para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.
- El autor proporciona una funcion de carga (`lab.pretrain.gpu.load_published`) para recuperar el modelo y el tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mini-frontier-lab-base | ~478 M | no disponible | MIT | Base GPT sin instrucciones, entrenado desde cero |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Referencia clasica de modelo base pequeno |
| GPT-2 medium (OpenAI) | 355 M | 1024 | MIT | Tamano comparable, ampliamente usado como baseline |
| Pythia-410M (EleutherAI) | 410 M | 2048 | Apache 2.0 | Suite de modelos base con checkpoints intermedios |

La comparacion se basa en categoria y tamano; no se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat, por lo que no debe usarse como asistente sin ajuste previo.
- Riesgo alto de alucinacion y de generar texto incoherente o repetitivo, especialmente fuera de dominios representados en FineWeb-Edu.
- Solo entiende y genera ingles; no hay soporte multilingue declarado.
- No se documenta la longitud de contexto, lo que impide garantizar ventanas largas en produccion.
- Sesgos heredados del corpus FineWeb-Edu, sin filtrado de alineacion ni mitigacion documentada.
- Entrenado con un presupuesto muy limitado (4.360 millones de tokens), insuficiente para calidad de produccion.
- La discrepancia entre el numero de parametros del Hub (477.973.760) y la model card (435.978.240) debe verificarse antes de integrarlo.
- Aunque la licencia MIT permite uso comercial, la ausencia de alineacion y las limitaciones de calidad desaconsejan su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarcelDeSutter/mini-frontier-lab-base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Curso mini-frontier-lab: no disponible (referenciado en la model card sin enlace)
- Paper o blog del autor: no disponible
