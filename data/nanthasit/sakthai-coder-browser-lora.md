# Nanthasit/sakthai-coder-browser-lora

## Resumen
`sakthai-coder-browser-lora` es un adaptador LoRA (rsLoRA) experimental publicado por Nanthasit sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`. Su objetivo es que un modelo de 1.500 millones de parámetros emita llamadas a herramientas estructuradas para tareas de automatización de navegador: navegar, hacer clic, escribir texto, hacer scroll, extraer contenido y rellenar formularios. El repositorio contiene únicamente los pesos del adaptador (unos 0,3 GB), no los pesos del modelo base, y se carga mediante PEFT.

El punto diferencial de esta ficha es que el propio autor lo marca como **experimental y defectuoso**, conservado solo por reproducibilidad. Un diagnóstico del 30 de diciembre de 2026 en Colab con una Tesla T4, en PyTorch con `transformers` y bfloat16, reprodujo un fallo intermitente de generación (EOS vacío en el prompt `bench_nav_click_extract_s42`) y argumentos JSON con doble serialización, tanto con el adaptador original como con una re-fusión limpia sobre el modelo base.

Su relevancia actual es, por tanto, metodológica y de auditoría: sirve como referencia para investigar agentes web de muy bajo coste en CPU o GPU comercial, pero el propio autor desaconseja su uso en producción y remite a alternativas de la misma familia como `sakthai-context-3b-merged-v8.1` o `sakthai-context-4b-tools-sft-v9`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador rsLoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-1.5B-Instruct |
| Parámetros totales | No disponible en la model card (el modelo base tiene 1,5B; el adaptador no publica su recuento) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se publica en safetensors; en las pruebas se usó GGUF Q4_K_M del modelo + LoRA en f16, y bfloat16 en PyTorch |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere `Qwen/Qwen2.5-Coder-1.5B-Instruct` en safetensors o GGUF |

## Arquitectura y entrenamiento
El modelo es un adaptador **rsLoRA** cargado sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1,5B parámetros orientado a código. El adaptador se entrenó mediante SFT con la librería TRL sobre los dos conjuntos de datos indicados: `Nanthasit/sakthai-coder-browser` y `Nanthasit/sakthai-irrelevance-supplement`, el segundo destinado a enseñar al modelo a no invocar herramientas cuando la petición no lo requiere.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros del rsLoRA (rango, alpha, capas objetivo), si hubo RLHF o DPO, ni innovaciones técnicas adicionales más allá del uso de rsLoRA y los parámetros de inferencia sugeridos (temperatura 0,3, top_p 0,9, máximo 256 tokens nuevos).

## Capacidades
- Generación de llamadas a herramientas estructuradas para acciones de navegador: `navigate`, `click`, `type`, `scroll`, `extract` y manejo de formularios.
- Soporte de function calling y tool calling con argumentos en JSON.
- Capacidad de rechazo: el dataset de suplemento de irrelevancia enseña al modelo a no invocar herramientas ante peticiones que no las requieren.
- Generación de código asociada al modelo base Qwen2.5-Coder (el adaptador no altera de forma documentada esas capacidades, aunque no hay evaluación específica).
- Conversación multi-turno básica a través del chat template del modelo base.
- **No** se documentan visión, audio, modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- **Evaluación de defectos en adaptadores LoRA**: el caso de uso principal declarado por el autor es la reproducibilidad e inspección del fallo de EOS vacío y de los argumentos JSON con doble serialización, cargando el adaptador sobre un Qwen2.5-Coder-1.5B-Instruct limpio.
- **Prototipado de agentes web con presupuesto mínimo**: validar en una sola máquina sin GPU el esquema de herramientas de navegación propuesto por la familia SakThai antes de migrar a `sakthai-context-3b-merged-v8.1` o `SakThai-4B-V9`.
- **Investigación sobre calibración de "no llamar" a herramientas**: comparar volumétricas de decisión tool/no-tool frente a alternativas de la misma familia usando las métricas de BFCL no-call recogidas en la model card.
- **Integración de pipelines de automatización con supervisión humana**: usar el modelo como generador de borradores de acciones de navegador que un humano valide antes de ejecutar, aplicando validación de esquema JSON aguas abajo para mitigar los defectos conocidos.
- **Banco de pruebas de servidores de inferencia**: comparar el comportamiento en llama.cpp con GGUF Q4_K_M + LoRA f16 frente a PyTorch bfloat16 en transformers, donde ya se ha observado un fallo de 1 de cada 7 prompts.
- **Reproducibilidad académica**: citar el adaptador completo como artefacto en estudios sobre SFT de bajo coste aplicado a tareas de function calling.

## Benchmarks y rendimiento

| Benchmark | Valor | Fecha | Notas |
|---|---|---|---|
| Tool-calling accuracy (sonda interna, 3 intentos, 1 prompt, GGUF Q4_K_M + LoRA f16 en CPU) | 1,0 (no verificado) | 2026-07-31 | Sonda de humo: 3/3 semillas emitieron llamadas de navegador sobre 1 único prompt; no es un benchmark general. Superada por el diagnóstico del 2026-12-30 |
| Diagnóstico PyTorch T4 (bfloat16, 7 prompts) | 6/7 respuestas no vacías (4/5 de tool-calling + 2/2 de no-tool) | 2026-12-30 | Fallo de EOS vacío (`output_tokens=1`) en `bench_nav_click_extract_s42` (seed=42, temp=0,2); argumentos JSON con doble serialización incluso en re-fusión limpia. Cero tensores NaN/Inf |

No hay resultados publicados de MMLU, HumanEval ni GSM8K para este adaptador en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: el modelo base de 1,5B en bfloat16 ocupa aproximadamente 3 GB de pesos, más memoria de activaciones y caché KV; el adaptador añade unos pocos cientos de MB. En cuantización Q4_K_M el modelo base baja de 1 GB de pesos.
- **GPU recomendadas**: el diagnóstico oficial se ejecutó en una NVIDIA Tesla T4 (Colab); cualquier GPU con 4 GB o más de VRAM es suficiente para bfloat16 o fp16. Para cuantización Q4_K_M basta con CPU.
- **Cabe en GPU de consumo**: sí, en RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria suficiente; el modelo es un candidato claro para portátiles.
- **Opciones de despliegue**: PEFT + `transformers` (aplicando el adaptador sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`), llama.cpp con GGUF + LoRA en f16 (combinación usada en la sonda de humo), vLLM con soporte de LoRA dinámico, Ollama o TGI con adaptadores.
- **Latencia y throughput**: no disponibles. El diagnóstico en T4 se limitó a validar calidad de salida, no velocidad.

