# IteraCompute/Devstral-Small-2505-MXFP4

## Resumen

Devstral-Small-2505-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo mistralai/Devstral-Small-2505, un modelo denso de 24.000 millones de parametros disenado por Mistral AI para tareas de ingenieria de software agente (SWE-agent). La cuantizacion la publica IteraCompute bajo licencia Apache 2.0 y reduce el peso del checkpoint original en BF16 de 43,91 GiB a 13,50 GiB, una reduccion del 69,2 %, lo que permite ejecutar el modelo en una unica GPU de 16 a 24 GB.

El modelo base es un transformer denso con 40 capas, hidden_size de 5120, intermediate_size de 32768, atencion GQA con 32 cabezas de consulta y 8 de clave/valor, y una ventana de contexto de 128K tokens. Esta orientado a flujos de trabajo de agentes de codigo como OpenHands y SWE-agent, y la cuantizacion MXFP4 preserva en BF16 nativo los modulos sensibles (embeddings, lm_head y las 81 Layer RMSNorms) para no degradar la generacion de diffs, parches y llamadas a herramientas.

La relevancia de esta build radica en que usa el formato abierto OCP MXFP4 con escalas E8M0 y group_size=32, lo que le da compatibilidad cruzada con GPUs NVIDIA Blackwell, Ampere/Hopper mediante Marlin W4A16 y AMD ROCm, a diferencia de la build hermana NVFP4, que prioriza fidelidad maxima en Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MistralForCausalLM), 40 capas, GQA 32/8 cabezas, hidden_size 5120, intermediate_size 32768 |
| Parametros totales | 24B (etiqueta dense-24b; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos), compressed-tensors; modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 643 tensores), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Devstral-Small-2505 es un transformer denso de Mistral AI con 40 capas, atencion GQA (32 cabezas de consulta, 8 de clave/valor), hidden_size de 5120 e intermediate_size de 32768, con una ventana de contexto de 128K tokens. Esta construido sobre la familia Mistral Small y ajustado especificamente para tareas de ingenieria de software agente, con soporte para los harness de OpenHands y SWE-agent. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta publicacion es la cuantizacion: IteraCompute aplica OCP MXFP4 sobre las 280 proyecciones lineales 2D del modelo, usando microbloques de 32 pesos y busqueda MSE de 3 candidatos de escala E8M0 por bloque ({E_base-1, E_base, E_base+1}), lo que produce un SQNR medio de 18,962 dB (minimo 18,02 dB) y un RMSE aproximado del 11,27 %. Los embeddings no atados (131K) y el lm_head se mantienen en BF16 nativo, igual que las 81 Layer RMSNorms, para preservar la exactitud en sintaxis, generacion de parches y tool calling. El checkpoint se construye desde el commit fijado c2a9d81a2989af566682b4cecc828c84556076c5 con validacion estructural previa, SHA256SUMS y quantization-run.json.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino, con soporte multilingue.
- Generacion y edicion de codigo, con enfasis en generacion de diffs y parches de software.
- Flujos de agente de ingenieria de software (SWE-agent, OpenHands) con razonamiento multi-paso.
- Soporte de tool calling y function calling, reforzado por el mantenimiento del lm_head en BF16.
- Ventana de contexto de 128K tokens para manejar repositorios y conversaciones largas.
- Capacidades de codificacion agente orientadas a resolucion de issues y tareas de SWE-Bench.

## Casos de uso

- Agente de resolucion de issues en repositorios: el modelo puede recibir el contexto de un repositorio (hasta 128K tokens) y generar parches mediante tool calling, integrándose en harness como OpenHands o SWE-agent para automatizar tareas de SWE-Bench.
- Revision de codigo automatizada en CI/CD: al soportar tool calling y generacion de diffs, puede insertarse en pipelines para analizar pull requests y proponer correcciones con contexto de multiples ficheros.
- Asistente de programacion en escritorio o estacion de trabajo con una unica GPU de 16-24 GB: la cuantizacion MXFP4 permite ejecutar el modelo localmente en GPUs consumer o de gama media (Blackwell, Ampere/Hopper con Marlin, AMD ROCm) sin depender de la nube.
- Generacion de tests y documentacion tecnica: el modelo puede producir pruebas unitarias y documentacion a partir del codigo fuente en ventanas de contexto largas.
- Automatizacion de refactorizaciones multi-fichero: gracias a la ventana de 128K y a las capacidades agente, puede planificar y ejecutar cambios coordinados en varios ficheros mediante llamadas a herramientas.
- Despliegue en servidores AMD ROCm o NVIDIA Ampere/Hopper: al usar OCP MXFP4 con escalas E8M0, la build es portable entre plataformas y permite servir el modelo con vLLM en infraestructura heterogenea.
- Chat tecnico multilingue (ingles y chino) para soporte de desarrollo: el modelo mantiene capacidades conversacionales multilingues utiles en equipos distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion: SQNR medio de 18,962 dB (minimo 18,02 dB) y RMSE aproximado del 11,27 % sobre las 280 proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada: 13,50 GiB de pesos en MXFP4 (14,49 GB); con overhead de KV cache y activaciones, encaja en una GPU de 16-24 GB.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), NVIDIA Ampere/Hopper mediante Marlin W4A16, AMD ROCm; la build NVFP4 hermana esta orientada a RTX 5090/4090/L4.
- Cabe en GPU consumer: si, en GPUs de 16-24 GB compatibles con Marlin o ROCm (por ejemplo, RTX 4090/5090 con Marlin).
- Opciones de despliegue: vLLM (libreria declarada en la model card), con soporte compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del checkpoint | Licencia | Notas |
|---|---|---|---|---|---|
| mistralai/Devstral-Small-2505 (BF16) | 24B denso | 128K | 43,91 GiB | Apache 2.0 | Referencia sin cuantizar; requiere 1x 80 GB o 2x 24-48 GB |
| IteraCompute/Devstral-Small-2505-MXFP4 | 24B denso | 128K | 13,50 GiB | Apache 2.0 | SQNR 18,962 dB; portable Blackwell, Marlin y ROCm |
| IteraCompute/Devstral-Small-2505-NVFP4 | 24B denso | 128K | 14,15 GiB | Apache 2.0 | SQNR 20,453 dB; orientado a Blackwell, RTX 5090/4090/L4 |

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce perdida de fidelidad (SQNR medio de 18,962 dB, RMSE aproximado del 11,27 %); puede afectar tareas sensibles a precision como generacion de parches complejos.
- El recuento de parametros de 24B no esta verificado segun la propia informacion de Hugging Face.
- El modelo esta orientado principalmente a ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en generacion de codigo y tool calling no cuantificado; no hay benchmarks publicados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base mistralai/Devstral-Small-2505.
- Requiere hardware compatible con MXFP4 o Marlin W4A16; en GPUs sin soporte adecuado el rendimiento puede degradarse o no ser ejecutable.
- No se documentan opciones de despliegue fuera de vLLM (llama.cpp, Ollama, TGI no mencionados).

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Devstral-Small-2505-MXFP4
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2505
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/Devstral-Small-2505-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
