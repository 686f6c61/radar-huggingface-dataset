# ColdTensor/Inkling-2-Small-TensorFold-1M

## Resumen

Inkling-2-Small TensorFold 1M Kit es un paquete de optimizacion de inferencia publicado por ColdTensor sobre el checkpoint cuantizado `Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw`, un modelo de lenguaje multimodal (image-text-to-text) de arquitectura MoE desarrollado originalmente por Mia-AiLab. No se trata de un modelo nuevo entrenado desde cero, sino de una serie de 30 parches lossless (bit-exactos, 0-ULP) aplicados sobre el motor de inferencia TensorFold para exprimir al maximo el hardware Blackwell de NVIDIA.

El objetivo concreto del kit es escalar la ventana de contexto de 128K a 1.048.576 tokens (8x), multiplicar por 4 la concurrencia (de 1 a 4 streams simultaneos) y ampliar la cache KV caliente de 128K a 1,05M en GPU mas 5,59M en una cache L2 en RAM de host de 48 GiB, todo ello sin anadir VRAM adicional sobre la configuracion base de 128K. Ademas, incorpora streaming de pesos de vision por PCIe Gen5 y graficos CUDA para las colas de muestreo.

Es relevante ahora porque demuestra que es posible servir contexto de un millon de tokens con vision sobre dos GPU de consumo profesional (RTX PRO 6000 Blackwell de 96 GiB) manteniendo recall exacto en pruebas needle-in-a-haystack (30/30 de 32K a 1.000.924 tokens). El repositorio en Hugging Face esta vacio (0.0 GB): solo contiene parches, scripts de arranque y verificadores; los pesos deben descargarse por separado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) sobre motor TensorFold |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) en este kit; 128K en la configuracion stock |
| Tipos de cuantizacion | EXL3 2.35 bpw para pesos del modelo; Q8 para capas densas y head; INT4 para KV cache; Q4 para el drafter especulativo DSpark |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (checkpoint base de 177,33 GB, descargado aparte) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal de Mia-AiLab con capacidad de vision (ViT) y pipeline image-text-to-text. ColdTensor no reentrena ni modifica los pesos: todos los parches son bit-exactos (0-ULP) sobre el checkpoint EXL3 2.35bpw con capas densas y head en Q8 y KV cache en INT4. Los parches se aplican sobre el motor TensorFold (base `ajensenwaud/TensorFold` commit `29b5f9385c29`, parches `0001`-`0092`, mas los 30 nuevos `0093`-`0122`), escrito en Zig 0.17 y compilado con CUDA 13.2+ para `sm_120`.

Las innovaciones tecnicas del kit incluyen: (1) liberacion de 3,9 GiB de VRAM en GPU0 moviendo embeddings, pesos del ViT y snapshots de prompt-cache a DDR5 fijada en host, con scratch MXFP8 compacto y pool de drafter especulativo acotado; (2) refcounting copy-on-write del KV global, cache L2 en RAM de host de 48 GiB por chunks (5,59M tokens calientes sobre PCIe Gen5) y streaming de vision por PCIe a GDDR7 con doble buffer; (3) colas de muestreo dentro de graficos CUDA para greedy, T=1.0 sin filtro, top_k<=64, top_p, min_p y lotes mixtos; (4) IPC P2P directo por PCIe Gen5 y prefetch de L2 de 128 MiB en Blackwell. Tambien calibra curvas de coste de verificacion especulativa sobre trazas reales de `sm_120`.

## Capacidades

- Generacion de texto y razonamiento en ingles con contexto ultralargo (hasta 1.048.576 tokens).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con streaming de pesos de vision por PCIe.
- Decodificacion especulativa mediante drafter DSpark Q4 integrado en el checkpoint base.
- Atencion a multiples streams concurrentes (4 simultaneos) con cache KV copy-on-write.
- Recall exacto en tareas de aguja en pajar (needle-in-a-haystack) verificado de 32K a 1.000.924 tokens (30/30).
- Muestreo configurable: greedy, T=1.0 estocastico, top_k, top_p, min_p y lotes mixtos, todos dentro de graficos CUDA.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Analisis de documentos extensos: el modelo puede ingerir hasta 1M tokens en una sola pasada, lo que permite procesar libros completos, expedientes o bases de codigo sin fragmentacion, gracias a la ventana de 1.048.576 tokens y al recall exacto verificado en NIAH.
- Busqueda y recuperacion sobre corpus masivos: con 5,59M tokens de cache KV caliente en RAM de host, las sesiones repetidas sobre el mismo corpus evitan re-prefill, adecuado para asistentes de documentacion tecnica con consultas iterativas.
- Atencion multimodal sobre imagenes de alta resolucion: el streaming de vision por PCIe Gen5 reduce el TTFT en frio de 2000x2000 de 4,714 s a 0,628 s sin VRAM adicional, util para inspeccion de documentos escaneados o analisis de imagenes medicas o industriales.
- Servicio multiinquilino ligero: los 4 streams concurrentes con cache KV copy-on-write permiten atender a varios usuarios sobre el mismo contexto base sin duplicar memoria, apropiado para prototipos de atencion al cliente o asistentes internos.
- Evaluacion de modelos de contexto largo: el verificador `bench/verify_gold.py` y los checksums permiten reproducir pruebas de determinismo, vision y NIAH, util para investigadores que validan tecnicas de extension de contexto.
- Investigacion en inferencia eficiente: los 30 parches documentados (refcounting, graficos CUDA, prefetch de L2 Blackwell) sirven como referencia para ingenieros que optimizan motores de serving sobre `sm_120`.
- Prototipado de pipelines RAG con contexto masivo: la combinacion de contexto de 1M y cache L2 en host permite concatenar muchos fragmentos recuperados sin truncar, reduciendo la perdida de informacion en la fase de generacion.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una maquina con 2x RTX PRO 6000 Blackwell (96 GiB cada una), Ryzen 9 9950X y 128 GiB DDR5:

