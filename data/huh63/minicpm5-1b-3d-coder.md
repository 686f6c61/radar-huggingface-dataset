# hUh63/MiniCPM5-1B-3D-Coder

## Resumen

MiniCPM5-1B-3D-Coder es un modelo de lenguaje de 1.080.632.832 parámetros (1,08 B) especializado en generación de código Three.js y activos 3D. Lo publica el usuario hUh63 en Hugging Face y parte del checkpoint destilado multi-profesor `XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled`, que a su vez deriva de `openbmb/MiniCPM5-1B`. Su tarea concreta es convertir una petición en lenguaje natural de una línea en una página HTML autónoma con Three.js que renderiza un activo low-poly y lo exporta como archivo GLB válido, listo para Godot, Blender o Unity.

El modelo es relevante porque cubre un nicho muy específico —generación de activos 3D procedimentales mediante código— con un tamaño lo suficientemente pequeño para ejecutarse en un portátil: el GGUF mixto de 4,799 bpw ocupa 653,3 MB y el checkpoint bf16 fusionado unos 2,16 GB. Todo el proceso de entrenamiento, conversión y cuantización se realizó únicamente en CPU (un runner de 24 núcleos y 48 GiB con `torch.cuda.is_available() == False`), lo que lo convierte en un caso poco habitual de fine-tuning completo sin GPU.

