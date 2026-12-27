# FastFlowLM/EXAONE-3.5-2.4B-Instruct-Q80-NPU2

## Resumen

EXAONE-3.5-2.4B-Instruct-Q80-NPU2 es una cuantización a 8 bits del modelo instructivo bilingüe (inglés y coreano) EXAONE 3.5 2.4B de LG AI Research, publicada por FastFlowLM para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI. El objetivo es tangible: llevar un modelo de razonamiento conversacional de 2.400 millones de parámetros no a una GPU, sino al acelerador neuronal integrado en portátiles y mini-PC con arquitrectura Strix Halo, con un formato de pesos propio (`q4nx`) que solo carga FastFlowLM (`flm`).

El artefacto conserva la arquitectura del modelo base, con 30 capas, dimensión oculta 2560, feed-forward SwiGLU de 7168 y 32 cabezas de atención con 8 cabezas KV; las matrices de proyección y MLP y la cabeza de salida se guardan en Q8_0, mientras que los embeddings y las normalizaciones permanecen en BF16. La ficha cuantizada documenta una fidelidad alta respecto al modelo BF16 en la NPU: coincidencia del top-1 en el 97,47 % de 3.909 posiciones y una divergencia KL media de 0,0065, lo que la hace relevante para despliegues locales con presupuesto energético reducido y sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (30 capas, hidden size 2560, SwiGLU de 7168, 32 cabezas de atencion con 8 cabezas KV, embeddings atados) |
| Parametros totales | 2,4B |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 para matrices de proyeccion, MLP y cabeza de salida; BF16 para embeddings y normalizaciones. Formato propietario `q4nx` |
| Idiomas soportados | Ingles y coreano (en, ko) |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (investigacion y uso no comercial) |
| Formato de pesos | `q4nx` (FastFlowLM); tamano del repositorio 3,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct: un transformer decoder-only de 30 capas con hidden size de 2560, feed-forward SwiGLU de 7168 y mecanismo de atencion agrupada (32 cabezas de consulta y 8 cabezas clave/valor) con embeddings atados. La publicación no incluye datos del entrenamiento original (tokens, composición del dataset, RLHF/DPO) ni introduce innovaciones arquitectónicas propias; el único cambio respecto al modelo base es la cuantización y el formato de fichero.

La cuantización reduce a 8 bits (Q8_0) todas las matrices de proyección y MLP y la cabeza de salida, dejando en BF16 los embeddings de tokens y las normalizaciones. Según la model card, el proceso preserva la distribución del siguiente token con una coincidencia top-1 del 97,47 % y una divergencia KL media de 0,0065 frente al modelo BF16, evaluado de forma forzada por profesor sobre 3.909 posiciones agrupadas en siete familias de tareas (sweep, chat, reason, code, tools, long, multi). La familia `reason` alcanza un 98,8 % de coincidencia y `tools` un 99,3 %.

## Capacidades

- Generacion de texto conversacional en ingles y coreano con instrucciones en formato instructivo.
- Razonamiento y resolucion de problemas moderados, con soporte de contexto largo de hasta 32.768 tokens.
- Generacion de codigo y completado de fragmentos de codigo.
- Tareas de comprension y resumen de documentos largos (familia `long` evaluada en la medicion).
- Conversaciones multi-turno con historial extenso.
- NO dispone de modo de razonamiento extendido (la model card indica explicitamente "no thinking mode") ni de etiquetas think.
- NO soporta tool calling ni function calling.
- Texto de entrada y texto de salida; sin vision, sin audio.

## Casos de uso

- Asistente conversacional local en portatiles y mini-PC con Ryzen AI: el modelo se ejecuta en la NPU XDNA 2 mediante FastFlowLM y permite mantener un asistente offline sin depender de nube ni de GPU dedicada, con contexto de hasta 32.768 tokens.
- Resumen y analisis de documentos extensos en ingles o coreano: la ventana de 32k permite procesar informes, correos acumulados o transcripciones completas con un prefill de 1.059 tokens/s en contexto de 32k (medido en Ryzen AI MAX+ PRO 395).
- Generacion de codigo asistida en editor local: el modelo completa y explica fragmentos de codigo; la familia `code` mantiene un 98,7 % de coincidencia top-1 con el BF16, por lo que el impacto de la cuantizacion es bajo.
- Prototipado de agentes conversacionales ligeros sin tool calling: util como nucleo de chatbot con estado largo cuando no se requiere invocar funciones externas.
- Investigacion sobre despliegue en NPU: el artefacto sirve como referencia para medir fidelidad y prestaciones de cuantizaciones Q8 en XDNA 2, con cifras publicadas de KL y tokens/s.
- Aplicaciones educativas bilingues ingles-coreano: explicaciones, ejercicios y tutoria dentro de un entorno sin conexion, aprovechando el soporte declarado de ambos idiomas.
- Generacion de borradores y reescritura de textos con requisitos de privacidad estricta, ya que el modelo no envia datos fuera del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad frente al modelo BF16 y de velocidad en hardware concreto:

