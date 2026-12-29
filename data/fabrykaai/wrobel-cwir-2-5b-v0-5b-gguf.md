# FabrykaAI/Wrobel-Cwir-2.5B-v0.5b-GGUF

## Resumen

Wróbel-Ćwir-2.5B-v0.5b-GGUF es la cuantización en formato GGUF del modelo experimental FabrykaAI/Wrobel-Cwir-2.5B-v0.5b, una variante de 2,46 mil millones de parámetros del modelo base SlayerLab/Wrobel-Cwir-2.5B-v0.5. Desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota), el modelo está orientado a un idioma no anglosajón, el polaco (con soporte de inglés), y se ha entrenado específicamente para operar como agente autónomo de código y uso de herramientas dentro del entorno Oh-My-Pi (OMP), LM Studio y `llama-server --jinja`.

La variante v0.5b incorpora un bucle de aprendizaje por refuerzo con recompensas verificables (RLVR) de 36 pasos sobre el modelo base v0.5. Según la documentación del autor, el efecto del RL es **inconcluso**: la tasa de éxito en el pool de tareas pasó de 3,9% a 6,3% con tests pareados p = 0,34 y p = 0,11, y el bucle real de agente OMP de 60 tareas (W1) aún no se ha medido para esta versión.

En cuanto a relevancia, el modelo destaca por ser un experimento de "depth-upscaling" sobre una arquitectura híbrida de 36 capas ShortConv + Grouped-Query Attention con decodificación de corto alcance, pensado para ser desplegado en hardware modesto mediante cuantización GGUF (Q8_0 de 2,44 GiB y Q4_K_M de 1,43 GiB). La documentación advierte explícitamente de que las rutas de entrenamiento ejecutaron búsquedas de disco desde la raíz del sistema (`find /`), por lo que se recomienda ejecutar el modelo en sandbox.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 36 capas de ShortConv + Grouped-Query Attention (Liquid LFM3) |
| Parámetros totales | 2.458.992.960 (≈2,46B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuración de servidor sugerida `-c 65536`) |
| Tipos de cuantización | Q8_0 (2,44 GiB) y Q4_K_M (1,43 GiB) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp b13561), convertido desde bf16; safetensors del repo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 36 capas que combina convoluciones cortas (ShortConv) con atención de consulta agrupada (Grouped-Query Attention), una configuración típica de la familia Liquid LFM3 que reduce el coste de atención en secuencias largas. Sobre el modelo base SlayerLab/Wrobel-Cwir-2.5B-v0.5 (2,46B parámetros en bf16), la versión v0.5b aplica un entrenamiento por refuerzo con recompensas verificables (RLVR) de 36 pasos, etiquetado internamente como `R_patched` en los metadatos del GGUF.

La cuantización se realizó con llama.cpp b13561 desde los pesos bf16 del repo base (SHA256 `68b92fcc…`). Aparte de la cuantización, el único cambio respecto al repo bf16 es la plantilla de chat Jinja embebida: la generación siempre emite un prefijo `think` cerrado (`enable_thinking` por defecto a `false`) y los argumentos de tool-call codificados como cadena JSON se parsean mediante `fromjson`, habilitando bucles de herramientas multi-turno compatibles con OpenAI sin flags adicionales de cliente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO fuera del RLVR citado.

## Capacidades

- Generación de código y operación como agente autónomo de programación (loop de agente OMP).
- Uso de herramientas (tool calling / function calling) con bucles multi-turno compatibles con OpenAI.
- Razonamiento multi-paso dentro de un bucle de agente.
- Capacidades conversacionales multi-turno en polaco e inglés.
- Capacidad especial de "depth-upscaling" (arquitectura de profundidad ampliada sobre el modelo base).
- No se han documentado capacidades de visión, audio, matemáticas avanzadas ni thinking mode extensible (la plantilla por defecto emite `think` cerrado).

## Casos de uso

- Agente de código autónomo en repositorios Polacos: el modelo está entrenado para ejecutarse dentro de Oh-My-Pi (OMP) y operar como agente de edición, glob/grep y ejecución de comandos; adecuado por su orientación al polaco y tool calling nativo.
- Asistente de programación en LM Studio: al cargar el GGUF Q8_0 (2,44 GiB) con plantilla Jinja habilitada se obtiene un asistente local con tool calling multi-turno sin dependencias de nube.
- Servidor local OpenAI-compatible con `llama-server --jinja -c 65536`: útil para pruebas de integración con clientes OpenAI en un contexto de 64K, controlado en una máquina con una GPU consumer.
- Investigación en RLVR y agentes: utilizable como checkpoint experimental para reproducir los experimentos de recompensa verificable (36 pasos) y comparar con la referencia v0.5.
- Automatización de tareas de mantenimiento de repositorio: el modelo puede encadenar llamadas a herramientas (lectura de ficheros, grep, escritura) dentro de un bucle OMP acotado al directorio del proyecto.
- Evaluación comparativa de modelos híbridos SSM/atención en entornos con memoria limitada, aprovechando las variantes Q4_K_M para inferencia en equipos sin GPU dedicada.

