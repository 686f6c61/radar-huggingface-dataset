# karipulli/amx-moe256-200b

## Resumen

amx-moe256-200b es un modelo de lenguaje de tipo mixture-of-experts (MoE) con difusión por bloques, desarrollado por el usuario karipulli. Se trata de un modelo base sin ajuste conversacional (no chat-tuned) de 480 millones de parámetros totales, de los cuales aproximadamente 15 millones están activos por token. Emplea la misma arquitectura que `gdiamos/amx-moe256-20b`, pero ha sido preentrenado con 200.000 millones de tokens en lugar de 20.000 millones, multiplicando por diez el presupuesto de entrenamiento.

La relevancia del modelo reside en su combinación poco habitual de tres técnicas: mezcla de expertos con enrutamiento por bloques, difusión de bloques para la generación (desenmascarado iterativo de bloques de 64 tokens en 8 pasos) y un tokenizador propio de ScalarXLM con vocabulario de 16.384 entradas. Frente a su predecesor de 20B tokens, amplía la ventana de contexto de 2.048 a 16.384 tokens y eleva el `rope_base` de 10.000 a 500.000.

Es un modelo de investigación orientado a tareas de código y matemáticas, con resultados medidos en entropía cruzada sobre soluciones de referencia (no en pass@1, que según el autor es prácticamente nulo a este tamaño). No está pensado para uso conversacional directo, sino como base para pipelines de ajuste supervisado o para estudiar dinámicas de enrutamiento MoE con difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion por bloques con mixture-of-experts (block-diffusion MoE) |
| Parametros totales | 480M (aprox.) |
| Parametros activos | ~15M por token |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (no especificada) |
| Formato de pesos | safetensors (`block0.safetensors` y pesos del modelo) |

## Arquitectura y entrenamiento

El modelo consta de 6 capas con dimensión de modelo d=320 y una secuencia de mixers lin/swa/swa/lin/swa/lin (combinación de atención lineal y atención de ventana deslizante). Las capas 1, 2 y 4 contienen un MLP denso con activación ReLU² de dimensión 800. Las capas 0, 3 y 5 incorporan la mezcla de expertos: 256 expertos con proyección 320→640→320, enrutador de clave producto y 4 expertos por token (2 de ellos compartidos). El enrutamiento se calcula por bloque de 64 tokens a partir del bloque anterior (`route_lag` 1), con puntuaciones sigmoideas y sesgo de selección.

La generación es de tipo difusión por bloques: bloques de 64 tokens que se desenmascaran en 8 pasos, con readout atado (tied readout) y vocabulario de 16.384 tokens. El entrenamiento totalizó 1.017.253 pasos × 196.608 tokens por paso (3 GPUs × 4 × 16.384), sumando 200.000 millones de tokens, lo que equivale a unos 417 tokens por peso. Se usó un esquema warmup-stable-decay con LR pico de 2,771e-3, warmup del 1% y decaimiento lineal hasta el 10% en el último 20%. Los datos se dividieron en dos fases: una de fundación de 160B tokens con ventanas de 8.192 tokens (web 13%, matemáticas 9%, QA de lectura 7,5%, code_cc 7%, web_syn 7%, code_syn 6%, papers 6%, más wiki, Stack, libros de texto y otros) y una fase de anneal de 40B tokens con ventanas de 16.384 tokens, reduciendo web al 2% y aumentando código y datos estilo SFT (code_ocr 12%, sft_code 9%, stem_sft 7%, code_syn 7%, sft_math 5%).

Un detalle crítico es el fichero `block0.safetensors`, que contiene el vector de estadística del bloque de ruta 0 con el que cada capa MoE (0, 3, 5) enruta los primeros 64 tokens. Este vector se calculó una sola vez a partir de los pesos iniciales y debe cargarse tal cual: recalcularlo con un forward BOS-only produce un vector casi ortogonal (coseno 0,005–0,09) y empeora la pérdida entre 0,2 y 0,3 nats en código. ScalarXLM a partir del commit 3db3bd5 lee el fichero; para empaquetar en el motor AMX se usa `export_b0file.py` del repo `karipulli/amx-moe256-200b-sft-v1`.

## Capacidades

- Generación de texto mediante difusión por bloques con desenmascarado iterativo de 64 tokens en 8 pasos.
- Razonamiento y generación de código (Python, C++ y otros), con foco en reparación de código (HumanEvalFix) y resolución de problemas (MBPP+).
- Matemáticas y datos de tipo STEM, reforzados en la fase de anneal con `sft_math` y `stem_sft`.
- Enrutamiento MoE condicionado por bloque con 256 expertos, lo que permite especialización por tipo de contenido.
- Contexto largo de 16.384 tokens, adecuado para ventanas de código o documentos extensos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa (modelo base sin ajuste conversacional).
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de difusión por bloques (no autoregresivo token a token), etiquetas think no mencionadas en la model card.

## Casos de uso

- Reparación automática de código: el modelo está entrenado específicamente sobre HumanEvalFix-py y HumanEvalFix-cpp, por lo que puede emplearse para corregir fragmentos de código defectuosos en pipelines de revisión, generando la corrección mediante desenmascarado del bloque afectado.
- Generación de parches en CI/CD: integrado en un flujo de integración continua, puede proponer correcciones a tests fallidos o a errores de compilación en C++ y Python, aprovechando su contexto de 16.384 tokens para incluir el fichero completo.
- Asistente de matemáticas y STEM en entornos educativos: la fase de anneal con `sft_math` y `stem_sft` lo hace adecuado para resolver problemas paso a paso en una herramienta de tutoría, siempre con verificación humana por su baja fiabilidad en pass@1.
- Base para ajuste supervisado (SFT): al ser un modelo base sin chat tuning, sirve como punto de partida para pipelines de SFT propios, como demuestra el repo `karipulli/amx-moe256-200b-sft-v1` del mismo autor.
- Investigación en arquitecturas MoE con difusión: permite estudiar el efecto del enrutamiento por bloques (`route_lag` 1) y del vector `block0` en la pérdida, comparando con la variante de 20B tokens.
- Procesamiento de documentos largos con ventanas de 16K: análisis de papers, libros de texto o ficheros de código extensos en una sola pasada, gracias a la ampliación de contexto respecto al modelo de 20B.
- Evaluación comparativa de tokenizadores: al mantener el tokenizador de ScalarXLM (vocab 16.384) respecto a `amx-moe256-20b`, facilita experimentos controlados sobre el efecto del presupuesto de entrenamiento.

## Benchmarks y rendimiento

Resultados de entropía cruzada sobre soluciones de referencia (nats por token enmascarado; 8 sorteos de máscara fijos por tarea; menor es mejor), publicados el 2026-12-07:

| Modelo | HumanEvalFix-py | HumanEvalFix-cpp | MBPP+ |
|---|---|---|---|
| **amx-moe256-200b** | **1,796** | **1,991** | **2,541** |
| amx-moe256-200b (block0 recalculado) | 2,061 | 2,193 | 2,735 |
| gdiamos/amx-moe256-20b | 3,013 | 2,889 | 3,532 |
| gdiamos/amx-moe256-20b-sft | 2,520 | 2,709 | 2,991 |

En el conjunto de validación de Sudnya (`sft-v1`), el modelo obtiene 2,689 en las 112 filas limpias, frente a 3,733 de `amx-moe256-20b` antes de cualquier SFT. El autor advierte que 22 de las 134 filas de validación aparecen literalmente en los datos de preentrenamiento, por lo que deben reportarse solo las filas limpias. El pass@1 en estos benchmarks de código es prácticamente nulo a este tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: con 480M parámetros totales, en fp16 requiere aproximadamente 1 GB de VRAM para los pesos; en cuantización de 8 bits, unos 0,5 GB; en 4 bits, unos 0,3 GB. El repo ocupa 1,9 GB, coherente con pesos en fp32 o fp16 más el fichero `block0`.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090. Para entrenamiento o ajuste se usaron 3 GPUs (modelo no especificado) con lotes de 4 × 16.384 tokens.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM para inferencia en fp16.
- Opciones de despliegue: el modelo requiere el motor ScalarXLM (commit 3db3bd5 o posterior) o el motor AMX con el empaquetado generado por `export_b0file.py`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Entropia HumanEvalFix-py |
|---|---|---|---|---|---|
| amx-moe256-200b | 480M | ~15M | 16.384 | other | 1,796 |
| gdiamos/amx-moe256-20b | 480M | ~15M | 2.048 | no disponible | 3,013 |
| gdiamos/amx-moe256-20b-sft | 480M | ~15M | 2.048 | no disponible | 2,520 |

La comparación directa con modelos de propósito general de tamaño similar (por ejemplo, familias densas de 0,5B parámetros) no está disponible en la información proporcionada, ya que los benchmarks publicados son de entropía cruzada sobre tareas de código y no son directamente comparables con métricas estándar como MMLU o pass@1.

## Limitaciones y advertencias

- Modelo base sin ajuste conversacional: no está pensado para diálogo directo; para ello debe usarse `karipulli/amx-moe256-200b-sft-v1`.
- Pass@1 prácticamente nulo en los benchmarks de código evaluados, según el propio autor; la utilidad práctica en generación de código requiere verificación o ajuste posterior.
- El vector `block0` debe cargarse desde `block0.safetensors`; recalcularlo degrada la pérdida entre 0,2 y 0,3 nats en código. Ignorar esto invalida los resultados.
- Contaminación de datos: 22 de las 134 filas del conjunto de validación de Sudnya aparecen literalmente en el preentrenamiento, por lo que las métricas deben reportarse solo sobre las 112 filas limpias.
- Licencia "other" sin texto especificado: no se confirma el uso comercial; es necesario contactar con el autor o revisar el repo para conocer las condiciones.
- Idiomas soportados no disponibles; el tokenizador ScalarXLM y la composición del dataset (mayoritariamente inglés técnico) sugieren un soporte limitado del castellano, aunque no se confirma.
- Riesgo de alucinación inherente a un modelo de 480M parámetros con ~15M activos, especialmente en tareas de razonamiento abierto.
- Dependencia de herramientas específicas (ScalarXLM, AMX): no hay soporte documentado en frameworks de inferencia estándar, lo que complica el despliegue en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karipulli/amx-moe256-200b
- Modelo predecesor: https://huggingface.co/gdiamos/amx-moe256-20b
- Variante con ajuste supervisado: https://huggingface.co/karipulli/amx-moe256-200b-sft-v1
- Motor ScalarXLM (commit 3db3bd5 o posterior): no disponible como enlace directo en la información proporcionada
- Script `amx/ref/m2r_export.py`: no disponible como enlace directo en la información proporcionada
- Script `export_b0file.py`: disponible en el repo `karipulli/amx-moe256-200b-sft-v1`
