# ggufvault/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es una version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, producida por ggufvault mediante llama.cpp. El modelo original es un Mixture of Experts (MoE) de 15.000 millones de parametros totales con 2.500 millones de parametros activos por token, disenado para despliegue en dispositivo y en el edge. La cuantizacion permite ejecutarlo en hardware de consumo con requerimientos reducidos de VRAM frente a los pesos en punto flotante.

El modelo resuelve el problema de ejecutar un MoE de 15B con contexto de 512K tokens en local, ofreciendo soporte de tool calling, modo conversacional y plantilla ChatML compatible con razonamiento. Los archivos disponibles en este repositorio son cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE, tipo minicpm5_moe) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants ponderados IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 28,4 GB |

Datos adicionales: plantilla de chat ChatML (Qwen / thinking-ready) con 5.859 caracteres, lista para `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>`; valores de muestreo por defecto `temperature=1.0`, `top_p=0.95`.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts denominada MiniCPM5MoEForCausalLM, con 15B parametros totales y 2,5B activos, lo que reduce el coste computacional por token al activar solo una fraccion de la red. La ventana de contexto alcanza los 524.288 tokens, orientada a tareas de contexto largo como analisis de documentos extensos o conversaciones multi-turno prolongadas.

Los datos de entrenamiento declarados incluyen openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605, cubriendo web, matematicas, codigo y datos de ajuste supervisado. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La cuantizacion GGUF se realizo con calibracion `bartowski_v6` (mezcla de chat, tool calling, CoT y codigo), con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y tokens EOS definidos.
- Razonamiento multi-paso (modo thinking-ready en la plantilla Qwen-compatible).
- Tool calling / function calling mediante bloques `<tools>`, `<tool_call>` y `<function>` en XML, con soporte de multi-step tool use en la plantilla Jinja.
- Contexto largo de hasta 524.288 tokens para documentos extensos y conversaciones prolongadas.
- Soporte de matematicas y codigo derivado de los datasets UltraData-Math y UltraData-Code.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Compatibilidad con agentes y flujos de llamada a herramientas iterativos.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 512K tokens de contexto para mantener historial extenso y llamar a APIs de consulta de pedidos mediante tool calling.
- Asistentes de codigo en local: generacion y revision de codigo en IDE mediante LM Studio o llama.cpp, con cuantizacion Q4_K_M para hardware consumer y soporte de function calling para ejecutar acciones.
- Analisis de documentos extensos en el edge: procesamiento de informes, contratos o bases de codigo que superen los 100K tokens gracias a la ventana de 512K tokens.
- Agentes autonomos de bajo coste: ejecucion de tareas de razonamiento multi-paso con llamadas a herramientas encadenadas, aprovechando que solo 2,5B parametros estan activos por token.
- Procesamiento en dispositivo sin conexion: despliegue en portatiles o estaciones de trabajo con GPU consumer mediante Ollama o Jan, sin dependencia de API externa.
- Chat bilingue en/zh: soporte de asistencia en ingles y chino para mercados que requieran ambos idiomas, con licencia Apache 2.0 para productos comerciales.
- Pipelines de CI/CD con revision automatica: integracion de llama.cpp en entornos de integracion para revisar diffs y generar pruebas, con llamadas al sistema de tickets por tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 en torno a 16-17 GB; Q6_K en torno a 12-13 GB; Q5_K_M en torno a 10-11 GB; Q4_K_M en torno a 9-10 GB (estimaciones segun 15B parametros y overhead de contexto KV).
- GPU recomendadas: A100 80GB, H100, L40S, RTX 4090 24GB para Q8_0; RTX 4080 16GB, RTX 3090 24GB suficiente para cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: si, en RTX 4090 y 3090 a partir de Q4_K_M; en tarjetas de 12-16 GB con cuantizaciones bajas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo GGUF es directamente compatible con estos runtimes.
- Latencia y throughput: no disponible en la informacion proporcionada; el coste por token se beneficia de los 2,5B parametros activos del MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GGUF (este) | 15,00B | 2,5B | 524.288 | Apache 2.0 | GGUF en HF |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,00B | 2,5B | 524.288 | Apache 2.0 | Pesos en HF |
| Otros MoE GGUF de ggufvault (i1-GGUF) | 15,00B | 2,5B | 524.288 | Apache 2.0 | iQuants en HF |

No se dispone de datos de benchmarks para comparar rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado si no se ajusta la temperatura (por defecto 1.0) en tareas factuales.
- La cuantizacion Q4_K_M puede degradar ligeramente la calidad respecto a Q8_0, especialmente en razonamiento y codigo.
- La plantilla Jinja usa bloques `<tools>` y `<function>`; la integracion con clientes que no soporten `--jinja` puede requerir formateo manual.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B.
- El contexto nominal de 512K tokens en cuantizaciones Q4_K_M puede exceder la VRAM disponible en GPU consumer; habra que limitar la longitud efectiva.
- No hay datos publicados de benchmarks ni metricas de seguridad en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio iQuant: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset UltraX-Preview: https://huggingface.co/datasets/openbmb/UltraX-Preview
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