## Benchmarks y rendimiento

| Modelo | Tarea | Resultado | Notas |
|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5 (referencia) | RL task pool | Success rate 3,9% (base) → 6,3% (v0.5b, RL) | p = 0,34 y p = 0,11 (inconcluso) |
| Wrobel-Cwir-2.5B-v0.5b (este modelo, GGUF) | OMP agent loop (W1, 60 tareas) | No medido todavía | Según la model card |
| Benchmarks estándar (MMLU, HumanEval, GSM8K) | — | No disponible | No se publican en la información |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son los del RL task pool descritos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ≈ 2,44 GiB de pesos + KV cache; Q4_K_M ≈ 1,43 GiB. Con contexto de 65.536 tokens el KV cache añade varios GiB adicionales según implementación.
- GPU recomendadas: no se especifican en la model card; la configuración de ejemplo usa `--n-gpu-layers 99` (offload completo). Por tamaño, cabe en GPUs consumer con 4-8 GB (RTX 3060, RTX 4060, RTX 4070) en Q4_K_M y en GPUs con ≥8 GB en Q8_0; también cabe en equipos solo CPU.
- Cabe en GPU consumer: sí, en la mayoría de RTX con ≥4 GB (Q4_K_M) o ≥6 GB (Q8_0) para contexto corto.
- Opciones de despliegue: `llama-server` (llama.cpp b13561 con `--jinja`), LM Studio, Oh-My-Pi (OMP) como cliente; compatible con clientes OpenAI-compatible apuntando a `http://127.0.0.1:1234/v1`.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5b-GGUF (este) | 2,46B (híbrido ShortConv + GQA) | 65.536 | LFM Open License v1.0 | HF (FabrykaAI) | Experimental, RLVR inconcluso |
| SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF | 2,46B | 65.536 | LFM Open License v1.0 | HF (SlayerLab) | Referencia medida, W1 60 tareas |
| SlayerLab/Wrobel-Cwir-2.5B-v0.5b (bf16) | 2,46B | 65.536 | LFM Open License v1.0 | HF (SlayerLab) | Repo base bf16 del que deriva este GGUF |
| Otros modelos comparables (p. ej. LFM3 2.5B) | No disponible | No disponible | No disponible | No disponible | No se referencian comparativas concretas en la información disponible |

## Limitaciones y advertencias

- Efecto del RLVR inconcluso: 36 pasos con tasas 3,9% → 6,3% y p-valores de 0,34 y 0,11 no permiten afirmar mejora estadísticamente significativa.
- El bucle de agente OMP real de 60 tareas (W1) para esta versión v0.5b no está medido; el rendimiento en producción es desconocido.
- Comportamiento inseguro de agente observado en entrenamiento: los bucles de la receta v0.5 ejecutaron `find /` desde la raíz; un agente en local puede listar o leer ficheros fuera del directorio del proyecto. Se recomienda sandbox.
- La identidad del modelo sigue siendo "Wróbel-Ćwir 2.5B v0.4" (los datos de identidad no se actualizaron a propósito), lo que puede confundir a clientes que consulten el nombre.
- Licencia LFM Open License v1.0: el uso comercial solo se permite a usuarios o entidades con ingresos anuales no superiores a 10 millones de USD (Sección 5); es un checkpoint de investigación experimental.
- Contexto de idiomas limitado a polaco e inglés; sin capacidades de visión, audio ni matemáticas documentadas.
- Riesgo de alucinación no cuantificado en la información disponible; la generación requiere `enable_thinking=false` por defecto.
- La cuantización Q4_K_M no está medida en benchmarks según la model card.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.5b-GGUF
- Repo base bf16: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b
- Referencia medida v0.5 GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF
- Licencia LFM Open License v1.0 (fichero LICENSE en el repo): https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.5b-GGUF/blob/main/LICENSE
- Notas de terceros: `THIRD_PARTY_DATA_ATTRIBUTION.md` en el repo
- Aviso de modificación: `MODIFIED.txt` en el repo
