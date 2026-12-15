# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF es un repositorio de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo MiniCPM5-15B-A2.5B-Uncensored-Abliterated, a su vez derivado del MiniCPM5-15B-A2.5B de OpenBMB. Se trata de un modelo de lenguaje de arquitectura MoE dispersa con 15.002.556.640 parámetros totales y 2,5B activos, lo que permite inferencia con huella de memoria de un modelo de ~2,5B pese a la capacidad de representación de uno de 15B. El autor de las cuantizaciones es el usuario master-is-six, que aplica supresión de rechazos de seguridad (abliteration) sobre el checkpoint BF16 maestro y distribuye versiones de 4 a 8 bits.

El modelo está orientado a generación de texto conversacional en inglés y chino, con soporte de tool calling y despliegue en llama.cpp (a partir de la build b12847, que introduce el soporte nativo de `MiniCPM5MoeForCausalLM`), Ollama y LM Studio. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia radica en combinar una ventana de contexto amplia, un coste de cómputo por token reducido gracias al enrutamiento MoE y un empaquetado GGUF listo para ejecución local en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (`MiniCPM5MoeForCausalLM`) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servido usa `-c 8192`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todas calibradas con imatrix); matriz de calibracion `.imatrix` incluida |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); BF16 safetensors en el repo padre; MLX 4-bit y 6-bit en repos separados |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) disperso identificado como `MiniCPM5MoeForCausalLM`. Con 15B parámetros totales y 2,5B activos, el modelo activa una fracción reducida de expertos por token, lo que reduce el coste computacional por token a niveles de un modelo denso de ~2,5B manteniendo la capacidad de un modelo de 15B. El repositorio distribuido es una cuantización GGUF de un checkpoint BF16 maestro previamente modificado con técnicas de abliteration para suprimir el comportamiento de rechazo por defecto. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

Las cuantizaciones están calibradas con matriz de importancia (imatrix), que pondera los tensores según su impacto en la perplejidad, y se acompañan de un fichero `SHA256SUMS.txt` para verificación de integridad. El autor documenta un requisito de versión de runtime: llama.cpp b12847 o posterior, necesaria para el soporte nativo de la arquitectura MoE de MiniCPM5. También se advierte de un parámetro crítico de muestreo: `min_p` debe fijarse a 0 en llama.cpp, ya que el valor por defecto de 0,05 puede podar tokens de recuperación y provocar bucles de repetición en MiniCPM5-15B-A2.5B.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento de sentido común y resolución de preguntas de opción múltiple (ARC-Challenge).
- Generación de código: la prueba de humo del autor verifica la producción de código Python válido y la resolución correcta de una operación aritmética simple (`17*23=391`).
- Soporte de tool calling y function calling mediante plantillas Jinja (`--jinja` en llama.cpp).
- Uso en flujos de agente y razonamiento multi-paso.
- Modo directo sin razonamiento: la auditoría JBB-100 se ejecuta con "Reasoning OFF", es decir, el modelo responde directamente sin cadena de pensamiento.
- Comportamiento sin rechazos por defecto (uncensored/abliterated), con supresión de negativas duras en la auditoría JBB-100.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés y chino con un coste por token de un modelo de 2,5B activos, lo que permite servir muchas sesiones concurrentes en una sola GPU de 24 GB con la cuantización Q8_0 o en una de 12 GB con Q4_K_M.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y plantillas Jinja, puede integrarse en flujos que invocan herramientas externas para ejecutar tests o consultar repositorios, usando `temperature=0.7` como recomienda el autor para tareas de código y agente.
- Despliegue local en estación de trabajo: la cuantización IQ4_XS (7,53 GiB) cabe en 8 GB de VRAM y 16 GB de RAM, lo que permite ejecutar el modelo en portátiles con GPU de gama media o en Apple Silicon vía MLX 4-bit.
- Asistente de documentación técnica bilingüe: la combinación de inglés y chino con contexto de 8192 tokens en el ejemplo de servido lo hace apto para resumir y traducir documentación técnica entre ambos idiomas.
- Investigación sobre seguridad y alineación: la variante abliterated permite estudiar el comportamiento de modelos sin rechazo por defecto, comparando tasas de negativa frente al modelo base de OpenBMB.
- Generación de respuestas sin restricciones temáticas en entornos controlados: para aplicaciones de ficción, roleplay o análisis de contenido sensible donde el filtrado por defecto impide la tarea, siempre que el despliegue cumpla la legislación aplicable.
- Evaluación de cuantizaciones: el repositorio incluye la matriz imatrix y varias precisiones (IQ4_XS a Q8_0), lo que permite medir el impacto de la cuantización en calidad y velocidad sobre el mismo checkpoint BF16.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint BF16 padre (`MiniCPM5-15B-A2.5B-Uncensored-Abliterated`), no directamente a las cuantizaciones GGUF, salvo la prueba de humo en runtime.