La arquitectura es un transformer `LlamaForCausalLM` de 24 capas con atención GQA y una ventana de contexto de 131.072 tokens. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM`, 24 capas, hidden size 1536, atención GQA (16 cabezas query / 2 KV, head dim 128), MLP con tamaño intermedio 4608 |
| Parametros totales | 1.080.632.832 (1,08 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (RoPE theta 5e6) |
| Tipos de cuantizacion | GGUF con cuantización mixta por tensor (4,799 bpw); pesos bf16 fusionados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sharded), GGUF |
| Vocabulario | 130.560 tokens |
| Tokens EOS | `</s>` (id 1) y `<|im_end|>` (id 130073) |
| Plantilla de chat | `<|im_start|>role\n…<|im_end|>\n`, con soporte de `reasoning_content` / `enable_thinking` |
| Tamano del repo | 5,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de la familia Llama, con 24 capas, dimensión oculta 1536, atención con consultas agrupadas (GQA) de 16 cabezas de consulta y 2 de clave/valor, y MLP de tamaño intermedio 4608. El tokenizador y la plantilla de chat son los del modelo base, sin cambios. La plantilla admite etiquetas think mediante `enable_thinking` y el campo `reasoning_content`; es imprescindible pasar ambos identificadores EOS en la generación para que el modelo se detenga al final del primer turno.

Los datos de entrenamiento se midieron con el tokenizador base: 13.119 filas brutas de cuatro datasets públicos quedaron en 8.594 filas y 56.948.446 tokens tras filtrar por longitud (límite de 12.288 tokens para el asistente en datos 3D y 8.192 en código). La composición por tokens es 49,4% de `ccore/ThreeJS-3D-GLB-Assets`, 30,2% de `ccore/ThreeJS-3D-Scenes-v2`, 18,9% de `Jackrong/…Competitive-Coding-Distill` y 1,4% de `AJ-Gonzalez/deepseek-4.1-1214-250x-plus-sec`, es decir, una proporción 79,6 : 18,9 : 1,4 entre 3D, código y trayectorias. Solo el tramo del asistente contribuye a la pérdida; los tokens de prompt se enmascaran a `-100`. El conjunto de evaluación retenido tiene 510 filas (404 GLB y 106 Scenes) de los splits de validación oficiales de los dos datasets 3D.

El procedimiento consta de tres fases ejecutadas en CPU con pesos bf16 y longitud de secuencia 512. Primero, SFT con LoRA (r=32, α=64, dropout 0,05) sobre las siete proyecciones lineales, con 22.413.312 parámetros entrenables, lr 1e-4, AdamW con weight_decay 0,01 y recorte de gradiente a norma 1,0; se usó muestreo de ventanas en streaming con lote efectivo de 24 ventanas (3 procesos × 2 secuencias × 4 pasos de acumulación) y se ejecutaron 393 pasos de optimizador (4.829.184 tokens) en 233 minutos, con pérdida de 1,1335 a 1,0912 y NLL retenido monitorizado de 1,2888 a 1,1092 en el paso 324. Después, DPO sobre el LoRA de SFT (β=0,1, lr 5e-6, máximo 2 épocas, 96 pasos, 867 s) con 48 pares de preferencia generados y puntuados por un verificador GLB en Chromium headless; la pérdida pasó de 0,6771 a 0,0 y el margen de recompensa implícito de 0,0324 a 11,4735. Finalmente se fusionó el adaptador seleccionado en la base bf16 y se guardó en safetensors fragmentados. En la medición retenida a nivel de token sobre 32 ventanas fijas, la NLL bajó de 1,33775 a 1,20740 (−9,74%) respecto a la base.

## Capacidades

- Generación de código Three.js: produce páginas HTML autónomas y legibles con un botón `Export GLB` que descarga un glTF binario válido.
- Generación de activos 3D low-poly mediante código, con exportación verificada en Chromium headless durante el entrenamiento.
- Generación de escenas 3D (dataset ThreeJS-3D-Scenes-v2), no solo activos individuales.
- Generación de código competitivo, gracias al 18,9% de tokens de código en el entrenamiento.
- Modo de razonamiento opcional con etiquetas think, controlable mediante `enable_thinking` y `reasoning_content`.
- Conversación multi-turno con la plantilla de chat del modelo base.
- Capacidad multilingüe limitada a inglés y chino.
- No dispone de soporte declarado de tool calling, function calling, visión ni audio.

## Casos de uso

- Generación de activos 3D para prototipado rápido: el desarrollador pide por texto un activo low-poly y el modelo devuelve una página HTML con Three.js que lo renderiza y permite exportarlo como GLB para importarlo en Godot, Blender o Unity.
- Integración en pipelines de contenido de videojuegos: el GLB exportado puede alimentar la importación automática de assets en un motor, reduciendo el tiempo de creación de props y decorados.
- Generación de escenas 3D completas: con los datos de ThreeJS-3D-Scenes-v2, el modelo puede producir código que componga varios activos en una escena, útil para maquetas o entornos de prueba.
- Asistente de código Three.js en el editor: el modelo puede completar o reescribir páginas de visualización 3D en una herramienta interna, dado que su salida es código editable y no una malla opaca.
- Evaluación y benchmarking de modelos pequeños: con 1,08 B de parámetros y entrenamiento en CPU, sirve como referencia reproducible para estudiar SFT con LoRA, DPO y cuantización mixta en entornos sin GPU.
- Despliegue en portátil o en el borde: el GGUF de 653,3 MB permite ejecutar el modelo en un portátil sin GPU dedicada para tareas de generación de código 3D bajo demanda.
- Generación de ejercicios de código competitivo: el 18,9% de tokens de código competitivo permite usarlo como generador de problemas o soluciones en ese dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas internas de entrenamiento y evaluación retenida:

| Metrica | Base | SFT | SFT + DPO |
|---|---|---|---|
| NLL retenida a nivel de token (32 ventanas fijas) | 1,33775 | 1,23144 | 1,20740 |
| Variacion respecto a la base | — | −7,95% | −9,74% |
| Perdida de entrenamiento SFT | — | 1,1335 → 1,0912 | — |
| NLL retenida monitorizada (4 ventanas) | — | 1,2888 → 1,1092 (paso 324) | — |

En DPO, la pérdida pasó de 0,6771 a 0,0 y el margen de recompensa implícito de 0,0324 a 11,4735 en 96 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bf16 fusionado ocupa unos 2,16 GB, por lo que la inferencia en bf16 requiere aproximadamente 2,5–3 GB de VRAM contando caché KV y overhead. El GGUF mixto de 4,799 bpw ocupa 653,3 MB y puede ejecutarse en CPU con unos 1–1,5 GB de RAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bf16 (por ejemplo, RTX 3050, RTX 4060, RTX 4090, A100, H100). Para el GGUF, CPU es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 4 GB de VRAM en bf16, y en CPU pura con el GGUF.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama para el GGUF, y TGI por compatibilidad declarada con text-generation-inference. El repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible. El modelo se entrenó en CPU con secuencia 512, pero no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-3D-Coder | 1,08 B | 131.072 | Three.js / GLB / activos 3D low-poly | apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-1B | no disponible | no disponible | propósito general | no disponible | Hugging Face |
| XiaoDev/MiniCPM5-1B-…-AtriaDawn-Distilled | no disponible | no disponible | destilación multi-profesor | no disponible | Hugging Face |

El modelo base `openbmb/MiniCPM5-1B` y el checkpoint destilado intermedio son las referencias naturales, pero no se dispone de datos de parámetros, contexto ni benchmarks de esos modelos en la información proporcionada. No se han identificado otros modelos comparables de generación de activos 3D mediante código en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación en código Three.js y en la estructura del GLB exportado; el propio autor verificó las salidas con Chromium headless, lo que sugiere que la validez del GLB no está garantizada sin comprobación externa.
- Es imprescindible pasar ambos identificadores EOS (`</s>` y `<|im_end|>`) en la generación; de lo contrario, el modelo no se detiene al final del primer turno.
- El entrenamiento SFT se detuvo por límite de tiempo (393 pasos, 233 minutos) y el DPO usó solo 48 pares de preferencia, por lo que el ajuste puede ser limitado.
- La cuantización GGUF mixta por tensor puede introducir degradación adicional respecto al checkpoint bf16; no se publican métricas de calidad tras cuantizar.
- El modelo no declara soporte de tool calling, visión ni audio, lo que restringe su uso a generación de texto y código.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento tienen sus propias condiciones que conviene revisar antes de producción.
- El tamaño del repo (5,0 GB) incluye múltiples artefactos (safetensors, GGUF); conviene seleccionar solo el archivo necesario para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-3D-Coder
- Modelo base destilado: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Dataset `ccore/ThreeJS-3D-GLB-Assets`: https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets
- Dataset `ccore/ThreeJS-3D-Scenes-v2`: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
- Dataset `Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill`: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset `AJ-Gonzalez/deepseek-4.1-1214-250x-plus-sec`: https://huggingface.co/datasets/AJ-Gonzalez/deepseek-4.1-1214-250x-plus-sec
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-1B