| Metrica | Stock (4 dic) | Kit 1M | Mejora |
|---|---|---|---|
| Contexto maximo | 128K | 1.048.576 | 8x |
| Streams concurrentes | 1 | 4 | 4x |
| Capacidad KV caliente | 128K (solo GPU) | 1,05M GPU L1 + 5,59M host L2 | 52x |
| Decode T=1.0 (tok/s) | 113,1 | 152,9 | +35,2% |
| Prefill en frio (tok/s) | 5.494-6.069 | 6.515-7.229 | +18,6% a +20,4% |
| TTFT vision 2000x2000 (s) | 4,714 | 0,628 | 7,5x mas rapido |
| Recall NIAH (32K-1.000.924) | no disponible | 30/30 exacto | no disponible |
| Prefill en frio a 1M (s) | no disponible | 317,3 (3.154 tok/s) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el kit esta disenado para 2x RTX PRO 6000 Blackwell de 96 GiB (97.248 MiB por GPU). En arranque usa 95.851 MiB en GPU0 y 95.598 MiB en GPU1; en estado estacionario con 160 grafos, 96.669 MiB y 96.420 MiB respectivamente.
- RAM de host: 55 GiB usados de 121 GiB utiles con 4,15M tokens en L2 caliente; se recomiendan 128 GiB DDR5.
- GPU recomendadas: exclusivamente RTX PRO 6000 Blackwell (`sm_120`, 96 GiB GDDR7). No se probaron GPU mas pequenas ni hosts de 64 GiB.
- Cabe en consumer GPU: no disponible; el modelo base pesa 177,33 GB en safetensors y el kit requiere dos GPU de 96 GiB.
- Despliegue: motor TensorFold compilado para `sm_120` con CUDA 13.2+, lanzador `start-2xpro6000.sh`, verificador `bench/verify_gold.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 152,9 tok/s a T=1.0; prefill en frio 6.515-7.229 tok/s; prefill a 1M de 317,3 s (3.154 tok/s); pausas de swap L2 de 4,0-6,6 s en consultas consecutivas cerca del techo de 1.050.624 tokens del pool GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small TensorFold 1M (este kit) | no disponible (MoE) | 1.048.576 | EXL3 2.35 bpw + Q8 + INT4 KV | Apache 2.0 | Repo de parches en HF; pesos aparte |
| Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw (base) | no disponible (MoE) | 128K (stock) | EXL3 2.35 bpw | Apache 2.0 | Checkpoint completo en HF |
| Motor TensorFold base (sin parches 0093-0122) | no disponible | 128K | segun checkpoint | no disponible | Repo de codigo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El repositorio de Hugging Face esta vacio (0.0 GB): solo contiene parches y scripts, no pesos. Requiere descargar el checkpoint base de 177,33 GB por separado.
- Hardware muy restrictivo: solo probado en 2x RTX PRO 6000 Blackwell; no se validaron GPU mas pequenas ni hosts de 64 GiB.
- Prefill en frio a 1M tarda 317,3 s y puede llevar una tarjeta Max-Q de 300 W a 86-88 C sin buena ventilacion del chasis.
- Cerca del techo de 1.050.624 tokens del pool GPU, consultas consecutivas que asignan paginas nuevas pueden provocar pausas de swap L2 de 4,0-6,6 s.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero los pesos base y el motor TensorFold tienen sus propias condiciones que deben verificarse.
- El kit es una optimizacion de inferencia, no un modelo nuevo: las capacidades cognitivas son las del checkpoint Inkling-2-Small base.
- Todos los datos de rendimiento provienen de una unica maquina y no han sido replicados de forma independiente.

## Enlaces

- Repositorio del kit: https://huggingface.co/ColdTensor/Inkling-2-Small-TensorFold-1M
- Modelo base: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw
- Motor TensorFold: https://github.com/ajensenwaud/TensorFold (referencia de commit `29b5f9385c29` en la model card)
- Licencia del modelo base: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw
