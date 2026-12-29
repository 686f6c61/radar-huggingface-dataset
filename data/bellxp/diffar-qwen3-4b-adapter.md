# BellXP/DiffAR-Qwen3-4B-Adapter

## Resumen

DiffAR-Qwen3-4B-Adapter es un adaptador de tipo bloque-difusión desarrollado por BellXP que convierte el modelo Qwen/Qwen3-4B en un modelo de difusión por bloques de 31/5 capas activas con factor de stride S=16. El adaptador se publica en formato safetensors con un tamaño de 615,51 MiB en bf16 e incluye una cabeza opcional de refresco basada en variación total (TV) de 1,48 MiB que se descubre automáticamente. El modelo base Qwen3-4B permanece congelado.

Su relevancia radica en que permite reducir el número de capas evaluadas por token de forma adaptativa sin degradar la calidad respecto a un decoder autorregresivo clásico (Clean-AR). En modo de razonamiento estándar, el modelo alcanza una paridad matemática casi exacta en MATH-500 (69,80 %) con 9,75 capas por token frente a las 36,00 del Clean-AR, y acelera la decodificación hasta 2,71× en configuraciones de alta concurrencia (B=16, Lp=8192, Lr=2048) sobre vLLM 0.21.0.

La arquitectura subyacente combina el transformer de Qwen3-4B con un esquema de difusión por bloques y decodificación adaptativa, fruto de un entrenamiento con datos on-policy y fineweb-edu. Se distribuye bajo licencia Apache 2.0 y está orientado a despliegues en producción con vLLM que busquen reducir latencia sin sacrificar precisión, con soporte para modo pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusion por bloques (block-diffusion), retrofit sobre Qwen3-4B |
| Parametros totales | No disponible (adaptador de 615,51 MiB en bf16; modelo base Qwen3-4B) |
| Parametros activos | No disponible (31/5 capas activas con stride S=16, no es MoE) |
| Longitud de contexto | Hasta 10240 tokens (max-model-len en servidor vLLM) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffar) |

## Arquitectura y entrenamiento

El modelo aplica un mecanismo de difusión por bloques sobre Qwen3-4B congelado. En lugar de evaluar las 36 capas por token de un decoder autorregresivo estándar, DiffAR agrupa las capas en bloques y utiliza un stride configurable (S=16 en la configuración 31/5), evaluando en promedio entre 6,94 y 12,75 capas por token según la política adaptativa. El adaptador se entrena para preservar exactamente el comportamiento del modelo Clean-AR (paridad con deriva 0,0) y se complementa con una cabeza TV opcional que decide dinámicamente cuándo refrescar activaciones.

El entrenamiento se realizó sobre dos conjuntos de datos: BellXP/DiffAR-Qwen3-4B-OnPolicy-DualMode, de generación on-policy en doble modo (con y sin razonamiento), y HuggingFaceFW/fineweb-edu como corpus de preentrenamiento. No se documenta el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es la combinación de difusión por bloques con un head de variación total que permite modos adaptativos (`refresh_head`, `age_entropy`, `off`) controlados mediante el parámetro τ, con cinco presets predefinidos (`max-speed`, `fast`, `balanced`, `quality`, `zero-head`).

## Capacidades

