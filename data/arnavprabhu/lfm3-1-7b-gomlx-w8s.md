# arnavprabhu/LFM3-1.7B-GoMLX-W8S

## Resumen

LFM3-1.7B-GoMLX-W8S es una cuantización de 8 bits en enteros con simetría por bloques del modelo LiquidAI/LFM3-1.7B, publicada por el desarrollador independiente arnavprabhu. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base de Liquid AI optimizada específicamente para Apple Silicon mediante el motor GoMLX, un fork de oMLX que implementa kernels Metal propios. El objetivo es preservar la fidelidad del modelo original reduciendo el peso en memoria y acelerando el procesamiento de prompts largos en chips de la serie M de Apple.

La innovación principal reside en el esquema de cuantización `gomlx_sym_block_int` con tamaño de bloque 128, sin sesgo ni offset de rango, combinado con una rotación de Walsh-Hadamard de 128 puntos fusionada en registro (FWHT-128) y recorte MSE por bloque. Según la model card, este enfoque alcanza un 99,3 % de coincidencia exacta con el modelo BF16 original en la predicción del siguiente token, frente al 97,3 % de la cuantización FP8 estándar de MLX, y procesa prompts de 4K tokens a 9.570 tok/s en un Apple M5 Pro, un 37 % más rápido que FP8.

El modelo está pensado para despliegue local en Macs con Apple Silicon (M1 a M6), con una huella de 2,01 GB y una licencia LFM 1.0 que impone restricciones de uso comercial. Es relevante para desarrolladores que necesitan ejecutar un modelo conversacional multilingüe de forma local con la máxima fidelidad posible respecto al original y con buen rendimiento en prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3 de Liquid AI; detalles completos no disponibles) |
| Parametros totales | 640.822.016 (según safetensors del repo de cuantización) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8S: enteros simétricos por bloques de 128 (`gomlx_sym_block_int`), con rotación FWHT-128 y recorte MSE por bloque; 8 bits de peso |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM 1.0 (lfm1.0, licencia "other") |
| Formato de pesos | safetensors (librería mlx, código personalizado) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un transformer de Liquid AI del que la información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización aplicado por GoMLX: se sustituye la representación FP8 por enteros simétricos por bloques de 128 elementos, sin sesgo ni término de rango, y se aplica una rotación Walsh-Hadamard de 128 puntos fusionada en registro (FWHT-128) junto con recorte MSE por bloque. Este esquema busca reducir el error de cuantización manteniendo el rendimiento en los kernels Metal de Apple.

La motivación técnica es específica de hardware: según la model card, los chips M5 carecen de instrucción tensorial nativa FP8×FP8, por lo que FP8/MXFP8 cae a dequantización BF16 con un techo de 30,5 TFLOPS en M5 Pro, mientras que los kernels INT8 de GoMLX alcanzan 51,0 TOPS. En M6, que sí incorpora FP8 nativo, GoMLX sigue manteniendo ventaja en precisión (99,3 % frente a 97,3 %) y en memoria. El modelo se distribuye con código personalizado (`custom_code`) y requiere el motor GoMLX para cargar los kernels específicos.

## Capacidades

- Generación de texto conversacional en 16 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Coincidencia de predicción del siguiente token del 99,3 % respecto al modelo BF16 original, lo que implica que conserva prácticamente intactas las capacidades del modelo base.
- Procesamiento rápido de prompts largos: 9.570 tok/s en prefill con contexto de 4K tokens en Apple M5 Pro.
- Generación a 112,1 tok/s en decode en Apple M5 Pro.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada (el tag `mlx-vlm` aparece en los metadatos, pero no se documenta capacidad multimodal).

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede gestionar diálogos multi-turno en el dispositivo con 2,01 GB de RAM unificada, dejando el resto libre para otras aplicaciones, gracias a su reducida huella y a la velocidad de decode de 112 tok/s.
- Procesamiento de documentos largos en local: con 9.570 tok/s de prefill en M5 Pro, un prompt de 4.000 tokens se digiere en aproximadamente 0,4 segundos, lo que lo hace adecuado para resumir o consultar documentos extensos sin enviar datos a la nube.
- Desarrollo de aplicaciones multilingües: al cubrir 16 idiomas, sirve para prototipar interfaces de chat o traducción asistida en mercados con requisitos de idioma diversos, ejecutando todo en el portátil del desarrollador.
- Servidor local compatible con OpenAI API: mediante `omlx serve` se expone una API compatible con OpenAI y una interfaz web, lo que permite integrar el modelo en herramientas existentes que ya consumen esa API sin cambios de código.
- Evaluación y comparación de esquemas de cuantización: investigadores pueden usar esta variante W8S como referencia de máxima fidelidad frente a W6S, Hybrid W6/W4 o FP8 estándar, todas publicadas por el mismo autor, para medir el impacto de la compresión en tareas concretas.
- Prototipado de agentes en Apple Silicon: la baja latencia de prefill y decode permite iterar rápidamente en flujos de razonamiento de varios pasos ejecutados localmente, siempre que se validen las capacidades de tool calling del modelo base.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse íntegramente en hardware local con Metal, es apto para casos donde los datos no pueden salir del dispositivo, como borradores de texto confidenciales o análisis internos.

