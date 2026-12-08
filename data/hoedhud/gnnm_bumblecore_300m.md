# Hoedhud/GNNM_bumblecore_300m

## Resumen

GNNM BumbleCore 300M es un modelo de lenguaje de tipo decoder-only desarrollado por Hoedhud dentro del ecosistema GajahMada, una iniciativa orientada a construir infraestructura de IA "soberana" para Indonesia. Se trata de un transformer nativo con atención de consultas agrupadas (GQA), RoPE, RMSNorm pre-norm y SwiGLU, implementado fuera del formato estándar de Hugging Face `transformers`, por lo que requiere su propio motor de inferencia (`GNNMInferenceEngine`). El modelo tiene 303,35 millones de parámetros entrenables (336,1 millones según los tensores almacenados) y una ventana de contexto de 2048 tokens.

Su relevancia actual es limitada pero concreta: es un hito de fundación ligero para lenguas indonesias y del sudeste asiático (indonesio, inglés, malayo, javanés y sondanés), con una licencia Apache 2.0 permisiva y un pipeline de gobernanza de datos documentado. No obstante, el entrenamiento está incompleto: solo se han procesado 153,3 millones de tokens de un presupuesto objetivo de 3.276,8 millones, con una pérdida de validación de 2,9274 y sin benchmarks de producción publicados.

El modelo se distribuye con pesos en `safetensors` y `model.pt` con paridad verificada (`max_logit_diff = 0.0`), y su vocabulario es un BPE a nivel de bytes de 32.000 entradas (`gnnm-bpe-v1`). Es, en la práctica, un artefacto de investigación y un paso intermedio hacia un modelo mayor, no una herramienta lista para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only nativo GNNM (pre-norm RMSNorm + RoPE + GQA + SwiGLU + gradient checkpointing) |
| Parametros totales | 336.118.784 (safetensors); 303.350.784 entrenables según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id), inglés (en), malayo (ms), javanés (jv), sondanés (su) |
| Licencia | Apache 2.0 (modelo y código); documentación CC BY 4.0 |
| Formato de pesos | safetensors + model.pt nativo (paridad verificada) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 capas con dimensión oculta de 1024, 16 cabezas de consulta y 4 de clave/valor (GQA 16:4), y una capa feed-forward de 2816 dimensiones. Emplea RMSNorm en configuración pre-norm, RoPE para codificación posicional, activación SwiGLU y gradient checkpointing durante el entrenamiento. No es compatible con `AutoModel` de Hugging Face: la carga debe hacerse mediante `gajahmada_ai.gnnm.inference.GNNMInferenceEngine`, lo que limita su integración con el ecosistema estándar (vLLM, TGI, llama.cpp, Ollama).

