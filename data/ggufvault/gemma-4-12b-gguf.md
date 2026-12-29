# ggufvault/gemma-4-12B-GGUF

## Resumen

Gemma 4 12B Unified es un modelo multimodal de Google (familia Gemma 4) publicado en diciembre de 2026 y redistribuido por el usuario ggufvault en formato GGUF cuantizado con llama.cpp. La arquitectura declarada es Gemma4UnifiedForConditionalGeneration (`gemma4_unified`) con 11.907.350.576 parámetros (≈11,96 B) y licencia Apache 2.0. El pipeline es `image-text-to-text`; la model card etiqueta el modelo como "any-to-any" e incluye métricas de visión y audio, aunque no detalla la ventana de contexto.

El aporte del repositorio `ggufvault/gemma-4-12B-GGUF` es una edición estática K-Quant (Q6_K, además de Q8_0/Q5_K_M/Q4_K_M documentados en el texto) lista para Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con un proyector multimodal (`mmproj-gemma-4-12B-Q8_0.gguf`) que habilita la entrada de imagen. Se publicó el 22 de diciembre de 2026 y el 28 de diciembre de 2026 contaba con 826 descargas y 1 like; el repositorio ocupa 10,2 GB.

Es relevante porque acerca un modelo multimodal de 12 B a hardware de consumo (el Q6_K requiere ~12,2 GB de RAM/VRAM) y porque la ficha del modelo base aporta comparativas con Gemma 4 31B, 26B A4B, E4B, E2B y Gemma 3 27B (MMLU Pro, LiveCodeBench v6, MMMU Pro, MRCR 128k). Los pesos publicados son una cuantización: no incorporan entrenamiento adicional, solo calibración para el cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), multimodal imagen-texto; tipo interno (transformer denso/MoE/híbrido) no disponible |
| Parametros totales | 11.907.350.576 (≈11,96 B) |
| Parametros activos | no disponible (la model card no indica que sea MoE) |
| Longitud de contexto | no disponible (la tabla de benchmarks incluye evaluaciones a 128k, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | Q6_K (publicado en este repo); Q8_0, Q5_K_M y Q4_K_M mencionados en la model card sin ficheros listados; iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado `ggufvault/gemma-4-12B-i1-GGUF` |
| Idiomas soportados | no disponible (metadato Hub vacío); la tabla de benchmarks incluye MMMLU |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en `transformers` |
| Parametros de muestreo del modelo base | temperature 1.0, top_p 0.95, top_k 64 |
| Tokens de parada | `<turn|>`, `<eos>` |
| Repositorio | 10,2 GB; fichero Q6_K de 10,03 GB; mmproj Q8_0 de 0,16 GB |

## Arquitectura y entrenamiento

La clase declarada es Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), con licencia Apache 2.0 y pipeline `image-text-to-text`. La model card etiqueta el modelo como "any-to-any" e incluye resultados de audio (CoVoST, FLEURS), visión (MMMU Pro, OmniDocBench 1.5, MATH-Vision, MedXPertQA MM) y contexto largo (MRCR v2 a 128k). No se documentan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de ajuste. La model card sí menciona un modo "think" de forma indirecta: la fila comparativa de Gemma 3 27B se etiqueta como "(no think)" y el tag del repositorio incluye "CoT" en el corpus de calibración; no se describe la mecánica ni las etiquetas concretas.

Este repositorio no entrena ni ajusta el modelo: es una conversión K-Quant estática con llama.cpp. La calibración usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El proyector multimodal se distribuye aparte en `mmproj-gemma-4-12B-Q8_0.gguf` (0,16 GB) y se activa con `--mmproj-auto` en llama.cpp. El servidor de llama.cpp se invoca con `-ngl 99` y `-fa auto` (attention flash) según la model card.

Formato de turno Gemma 4:

```text
<bos><|turn>system
{system_prompt}<turn|>
<|turn>user
{prompt}<turn|>
<|turn>model
```

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (la model card usa la etiqueta "CoT" en el corpus de calibración y compara contra Gemma 3 27B "no think").
- Comprensión de imagen: pipeline `image-text-to-text`, proyector mmproj incluido; métricas de visión en MMMU Pro, MATH-Vision, OmniDocBench 1.5 y MedXPertQA MM.
- Audio: la tabla del modelo base incluye CoVoST y FLEURS con resultados para la variante 12B Unified.
- Código: LiveCodeBench v6 y Codeforces ELO en la tabla comparativa.
- Matemáticas y razonamiento científico: AIME 2026 no tools, GPQA Diamond, HLE.
- Tool calling / agents: métrica Tau2 (media de 3) y corpus de calibración con function/tool calling.
- Contexto largo: evaluado con MRCR v2 de 8 agujas a 128k (43,4 % en 12B Unified).
- Multilingüe: MMMLU reportado para el modelo base; lista de idiomas no disponible.

