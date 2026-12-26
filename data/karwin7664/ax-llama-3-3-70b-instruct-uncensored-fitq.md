# karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ

## Resumen
AX-Llama-3.3-70B-Instruct-Uncensored-FITQ es una conversión a GGUF cuantizado del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, una variante "abliterated" (sin el rechazo aprendido por alineamiento) de Llama-3.3-70B-Instruct de Meta. Lo publica el usuario karwin7664 y está empaquetado para el motor de inferencia AmpereXceed-Dense (`axd`), parte del ecosistema CUDAXceed, con soporte nativo para GPUs Ampere y compatibilidad con Volta, Turing, Ada y Blackwell.

El objetivo es ofrecer un 70B denso sin censura en formato cuantizado propietario FITQ (trellis quantizer) con decodificación especulativa incluida mediante un drafter Llama-3.2-1B-Instruct cuantizado. La motivación práctica es ejecutar un modelo de gran tamaño en GPUs de 24-32 GB o de 48-80 GB con pesos ya adaptados al motor y sin necesidad de cuantizar en el momento de la carga.

El repositorio ocupa 62,1 GB e incluye dos variantes de pesos del 70B (26,63 GiB y 30,61 GiB) más el drafter de 615 MiB. La licencia es llama3.3, heredada del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3) |
| Parametros totales | 70B (según nombre del modelo y model card; alcance sin verificar por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `--ctx 16384` |
| Tipos de cuantizacion | FITQ_T3 (FFN) + FITQ_T3P5 (attention) + FITQ_T4 (head); FITQ_T3P5 + FITQ_T4; FITQ_T4 para el drafter |
| Idiomas soportados | No disponibles oficialmente; la model card menciona generación coherente en inglés y coreano |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (formato propietario FITQ dentro del contenedor GGUF) |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva de Llama-3.3-70B-Instruct de Meta. La arquitectura subyacente es un transformer denso de 70B parámetros con attention multi-cabeza agrupada (GQA) y RoPE, característica estándar de la familia Llama 3.x. El proceso "abliterated" del modelo base consiste en una edición de pesos orientada a eliminar la dirección de rechazo aprendida durante el ajuste de instrucciones, sin reentrenamiento completo.

La conversión a FITQ aplica un cuantizador trellis (fitq-Volta) con distintos niveles de precisión por componente: los bloques FFN usan T3 o T3P5, la atención T3P5 o T4 y la cabeza de salida T4. No hay información sobre tokens de entrenamiento, composición del dataset ni si el modelo base pasó por RLHF o DPO más allá del ajuste de instrucciones original de Meta. La innovación destacable es el emparejamiento con un drafter Llama-3.2-1B-Instruct cuantizado para decodificación especulativa sin pérdida (verificación exacta), con factores de aceptación reportados de E[tau]=4,40 en código y E[tau]=3,81 en prosa coreana.

## Capacidades
- Generación de texto en inglés (y, según la model card, coreano) con el rechazo de instrucciones atenuado.
- Razonamiento de propósito general y comprensión de instrucciones heredadas de Llama-3.3-70B-Instruct.
- Generación de código, evaluada explícitamente en el conjunto de prompts `sparkDash EN Code`.
- Decodificación especulativa integrada mediante el drafter Llama-3.2-1B-Instruct empaquetado, con verificación sin pérdida.
- Soporte de cuantización nativa FITQ para ejecución en GPUs Volta, Turing, Ampere, Ada y Blackwell según el fork de CUDAXceed.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Generación de código sin filtros en pipelines internos: el modelo funciona bien con prompts de programación (`sparkDash EN Code`) y el drafter de 1B reduce latencia, algo útil en entornos de desarrollo donde se quieren respuestas directas sin rechazos.
- Asistencia de escritura creativa sin restricciones: la variante abliterated evita rechazos en ficción y guiones, y la ventana de contexto larga de Llama 3.3 permite mantener tramas y personajes.
- Investigación sobre alineamiento y seguridad: sirve como referencia de modelo abliterated para estudiar qué cambia al eliminar la dirección de rechazo y comparar con Llama-3.3-70B-Instruct original.
- Inferencia en GPUs de 24-32 GB: la variante T3 (26,63 GiB) cabe en una RTX 3090 con configuración híbrida de 3 vías o en una GPU de 32 GB a VRAM completa, lo que permite ejecutar un 70B donde normalmente haría falta un 80 GB.
- Servidores de 48-80 GB: la variante T3P5/T4 (30,61 GiB) se recomienda para A6000 o A100 con el drafter como compañero, orientada a mayor fidelidad de pesos.
- Evaluación de cuantización trellis: sirve para medir el impacto de FITQ_T3 frente a FITQ_T3P5/T4 en calidad de generación y throughput frente a otros esquemas como GGUF Q4_K_M.
- Despliegue con servidor HTTP del hub CUDAXceed: el comando `axd serve` expone una API local con contexto de 16K, útil para pruebas integradas de prototipos.

## Benchmarks y rendimiento

| Configuracion | Conjunto | Temp | Throughput (tok/s) | E[tau] |
|---|---|---|---|---|
| V100 32GB · FITQ_T3 + drafter 1B | sparkDash EN Code | 0.0 | 28,33 | 4,40 |
| V100 32GB · FITQ_T3 + drafter 1B | sparkDash-KO Prose | 0.0 | 24,42 | 3,81 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones del autor en hardware V100 32GB con decodificación especulativa sin pérdida.

## Requisitos de hardware
- VRAM estimada: 26,63 GiB para la variante FITQ_T3 y 30,61 GiB para la variante T3P5/T4; el drafter de 1B ocupa 615 MiB adicionales.
- GPU recomendadas: A100 80GB, A6000 48GB, V100 32GB (validada por el autor), RTX 3090 24GB en modo híbrido de 3 vías para la variante T3.
- En consumer GPU: cabe en RTX 3090 solo con la variante T3 y configuración híbrida; las RTX 4090 de 24GB requerirían la misma estrategia, no confirmada en la model card.
- Despliegue: motor AmpereXceed-Dense (`axd`) del ecosistema CUDAXceed; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 28,33 tok/s en código y 24,42 tok/s en prosa coreana sobre V100 32GB con drafter activo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AX-Llama-3.3-70B-Instruct-Uncensored-FITQ | 70B denso | No disponible (ejemplo con 16K) | llama3.3 | Hugging Face, solo motor `axd` |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B denso | 128K según Llama 3.3 | llama3.3 | Hugging Face, safetensors |
| Llama-3.3-70B-Instruct (Meta) | 70B denso | 128K | llama3.3 | Hugging Face, safetensors; soporte amplio |
| Llama-3.2-1B-Instruct (drafter) | 1B | 128K | llama3.2 | Hugging Face; usado como drafter empaquetado |

Frente al modelo base original, la ventaja es la cuantización fija y el soporte especulativo listo para usar; la desventaja es que la ejecución queda atada a un motor propio y menos extendido que llama.cpp o vLLM.

## Limitaciones y advertencias
- La variante abliterated elimina restricciones de seguridad; es esperable la generación de contenido que el modelo original rechazaría. No es apta para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación propio de un 70B instruido, agravado por la cuantización trellis T3/T3P5, cuyos efectos en calidad no están medidos con benchmarks estándar.
- Idiomas: la model card solo verifica generación en inglés y coreano; no hay confirmación de rendimiento en castellano.
- Licencia llama3.3: impone condiciones de uso comercial y requisitos de atribución del modelo de Meta; su cumplimiento recae en el usuario al redistribuir derivados.
- El alcance del recuento de parámetros está sin verificar por el autor; el tamaño del repo (62,1 GB) incluye varias variantes de pesos, no un único checkpoint.
- Dependencia fuerte del motor `axd`: no se documenta compatibilidad con herramientas estándar y la verificación de integridad depende de `SHA256SUMS.txt`.
- Repositorio con 0 likes y 869 descargas; soporte y madurez limitados.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