El entrenamiento se realizó sobre un presupuesto objetivo de 3.276.800.000 tokens con una mezcla de pretraining documentada: 40% indonesio, 20% multilingüe (en/ms/jv/su), 15% razonamiento lógico y matemático, 15% conocimiento enciclopédico y factual, y 10% programación (Python, JS, TS, C++, SQL), con un tope del 55% para dominancia de fuente única. El pipeline de gobernanza incluye clasificación de licencias en 6 niveles, redacción de PII, normalización Unicode NFC, filtrado de calidad y deduplicación con SHA-256 y SimHash de 64 bits. El estado real es parcial: 4.619 pasos globales, 153,3 millones de tokens procesados (4,7% del presupuesto) y pérdida de validación de 2,9274, con reanudación desde estado exacto de GPU (`--resume auto`). Se documenta soporte SFT en cuatro formatos (instruction/response, question/answer, messages multi-turno y ShareGPT conversations) con enmascaramiento de prompt a -100, aunque no se especifica si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés, malayo, javanés y sondanés.
- Razonamiento lógico y matemático básico, según la composición del corpus (15% del presupuesto).
- Generación de código en Python, JavaScript, TypeScript, C++ y SQL (10% del corpus).
- Conocimiento factual enciclopédico (15% del corpus), sujeto a verificación externa.
- Soporte de formatos SFT para instrucciones, pares pregunta/respuesta y conversaciones multi-turno.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre modelos fundacionales para lenguas indonesias: sirve como punto de partida reproducible para estudiar tokenización BPE a nivel de bytes y ajuste en id/ms/jv/su con un presupuesto computacional modesto.
- Generación de texto asistida en indonesio para prototipos internos: adecuado para borradores de contenido breve (menos de 2048 tokens) donde la latencia y el coste importan más que la precisión factual.
- Clasificación y etiquetado de texto multilingüe del sudeste asiático: con ajuste fino SFT sobre pares instruction/response, puede adaptarse a tareas de extracción o categorización en malayo y javanés.
- Generación de fragmentos de código en entornos de desarrollo: útil para autocompletar funciones cortas en Python o SQL dentro de herramientas internas, siempre con revisión humana.
- Base para experimentos de destilación o comparación de arquitecturas: su implementación nativa (RMSNorm, RoPE, GQA, SwiGLU) permite estudiar variantes sin depender de `transformers`.
- Fine-tuning educativo y docencia: el tamaño de 303M y la licencia Apache 2.0 facilitan su uso en cursos de entrenamiento de LLM y en la reproducción de pipelines de gobernanza de datos.
- Verificación de pipelines de exportación de pesos: la paridad `safetensors`/`model.pt` con `max_logit_diff = 0.0` lo convierte en un caso de prueba útil para validar herramientas de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de benchmark de producción adjuntos y que el entrenamiento sigue en curso (153,3M de 3.276,8M tokens, pérdida de validación 2,9274).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (336M parámetros × 4 bytes) y alrededor de 0,7 GB en FP16/BF16; el estado de optimizador no se incluye en los artefactos exportados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: únicamente el motor nativo `gajahmada_ai.gnnm.inference.GNNMInferenceEngine`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; no se publican mediciones. Con 24 capas y contexto de 2048, se espera un throughput alto en GPU consumer, pero no hay cifras verificables.
- Tamaño del repositorio: 483,8 GB, muy superior al peso del modelo, lo que sugiere artefactos auxiliares (checkpoints, estados de optimizador o datasets) que deben revisarse antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / ecosistema |
|---|---|---|---|---|---|
| GNNM BumbleCore 300M | 303M entrenables / 336M almacenados | 2.048 | id, en, ms, jv, su | Apache 2.0 | Nativo GNNM, motor propio |
| Qwen2.5-0.5B | 494M | 32.768 | multilingüe amplio | Apache 2.0 | transformers, GGUF, vLLM |
| Gemma 2 2B | 2.600M | 8.192 | multilingüe amplio | Gemma license | transformers, GGUF, vLLM |
| SmolLM2-360M | 362M | 8.192 | principalmente inglés | Apache 2.0 | transformers, GGUF, llama.cpp |

La comparación es desfavorable en contexto (2.048 frente a 8.192-32.768), ecosistema (sin soporte estándar) y madurez de entrenamiento (4,7% del presupuesto). Su ventaja diferencial es la cobertura específica de javanés y sondanés y una licencia Apache 2.0 sin restricciones adicionales.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo 153,3M de 3.276,8M tokens objetivo (4,7%), con pérdida de validación de 2,9274; la calidad esperada es propia de un checkpoint intermedio.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas multilingües.
- Riesgo elevado de alucinación: la model card recomienda verificar afirmaciones factuales contra la arquitectura de conocimiento híbrida del ecosistema (FAISS + SQLite WAL + grafo de conocimiento).
- Contexto muy corto (2.048 tokens): inadecuado para documentos largos, conversaciones extensas o análisis de repositorios.
- Integración limitada: no funciona con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere el motor propietario `GNNMInferenceEngine`.
- Idiomas: cobertura declarada de cinco lenguas, pero sin evaluación de calidad por idioma; el javanés y el sondanés probablemente tengan representación limitada en el corpus efectivamente procesado.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni robustez; el corpus incluye fuentes de Hugging Face con gobernanza de licencias, pero no se detallan análisis de sesgo demográfico o cultural.
- Licencia: Apache 2.0 permite uso comercial, pero la documentación y el whitepaper están bajo CC BY 4.0 y el autor incluye un descargo legal que excluye el uso como asesoramiento jurídico.
- Tamaño del repositorio (483,8 GB) desproporcionado respecto al modelo: riesgo de descargas costosas y de confusión sobre qué artefactos son necesarios para inferencia.
- Fecha de creación futura (2026-11-27) en los metadatos de Hugging Face: inconsistencia que conviene verificar antes de integrar el modelo en cualquier pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Panel de control en vivo: https://gajahmada.vercel.app/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