## Comparativa con modelos similares

| Modelo | Tamaño y tipo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Nanthasit/sakthai-coder-browser-lora` (este) | 1,5B, adaptador LoRA | No disponible | Sonda 3/3 en 1 prompt; 6/7 en diagnóstico T4 con fallo EOS | Apache 2.0 | HF, experimental y desaconsejado para producción |
| `Nanthasit/sakthai-context-1.5b-tools-sft-v7` | 1,5B, adaptador LoRA | No disponible | BFCL v3 Non-Live AST 65,6%, no-call 72,5% | Apache 2.0 | HF, recomendado como mejor 1,5B de la familia |
| `Nanthasit/sakthai-context-3b-merged-v8.1` | 3B, pesos completos + GGUF | No disponible | BFCL v3 AST 86,5%, no-call 78,8% | No comercial (Qwen Research License) | HF, recomendado como mejor 3B |
| `Nanthasit/sakthai-context-4b-tools-sft-v9` (`SakThai-4B-V9`) | 4B, LoRA + GGUF | No disponible | BFCL v3 AST 91,1%, no-call 88,75% | Apache 2.0 | HF, flagship de la familia |

Los resultados BFCL v3 son mediciones del propio autor con un evaluador externo sobre 1.240 filas, y no son directamente comparables con este adaptador, que solo cuenta con sondas internas. El autor advierte de que los modelos mayores usaron su propio chat template mientras los dos pequeños usaron el prompt SakThai.

## Limitaciones y advertencias
- **Adaptador defectuoso por reconocimiento del autor**: el diagnóstico del 2026-12-30 identifica un fallo de EOS vacío reproducible (1 de 7 prompts) y argumentos JSON con doble serialización, atribuibles al adaptador y no a un error de fusión.
- **No usar los repositorios derivados**: el autor indica explícitamente que `sakthai-coder-browser` y `sakthai-coder-browser-gguf` no son sustitutos válidos porque reproducen el mismo fallo.
- **Validación inexistente fuera de sondas internas**: el 1,0 de tool-calling accuracy proviene de un único prompt con tres semillas; no hay evaluación en BFCL ni en conjuntos públicos.
- **Solo inglés**: la model card declara únicamente `en`; no hay soporte verificado de castellano.
- **Salida JSON no fiable**: la doble serialización de argumentos obliga a un saneado posterior en cualquier integración real, y el fallo de EOS vacío exige reintentos o comprobaciones de longitud de salida.
- **Riesgo de alucinación**: no se ha medido; al ser un modelo de 1,5B en tareas de agente web, el riesgo de inventar selectores o URLs es alto.
- **Ventana de contexto**: no documentada en la información disponible; no asumir los 32K del Qwen2.5-Coder base sin verificación.
- **Licencia**: Apache 2.0 para este adaptador, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tiene su propia licencia Qwen; revisar términos antes de uso comercial.
- **Estado del repositorio**: con 351 descargas y 13 likes, y actualizado en diciembre de 2026, el autor lo mantiene solo por reproducibilidad; cualquier uso nuevo debería vertebrarse sobre `sakthai-context-3b-merged-v8.1` o `SakThai-4B-V9`, con sus propias licencias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-coder-browser
- Dataset de suplemento de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Repositorios derivados desaconsejados: https://huggingface.co/Nanthasit/sakthai-coder-browser y https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Alternativa recomendada de 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Alternativa recomendada flagship: https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
- Alternativa 1,5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- Perfil de GitHub: https://github.com/beer-sakthai
- Leaderboard propio: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
