# ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-15B-A2.5B, desarrollado por OpenBMB y empaquetado por ggufvault. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que permite un coste de inferencia cercano al de un modelo de 2,5B manteniendo la capacidad de uno de 15B.

La caracteristica mas destacable es su ventana de contexto de 524.288 tokens (512K), que lo situa en la categoria de modelos de contexto largo junto con soporte explicito de tool calling mediante plantilla ChatML. El modelo esta orientado a despliegue en dispositivo (on-device y edge-ai), con cuantizaciones IQ4_NL e IQ4_XS generadas mediante importance matrix (imatrix) para reducir la perdida de calidad en entornos con memoria limitada.

Esta ficha cubre la variante i1-GGUF publicada el 14 de diciembre de 2026, con licencia Apache 2.0, disponible en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Es relevante ahora porque combina contexto de 512K, arquitectura MoE eficiente y cuantizacion de baja huella en un unico paquete listo para produccion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (transformer MoE, `minicpm5_moe`) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | ~2,5B (segun denominacion A2.5B del modelo base) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con imatrix); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts denominada `MiniCPM5MoEForCausalLM`, con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. Esta configuracion permite escalar la capacidad del modelo sin multiplicar proporcionalmente el coste computacional de inferencia, algo critico para despliegue en GPU de consumo y dispositivos edge. La ventana de contexto alcanza los 524.288 tokens, lo que exige mecanismos de atencion eficientes aunque la model card no detalla si se emplea atencion lineal, sliding window o RoPE extendido.

Los datos de entrenamiento del modelo base proceden de varios conjuntos publicos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. Esta mezcla cubre texto web filtrado de alta calidad, matematicas, codigo y datos de ajuste supervisado. La model card no especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1-GGUF se genero con importance matrix sobre un corpus de calibracion hibrido (bartowski_v6) que combina chat multi-turno, tool calling, chain-of-thought matematico y codigo, con 40 chunks de 512 tokens (~20.480 tokens de calibracion) y proteccion de tensores `sota_protect`.

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla ChatML (compatible con Qwen y con modo thinking, segun la model card).
- Razonamiento multi-paso y chain-of-thought, reforzado por el corpus de calibracion que incluye GSM8K.
- Tool calling y function calling estructurado mediante etiquetas XML `<tool_call>` y `<function>`, con soporte de parametros multilinea y bloques CDATA.
- Soporte de agentes y razonamiento multi-paso: la plantilla Jinja2 gestiona cadenas de llamadas a herramientas con `<tool_response>` y deteccion de `multi_step_tool`.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos, repositorios de codigo o historiales de conversacion prolongados.
- Generacion de codigo, apoyada por el dataset UltraData-Code y el corpus de calibracion con instrucciones Python.
- Capacidades matematicas, con datos de UltraData-Math y GSM8K en calibracion.
- Modo thinking-ready segun la nomenclatura de la plantilla, aunque la model card no detalla los detalles de activacion.
- No se documentan capacidades de vision, audio ni multimodalidad en esta variante.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historiales de hasta 512K tokens, lo que permite conservar todo el contexto de un cliente sin resumir ni truncar. La ventana de contexto larga y el soporte de ChatML facilitan integrarlo en backends existentes.
- Agentes autonomos con herramientas: gracias al soporte nativo de tool calling con etiquetas XML y a la gestion multi-paso de la plantilla Jinja2, el modelo puede encadenar llamadas a APIs, bases de datos o funciones locales dentro de un bucle agentico.
- Generacion de codigo en produccion: el modelo esta entrenado con UltraData-Code y calibrado con instrucciones Python; puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten autocompletado y refactorizacion con contexto de repositorio.
- Analisis de documentos extensos: con 512K tokens de contexto, es viable procesar contratos, informes tecnicos o libros completos en una sola pasada sin chunking, reduciendo perdida de informacion entre fragmentos.
- Despliegue on-device y edge: al ser un MoE con ~2,5B parametros activos y cuantizaciones IQ4 de baja huella, puede ejecutarse en portatiles con GPU de consumo o en dispositivos edge con memoria limitada mediante llama.cpp u Ollama.
- Asistente de investigacion y resumen: la combinacion de contexto largo y capacidades de razonamiento permite resumir articulos cientificos o extraer informacion estructurada de corpus extensos en ingles y chino.
- Chatbot multilingue ingles-chino: para productos dirigidos a mercados angloparlantes y sinofonos, el modelo cubre ambos idiomas de forma nativa sin necesidad de modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la variante cuantizada no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos; solo describe el corpus de calibracion y los parametros de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_NL o IQ4_XS de 4 bits, el peso del modelo ronda los 8-9 GB, por lo que se necesita aproximadamente 10-12 GB de VRAM para cargar pesos y cache KV con contexto moderado. Con contexto completo de 512K tokens, la cache KV crece de forma significativa y puede requerir 24 GB o mas segun la implementacion.
- GPU recomendadas: NVIDIA A100 40GB, H100 80GB o RTX 4090 24GB para contexto largo; RTX 3090 24GB o RTX 4080 16GB para contexto medio; GPUs de 12 GB como RTX 3060 12GB pueden ejecutar el modelo con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y RTX 3060 12GB con cuantizacion IQ4 y contexto acotado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF. La model card indica compatibilidad con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con ~2,5B parametros activos, el throughput esperado es sustancialmente mayor que el de un modelo denso de 15B, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este, i1-GGUF) | 15B totales / ~2,5B activos | 512K | Apache 2.0 | GGUF en HF, llama.cpp, Ollama |
| MiniCPM5-15B-A2.5B (base safetensors) | 15B totales / ~2,5B activos | 512K | Apache 2.0 | safetensors en HF |
| MiniCPM5-15B-A2.5B-GGUF (K-quants) | 15B totales / ~2,5B activos | 512K | Apache 2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M en HF |
| Otros MoE de ~15B con contexto largo | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparativas con modelos de otros autores; las alternativas listadas son variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse con datos web (Ultra-FineWeb) es esperable heredar sesgos de dichas fuentes.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad ni tasas de alucinacion; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en contexto largo donde la atencion se diluye.
- Limitaciones de contexto o idioma: solo se soportan ingles y chino de forma declarada; el rendimiento en castellano no esta garantizado. El contexto de 512K es teorico y su uso efectivo depende de la implementacion y de la memoria disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las obligaciones de la licencia en productos derivados.
- Caveats para produccion: la cuantizacion IQ4 introduce perdida de precision frente al modelo base en safetensors; para tareas sensibles a exactitud (matematicas, codigo critico) puede ser preferible Q5_K_M, Q6_K o el modelo base. La calibracion imatrix se hizo con un corpus acotado (~20.480 tokens), por lo que la calidad en dominios muy alejados del corpus puede degradarse. El modelo esta etiquetado como thinking-ready, pero no se detalla el comportamiento del modo thinking ni su activacion.
- La plantilla de chat usa etiquetas XML para tool calling, lo que exige que el cliente o framework respete dicho formato; no es compatible directamente con esquemas JSON de otras convenciones sin adaptacion.

## Enlaces

- Repositorio Hugging Face (esta variante): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante K-quants: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo de calibracion imatrix: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
