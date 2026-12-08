# FlagRelease/Qwen3.8-27B-BF16-hygon-FlagOS-Express

## Resumen

Qwen3.8-27B es un modelo de lenguaje y visión de 27.781 millones de parámetros desarrollado por Alibaba, distribuido aquí por la comunidad FlagRelease como un artefacto de despliegue optimizado para el stack FlagOS sobre aceleradores Hygon. El repositorio no contiene un modelo nuevo, sino los pesos en BF16 (55,6 GB) empaquetados junto con instrucciones de despliegue verificadas para el ecosistema FlagOS, que unifica las capas de modelo, sistema y chip mediante FlagScale, FlagGems, FlagCX y FlagTree.

La relevancia de esta publicación es la adaptación multi-chip en el día cero: el mismo modelo se ha validado sobre 11 aceleradores distintos (T-Head, NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise), con soporte FP8 en NVIDIA y Moore Threads y BF16 en el resto. Además, FlagOS extiende la adaptación a plataformas ARM de borde mediante una variante W4A8 de baja precisión.

El modelo base emplea la arquitectura qwen3_5 (según los tags del repositorio), soporta una longitud de contexto de 262.144 tokens (configurada en el script de servicio con `--max-model-len 262144`) y está orientado a cargas multimodales y de razonamiento. La licencia Apache 2.0 facilita su adopción comercial, aunque la información pública disponible sobre el entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según tag del repositorio); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (configurado en el script de despliegue) |
| Tipos de cuantizacion | BF16 (pesos publicados); FP8 soportado en NVIDIA y Moore Threads; W4A8 en plataformas ARM de borde |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vision | sí (modelo vision-language según la model card) |
| Tamano del repositorio | 55,6 GB |
| Hardware de referencia | Hygon (BF16), con adaptación a 11 chips |

## Arquitectura y entrenamiento

La model card describe Qwen3.8-27B como un modelo vision-language, lo que implica un codificador visual acoplado a un backbone de lenguaje. El tag `qwen3_5` sugiere la familia arquitectónica Qwen 3.5, pero no se detallan en la información disponible el número de capas, la dimensión oculta, el mecanismo de atención ni la composición del dataset de entrenamiento. Tampoco se especifican el volumen de tokens, las fases de RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal.

Lo que sí está documentado es la capa de sistema: FlagOS proporciona un stack unificado con FlagScale (framework distribuido de entrenamiento e inferencia), FlagGems (librería de operadores en Triton, neutral respecto al backend), FlagCX (comunicación) y FlagTree (compilador unificado). La adaptación a Hygon se valida con precisión BF16 y paridad numérica frente al stack nativo de NVIDIA, con resultados de benchmark equivalentes o ligeramente superiores (ver sección de benchmarks). El despliegue se realiza sobre vLLM 0.20.0 con un plugin `fl` específico y un parser de razonamiento `qwen3`, lo que confirma soporte de modo de razonamiento con etiquetas think.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (parser `qwen3` y etiquetas think).
- Comprensión de imágenes: el modelo es vision-language, por lo que acepta entradas visuales junto a texto.
- Razonamiento matemático y de sentido común de nivel alto, según los benchmarks publicados (GPQA Diamond 90,91; MuSR murder mysteries 78,31).
- Soporte multilingüe limitado a chino e inglés según los metadatos oficiales.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Servicio compatible con la API OpenAI (`/v1/chat/completions`), lo que habilita integración con clientes estándar como AnythingLLM.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente autónomo: no documentadas en la información disponible.

## Casos de uso

- Análisis de documentos largos en chino e inglés: con 262.144 tokens de contexto, el modelo puede procesar contratos, informes técnicos o expedientes completos sin fragmentación, manteniendo coherencia entre secciones.
- Asistentes de razonamiento técnico: el modo de razonamiento con parser `qwen3` permite desplegar respuestas con cadena de pensamiento para diagnóstico de fallos, revisión de arquitectura o resolución de problemas matemáticos.
- Procesamiento de documentación con imágenes: al ser vision-language, resulta adecuado para extraer información de capturas, diagramas, facturas escaneadas o figuras técnicas combinadas con texto.
- Despliegue soberano sobre hardware no NVIDIA: organizaciones con aceleradores Hygon, Ascend o Kunlunxin pueden ejecutar el modelo mediante el contenedor FlagOS sin reescribir el stack de inferencia, reduciendo la dependencia de CUDA.
- Inferencia en el borde con ARM: la variante W4A8 permite llevar el modelo a plataformas ARM de baja precisión para escenarios con restricciones de memoria y consumo.
- Integración en aplicaciones corporativas vía API OpenAI: el endpoint compatible permite conectar el modelo a AnythingLLM, frameworks de RAG o pipelines internos sin adaptadores propietarios.
- Evaluación comparativa de stacks: útil para equipos que necesitan medir la paridad de rendimiento entre el stack nativo del fabricante y FlagOS antes de migrar cargas de producción.

## Benchmarks y rendimiento

| Métrica | Qwen3.8-27B NVIDIA (nativo) | Qwen3.8-27B Hygon (FlagOS) |
|---|---|---|
| MuSR murder mysteries | 76,8 | 78,31 |
| GPQA Diamond | 90,4 | 90,91 |

| Escenario de rendimiento | 4k entrada / 1k salida, 64 concurrentes |
|---|---|
| Ratio de aceleración (Hygon-FlagOS / NVIDIA nativo) | 82,98 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los datos anteriores corresponden a la validación de consistencia entre stacks, no a una evaluación exhaustiva del modelo base.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de KV cache; con contexto de 262.144 tokens el consumo adicional es significativo y requiere planificación por lote.
- Configuración de referencia del autor: 2 GPUs Hygon con tensor parallelism 2, `gpu-memory-utilization` 0,925 y `max-num-batched-tokens` 8192.
- GPUs recomendadas: Hygon (validado), NVIDIA A100/H100 con FP8, Moore Threads con FP8; también validado en Ascend, MetaX, Kunlunxin, Iluvatar CoreX, Enflame, T-Head, Tsingmicro y Sunrise en BF16.
- GPU de consumo: no confirmado. Los 55,6 GB en BF16 exceden la VRAM de tarjetas consumer típicas (24 GB); sería necesaria cuantización adicional no publicada en este repositorio.
- Opciones de despliegue: vLLM 0.20.0 con plugin `fl` dentro del contenedor FlagOS; el formato safetensors es compatible con otros motores, pero la validación documentada es solo la del stack FlagOS.
- Throughput: 82,98 % del rendimiento del stack nativo NVIDIA en el escenario 4k/1k con 64 concurrentes sobre Hygon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B (este) | 27,8 B | 262.144 | Apache 2.0 | Vision-language, multi-chip FlagOS |
| Qwen2.5-VL-32B | ~32 B | 128k (típico) | Apache 2.0 | Vision-language de Alibaba, ecosistema maduro |
| Gemma 3 27B | 27 B | 128k | Gemma Terms | Vision-language de Google, licencia no Apache |
| Mistral Small 3.1 24B | 24 B | 128k | Apache 2.0 | Vision-language, sin adaptación multi-chip documentada |

La comparación cuantitativa de rendimiento con estas alternativas no está disponible en la información proporcionada; los únicos datos publicados son los de paridad entre stacks sobre el mismo modelo.

## Limitaciones y advertencias

- Idiomas oficiales limitados a chino e inglés; el rendimiento en castellano no está validado ni documentado.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de error ni evaluaciones de fidelidad.
- Sesgos: no se documenta ninguna evaluación de sesgo, toxicidad o alineación en la información disponible.
- La model card no detalla el dataset de entrenamiento, lo que dificulta evaluar procedencia de datos y posibles contaminaciones.
- El repositorio es un artefacto de despliegue de FlagRelease, no la publicación oficial de Alibaba; conviene contrastar con el repositorio original de Qwen para pesos canónicos y documentación completa.
- El soporte de tool calling y de agentes no está confirmado; verificar antes de diseñar pipelines que dependan de ello.
- El despliegue validado requiere el contenedor FlagOS y drivers Hygon específicos (`/dev/kfd`, `/dev/mkfd`, `/opt/hyhal`); la portabilidad a otros entornos no está garantizada por el autor.
- El contexto de 262.144 tokens implica un coste de KV cache elevado; en producción conviene limitar `max-model-len` al caso de uso real.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de dependencias del stack (vLLM, FlagGems, drivers de fabricante) deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-hygon-FlagOS-Express
- Descarga vía ModelScope: `modelscope download --model FlagRelease/Qwen3.8-27B-BF16-hygon-FlagOS`
- Imagen de contenedor: `harbor.baai.ac.cn/flagrelease-public/qwen3.8-27b-hygon001-gems5.0.2-tree0.6.1-cxnone-plugin0.1.1-vllm0.20.0-cp310-pt210-dtk2604-x64-6.3.30-v1.4.1a:202608131925`
- AnythingLLM: https://anythingllm.com/
- Triton (base de FlagGems): https://github.com/openai/triton
- Repositorio oficial de Qwen: no disponible en la información proporcionada
- Paper técnico de Qwen3.8-27B: no disponible en la información proporcionada