### Fidelidad frente a BF16 (evaluacion forzada por profesor)

| Familia | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 493 | 0,0124 | 93,5 % |
| chat | 219 | 0,0125 | 94,5 % |
| reason | 2.130 | 0,0042 | 98,8 % |
| code | 384 | 0,0050 | 98,7 % |
| tools | 275 | 0,0050 | 99,3 % |
| long | 192 | 0,0116 | 94,8 % |
| multi | 216 | 0,0100 | 94,4 % |
| **Total** | **3.909** | **0,0065** | **97,5 %** |

### Velocidad en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM, Ubuntu 24.04, NPU por defecto, media de 3 ejecuciones)

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 3.641 | 3.587 | 3.046 | 2.399 | 1.733 | 1.059 |
| Decode (tokens/s) | 20,5 | 19,7 | 18,3 | 16,5 | 13,4 | 9,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica VRAM dedicada; el modelo corre en la memoria del sistema y en la NPU. El repositorio ocupa 3,1 GB en disco.
- Hardware objetivo: NPU XDNA 2 de procesadores AMD Ryzen AI. La medición oficial se realizó en un Ryzen AI MAX+ PRO 395 (Strix Halo) con 128 GB de DRAM.
- Cabe en consumer hardware, concretamente en plataformas Ryzen AI equipadas con NPU XDNA 2; no se ejecuta en GPU NVIDIA/AMD tradicionales mediante este artefacto.
- Opciones de despliegue: exclusivamente FastFlowLM (`flm`) en versión igual o superior a 1.0.18, tanto en modo ejecución directa (`flm run exaone3.5-q80:2.4b`) como en servidor (`flm serve exaone3.5-q80:2.4b`).
- Latencia y throughput medidos: decodificación de 20,5 tokens/s en contexto de 1k descendiendo hasta 9,9 tokens/s en 32k; prefill de 3.641 tokens/s en 1k hasta 1.059 tokens/s en 32k.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `q4nx`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct-Q80-NPU2 | 2,4B | 32.768 | EXAONE 1.1-NC (no comercial) | Solo FastFlowLM en NPU XDNA 2 | 97,5 % top-1 frente a BF16; 20,5 tok/s decode en 1k |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (BF16) | 2,4B | 32.768 | EXAONE 1.1-NC (no comercial) | Cualquier runtime compatible con transformers; GPU | Referencia de fidelidad |
| Otros modelos instructivos de ~2-3B bilingues ingles-coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados en esta ficha para comparar con alternativas concretas de la misma categoría (por ejemplo, otros modelos instructivos de 2-3B). La única comparación directa documentada es contra el modelo BF16 del que deriva.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso restringido a investigación y fines no comerciales. Cualquier despliegue comercial queda prohibido sin autorización expresa.
- Formato propietario `q4nx`: no es cargable por otros runtimes (llama.cpp, vLLM, Ollama, TGI). El modelo queda atado a FastFlowLM y a hardware AMD Ryzen AI con NPU XDNA 2.
- Sin modo de razonamiento extendido ni tool calling: no apta para los flujos agénticos que requieren invocar herramientas o function calling.
- Solo inglés y coreano: no hay soporte declarado para español ni para otros idiomas, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación propio de un modelo de 2,4B; sin datos publicados sobre mitigación específica.
- Evaluación de rendimiento publicada en hardware concreto (Ryzen AI MAX+ PRO 395, build de desarrollo de FLM 1.0.18), por lo que las cifras pueden variar en otras configuraciones.
- La cuantización introduce una divergencia mínima pero medible (KL media 0,0065); en tareas de contexto largo la coincidencia baja al 94,8 %.
- Requiere FLM >= v1.0.18; versiones anteriores no cargan el modelo.
- La model card no documenta sesgos específicos ni filtros de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/EXAONE-3.5-2.4B-Instruct-Q80-NPU2
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía del modelo en FastFlowLM: https://fastflowlm.com/docs/models/exaone/
- Benchmarks de EXAONE 3.5 en FastFlowLM: https://fastflowlm.com/docs/benchmarks/exaone3.5_results/
- Licencia: archivo `LICENSE` incluido en el repositorio del modelo