## Casos de uso

- Asistente multimodal local en portátil o sobremesa: con el Q6_K (10,03 GB, ~12,2 GB de RAM/VRAM) y el mmproj Q8_0 se puede ejecutar en Ollama o LM Studio y responder preguntas sobre capturas, diagramas o documentos escaneados sin salir del equipo.
- Atención al cliente con entrada de imagen: la arquitectura imagen-texto permite adjuntar tickets, facturas o fotos de producto; el formato de turnos Gemma 4 y los tokens de parada `<turn|>`/`<eos>` simplifican el bucle multi-turno en servidores OpenAI-compatibles (llama.cpp, TGI, vLLM).
- Automatización de agentes con herramientas: los 69,0 % en Tau2 y la calibración con function calling lo hacen apto para flujos de varios pasos que invocan APIs; conviene fijar temperature 1.0, top_p 0.95 y top_k 64 como en la configuración del modelo base.
- Asistencia de código en editor: 72,0 % en LiveCodeBench v6 y ELO 1659 en Codeforces permiten usarlo como autocompletado y revisión de parches en CI/CD, conectado al endpoint local de llama.cpp.
- Digitalización y extracción de documentos: los datos de OmniDocBench 1.5 (distancia de edición 0,164, menor es mejor) indican un nivel razonable de transcripción de documentos; útil para extraer tablas de PDFs escaneados en un pipeline local sin coste por token.
- Transcripción y traducción de audio: con CoVoST 38,5 y FLEURS 0,069 (menor es mejor) a nivel base, puede servir para subtitulado o dictado en escenarios con privacidad de datos, verificando antes la calidad real en el GGUF.
- Búsqueda y resumen sobre 128k: el MRCR v2 a 128k (43,4 %) indica capacidad de recuperar información en contextos largos, aunque menor que la de Gemma 4 31B (66,4 %); adecuado para resumir contratos o actas de extensión media.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (cifras previas a la cuantización, copiadas de `google/gemma-4-12B`; no son mediciones del GGUF).

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|---:|
| MMLU Pro | 77,2 % | 85,2 % | 82,6 % | 69,4 % | 67,6 % |
| AIME 2026 (sin herramientas) | 77,5 % | 89,2 % | 88,3 % | 42,5 % | 20,8 % |
| LiveCodeBench v6 | 72,0 % | 80,0 % | 77,1 % | 52,0 % | 29,1 % |
| Codeforces ELO | 1659 | 2150 | 1718 | 940 | 110 |
| GPQA Diamond | 78,8 % | 84,3 % | 82,3 % | 58,6 % | 42,4 % |
| Tau2 (media de 3) | 69,0 % | 76,9 % | 68,2 % | 42,2 % | 16,2 % |
| HLE (sin herramientas) | 5,2 % | 19,5 % | 8,7 % | no disponible | no disponible |
| BigBench Extra Hard | 53,0 % | 74,4 % | 64,8 % | 33,1 % | 19,3 % |
| MMMLU | 83,4 % | 88,4 % | 86,3 % | 76,6 % | 70,7 % |
| MMMU Pro (visión) | 69,1 % | 76,9 % | 73,8 % | 52,6 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,131 | 0,149 | 0,181 | 0,365 |
| MATH-Vision | 79,7 % | 85,6 % | 82,4 % | 59,5 % | 46,0 % |
| MedXPertQA MM | 48,7 % | 61,3 % | 58,1 % | 28,7 % | no disponible |
| CoVoST | 38,5 | no disponible | no disponible | 35,54 | no disponible |
| FLEURS (menor es mejor) | 0,069 | no disponible | no disponible | 0,08 | no disponible |
| MRCR v2 8 agujas 128k (media) | 43,4 % | 66,4 % | 44,1 % | 25,4 % | 13,5 % |

No se han publicado resultados de benchmarks específicos para los ficheros GGUF de este repositorio.

## Requisitos de hardware