- Generacion de texto autoregresiva con aceleracion por difusion de bloques y stride adaptativo.
- Razonamiento en modo thinking (etiquetas think) con hasta 4096 tokens de presupuesto de pensamiento.
- Generacion de codigo: entrenado y evaluado en HumanEval con resultados competitivos en modo estandar y de razonamiento.
- Resolucion de problemas matematicos: evaluado en GSM8K y MATH-500 con paridad frente al modelo autorregresivo original.
- Inferencia adaptativa: seleccion de politica (fixed stride 1/4/8/16, `age_entropy`, `refresh_head`) mediante presets y umbral τ.
- Soporte de servidor OpenAI-compatible a traves de vLLM 0.21.0 con plugin `diffar_vllm`.
- Capacidad bilingue de razonamiento dual-mode (activado/desactivado) mediante `enable_thinking` en la plantilla de chat de Qwen3.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con ventana de contexto de hasta 10240 tokens, usando el preset `balanced` para equilibrar calidad de respuesta y coste de inferencia.
- Generacion de codigo en produccion: integracion en pipelines CI/CD que requieran latencia reducida; el preset `fast` acelera la decodificacion hasta 2,4× con perdida minima en HumanEval (68,90 % frente a 82,32 % del stride 1).
- Razonamiento matematico en entornos de alta concurrencia: despliegues con B=16 o B=64 donde `quality` (τ=0,125) mantiene el 69,80 % en MATH-500 con 9,75 capas por token y 2,35× de speedup end-to-end.
- Evaluacion de agentes multi-paso: el modo `thinking @ 4096` permite cadenas internas de razonamiento con hasta 4096 tokens, util para planificacion y seleccion de herramientas.
- Servicios de inferencia con presupuesto de VRAM limitado: al no modificar el modelo base y anadir solo 615 MiB de adaptador, se puede desplegar sobre una unica GPU con el checkpoint Qwen3-4B original.
- Investigacion sobre eficiencia en transformers: el adaptador sirve como banco de pruebas para estudiar politicas de salto de capas (stride fijo, entropia, TV) manteniendo un baseline autorregresivo de referencia.
- Benchmarking de sistemas de inferencia: los presets permiten comparar polizas en un mismo hardware con vLLM 0.21.0 y medir el impacto de la difusion por bloques en throughput y latencia.

## Benchmarks y rendimiento

Modo estandar (`no_thinking`):

| Politica | HumanEval (%) | GSM8K (%) | MATH-500 (%) | Capas medias/tok |
|---|---:|---:|---:|---:|
| Clean-AR (36 capas) | 81,10 | 90,67 | 68,20 | 36,00 |
| Stride fijo k=1 | 82,32 | 90,07 | 70,00 | 36,00 |
| Stride fijo k=4 | 72,56 | 89,84 | 66,60 | 12,75 |
| Stride fijo k=8 | 62,20 | 86,66 | 62,60 | 8,88 |
| Stride fijo k=16 (`max-speed`) | 42,68 | 79,98 | 49,60 | 6,94 |
| `age_entropy` τ=0,125 (`zero-head`) | 78,05 | 89,76 | 68,80 | 10,55 |
| TV Head τ=0,3 (`fast`) | 68,90 | 86,43 | 60,60 | 7,95 |
| TV Head τ=0,2 (`balanced`) | 68,90 | 88,32 | 65,40 | 8,71 |
| TV Head τ=0,125 (`quality`) | 75,00 | 89,99 | 69,80 | 9,75 |

Modo razonamiento (`thinking @ 4096`):

| Politica | HumanEval (%) | GSM8K (%) | MATH-500 (%) | Capas medias/tok |
|---|---:|---:|---:|---:|
| Clean-AR (36 capas) | 70,73 | 87,11 | 54,80 | 36,00 |
| Stride fijo k=1 | 70,73 | 87,49 | 55,80 | 36,00 |
| Stride fijo k=4 | 62,20 | 85,82 | 53,20 | 12,75 |
| Stride fijo k=8 | 50,61 | 83,32 | 46,40 | 8,88 |
| Stride fijo k=16 (`max-speed`) | 29,88 | 77,33 | 34,20 | 6,94 |
| `age_entropy` τ=0,125 (`zero-head`) | 65,24 | 87,64 | 54,40 | 12,34 |
| TV Head τ=0,3 (`fast`) | 54,88 | 84,46 | 47,40 | 8,21 |
| TV Head τ=0,2 (`balanced`) | 61,59 | 84,38 | 53,20 | 9,29 |
| TV Head τ=0,125 (`quality`) | 62,20 | 86,20 | 56,00 | 10,86 |

Aceleracion en vLLM 0.21.0 (GPU unica):

| Configuracion (B, Lp, Lr) | AR Dec (tok/s) | Stride 16 Dec (×) | Stride 16 E2E (×) | Stride 8 Dec (×) | Stride 8 E2E (×) | Stride 4 Dec (×) | Stride 4 E2E (×) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B=1, Lp=4096, Lr=2048 | 275,7 | 2,41× | 2,38× | 1,96× | 1,94× | 1,55× | 1,54× |
| B=16, Lp=4096, Lr=2048 | 2540,6 | 2,39× | 2,16× | 1,99× | 1,85× | 1,49× | 1,43× |
| B=64, Lp=4096, Lr=2048 | 4236,5 | 2,03× | 1,80× | no disponible | no disponible | no disponible | no disponible |

