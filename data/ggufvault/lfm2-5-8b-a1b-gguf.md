# ggufvault/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B-GGUF es la version cuantizada en formato GGUF del modelo LFM2.5-8B-A1B desarrollado por LiquidAI. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 8.470 millones de parametros totales, disenado para despliegue en entornos locales y con soporte para llama.cpp, Ollama y LM Studio.

La cuantizacion ha sido realizada por ggufvault mediante conversion estatica K-Quant con llama.cpp, ofreciendo cuatro niveles de precision: Q8_0, Q6_K, Q5_K_M y Q4_K_M. El modelo soporta ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol) y una ventana de contexto de 128.000 tokens.

Es relevante para desarrolladores que necesitan ejecutar un modelo MoE de ~8B en hardware de consumo o en servidores sin GPU de gran capacidad, manteniendo capacidades conversacionales y de tool calling con pesos cuantizados que reducen significativamente los requisitos de memoria frente al modelo original en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (lfm2_moe, MoE) |
| Parametros totales | 8.467.856.832 (~8,47B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (125K segun model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo i1 separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Lfm2MoeForCausalLM`, una variante Mixture of Experts (MoE) de la familia LFM2.5 de LiquidAI. El nombre A1B sugiere una configuracion MoE con aproximadamente 1B de parametros activos, aunque el dato exacto de parametros activos no se proporciona en la informacion disponible. El modelo cuenta con una ventana de contexto maxima de 128.000 tokens.

El proceso de cuantizacion es de tipo estatico K-Quant realizado con llama.cpp, lo que permite ejecutar el modelo sin necesidad de reconstruir capas en tiempo de carga. Los metadatos de generacion originales (temperatura 0,2, top_k 80, repetition_penalty 1,05) se conservan del modelo base. El plantilla de chat es ChatML compatible con Qwen y con etiquetas think, lista para `--jinja` en llama.cpp. No se dispone de informacion detallada sobre el dataset de entrenamiento, composicion de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multi-paso (el template de chat esta preparado para etiquetas think).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Modo conversacional y ajuste fino para tareas de asistente.
- Compatibilidad con endpoints y runtimes de inference locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- **Atencion al cliente local**: el modelo puede gestionar conversaciones multi-turno con hasta 128.000 tokens de contexto, ejecutandose en GPU de consumo mediante Q4_K_M o Q5_K_M, lo que permite desplegar asistentes en infraestructura propia sin depender de APIs externas.
- **Asistentes personales en escritorio**: integrandolo en Ollama o LM Studio, un desarrollador puede ejecutar un asistente conversacional multilingue en un portatil con GPU consumer, usando la version Q4_K_M para minimizar memoria.
- **Agentes con tool calling en pipelines locales**: la plantilla ChatML con bloque `<tools>` y `<tool_call>` permite integrarlo en sistemas de agentes que invocan funciones externas (consultas a bases de datos, llamadas a APIs internas) sin necesidad de servidores externos.
- **Generacion de codigo asistida en IDE con backend local**: mediante llama.cpp con formato GGUF y soporte de plantilla `--jinja`, se puede conectar a extensiones de IDE o dashboards tipo Open WebUI para autocompletado y refactorizacion en entornos sin conexion.
- **Procesamiento de documentos largos multilingues**: con 128.000 tokens de contexto, el modelo puede resumir o extraer informacion de contratos, articulos tecnicos o informes en ingles, espanol, frances, aleman, chino, japones, coreano o arabe sin truncar el documento.
- **Chatbots en multiples idiomas para soporte interno**: el soporte de ocho idiomas permite desplegar una unica instancia que atienda consultas en ingles, espanol, frances, aleman, japones, coreano, chino y arabe, reduciendo el numero de modelos en produccion.
- **Evaluacion de modelos MoE en entornos de desarrollo**: la disponibilidad en GGUF permite a investigadores comparar el rendimiento de un MoE de ~8B en hardware consumer frente a modelos densos del mismo tamano, usando cuantizaciones Q6_K o Q8_0 como referencia proxima al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada como cifras concretas; como referencia orientativa basada en el tamano de pesos (8,47B) y las cuantizaciones disponibles, Q4_K_M suele situarse en torno a 5-6 GB, Q5_K_M en torno a 6-7 GB, Q6_K en torno a 7-8 GB y Q8_0 en torno a 9-10 GB, sin contar el espacio de contexto KV cache (que con 128.000 tokens puede ser considerable).
- **GPU recomendadas**: no se especifican en la informacion disponible; por el tamano del modelo y las cuantizaciones, es apto para GPUs consumer de gama alta (RTX 4090, RTX 4080) en cuantizaciones bajas, y para GPU de servidor (A100, H100) en Q8_0 con contexto largo.
- **Compatibilidad con GPU consumer**: si, cabe en GPUs consumer de gama media-alta en Q4_K_M/Q5_K_M (dato inferido del tamano del modelo; no confirmado explicitamente en la informacion).
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. No se menciona vLLM ni TGI en la model card.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE ~8B cuantizados en GGUF).

## Limitaciones y advertencias

- **Licencia "other"**: no es una licencia reconocida como Apache 2.0, MIT o Llama; es necesario revisar los terminos completos del modelo base `LiquidAI/LFM2.5-8B-A1B` antes de uso comercial, ya que la model card no detalla restricciones concretas.
- **Riesgo de alucinacion**: no se documenta en la model card; como todo LLM, existe riesgo en tareas factuales.
- **Sesgos conocidos**: no disponible.
- **Limitaciones de idioma**: el modelo esta oficialmente soportado en ocho idiomas; el rendimiento en otros idiomas no esta documentado.
- **Cuantizacion**: al ser cuantizaciones estaticas K-Quant, puede haber degradacion en tareas sensibles a precision numerica (matematicas, codigo) respecto al modelo base en safetensors, especialmente en Q4_K_M.
- **Contexto largo**: aunque la ventana es de 128.000 tokens, la memoria de la KV cache puede crecer significativamente en contextos largos y debe planificarse en el despliegue.
- **Parametros activos no documentados**: al ser MoE, se desconoce el numero real de parametros activos en la informacion disponible, lo que afecta a las estimaciones de throughput.
- **Repositorio con 0 likes y 1.880 descargas**: es un modelo recien creado (15 de diciembre de 2026) y algunas cifras de rendimiento aun no estan publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base (lineage): https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Variante iQuant: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil ggufvault: https://huggingface.co/ggufvault
