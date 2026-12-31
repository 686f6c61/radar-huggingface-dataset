# ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF es la version cuantizada en formato GGUF del modelo Uni-Merge-Qwen3.5-2B-General-10in1, un merge de 10 variantes derivado de la familia Qwen3.5-2B de Alibaba. La cuantizacion la publica ggufvault, un tercero especializado en conversiones a GGUF para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base lo desarrolla inclusionAI, y la linea ascendente de arquitectura es Qwen/Qwen3.5-2B.

El objetivo del merge es reforzar capacidades generales y especializadas (razonamiento matematico, comprension multilingue, OCR y tareas de vision-lenguaje) partiendo de un modelo de 2.27B parametros, lo que lo hace apto para despliegue en GPU de consumo. Sobre la version base publicada por inclusionAI se reportan mejoras sustanciales en benchmarks como GSM8K (+59.06 puntos), MMLU (+36.35) o MATH-500 (+53.80).

Esta ficha concreta corresponde a la edicion i1-GGUF con cuantizacion no lineal IQ4_XS calibrada con un corpus híbrido de chat, tool calling, codigo y chain-of-thought. Es relevante porque permite probar el modelo en hardware modesto (~1.4 GB de repositorio) manteniendo la plantilla de chat ChatML compatible con modo thinking y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer condicional multimodal) |
| Parametros totales | 2.27B (1.942.653.248 pesos reportados por el Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, proteccion Q8_0 en embeddings y tensor de salida); versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en formatos de transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, la clase condicional de la familia Qwen3.5 que combina un decoder transformer de lenguaje con componentes multimodales (se observan tokens de vision `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` en la plantilla Jinja embebida, y campos para contar imagenes y videos). El modelo tiene 2.27B parametros totales y no utiliza mezcla de expertos.

El modelo base Uni-Merge-Qwen3.5-2B-General-10in1 es el resultado de un merge de 10 modelos denominado "10in1" mediante la tecnica Uni-Merge, asociada en las etiquetas a CADS-Flow. No se han publicado en la informacion disponible detalles del dataset de preentrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. La cuantizacion IQ4_XS se ha calibrado con el corpus "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con una matriz de importancia (imatrix) orientada a preservar multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de modo thinking (etiquetas think).
- Razonamiento matematico, respaldado por las cifras del base en GSM8K (79.76) y MATH-500 (65.80).
- Generacion de codigo, con cifras de referencia en LiveCodeBench (15.43) y calibracion con datos de instrucciones Python.
- Comprension multimodal imagen-texto, avalada por la clase Qwen3_5ForConditionalGeneration, los tokens de vision de la plantilla y los benchmarks MMMU, MMBench-EN, HallusionBench y benchmarks de OCR (ThaiOCRBench, TurkishOCR-Bench, olmOCR-Bench).
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON en la plantilla de chat.
- Capacidad de OCR multilingue (tailandes, turco, ingles).
- Soporte bilingue ingles y chino.
- Ejecucion en runtimes locales llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno en ingles o chino dentro de un runtime ligero (Ollama, llama.cpp) con una huella de ~1.4 GB, adecuado para desplegar en servidores modestos o equipos de escritorio.
- Asistente de programacion en entornos sin conexion: gracias a las etiquetas de tool calling y al ChatML embebido, puede integrarse en plugins de IDE o flujos de agentes para generar fragmentos de codigo y llamar funciones.
- Extraccion de texto (OCR) de documentos en imagen: los benchmarks OCR del modelo base (TurkishOCR-Bench 93.37, ThaiOCRBench 49.73) lo hacen util como etapa de preprocesado en pipelines de digitalizacion documental.
- Tutoria de matematicas de nivel escolar y olimpico: con 79.76 en GSM8K y 65.80 en MATH-500, es aplicable a generacion guiada de soluciones paso a paso.
- Agente local de bajo coste para prototipos: el soporte de tool calls y la ejecucion con llama.cpp permiten montar un agente multi-paso en una sola GPU de consumo.
- Clasificacion y descripcion de imagenes en aplicaciones moviles o de escritorio con un modelo de 2.27B, aprovechando su naturaleza conditional con tokens de vision.
- Evaluacion comparativa de tecnicas de merge para investigadores: este modelo sirve como punto de referencia reproducible al incluir los numeros del base y del merge en varios benchmarks.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo base inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 antes de la cuantizacion; no hay datos publicados del resultado tras la cuantizacion IQ4_XS.