El pico global reportado es de 2,71× en decodificacion y 2,25× end-to-end en B=16, Lp=8192, Lr=2048.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 615,51 MiB en bf16 y la cabeza TV 1,48 MiB, sobre el checkpoint Qwen3-4B base.
- GPU recomendadas: los datos de rendimiento se obtuvieron en una GPU unica con vLLM 0.21.0, sin especificar modelo (no disponible).
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado exige vLLM 0.21.0 con `--enforce-eager` y `--max-model-len 10240`.
- Opciones de despliegue: vLLM 0.21.0 con el plugin `diffar_vllm` (comando `diffar-serve` o `vllm serve` con `VLLM_PLUGINS=diffar`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Throughput estimado: 275,7 tok/s en decodificacion AR con B=1, hasta 4236,5 tok/s con B=64 (Lp=4096, Lr=2048); multiplicadores segun stride y preset en la tabla de benchmarks.
- Latencia: no se reportan valores absolutos de latencia, solo ratios de speedup end-to-end y de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DiffAR-Qwen3-4B-Adapter | Base 4B + 615,51 MiB adaptador | Hasta 10240 | Apache 2.0 | Difusion por bloques sobre Qwen3-4B |
| Qwen/Qwen3-4B (base) | 4B | No disponible en la ficha | Apache 2.0 | Transformer autorregresivo |
| Clean-AR sobre Qwen3-4B | 4B | 10240 | Apache 2.0 | Baseline autoregresivo de 36 capas por token |

No se dispone de datos de benchmarks de Qwen3-4B base sin adaptador ni de otros modelos de difusion de similares caracteristicas en la informacion proporcionada, por lo que la comparativa de rendimiento frente a alternativas externas queda como no disponible. Los unicos datos comparativos disponibles son los de DiffAR frente a Clean-AR sobre el mismo base, recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- Solo se declara el ingles como idioma soportado; no hay datos sobre otros idiomas.
- No se han publicado evaluaciones de sesgos, toxicidad ni alucinacion especificas para este adaptador.
- El adaptador requiere vLLM 0.21.0 con el plugin `diffar` instalado desde el repositorio de GitHub (`git+https://github.com/BellXP/DiffAR.git@v1.2`); no es compatible con instalaciones estandar de vLLM ni con otros motores de inferencia sin soporte documentado.
- Las aceleraciones reportadas dependen de configuraciones especificas (B, Lp, Lr) que exigen desactivar prefijo caching, chunked prefill y cascade attention, lo que limita su uso en escenarios con altas tasas de reutilizacion de contexto.
- Las politicas agresivas (`max-speed` con stride k=16) degradan gravemente la calidad en HumanEval (42,68 % frente a 81,10 % del Clean-AR) y MATH-500 (49,60 %); no se recomiendan en tareas sensibles a precision.
- El modo `thinking @ 4096` eleva el coste computacional y reduce las ganancias de speedup; en HumanEval baja a 70,73 % incluso en Clean-AR.
- La licencia Apache 2.0 permite uso comercial, pero se debe heredar el cumplimiento de la licencia de Qwen/Qwen3-4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el arXiv ID referenciado (2612.30417) no ha podido ser verificado como publicado en la informacion disponible.
- El tamano de contexto maximo por defecto (10240 tokens) es inferior al contexto nativo de Qwen3-4B, por lo que secuencias mas largas requieren reconfiguracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BellXP/DiffAR-Qwen3-4B-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- arXiv: https://arxiv.org/abs/2612.30417
- GitHub: https://github.com/BellXP/DiffAR
- Informe tecnico: https://github.com/BellXP/DiffAR/blob/v1.2/docs/qwen3_retrofit_31_5.md
- Dataset de entrenamiento: https://huggingface.co/datasets/BellXP/DiffAR-Qwen3-4B-OnPolicy-DualMode
- Coleccion: https://huggingface.co/collections/BellXP/diffar-6b28a4a224f388f487232ed1
