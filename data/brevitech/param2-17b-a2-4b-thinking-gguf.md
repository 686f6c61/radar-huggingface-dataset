# brevitech/Param2-17B-A2.4B-Thinking-GGUF

## Resumen
Param2-17B-A2.4B-Thinking es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por BharatGen Technology Foundation, una iniciativa respaldada por el Department of Science and Technology (DST) y la IndiaAI Mission del Ministerio de Electrónica y Tecnología de la India. El modelo resuelve el problema de la soberanía tecnológica en IA para el subcontinente indio, ofreciendo un modelo de razonamiento nativo en inglés, hindi y 20 lenguas indias adicionales, con especial atención a idiomas de bajos recursos como el sánscrito, el santali o el bodo.

La versión aquí descrita es una cuantización GGUF publicada por Brevitech, que empaqueta el modelo original en un único fichero de 10,54 GB con cuantización Q4_K_M (4,8401 BPW), lo que reduce el almacenamiento un 69,26 % respecto a los 34,30 GB del modelo original en bfloat16. Esta versión está optimizada para inferencia local mediante llama.cpp, Ollama y runtimes compatibles, lo que permite ejecutar un MoE de 17B parámetros totales (2,4B activos por token) en hardware de consumo.

La arquitectura es un transformer MoE híbrido identificado como `bailingmoe2` (implementación `Param2MoEForCausalLM`), con 21 capas (1 densa inicial + 20 MoE), ventana de contexto de 32.768 tokens y un vocabulario de 128.000 entradas. Su relevancia actual radica en combinar razonamiento explícito (modo thinking), eficiencia de parámetros activos y cobertura multilingüe india en un formato desplegable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`bailingmoe2` / `Param2MoEForCausalLM`); 21 capas (1 densa + 20 MoE) |
| Parametros totales | 17.413.269.376 (17,41B con `output.weight` atado) |
| Parametros activos | 2,4B por token |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (4,8401 BPW); 137 tensores Q4_K, 30 Q6_K, 125 F32 |
| Idiomas soportados | Inglés, hindi y 20 lenguas indias: asamés, bengalí, bodo, dogri, guyaratí, canarés, cachemirí, maithili, malabar, manipurí, maratí, nepalí, odia, panyabí, sánscrito, santali, sindhi, tamil, telugu y urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `Param2-17B-A2.4B-Thinking-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE con 64 expertos enrutados (top-6) más 2 expertos compartidos (tamaño intermedio combinado de 4.096), con gating sigmoide, `expert_bias` y `routed_scaling_factor` de 2,5. La atención usa 32 cabezas Q y 8 cabezas KV (GQA), `head_dim = 64`, RMSNorm en Q/K con epsilon 1e-6 y RoPE con dimensión 64 y theta 500.000. El tokenizador es BPE byte-level de tipo GPT-2 con pre-tokenizador `qwen35` y vocabulario de 128.000 entradas.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El modelo incorpora un modo de razonamiento explícito (etiquetas think) que separa el proceso de pensamiento de la respuesta final. La cuantización fue realizada con `ggml-org/llama.cpp` (commit `db1165480c214ae0634bb6ad8a6ddc3783f6022b`, con parche `scripts/patch_llama_cpp.py`) y validada con el commit `b80ec40d090c71399d9eb42eed17f4575ddef97c`, verificando integridad SHA-256 (`e84708cc8261f600c8dd8eaadac15395457a12101220e4b3dc364977bb73604a`).

## Capacidades
- Generación de texto con razonamiento explícito en modo thinking (etiquetas think), verificado en pruebas factuales y aritméticas.
- Razonamiento aritmético básico: se validó `17 * 24 + 19 = 427` con `--temp 0 --seed 42`.
- Capacidades multilingües nativas en 22 idiomas, con especial énfasis en lenguas indias (devanagari verificado en hindi: `नई दिल्ली`, `कुतुब मीनार`, `लाल किला`).
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints OpenAI a través de `llama-server` (flag `--jinja`).
- Soporte de ejecución con plantilla Jinja para gestión correcta de etiquetas think y parada en `<<|EOS|>>` o `<|im_start|>`.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso
- Asistencia conversacional en lenguas indias: el modelo puede atender consultas en hindi, tamil, bengalí o urdu con contexto de hasta 32.768 tokens, lo que permite conversaciones multi-turno extensas en idiomas con poca cobertura en modelos occidentales.
- Despliegue soberano en infraestructura local: organizaciones indias pueden ejecutar el modelo sin depender de APIs alojadas, cumpliendo requisitos de residencia de datos gracias a su licencia Apache 2.0 y formato GGUF de fichero único.
- Razonamiento aritmético y factual verificable: el modo thinking permite auditar el proceso de razonamiento en tareas de cálculo o consultas factuales, útil en entornos educativos o de validación.
- Inferencia en hardware de consumo: con 10,54 GB en Q4_K_M, cabe en equipos con 16 GB de memoria unificada (verificado en Apple M2 Pro a ~57,6–60,3 tok/s), lo que habilita prototipado en portátiles sin GPU dedicada.
- Servicio compatible con OpenAI: mediante `llama-server --jinja --port 8080` se puede integrar en aplicaciones existentes que esperan la API de OpenAI, facilitando la migración sin cambios de código.
- Investigación lingüística comparada: el soporte de 22 idiomas, incluidos sánscrito, santali o bodo, permite estudios de generación y traducción en lenguas de bajos recursos.
- Procesamiento por lotes en CPU: con ~10,2 tok/s en 4 vCPU Xeon (verificado en Kaggle), es viable para tareas de generación offline no sensibles a latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento medidos son de throughput de inferencia:

| Entorno | Configuracion | Throughput medido |
|---|---|---|
| Apple M2 Pro (16 GB unificada, Ollama Metal GPU) | `num_ctx = 4096` | ~57,6 – 60,3 tok/s |
| CPU-only (Kaggle, 4 vCPU Xeon) | `llama-completion` | ~10,2 tok/s |

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: ~10,54 GB para el fichero Q4_K_M; con overhead de contexto se recomienda al menos 12–16 GB de memoria total.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 4090 (24 GB) o A100/H100 son suficientes, aunque el modelo está optimizado para inferencia local.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) y en equipos Apple Silicon con 16 GB unificados (verificado en M2 Pro).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/brevitech/Param2-17B-A2.4B-Thinking-GGUF:Q4_K_M`), LM Studio, Jan y Open WebUI.
- Latencia y throughput: ~57,6–60,3 tok/s en M2 Pro con Metal y ~10,2 tok/s en CPU de 4 núcleos; no se proporcionan datos para GPU dedicadas.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas directas en la información proporcionada. A continuación se comparan únicamente características estructurales verificables frente a alternativas MoE de tamaño y propósito comparable, marcando como "no disponible" lo que no se conoce.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Param2-17B-A2.4B-Thinking (esta ficha) | 17,41B / 2,4B | 32.768 | Apache 2.0 | GGUF Q4_K_M (10,54 GB) |
| Alternativas MoE de ~17B | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de ~7–8B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables concretos con datos verificables de rendimiento, por lo que la comparativa cuantitativa queda pendiente.

