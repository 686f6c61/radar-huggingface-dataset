# Hewale/Inkling-2-Mini-VQ2

## Resumen

Inkling-2-Mini-VQ2 es una variante cuantizada a 2 bits mediante cuantización vectorial (VQ2) del modelo base Inkling-2-Mini, publicada por Hewale bajo el identificador `Hewale/Inkling-2-Mini-VQ2`. Su propuesta principal es reducir el peso en disco a aproximadamente 8,4 GB para permitir inferencia local privada en equipos Apple silicon con 16 GB de memoria unificada o más, evitando escrituras en SSD en estado estacionario (0 B de escrituras sostenidas).

La cuantización emplea codebooks 4D de Hadamard, una corrección de bajo rango y pesos de borrador MTP (multi-token prediction) para decodificación especulativa. El autor reporta 129,9 tok/s en decodificación de código con MTP y 1.296 tok/s en prefill sobre un Apple M5 Pro con 64 GB de RAM.

La ficha se basa exclusivamente en la información pública disponible en el repositorio y la model card; no se han publicado detalles sobre arquitectura base, número de parámetros, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el pipeline y la model card no describen la arquitectura del modelo base) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VQ2 (cuantización vectorial a 2 bits con codebooks 4D de Hadamard, corrección de bajo rango y pesos de borrador MTP) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería `dade`, etiqueta `inkling2_loop`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Inkling-2-Mini (tipo transformer, MoE, híbrido, etc.), el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

Lo que sí se documenta es la técnica de compresión aplicada: cuantización vectorial a 2 bits (VQ2) construida sobre codebooks 4D de Hadamard combinados con una corrección de bajo rango. El paquete incluye además pesos de borrador para predicción multitoken (MTP), que habilitan decodificación especulativa en el runtime. La librería de ejecución es `dade` y el modelo está optimizado para Apple silicon con Metal 4, según las etiquetas declaradas por el autor. El repo ocupa 9,0 GB, con un peso en disco aproximado de 8,4 GB.

## Capacidades

- Generación de texto e inferencia general en local (las capacidades concretas del modelo base no están documentadas).
- Decodificación de código acelerada mediante MTP: el autor reporta 129,9 tok/s en un Apple M5 Pro.
- Prefill rápido: 1.296 tok/s medidos en Apple M5 Pro.
- Inferencia privada con 0 B de escrituras sostenidas en SSD.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente de código local en Mac: ejecutando el modelo con Hewale sobre Apple silicon se obtienen 129,9 tok/s en decodificación con MTP, suficiente para autocompletado y generación de fragmentos de código sin depender de la nube.
- Desarrollo con requisitos estrictos de privacidad: la inferencia se realiza íntegramente en el equipo del desarrollador con 0 B de escrituras sostenidas en SSD, lo que resulta adecuado para entornos con datos sensibles o políticas de no exfiltración.
- Prototipado rápido en portátiles de 16 GB: con 8,4 GB en disco, el modelo cabe en Macs de gama media y permite iterar sobre prompts y agentes sin infraestructura dedicada.
- Procesamiento por lotes de prompts largos en local: los 1.296 tok/s de prefill reportados facilitan el análisis de documentos o transcripciones en lotes mediante scripts que invoquen el runtime Hewale.
- Evaluación y benchmarking de cuantización VQ2: útil para investigadores que quieran comparar calidad y velocidad de un modelo a 2 bits frente a cuantizaciones GGUF convencionales en el mismo hardware.
- Demostraciones offline: al no requerir red ni escrituras significativas en disco, encaja en entornos aislados (aulas, laboratorios, ferias) donde se muestra inferencia de LLM en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Solo se reportan métricas de rendimiento de inferencia:

| Métrica | Valor | Hardware |
|---|---|---|
| Decodificación de código (MTP) | 129,9 tok/s | Apple M5 Pro, 64 GB |
| Prefill de prompt | 1.296 tok/s | Apple M5 Pro, 64 GB |
| Escrituras en SSD en estado estacionario | 0 B | Apple M5 Pro, 64 GB |
| Tamaño en disco | ~8,4 GB | — |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 8,4 GB para los pesos VQ2; viable en equipos con 16 GB o más de memoria unificada según el autor.
- GPU recomendadas: Apple silicon (etiquetas apple-silicon y metal4); el autor midió con un Apple M5 Pro de 64 GB.
- Compatibilidad con GPU consumer NVIDIA/AMD: no disponible.
- Opciones de despliegue: runtime Hewale (núcleo gratuito, nativo para Apple silicon), con el modelo seleccionable como "Inkling-2-Mini (VQ2)" en su catálogo. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 129,9 tok/s de decodificación con MTP y 1.296 tok/s de prefill en Apple M5 Pro; sin datos para otros equipos.

## Comparativa con modelos similares

No disponible. No se han publicado modelos comparables con cuantización VQ2 ni alternativas de referencia en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de licencia declarada en el repositorio: no debe asumirse uso comercial permitido sin consultar al autor.
- El recuento de parámetros no está verificado y la model card no documenta tamaño del modelo base, ventana de contexto ni idiomas.
- Una cuantización a 2 bits (VQ2) implica pérdida de calidad frente al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradación.
- No hay benchmarks de calidad, por lo que no es posible validar el rendimiento frente a alternativas.
- El soporte se limita explícitamente a Apple silicon con Metal 4 y al runtime Hewale; el despliegue en otros ecosistemas no está documentado.
- Riesgo de alucinación y sesgos: no disponible.
- Las métricas de velocidad provienen de una única medición del autor en un Apple M5 Pro de 64 GB y pueden no ser representativas en otros equipos.

## Enlaces

- [Hugging Face: Hewale/Inkling-2-Mini-VQ2](https://huggingface.co/Hewale/Inkling-2-Mini-VQ2)
- [Hewale (runtime para Apple silicon)](https://hewale.ai)
