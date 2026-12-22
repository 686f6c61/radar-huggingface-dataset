# ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones de parametros activos. Lo desarrolla OpenBMB y esta cuantizacion corre a cargo de ggufvault, usando cuantizacion ponderada por matriz de importancia (imatrix) con los tipos IQ4_NL e IQ4_XS.

El modelo resuelve el problema de desplegar un LLM de 15.000 millones de parametros en hardware de consumo o entornos edge: al activar solo 2.500 millones de parametros por token, mantiene un coste de inferencia bajo mientras ofrece una ventana de contexto de 524.288 tokens (512K). Es relevante ahora porque combina contexto largo, soporte de tool calling y un formato GGUF listo para Ollama, llama.cpp y LM Studio, con licencia Apache 2.0.

Esta ficha describe la variante i1-GGUF (cuantizacion imatrix); el modelo base sin cuantizar y las cuantizaciones estaticas K-quants se distribuyen en repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE, transformer) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (segun el nombre del modelo, A2.5B) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 17,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts denominada MiniCPM5MoEForCausalLM (tipo `minicpm5_moe`), con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. El contexto maximo es de 524.288 tokens. La plantilla de chat es ChatML estilo Qwen, con soporte de modo thinking y de tool calling mediante etiquetas XML `<tools>` y `<function>`. Los tokens de parada son `<|im_start|>` y `<|im_end|>`.

Los datasets indicados en la model card son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605, lo que sugiere entrenamiento en fases de preentrenamiento web, datos matematicos, codigo y ajuste supervisado. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La cuantizacion imatrix usa el corpus de calibracion `bartowski_v6` (mezcla de chat multi-turno, tool calling, razonamiento matematico y codigo) con `--chunks 40 --chunk 512`, unos 20.480 tokens de calibracion, y proteccion de tensores `sota_protect`. Los valores por defecto de muestreo son temperature=1.0 y top_p=0.95.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 512K tokens.
- Razonamiento y modo thinking (la plantilla ChatML es "thinking-ready").
- Tool calling y function calling mediante formato XML embebido en la plantilla.
- Razonamiento multi-paso con agentes (la plantilla gestiona respuestas `tool_response` encadenadas).
- Generacion de codigo y resolucion de problemas matematicos (datasets UltraData-Code y UltraData-Math).
- Capacidades multilingues limitadas a ingles y chino.
- Orientado a despliegue on-device y edge-AI por su bajo numero de parametros activos.

## Casos de uso

- Asistentes locales en portatiles o equipos de sobremesa: con cuantizacion IQ4 los pesos ocupan del orden de 8-9 GB, por lo que el modelo cabe en GPU de consumo de 12-16 GB y permite conversaciones privadas sin conexion via Ollama o LM Studio.
- Atencion al cliente automatizada: la ventana de 512K tokens permite mantener historiales largos y documentos de referencia en el mismo contexto sin truncar.
- Agentes con tool calling: la plantilla ChatML con `<tools>` y `<function>` facilita integrar el modelo en flujos que invocan APIs, bases de datos o funciones locales.
- Generacion y revision de codigo en pipelines de desarrollo: entrenado sobre UltraData-Code, puede usarse como asistente de autocompletado o explicacion de codigo en entornos con recursos limitados.
- Analisis de documentos extensos: resumen y extraccion de informacion sobre contratos, informes o codigo fuente que superen cientos de miles de tokens.
- Razonamiento matematico asistido: resolucion paso a paso de problemas, aprovechando el modo thinking y los datos UltraData-Math.
- Despliegue en dispositivos edge: el bajo coste por token (2,5B activos) lo hace viable en hardware con recursos moderados y en aplicaciones embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ4_NL/IQ4_XS, los pesos de 15B ocupan aproximadamente 8-9 GB; con Q8_0 se acercaria a 16 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti (16 GB) para IQ4 con contexto largo; A100/H100 solo si se requiere contexto completo de 512K o mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con cuantizacion IQ4 y contexto moderado; el contexto completo de 512K exige mucha mas memoria KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 2,5B activos se espera un throughput alto por token, pero no hay cifras publicadas aqui.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, este modelo se situa en la categoria de MoE de ~15B totales con ~2,5B activos y contexto de 512K, con licencia Apache 2.0, pero no se han facilitado cifras de otros modelos para comparar.

## Limitaciones y advertencias

- Idiomas soportados solo ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los LLM; no hay evaluaciones de fiabilidad publicadas en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La cuantizacion IQ4 introduce perdida de precision frente al modelo base; para tareas sensibles conviene usar Q8_0 o el modelo sin cuantizar.
- El contexto de 512K es el maximo nominal; el uso real de contextos muy largos exige memoria KV considerable y puede degradar la calidad.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero deben respetarse los terminos del modelo base openbmb/MiniCPM5-15B-A2.5B.
- No hay datos publicados de benchmarks ni de latencia en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Cuantizaciones K-quants estaticas: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion imatrix: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF/resolve/main/imatrix.dat