## Benchmarks y rendimiento

Datos medidos en un Apple M5 Pro de 64 GB según la model card del autor:

| Modelo | Precisión (coincidencia exacta) | Prefill (tok/s) | Decode (tok/s) | Tamaño |
|---|---:|---:|---:|---:|
| Original BF16 | 100,0 % | 7.455 | 74,7 | 3,46 GB |
| MLX MXFP8 | 97,3 % | 6.992 | 112,7 | 2,04 GB |
| GoMLX W6S | 98,1 % | 8.727 | 129,3 | 1,65 GB |
| GoMLX W8S (este modelo) | 99,3 % | 9.570 | 112,1 | 2,01 GB |
| GoMLX Hybrid W6/W4 | 96,0 % | 9.079 | 146,2 | 1,39 GB |
| MLX Q4 | 94,0 % | 7.409 | 161,3 | 1,35 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 2,01 GB para los pesos en W8S; el consumo total dependerá del contexto y de la implementación.
- Hardware objetivo: Macs con Apple Silicon M1 a M6; los kernels Metal 4 NAX se activan automáticamente en M5 y M6.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada, dado el reducido tamaño de los pesos.
- Despliegue: requiere el motor GoMLX (fork de oMLX), que se instala compilando desde el repositorio con `make install` y necesita el Metal Toolchain de Xcode para los kernels nativos de M5. Se arranca con `omlx serve --model-dir`, que expone una API compatible con OpenAI y una interfaz web.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible, al depender de kernels Metal personalizados y de la librería mlx.
- Rendimiento medido en M5 Pro: 9.570 tok/s en prefill (prompt de 4K) y 112,1 tok/s en decode. No se proporcionan cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión vs BF16 | Tamaño | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| GoMLX W8S (este) | 640,8 M (repo) | no disponible | 99,3 % | 2,01 GB | LFM 1.0 | Hugging Face, requiere GoMLX |
| GoMLX W6S | mismo base | no disponible | 98,1 % | 1,65 GB | LFM 1.0 | Hugging Face, requiere GoMLX |
| GoMLX Hybrid W6/W4 | mismo base | no disponible | 96,0 % | 1,39 GB | LFM 1.0 | Hugging Face, requiere GoMLX |
| MLX MXFP8 | mismo base | no disponible | 97,3 % | 2,04 GB | LFM 1.0 | Hugging Face, MLX estándar |
| MLX Q4 | mismo base | no disponible | 94,0 % | 1,35 GB | LFM 1.0 | Hugging Face, MLX estándar |

## Limitaciones y advertencias

- La licencia LFM 1.0 impone restricciones de uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en producción.
- El modelo depende de un motor externo (GoMLX) y de kernels Metal personalizados; no funciona con los runners estándar de MLX, llama.cpp u Ollama, lo que limita la portabilidad fuera de macOS con Apple Silicon.
- La compatibilidad está acotada a chips M1 a M6; en M5 el rendimiento depende de los kernels INT8 NAX y en M6 de la ruta FP8 nativa, con comportamientos distintos según la generación.
- La precisión del 99,3 % se mide como coincidencia exacta del siguiente token, no como rendimiento en tareas completas; puede haber degradación acumulada en generaciones largas o en tareas de razonamiento complejo.
- Riesgo de alucinación inherente al modelo base LFM3-1.7B, agravado por su reducido tamaño; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- El repositorio tiene 81 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de una publicación reciente y poco validada por la comunidad.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no deben asumirse en producción sin verificación previa.
- El número de parámetros reportado por safetensors (640,8 M) no coincide con la denominación "1.7B" del modelo base; conviene verificar la correspondencia exacta de pesos antes de confiar en la nomenclatura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Fork oMLX upstream: https://github.com/jundot/omlx
- Variante W6S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S
- Variante Hybrid W6/W4: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4
- Licencia: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S/blob/main/LICENSE