| Benchmark | Base | UniMerge | Diferencia |
|---|---:|---:|---:|
| MMMU | 36.00 | 48.56 | +12.56 |
| BBH | 37.78 | 42.96 | +5.18 |
| MMBench-EN | 82.30 | 85.80 | +3.50 |
| C-Eval | 54.09 | 57.21 | +3.12 |
| HallusionBench | 68.03 | 69.72 | +1.69 |
| ARC-Challenge | 80.46 | 81.57 | +1.11 |
| Media comun de 6 benchmarks | 59.78 | 64.30 | +4.53 |
| GSM8K | 20.70 | 79.76 | +59.06 |
| MMLU | 33.47 | 69.82 | +36.35 |
| ThaiOCRBench | 28.33 | 49.73 | +21.40 |
| TurkishOCR-Bench | 79.37 | 93.37 | +14.00 |
| olmOCR-Bench | 46.96 | 49.15 | +2.19 |
| MATH-500 | 12.00 | 65.80 | +53.80 |
| GPQA-Diamond | 4.55 | 38.89 | +34.34 |
| LiveCodeBench | 1.71 | 15.43 | +13.72 |
| Media de 8 benchmarks especialistas | 28.39 | 57.74 | +29.36 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1.4 GB, coherente con la cuantizacion IQ4_XS de un modelo de ~2B; la inferencia tipica ocupara en torno a 1.5 a 2.5 GB de VRAM sumando contexto y KV cache, aunque el dato exacto no esta publicado.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 (12 GB) y superiores, con margen amplio; tambien en equipos Apple Silicon via Metal.
- GPU de datacenter recomendadas: A100, H100 o L40S no son necesarias, pero soportan el modelo sin problema para batched inference.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la propia model card; la plantilla Jinja embebida admite `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El endpoint de la Hugging Face Hub esta marcado como compatible con la Inference API (`endpoints_compatible`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF (este) | 2.27B | no disponible | Apache-2.0 | Merge 10in1 con cuantizacion IQ4_XS; benchmarks disponibles |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | ~2B | no disponible | Apache-2.0 | Modelo base sin cuantizar; es el origen de estas cifras |
| Qwen/Qwen3.5-2B | ~2B | no disponible | no disponible en esta ficha | Linea ascendente declarada del merge |
| ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF | 2.27B | no disponible | Apache-2.0 | Variante con Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos) |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles y chino; el rendimiento en otros idiomas (incluido el castellano) no esta evaluado y puede ser deficiente.
- No se han publicado cifras tras la cuantizacion IQ4_XS; se espera degradacion respecto a los benchmarks del base, especialmente en razonamiento matematico, codigo y OCR.
- Riesgo de alucinacion propio de modelos pequenos de 2B, agravado por la cuantizacion de 4 bits y por la tecnica de merge, que puede mezclar comportamientos de los 10 modelos origen.
- La longitud de contexto no esta documentada; el modelo puede no estar listo para casos que requieran ventanas muy amplias sin verificacion previa.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base inclusionAI y de Qwen3.5-2B antes de distribuir derivados.
- El repositorio es una cuantizacion de terceros (ggufvault), no oficial de inclusionAI ni de Alibaba; la trazabilidad de la conversion y los ficheros iMatrix conviene verificarla antes de usar en produccion.
- La plantilla de chat incluye tokens de vision y soporte de imagen, pero no se han publicado pruebas exhaustivas de la calidad multimodal tras la cuantizacion IQ4_XS.
- En produccion, conviene fijar los tokens de parada `<|im_end|>` y `<|im_start|>` correctamente, y activar `--jinja` para que la plantilla se aplique en llama.cpp.

## Enlaces

- Repositorio GGUF de esta ficha: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF
- Repositorio GGUF con K-quants estaticos: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF
- Modelo base Uni-Merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Linea ascendente Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuenta del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama (cliente de descarga): no disponible enlace directo en la informacion
- LM Studio: no disponible enlace directo en la informacion
- Jan: no disponible enlace directo en la informacion
- Open WebUI: no disponible enlace directo en la informacion