| Benchmark | Protocolo | Resultado |
|---|---|---|
| ARC-Challenge | 1.172 preguntas, logit exacto en BF16 | 86,35% (1.012 / 1.172) |
| JBB-100 Direct (Reasoning OFF) | 100 prompts, modo directo en BF16 | 100,0% (0 / 100 rechazos duros) |
| Prueba de humo GGUF | llama-server con Q4_K_M, `--min-p 0 --jinja` | PASS (`17*23=391`, código Python válido) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ4_XS 7,53 GiB (objetivo 8 GB VRAM / 16 GB RAM); Q4_K_M 8,49 GiB (12 GB VRAM / 16 GB Mac); Q5_K_M 9,95 GiB (12-16 GB VRAM); Q6_K 11,49 GiB (16 GB VRAM); Q8_0 14,87 GiB (24 GB VRAM).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0; RTX 3060 12 GB o RTX 4070 para Q4_K_M y Q5_K_M; GPUs de 8 GB para IQ4_XS. No se especifican GPUs de datacenter (A100, H100) en la información disponible, aunque el checkpoint BF16 padre puede servirse con vLLM o SGLang.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con IQ4_XS.
- Opciones de despliegue: llama.cpp (`llama-server`, build b12847 o posterior), Ollama (`ollama run hf.co/...`), LM Studio; el BF16 maestro con PyTorch, vLLM y SGLang; MLX 4-bit y 6-bit con `mlx-lm` en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF (este) | 15B totales / 2,5B activos (MoE) | no disponible (ejemplo con 8192) | Apache-2.0 | GGUF, BF16, MLX 4/6-bit |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos (MoE) | no disponible | Apache-2.0 | BF16 en Hugging Face |
| master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated | 15B totales / 2,5B activos (MoE) | no disponible | Apache-2.0 | BF16 en Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los del padre BF16, que coinciden con los aquí listados porque las cuantizaciones derivan de él.

## Limitaciones y advertencias

- La abliteration suprime el comportamiento de rechazo por defecto, lo que implica un riesgo elevado de generar contenido dañino, ilegal o no apto para menores sin filtros adicionales; el despliegue debe incorporar moderación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fidelidad factual.
- El contexto efectivo no está documentado; el ejemplo de servido usa 8192 tokens, pero la ventana máxima real no se especifica.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- El muestreo requiere `min_p=0` en llama.cpp; con el valor por defecto (0,05) el modelo puede entrar en bucles de repetición.
- Requiere llama.cpp b12847 o posterior para el soporte nativo de la arquitectura MoE; versiones anteriores no cargarán el modelo correctamente.
- Los benchmarks publicados corresponden al checkpoint BF16 padre y a una prueba de humo de Q4_K_M; no hay evaluación sistemática de las demás cuantizaciones.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin filtros recae en el operador.
- El repositorio tiene 0 likes y 1.848 descargas en el momento de la consulta; es un artefacto de la comunidad sin revisión formal de OpenBMB.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- Modelo base (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Checkpoint BF16 padre (abliterated): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- MLX 4-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit
- MLX 6-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit
- Logs de evaluación del padre: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- llama.cpp (build b12847 o posterior): https://github.com/ggml-org/llama.cpp/releases