## Limitaciones y advertencias
- No se documentan evaluaciones de sesgo; al ser un modelo entrenado con foco en India, puede presentar sesgos culturales o lingüísticos hacia ese contexto.
- Riesgo de alucinación inherente a los modelos generativos; el modo thinking no garantiza corrección factual, solo trazabilidad del razonamiento.
- Ventana de contexto limitada a 32.768 tokens, inferior a la de modelos actuales con 128K o más.
- Cobertura multilingüe centrada en lenguas indias; el rendimiento en idiomas europeos distintos del inglés no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero se debe preservar el aviso de copyright de BharatGen Technology Foundation (2026) según el fichero NOTICE.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original en bfloat16; no se han publicado métricas de degradación.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El repositorio tiene pocas descargas (322) y 0 likes en el momento de la consulta, lo que sugiere validación comunitaria limitada.

## Enlaces
- Repositorio GGUF: https://huggingface.co/brevitech/Param2-17B-A2.4B-Thinking-GGUF
- Modelo base original: https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking
- Commit del modelo base referenciado: `a49618234cc317129db8c77778973d3b2bb0d6d1`
- Commit de conversión llama.cpp: `db1165480c214ae0634bb6ad8a6ddc3783f6022b`
- Commit de validación llama.cpp: `b80ec40d090c71399d9eb42eed17f4575ddef97c`
- Informe de validación: `validation_report.md` (incluido en el repositorio)
- Script de parche: `scripts/patch_llama_cpp.py` (incluido en el repositorio)
