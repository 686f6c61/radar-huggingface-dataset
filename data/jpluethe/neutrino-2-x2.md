# Jpluethe/Neutrino-2-X2

## Resumen

Neutrino-2-X2 es un port del modelo de generacion de texto Neutrino-2, desarrollado originalmente por Fermion Research, adaptado por el autor Jpluethe para ejecutarse en plataformas Snapdragon X2 (ARM64 Linux) y, de forma experimental, en la NPU Hexagon v81. El modelo no ha sido reentrenado ni ajustado: se trata de una conversion de pesos y del runtime hacia contenedores propietarios denominados Ghostdrake, disenados para aprovechar la memoria mapeada y las capacidades de la NPU de Qualcomm.

El repositorio se distribuye como cinco imagenes `.x2` preempaquetadas de distintos tamanos (7,43 GB las variantes para NPU y CPU empaquetada, hasta 27,80 GB la variante int8), cada una con el modelo Neutrino-2 y su cabeza especulativa EAGLE-3 (Neutrino-2-Draft) integrados. La relevancia actual radica en que propone un flujo de inferencia local en hardware ARM64 de portatiles con Snapdragon X2, sin conversion local de pesos, mediante el runtime Ghostdrake (v0.2.1) y con resultados medidos de paridad numerica y de decodificacion especulativa en la NPU.

No se dispone en la informacion proporcionada de datos sobre arquitectura interna detallada, numero de parametros, contexto maximo ni resultados de benchmarks de tarea; solo metricas de paridad entre implementaciones y rendimiento de decodificacion en Hexagon v81.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Neutrino-2 de Fermion Research; contiene modulos de atencion de bajo rango y cabeza especulativa EAGLE-3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se mencionan "expertos" y "packed expert codes", pero no se confirma MoE ni su numero) |
| Longitud de contexto | al menos 8K (pruebas de recuperacion a 1.024, 2.048, 4.096 y 8.192; maximo no disponible) |
| Tipos de cuantizacion | empaquetado de codigos de experto (packed), indices de 16 bits, filas de experto int8; no se detallan esquemas como GPTQ/AWQ |
| Idiomas soportados | no disponible |
| Licencia | fermion-community-license-1.1 (licencia "other"); incluye LICENSE-APACHE-2.0.txt y NOTICE |
| Formato de pesos | imagenes propietarias `.x2` para Ghostdrake (no safetensors ni GGUF); tambien tokenizer.json y chat_template.jinja |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de Neutrino-2 mas alla de referencias a proyecciones de atencion de bajo rango ("low-rank attention projections"), expertos empaquetados y una cabeza especulativa EAGLE-3 (Neutrino-2-Draft). La conversion realizada por Jpluethe reordena proyecciones, almacena matrices densas en layouts especificos del runtime y empaqueta el tokenizer y el draft; las variantes para CPU difieren en la expansion de expertos, y las imagenes para NPU usan baldosas HMX (Hexagon Matrix eXtensions) y flujos de expertos empaquetados. La variante GHOSTHT2 reorganiza el directorio y elimina una tabla de vocabulario redundante.

No se realizo entrenamiento ni fine-tuning durante la portabilidad, segun la model card. Tampoco se ofrecen datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO) del modelo original. La innovacion tecnica destacable es la integracion del runtime Ghostdrake con soporte de decodificacion especulativa EAGLE-3 (profundidad 2, adaptativa hasta 16 y arbol de dos hijos) y la gestion de KV cache mediante Ghostdrake-KV en modo "balanced".

## Capacidades

- Generacion de texto conversacional en modo autoregresivo (`text-generation`, `conversational`).
- Inferencia local en ARM64 Linux mediante binarios CPU de Ghostdrake v0.2.1.
- Inferencia experimental en NPU Hexagon v81 de Snapdragon X2 (imagenes `htp` y `resident`).
- Decodificacion especulativa con cabeza EAGLE-3 en tres estrategias (profundidad 2, adaptativa hasta 16, arbol de dos hijos).
- Recuperacion en contexto largo verificado hasta 8K tokens (pruebas lighthouse y archive con Ghostdrake-KV balanced).
- Servidor de API local mediante `./htp serve`.
- Plantilla de chat incluida (`chat_template.jinja`), lo que sugiere modo conversacional estructurado.
- No se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Asistente conversacional offline en portatiles Snapdragon X2: el modelo se ejecuta con `./htp serve` y la imagen `neutrino-x2-htp.x2` (7,43 GB), sin necesidad de GPU ni de conversion de pesos, aprovechando la NPU Hexagon v81.
- Recuperacion sobre documentos extensos: las pruebas de 8K tokens con clasificacion de respuestas (lighthouse y archive) indican viabilidad para busqueda semantica y Q&A sobre contexto largo en local.
- Prototipado de decodificacion especulativa: la integracion de EAGLE-3 permite experimentar con distintas estrategias de draft y medir su efecto en tokens/s en hardware ARM64.
- Evaluacion de portabilidad de modelos: util para investigadores que quieran comparar paridad numerica entre implementacion Python, CPU ARM64 y NPU Hexagon v81 (se documentan 98/100 y 100/100 de coincidencia en primer token).
- Desarrollo de aplicaciones edge en Linux ARM64: la variante `neutrino-x2-packed.x2` (7,43 GB) ofrece el menor consumo de almacenamiento para CPU.
- Servicios de texto de bajo rendimiento en entornos sin GPU: con 7,43 GB de imagen, cabe en dispositivos con almacenamiento y memoria reducidos comparado con variantes int8 (27,80 GB).
- Integracion en pipelines de chat mediante chat_template.jinja para interfaces conversacionales personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas existentes miden paridad entre implementaciones y velocidad de decodificacion en Hexagon v81:

