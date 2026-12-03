# alistairreay/Ternary-Bonsai-2.5-27B-OpenCode-v2

## Resumen

Ternary-Bonsai-2.5-27B-OpenCode-v2 es un adaptador LoRA de rango 16 en F16 publicado por el usuario alistairreay sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, un modelo de 27B con pesos ternarios (ternary) empaquetados y desplegable mediante llama.cpp. El adaptador está entrenado específicamente para tareas de programación agéntica con OpenCode, es decir, para que el modelo base opere como agente local que lee, escribe y edita ficheros, ejecuta comandos de shell y busca en el sistema de ficheros mediante herramientas (tool calling).

El objetivo declarado es habilitar un agente de código funcional en Macs con Apple Silicon de 16-18 GB de memoria unificada y en GPUs de 8-12 GB, aprovechando el formato ternario del modelo base para reducir la huella de memoria y la decodificación especulativa MTP (multi-token prediction) para acelerar la generación. El adaptador se entrenó sobre los pesos BF16 desempaquetados del base, no sobre los cuantizados, con una ventana de 8.192 tokens.

La relevancia actual radica en que demuestra un flujo de trabajo completo de ajuste fino sobre un modelo ternario de gran tamaño con verificación de paridad numérica frente al fork de llama.cpp de PrismML, y publica resultados deterministas sobre un conjunto de 15 tareas de agente con seis herramientas. El adaptador ocupa 159,4 MB en GGUF F16 y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer denso ternario; el base es Ternary-Bonsai-2.5-27B |
| Parametros totales | 79.691.776 parametros entrenables en el adaptador (512 tensores); el modelo base es de 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en entrenamiento; el ejemplo de servicio usa `-c 32768` |
| Tipos de cuantizacion | LoRA en F16 GGUF; el base se sirve en PTQ1_0-mtp, PQ2_0-mtp o Q2_0-mtp |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA F16, 159,4 MB) y PEFT safetensors (`peft/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado a las siete proyecciones lineales del transformer base, lo que suma 512 tensores y 79,7 millones de parámetros entrenables. Se entrenó contra los pesos BF16 del base tras desempaquetar el formato ternario PTQ1_0-mtp mediante una rotación de Hadamard firmada por bloques de 1024, con una puerta de paridad previa al entrenamiento que verificó coincidencia exacta de 80/80 tokens greedy en 5/5 prompts y KL = 0,0 frente a la implementación de referencia PrismML-Eng/llama.cpp.

El entrenamiento se ejecutó en una A100 SXM4 de 80 GB con un pico de 66,53 GB de VRAM y 45,5 minutos de tiempo de pared, usando `max_seq_len=8192`, pérdida de entropía cruzada por chunks de 512 en la cabeza LM, optimizador con lr 1e-5 y schedule coseno, una época y acumulación de gradiente 4. La mezcla de datos `mix_8k` contiene 155 anclas propias del modelo Stock (29,8%) y 366 trazas de OpenCode y Claude-Code, con predominio de Python (125), JavaScript (123) y TypeScript (87), seguidas de Shell (66), Go (22), Rust (15) y otras (83). La pérdida de validación bajó de 0,35189 a 0,31906 sobre 469 ejemplos de entrenamiento y 52 de validación.

## Capacidades

- Generación de código y edición de ficheros en un bucle agéntico con las herramientas `read`, `write`, `edit`, `shell`, `glob` y `grep`.
- Tool calling y function calling integrado en el formato Jinja de llama-server (`--jinja`).
- Razonamiento multi-paso orientado a tareas de agente (planificación, ejecución de comandos, verificación de resultados).
- Soporte multilingüe de lenguajes de programación: Python, TypeScript, JavaScript, Shell, Go y Rust en el conjunto de entrenamiento.
- Compatibilidad con decodificación especulativa MTP (`--spec-type draft-mtp`) del base, con tasas de aceptación en torno al 75-77%.
- Modo de pensamiento del base con control de fugas: 0 fugas de "think" registradas en las evaluaciones.
- Idiomas naturales: únicamente inglés.

## Casos de uso

- Agente de código local en Mac Apple Silicon de 16-18 GB: servir el base Q2_0-mtp con este LoRA a escala 1.0 permite un agente OpenCode con 0 errores de herramienta y un 28,2% menos de turnos que el modelo Stock, lo que encaja en memoria unificada limitada.
- Automatización de refactorizaciones multi-fichero: el adaptador usa `edit`, `glob` y `grep` de forma combinada para localizar y modificar código en Python y TypeScript con una tasa de éxito del 93,3% al primer intento.
- Enrutado de comandos en TypeScript: el modelo a escala 0.5 resuelve tareas como `ts_command_router` que el base Stock no supera, útil para generar routers y utilidades tipadas.
- Paginación y consultas en JavaScript/TypeScript: cubre `ts_cursor_pagination` y tareas equivalentes en JS, adecuado para generar código de acceso a datos con cursores.
- Ejecución de scripts de shell en pipelines: con la herramienta `shell` puede orquestar comandos de build, test y despliegue dentro de un flujo agéntico controlado.
- Asistente de CI/CD para corrección automática: la combinación de `read`, `edit` y `shell` permite leer el fallo de un test, parchear el fichero y reejecutar la suite con un número de turnos reducido.
- Prototipado en GPUs de consumo de 8-12 GB: el base ternario cuantizado a Q2_0-mtp más el LoRA F16 cabe en GPUs pequeñas, lo que habilita agentes de código en estaciones de trabajo modestas.
- Evaluación y ajuste de agentes: los scripts de desempaquetado Hadamard, puerta de paridad, mezclador de datos y verificador multi-base publicados permiten reproducir el pipeline sobre otros modelos ternarios.

## Benchmarks y rendimiento

Resultados deterministas a `temperature=0.0` sobre una suite OpenCode de 15 tareas y 6 herramientas (5 Python, 5 TypeScript, 5 JavaScript), más un benchmark MTP de 20 prompts:

| Build | Escala LoRA | Gate B superado | Primer intento | Tasa de error de herramienta | Turnos medios | Fugas de think | Aceptación MTP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stock Bonsai 2.5 | — | 13/15 (86,7%) | 12/15 (80,0%) | 0,067 | 11,33 | 0 | 77,08% |
| v2-8k-r16 | 0,5 | 15/15 (100,0%) | 13/15 (86,7%) | 0,267 | 11,93 | 0 | 75,61% |
| v2-8k-r16 | 1,0 | 14/15 (93,3%) | 14/15 (93,3%) | 0,000 | 8,13 (-28,2%) | 0 | 75,55% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador añade 159,4 MB en F16; el grueso lo determina el base cuantizado Q2_0-mtp, pensado para 8-12 GB de VRAM o 16-18 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA A100-SXM4-80GB (pico 66,53 GB en BF16). Para inferencia, GPUs de consumo de 8-12 GB y Macs con 16-18 GB de memoria unificada.
- Cabe en GPU de consumo: sí, según el autor, en el rango de 8-12 GB con el base Q2_0-mtp y el LoRA a escala 1.0 o 0.5.
- Despliegue: `llama-server` de llama.cpp (versión >= b11556 para Q2_0-mtp; PQ2_0-mtp requiere el fork de PrismML). Flags de ejemplo: `-ngl 99 -fa on -c 32768 -np 1 --jinja -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-min 0 --spec-draft-n-max 3 --spec-draft-p-min 0.1`.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; sí la aceptación de decodificación especulativa MTP (75,55-75,61% con el adaptador frente a 77,08% del Stock) y la reducción de turnos medios a 8,13 con escala 1.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en suite OpenCode | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenCode-v2 (este) | 27B base + LoRA 79,7M | 8.192 entrenamiento | 14/15 a escala 1.0; 15/15 a escala 0.5 | Apache-2.0 | Hugging Face |
| Ternary-Bonsai-2.5-27B Stock | 27B | no disponible | 13/15; 12/15 primer intento | no disponible | Hugging Face (prism-ml) |
| Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 | 27B base + LoRA | no disponible | no disponible | no disponible | Hugging Face (gragonses) |

No se dispone de datos de benchmarks estándar ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; no hay soporte declarado para otros idiomas naturales.
- La ventana de entrenamiento es de 8.192 tokens; servir con `-c 32768` excede el contexto visto durante el ajuste y puede degradar la calidad en prompts largos.
- A escala 0.5 mejora la cobertura (15/15) pero dispara la tasa de error de herramienta a 0,267 frente a 0,000 a escala 1.0; la elección de escala afecta al comportamiento de forma significativa.
- El conjunto de evaluación es reducido (15 tareas y 20 prompts MTP) y de naturaleza determinista, por lo que los porcentajes no deben extrapolarse a cargas de producción diversas.
- Dependencia fuerte del base ternario y de la implementación de llama.cpp: Q2_0-mtp requiere llama.cpp >= b11556 y PQ2_0-mtp el fork de PrismML; cambios en el runtime pueden romper la paridad.
- Riesgo de alucinación inherente al modelo base de 27B cuantizado a 2 bits; no se han publicado evaluaciones de sesgo.
- El modelo Stock del que parte no declara licencia en la información disponible; el adaptador es Apache-2.0, pero conviene verificar la licencia del base antes de uso comercial.
- Solo 52 descargas y 1 like en el momento de la consulta: ecosistema de validación muy pequeño.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/alistairreay/Ternary-Bonsai-2.5-27B-OpenCode-v2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Adaptador inspirador: https://huggingface.co/gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp (referenciado en la model card)