- VRAM/RAM mínima según fichero: Q6_K 10,03 GB con ~12,2 GB de RAM/VRAM recomendados; mmproj Q8_0 0,16 GB con ~0,8 GB adicionales.
- Cuantizaciones más bajas: la model card cita Q8_0, Q6_K, Q5_K_M y Q4_K_M, y remite a `ggufvault/gemma-4-12B-i1-GGUF` para IQ4_NL, IQ4_XS e IQ3_M; los tamaños de esos ficheros no aparecen en la información disponible.
- GPU de consumo: con Q6_K en 12,2 GB de memoria cabe en tarjetas de 16 GB (por ejemplo RTX 4060 Ti/4070 Ti Super/4080/4090) y en Apple Silicon con 24 GB unificados; en tarjetas de 12 GB (RTX 3060 12GB, 4070) el Q6_K no deja margen y habría que recurrir a Q4_K_M o iQuants.
- GPU de centro de datos: A100 40/80 GB, H100 y L40S soportan el fichero completo con holgura de contexto y procesamiento de imágenes; no hay cifras de latencia ni throughput publicadas.
- Despliegue: llama.cpp (`llama serve -hf ggufvault/gemma-4-12B-GGUF:Q6_K --mmproj-auto -ngl 99 -fa auto --temp 1.0 --top-p 0.95 --top-k 64`), Ollama (`ollama run hf.co/ggufvault/gemma-4-12B-GGUF:Q6_K`), LM Studio, Jan y Open WebUI; la model card menciona compatibilidad con endpoints pero no detalla configuración de vLLM o TGI más allá de la mención general.
- Si un fichero se divide en shards `00001-of-0000N.gguf`, hay que descargarlos todos y pasar solo el primero al runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de referencia | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Gemma 4 12B Unified (este GGUF) | 11,96 B | no disponible (evaluado a 128k) | MMLU Pro 77,2 %; LiveCodeBench v6 72,0 %; MMMU Pro 69,1 % | Apache 2.0 | GGUF Q6_K en `ggufvault/gemma-4-12B-GGUF`; base en `google/gemma-4-12B` |
| Gemma 4 26B A4B | 26 B (activos no disponibles) | no disponible | MMLU Pro 82,6 %; AIME 89,2 %; Tau2 68,2 % | no disponible en la información | modelo base de la familia |
| Gemma 4 E4B | no disponible | no disponible | MMLU Pro 69,4 %; MMMU Pro 52,6 % | no disponible en la información | modelo base de la familia |
| Gemma 3 27B (no think) | 27 B | no disponible | MMLU Pro 67,6 %; LiveCodeBench v6 29,1 %; MMMU Pro 49,7 % | no disponible en la información | generación anterior |

Frente a los 26B A4B y los 31B, el 12B Unified sacrifica aproximadamente 5-8 puntos en MMLU Pro, AIME y LiveCodeBench, pero gana en Tau2 (69,0 % frente a 68,2 % del 26B A4B) y en MRCR 128k (43,4 % frente a 44,1 %, prácticamente empatado); la ventaja práctica es el tamaño: 10,03 GB frente a repositorios sensiblemente mayores.

## Limitaciones y advertencias

- Es una cuantización Q6_K: el rendimiento real puede diferir de las cifras de la model card; no hay evaluación del GGUF publicada.
- La ventana de contexto máxima no se declara; los resultados MRCR v2 a 128k (43,4 %) indican que la recuperación en contextos largos se degrada de forma apreciable frente al 31B (66,4 %).
- HLE sin herramientas es muy bajo (5,2 %) y BigBench Extra Hard cae a 53,0 %; en tareas de razonamiento extremo, los modelos grandes son muy superiores.
- MedXPertQA MM (48,7 %) y MATH-Vision (79,7 %) muestran que el rendimiento en visión es bueno pero no de referencia; no debe usarse en dominios clínicos sin validación.
- Idiomas soportados no disponibles; solo hay MMMLU como indicador agregado y no cubre español ni idiomas minoritarios de forma verificable.
- Riesgo de alucinación inherente a modelos generativos y agravado por la cuantización; conviene validar salidas estructuradas y usar tool calling para hechos verificables.
- Licencia Apache 2.0: permite uso comercial y distribución, pero la ficha recuerda que el modelo base es `google/gemma-4-12B`; conviene revisar la licencia del modelo base original por si añade términos adicionales.
- Sesgos no documentados en la información disponible.
- El modo "think"/razonamiento se menciona indirectamente; no hay instrucciones de formato en la model card, por lo que la integración con agentes puede requerir pruebas previas.
- El proyector multimodal (`mmproj-gemma-4-12B-Q8_0.gguf`) debe descargarse aparte: sin él, el fichero Q6_K solo procesa texto y las entradas de imagen fallarán.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/resolve/main/gemma-4-12B-Q6_K.gguf
- Proyector multimodal: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/blob/main/mmproj-gemma-4-12B-Q8_0.gguf
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/google/gemma-4-12B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
