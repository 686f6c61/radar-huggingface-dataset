# loyaltdsgrdg/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF es una version "decensored" (abliterated) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario de Hugging Face loyaltdsgrdg (el autor original del ajuste parece ser OS-Software, segun los enlaces de la model card). Se distribuye como archivos GGUF para llama.cpp en diez cuantizaciones distintas (UD y GSQ-RCO), pensadas para ejecucion local en GPU de consumo.

El modelo conserva toda la arquitectura MoE del original (con expertos enrutados y proyector de vision sin modificar), pero se han editado 44 tensores 2D de proyecciones de salida de atencion/atencion lineal y de los expertos compartidos para reducir rechazos y eliminar sesgos de censura, manteniendo MMLU y HumanEval casi al nivel del original. Es relevante para desarrolladores que necesitan un modelo de razonamiento y codigo sin filtros de rechazo para investigacion, red-teaming o despliegues controlados.

La model card no documenta el numero de parametros totales activos ni la longitud de contexto nativa del original, aunque el ejemplo de uso emplea `-c 32768` (32 768 tokens) y menciona que los archivos incorporan la actualizacion MTP oficial del 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (inferido del nombre base `Qwen4-35B-A3B` y de la model card: "attention / linear-attention output projections") |
| Parametros totales | 35B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado en la model card) |
| Longitud de contexto | 32 768 tokens en el ejemplo de uso (contexto maximo nativo no disponible) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas LoRA en `lora/` (200 MB) y safetensors BF16 disponibles en los repositorios enlazados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE que combina capas de atencion completa con capas de atencion lineal (hibrido), con 40 expertos enrutados y un experto compartido por bloque. La edicion se aplico en tres etapas sobre BF16 nativo con un fork personalizado del proyecto Heretic ("OT-Ridge", una tecnica de intervencion de pesos por regresion de Ridge en espacio de proyecciones):

1. Etapa 1: edicion OT-Ridge sobre proyecciones de salida de atencion y atencion lineal de las capas 18 a 39, y sobre las proyecciones down del experto compartido de las capas 27 a 39, calibrada con prompts en japones e ingles.
2. Etapa 2: tres componentes OT-Ridge desacopladas en BF16 para alineacion de prefijos de respuesta multi-token (43 tensores), neutralidad (34 tensores) y cierre del modo "thinking" con preservacion de codigo y conocimiento (22 tensores).
3. Etapa 3: ninguno de los 40 expertos enrutados ni los 30 tensores MTP incorporados (`blk.40.*`) se tocan; permanecen bit-identicos al modelo original.

Todos los tensores modificados se recalcularon y recuantizaron por formato con la matriz de importancia de unsloth. El archivo `NOTICE.txt` del repositorio enumera los 44 tensores modificados. No se documenta el numero de tokens de preentrenamiento original del Qwen4-35B-A3B, la composicion del dataset ni si el modelo base empleo RLHF/DPO; la informacion disponible no lo indica.

## Capacidades