| Metrica | Valor |
|---|---|
| Paridad CPU vs Python (100 prompts, primer token) | 98/100 |
| Paridad Hexagon v81 vs CPU (100 prompts, primer token) | 100/100 (mejorado desde 87/100) |
| Paridad Hexagon v81 vs Python (100 prompts, primer token) | 98/100 (mejorado desde 88/100) |
| Recuperacion 8K tokens (lighthouse y archive) | acierto en posicion 1 a 1.024, 2.048, 4.096 y 8.192 |

Rendimiento de decodificacion en Hexagon v81 (comparacion de 64 tokens, sin contar tiempo al primer token):

| Estrategia | Tokens/s | Primer token | Tiempo total |
|---|---:|---:|---:|
| Ordinaria | 0,547 | 17,19 s | 132,27 s |
| EAGLE-3 profundidad 2 | 0,496 | 17,21 s | 144,33 s |
| Adaptativa hasta 16 | 0,481 | 17,10 s | 148,04 s |
| Arbol de dos hijos | 0,373 | 17,22 s | 186,26 s |

Las cuatro estrategias reprodujeron la salida ordinaria de forma exacta. En este prompt, la decodificacion ordinaria fue la mas rapida.

## Requisitos de hardware

- NPU Hexagon v81 (Snapdragon X2): imagenes `neutrino-x2-htp.x2` (7,43 GB) y `neutrino-x2-resident.x2` (7,43 GB, experimental).
- CPU ARM64 Linux: `neutrino-x2-packed.x2` (7,43 GB), `neutrino-x2-index16.x2` (15,57 GB) y `neutrino-x2-int8.x2` (27,80 GB).
- VRAM: no aplica directamente (ejecucion en NPU/CPU); no se especifica memoria RAM minima, aunque se sugiere `--resident 2100` en el ejemplo de CLI.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas segun la informacion disponible; el runtime es especifico para ARM64 Linux y Hexagon.
- Consumer GPU: no aplica.
- Despliegue: Ghostdrake v0.2.1 (binarios ARM64 Linux CPU), compilacion local de soporte Hexagon con el SDK de Qualcomm; servidor API local con `./htp serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados en Hexagon v81: 0,547 tokens/s en decodificacion ordinaria, primer token de ~17 s y 132 s para 64 tokens; en CPU no se publican cifras absolutas, solo paridad.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de parametros, contexto ni rendimiento de modelos comparables (por ejemplo, otros ports de Neutrino-2 o modelos locales para ARM64/NPU).

## Limitaciones y advertencias

- El modelo es un port sin reentrenamiento; hereda las limitaciones del base Neutrino-2, cuyas caracteristicas no se detallan.
- Riesgo de alucinacion no evaluado; los benchmarks de paridad miden coincidencia entre implementaciones, no exactitud de tarea.
- Contexto maximo documentado solo hasta 8K; el limite real no se especifica.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia `fermion-community-license-1.1` (other): deben revisarse las restricciones de uso comercial en LICENSE.md; el repo tambien incluye LICENSE-APACHE-2.0.txt y NOTICE.
- El soporte Hexagon v81 es experimental; requiere SDK de Qualcomm y version minima Ghostdrake v0.2.1 (v0.2.0 tiene un fallo en proyecciones de atencion de bajo rango).
- Los rendimientos en NPU son muy bajos (menos de 1 token/s); no apto para produccion de baja latencia.
- Las imagenes `.x2` son propietarias y requieren Ghostdrake; no son compatibles con safetensors, GGUF ni otros runtimes estandar.
- Dependencia de hardware ARM64 Snapdragon X2; sin soporte documentado para x86 ni GPU dedicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; comunidad minima y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Jpluethe/Neutrino-2-X2
- Licencia: https://huggingface.co/Jpluethe/Neutrino-2-X2/blob/main/LICENSE.md
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Draft EAGLE-3: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Runtime Ghostdrake: https://github.com/JLuethe/snapdragon-x2-neutrino
- Release v0.2.1: https://github.com/JLuethe/snapdragon-x2-neutrino/releases/tag/v0.2.1
- Setup NPU: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/npu/README.md#setup
- Guia de release: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/RELEASE.md
- Arquitectura: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/docs/architecture/Neutrino-2-X2.png
- Resultados CPU layouts: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/results/eora-layouts.jsonl
- Resultados paridad CPU (100 prompts): https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/results/cpu-parity100.jsonl
- Resultados precision v81 (100 prompts): https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/results/v81-precision100.jsonl
- Resultados baseline v81 (100 prompts): https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/results/v81-baseline100.jsonl
- Resultados generacion 64 tokens v81: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/results/v81-sustained64.jsonl
- Resultados retrieval 8K lighthouse: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/results/v81-balanced8k.jsonl
- Resultados retrieval 8K archive: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/results/v81-archive8k.jsonl