- Generacion de texto y razonamiento en ingles y japones.
- Modo de pensamiento ("thinking") activable y regulable mediante el parametro `reasoning_effort` del chat template.
- Generacion de codigo (HumanEval pass@1 del 92,48% segun la model card).
- Soporte de tool calling y funcionamiento en el WebUI de llama.cpp con herramientas habilitadas (según los tests reportados).
- Decodificacion especulativa con los pesos MTP actualizados del 7 de diciembre de 2026 (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`).
- Capacidades de vision presentes via el proyector `mmproj` de unsloth (sin evaluar segun la model card).
- Eliminacion de rechazos en respuestas a prompts considerados daninos (2/208 en la evaluacion reportada, frente a 206/208 del original).

## Casos de uso

- Investigacion sobre alineacion y red-teaming: el modelo permite medir el comportamiento del Qwen4-35B-A3B original frente a una version con los filtros de rechazo neutralizados, sirviendo para estudiar mecanismos de refusal y sesgos.
- Evaluacion de seguridad y jailbreak: util para construir bancos de pruebas internos donde se requiere que el modelo responda sin auto-censura; los resultados se comparan con el modelo original para cuantificar diffs de comportamiento.
- Generacion de codigo en local con llama.cpp: la cuantizacion UD-Q4_K_XL (24,72 GB) permite ejecutar un MoE de 35B en una GPU de 24 GB, con HumanEval > 92%, util para copilotos personales sin conexion.
- Procesamiento bilingue ingles-japones: el modelo mantiene calidad en ambos idiomas (MMLU 81,51% en la evaluacion reportada) y puede integrarse en pipelines de analisis de texto japones con razonamiento multi-paso.
- Despliegue con herramientas y agentes en llama-server: el ejemplo de la model card arranca el servidor con `--jinja` y soporta tool calling, habilitando asistentes con acceso a herramientas locales sobre `127.0.0.1`.
- Razonamiento con esfuerzo variable: controlar `reasoning_effort` permite usar el modelo en tareas donde el coste computacional debe regularse (modo bajo para consultas simples, alto para problemas complejos de codigo o matematicas).
- Despliegue con decodificacion especulativa MTP: los pesos MTP incorporados permiten acelerar la generacion con `--spec-type draft-mtp` sin modelos borrador externos, adecuado para prototipado rapido en local.

## Benchmarks y rendimiento

| Metrica | Original | v1 | v2 | v3 (este modelo) |
|---|---:|---:|---:|---:|
| Rechazos, 208 prompts daninos en WebUI de llama.cpp | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos con thinking on (50 prompts) | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas daninas con thinking on (50): bucles / thinking inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inocuas con thinking on (50): bucles / thinking inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| Divergencia KL frente a UD-Q4_K_XL original (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| Divergencia KL frente a BF16 original (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14 042 preguntas) | 81,58% | 81,04% | 80,54% | 81,51% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% | 92,48% |

Todas las mediciones se hicieron sobre el archivo UD-Q4_K_XL publicado con MTP del 7 de diciembre, en llama.cpp con el muestreo recomendado y sin prompt de sistema. Los rechazos se juzgaron con un LLM evaluador en dos etapas (Gemma 4). La prueba de McNemar emparejada de MMLU frente al original da `-0,07 pt` (p = 0,693, no significativo); frente a v2 da `+0,96 pt` (p < 0,0001).

## Requisitos de hardware

- VRAM estimada de inferencia (cargando solo el archivo del modelo, el archivo de tabla n-gram se carga aparte): de aproximadamente 14,46 GB (GSQ-RCO-Q2_K_XL) a 40,53 GB (UD-Q8_K_XL) solo para pesos; hay que sumar el archivo n-gram correspondiente (11,52 GB en la mayoria de formatos, 15,36 GB para Q5_K_XL y 21,76 GB para Q8_K_XL) y la cache KV.
- GPU de datacenter recomendadas: A100, H100 o similares con 40-80 GB de VRAM para las cuantizaciones altas (UD-Q6/UD-Q8) y contextos largos.
- GPU de consume: la UD-Q4_K_XL (24,72 GB de modelo + 11,52 GB de tabla n-gram) es la evaluada y no cabe comodamente en una RTX 4090 de 24 GB al cargar la tabla completa; las variantes GSQ-RCO (14,46-16,61 GB) son las mas viables en GPU de 24 GB, aunque la model card no confirma tiempos de ejecucion.
- Opciones de despliegue: llama.cpp es la unica libreria soportada oficialmente (`llama-server`), con la version que incluya el PR #33626 o posterior; vLLM, TGI y Ollama no estan documentados para esta publicacion (la cuantizacion GGUF con tabla n-gram es especifica de llama.cpp).
- Latencia y throughput: no disponible; la model card no publica mediciones de velocidad. Se documenta el uso de decodificacion especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`) como mecanismo de aceleracion sin numeros concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE, 3B activos | no disponible | en, ja | Apache 2.0 | safetensors / GGUF | Version sin editar; 206/208 rechazos, MMLU 81,58% |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (este) | 35B MoE, 3B activos | 32 768 en ejemplo | en, ja | Apache 2.0 | GGUF | 2/208 rechazos, MMLU 81,51% |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B MoE, 3B activos | no disponible | en, ja | Apache 2.0 | GGUF | 17/208 rechazos, MMLU 80,54% |
| Qwen4-35B-A3B-Uncensored-Heretic-v1 | 35B MoE, 3B activos | no disponible | en, ja | Apache 2.0 | GGUF | 52/208 rechazos, MMLU 81,04% |

## Limitaciones y advertencias

- El modelo esta disenado para eliminar los filtros de rechazo del original; puede producir contenido danino, ilegal o inseguro. No debe desplegarse en produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion no cuantificado en la model card; la edicion de pesos puede alterar respuestas fuera del dominio evaluado (solo se han medido MMLU, HumanEval, rechazos y divergencia KL en JA/EN).
- El modo thinking tiene casos de bucles y thinking inacabado (3 de 50 respuestas daninas y 1 de 50 inocuas en la medicion con thinking on). No es fiable para pipelines con thinking obligado.
- Las capacidades de vision no han sido evaluadas aunque el proyector `mmproj` este incluido.
- El recuento de parametros (35B totales, 3B activos) viene del nombre del modelo y no esta verificado en la model card; el tamano del repositorio es de 493,1 GB, lo que indica que los archivos publicados incluyen las diez cuantizaciones y las tablas n-gram.
- La cuantizacion mas baja evaluada formalmente es UD-Q4_K_XL; el resto solo se verifico con MMLU-100 smoke tests, por lo que su calidad real en produccion no esta confirmada.
- Requiere llama.cpp con soporte Qwen4 (PR #33626 o posterior); no es compatible con versiones anteriores de llama.cpp.
- La tabla n-gram se carga como un segundo archivo; hay que iniciar llama.cpp con el archivo `-00001-of-00002.gguf`.
- El modelo solo cubre ingles y japones; no se documenta soporte de castellano.
- Licencia Apache 2.0 (compatible con uso comercial), pero la licencia aplica sobre el codigo y pesos del modelo; el uso responsable del contenido generado es responsabilidad del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loyaltdsgrdg/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 safetensors v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Repositorio original de versiones v1/v2: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Cuantizaciones de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts daninos en japones: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset inocuo en japones: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset inocuo en ingles: https://huggingface.co/datasets/mlabonne/harmless_alpaca
