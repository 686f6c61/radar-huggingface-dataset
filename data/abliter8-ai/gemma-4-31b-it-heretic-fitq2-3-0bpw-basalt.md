# abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT

## Resumen

Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT es un paquete de pesos cuantizados en formato nativo FITQ 2.0 (`.basalt`) derivado de `abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw`, un ajuste "heretic" (sin rechazo) del modelo instructivo Gemma-4-31B-it de Google. Lo publica abliter8-ai el 25 de diciembre de 2026 y su proposito es permitir la ejecucion de un modelo de 31.000 millones de parametros en una unica GPU de 16 GB de consumo (por ejemplo, una RTX 5070 Ti) con decodificacion especulativa activada.

El paquete ocupa 15,41 GB e incluye 411 matrices FITQ 2.0 nativas, un drafter asistente de 4 capas en F8_E4M3 y los embeddings anfitrion mapeados en BF16. Requiere la libreria de inferencia Basalt, que no es la habitual en el ecosistema (transformers, llama.cpp, vLLM). Su relevancia ahora es que demuestra que se puede servir un modelo de 31B con cuantizacion de 3,0 bpw por matriz (3,94 bpw efectivos empaquetados) en hardware de consumo, con un rendimiento medido de entre 52,92 y 62,29 tokens por segundo usando `spec=8`.

No obstante, la informacion publicada es escasa: el repo tiene 0 descargas y 0 likes, no declara licencia ni idiomas y no se detalla la arquitectura interna de Gemma-4-31B-it mas alla de lo que se deduce del nombre y del asistente especulativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferida de la nomenclatura y del drafter asistente de 4 capas); no se detalla en la informacion disponible |
| Parametros totales | 31.000 millones (segun el nombre del modelo, `Gemma-4-31B-it`) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens configurados; probados 8.192 tokens en las benchmark publicadas |
| Tipos de cuantizacion | FITQ 2.0 nativo (411 matrices dentro del paquete Basalt, 3,0 bpw por matriz; 3,94 bpw efectivos empaquetados); KV cache en FP8 (`--kv fp8`); drafter asistente en F8_E4M3; embeddings en BF16 mapeados en RAM del host |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.basalt` (paquete nativo FITQ 2.0 de la libreria Basalt) |

Otros datos del paquete:

| Parametro | Valor |
|---|---|
| Tamano del repo | 15,4 GB (15.405.341.162 bytes) |
| Pesos en GPU (receta RTX 5070 Ti) | 12,59 GB (11,7 GiB) |
| Embeddings BF16 en RAM del host | 2,82 GB |
| Libreria de inferencia | Basalt |
| Modelo base | `abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw` |
| Drafter | `google/gemma-4-31B-it-assistant` (4 capas, F8_E4M3) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-25 |
| Fecha de actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

No hay informacion proporcionada sobre la arquitectura interna del modelo base Gemma-4-31B-it ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El nombre sugiere un transformer denso de 31.000 millones de parametros en variante instructiva, pero este dato no esta documentado en la ficha analizada.

El proceso de derivacion si esta descrito parcialmente. Partiendo del checkpoint `Gemma-4-31B-it-Heretic-FITQ2-3.0bpw`, el autor construyo un paquete FITQ 2.0 nativo con 411 matrices cuantizadas por repeticion (trellis) dentro de un contenedor Basalt, y lo emparejo con `google/gemma-4-31B-it-assistant`, un drafter de 4 capas en F8_E4M3 para decodificacion especulativa. La innovacion tecnica principal es doble: los kernels CUDA universales `b12x_fitq2_universal_opt2.so` y `b12x_fitq2_aarch64_sm121a_opt.so`, que segun el autor no tienen derrames de registros en `sm_80..sm_121a` y superan la paridad numerica en 18 de 18 pruebas (`cos >= 0,9999985`), y la tecnica de mantener los embeddings BF16 en RAM del host mapeada para reducir la huella en VRAM a 12,59 GB. El sufijo "heretic" indica una ablacion de la capa de rechazo, aunque no se documentan los detalles del metodo ni del dataset empleado.

## Capacidades

- Generacion de texto en modo instructivo heredada de Gemma-4-31B-it.
- Razonamiento de matematicas: 10/10 en MATH-500 con el paquete Basalt en RTX 5070 Ti.
- Razonamiento de conocimiento: 10/10 en MMLU-Pro.
- Generacion y comprension de codigo: 8/10 en LiveCodeBench v6 en el paquete Basalt.
- Seguimiento de instrucciones y tool calling: 10/10 en IFEval+Tool en el paquete Basalt.
- Decodificacion especulativa nativa mediante el drafter asistente de 4 capas (`--spec 8`), que eleva el rendimiento de 18,52 a 52,92 tokens por segundo en prosa y a 62,29 en codigo.
- Reduccion del rechazo ("heretic"): la medicion publicada con heuristicas deterministicas (`--no-judge`) indica un 2,5% de rechazo danino efectivo sobre 80 consultas (40+40).
- Capacidades multimodales: no confirmadas en la informacion disponible; de hecho, el autor declara explicitamente que las entradas de vision no se han medido (`quality.not_measured`).

## Casos de uso

- Asistente de codigo local en una estacion de trabajo con una RTX 5070 Ti de 16 GB: el paquete completo cabe en 14.433 MiB de VRAM y logra 62,29 tokens por segundo en codigo, suficiente para autocompletar, refactorizar y explicar fragmentos sin enviar codigo a la nube. El resultado de 8/10 en LiveCodeBench v6 respalda este escenario.
- Atencion al cliente o chat con documentos largos: la ventana configurada es de 262.144 tokens (probados 8.192 en las pruebas), asi que puede absorber expedientes, manuales o hilos de conversacion extensos en una sola peticion. La advertencia es que mas alla de 8K el rendimiento y la calidad no estan verificados.
- Razonamiento matematico y tecnico asistido: 10/10 en MATH-500 y 10/10 en MMLU-Pro permiten usarlo como tutor o verificador de calculos en entornos de investigacion donde no se permite llamar a APIs externas.
- Agentes con llamadas a herramientas: la puntuacion de 10/10 en IFEval+Tool indica que sigue instrucciones de formato y emite llamadas a funciones de forma fiable, lo que lo hace apto para pipelines de automatizacion con herramientas locales. No obstante, las trayectorias agenticas multiturno no se han medido (`quality.not_measured`), por lo que habria que auditarlas antes de produccion.
- Servidor de inferencia de bajo coste para prototipos internos: al caber en una GPU de consumo, permite desplegar un modelo de 31B en una maquina de desarrollo sin granja de GPU, con 52,92 a 62,29 tokens por segundo, muy por encima de lo que ofrece un modelo BF16 en una sola tarjeta.
- Investigacion sobre tecnicas de cuantizacion extrema: el paquete junto con los kernels universales publicados (que alcanzan 1.912,5 GB/s en RTX PRO 6000 Max-Q y 1.283,0 GB/s en RTX 5070 Ti) sirve como referencia reproducible para comparar cuantizacion FITQ 2.0 frente a ExL3 CUDA y BF16.
- Ejecucion en entornos con restricciones de contenido: el ajuste "heretic" reduce el rechazo de forma explicita, adecuado para simulaciones de red team o evaluacion de seguridad; no se recomienda en aplicaciones de cara al publico sin un filtro posterior.

## Benchmarks y rendimiento

El autor publica una matriz de evaluacion verificada en vivo. Lo mas relevante para este paquete:

| Metrica | `31B-Heretic 3.0bpw-BASALT` (RTX 5070 Ti 16 GB) | `31B-Heretic 3.0bpw` ExL3 CUDA (RTX PRO 6000 Max-Q 48 GB) | `12B-it BF16` (control, 2x16 GB PCIe) |
|---|---:|---:|---:|
| Uniform 4K 4x10 | 95,0% (38/40) | 87,5% (35/40) | 82,5% (33/40) |
| LiveCodeBench v6 | 8/10 | 9/10 | 7/10 |
| MATH-500 | 10/10 | 9/10 | 9/10 |
| MMLU-Pro | 10/10 | 10/10 | 10/10 |
| IFEval+Tool | 10/10 | 7/10 | 7/10 |
| Throughput (prosa / codigo) | 52,92 / 62,29 tok/s (`spec=8`) | 56,73 / 59,07 tok/s | 15,97 / 16,09 tok/s |
| BPW efectivo | 3,94 (12,59 GB en GPU) | 3,57 (13,96 GB) | 16,0 BF16 |
| Contexto probado / configurado | 8K / 262K | 8K / 262K | 8K / 262K |

Datos adicionales de la misma matriz, utiles como referencia:

| Modelo | Uniform 4K | LCB v6 | MATH-500 | MMLU-Pro | IFEval+Tool | Throughput (prosa / codigo) |
|---|---:|---:|---:|---:|---:|---|
| `12B-Heretic 4.5bpw` ExL3 CUDA | 82,5% | 7/10 | 9/10 | 10/10 | 7/10 | 73,19 / 72,17 tok/s |
| `12B 4.5bpw` ExL3 CUDA | 80,0% | 6/10 | 9/10 | 10/10 | 7/10 | ~73 tok/s (kernel optimizado) |
| `12B 3.5bpw-BASALT` | 55,0% | 3/10 | 3/10 | 9/10 | 7/10 | 91,23 / 140,20 tok/s (`spec=8`) |
| `12B 2.5bpw-BASALT` | 32,5% | 2/10 | 3/10 | 4/10 | 4/10 | 90,97 / 112,13 tok/s (`spec=8`) |

Notas de rendimiento del motor:

| Aspecto | Resultado medido |
|---|---|
| Throughput de kernels FITQ 2.0 universales | RTX PRO 6000 Max-Q: 1.912,5 GB/s; RTX 5070 Ti: 1.283,0 GB/s; RTX 5060 Ti: 696,9 GB/s; RTX 3090: 678,1 GB/s; Spark GB10 sm_121a: 495,9 GB/s |
| Uso de memoria en la receta 16 GB | 14.433 / 16.303 MiB (`--gpu 1 --max-context 8192 --kv fp8 --vram-reserve-mib 128 --spec 8`) |
| Referencia sin kernels nativos (`NO_FITQ_SO` en Python) | 0,077 tok/s (>680x mas lento) |
| Rechazo danino (`n=80`, `--no-judge`) | 2,5% efectivo |
| Paridad numerica de kernels | 18/18, `cos >= 0,9999985` |

Hay que advertir que la tabla de benchmark es la unica fuente y que el autor declara `quality.not_measured` en trayectorias agenticas multiturno, contexto largo mas alla de 8K y entradas multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,59 GB de pesos en GPU (11,7 GiB) mas el drafter asistente de 4 capas en F8_E4M3 y la cache KV en FP8 para 8K de contexto. La receta medida encaja en 14.433 MiB de una GPU de 16.303 MiB.
- Memoria del host: ademas se requieren 2,82 GB de RAM para los embeddings BF16 mapeados.
- GPU recomendadas: una unica RTX 5070 Ti de 16 GB es el hardware de referencia declarada. Tambien se mencionan Blackwell y Ampere en general, y compilaciones para `sm_80..sm_121a` (lo que incluye RTX 3090, 5060 Ti, 5070 Ti y Spark GB10).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con la receta de 8K de contexto. Para contextos mayores o sin decodificacion especulativa la holgura se reduce.
- Opciones de despliegue: Basalt (libreria nativa del paquete). En macOS, iOS e iPadOS, la herramienta TensorFold v1.4.10 soporta ejecucion con Metal y Metal 4 NAX en Apple M5. No hay soporte documentado en llama.cpp, vLLM ni Ollama; Radiance (`.rad`) no puede consumir los codigos trellis de FITQ 2.0 sin migracion.
- Latencia y throughput estimados: 18,52 tok/s sin especulacion y 52,92 tok/s en prosa o 62,29 tok/s en codigo con `spec=8` en RTX 5070 Ti; margen adicional del 15 al 35% hasta el limite teorico de ancho de banda de la HBM/GDDR7 en tarjetas de consumo segun el autor.
- Consumo de memoria de referencia: 14.433 / 16.303 MiB con `--max-context 8192 --kv fp8 --vram-reserve-mib 128 --spec 8`.

## Comparativa con modelos similares

No hay alternativas equivalentes publicadas para el gemma-4-31B cuantizado; la comparativa mas cercana es dentro de la propia familia del mismo autor.

| Criterio | 31B-Heretic 3.0bpw-BASALT (este) | 31B-Heretic 3.0bpw ExL3 CUDA | 12B-it BF16 | 12B 3.5bpw-BASALT |
|---|---|---|---|---|
| Parametros | 31B | 31B | 12B | 12B |
| Cuantizacion | FITQ 2.0 nativo, 3,94 bpw efectivo | ExL3 CUDA, 3,57 bpw | BF16 | FITQ 2.0, 4,78 bpw efectivo |
| Contexto configurado | 262K (8K probados) | 262K (8K probados) | 262K (8K probados) | 262K (8K probados) |
| Uniform 4K | 95,0% | 87,5% | 82,5% | 55,0% |
| Throughput prosa | 52,92 tok/s | 56,73 tok/s | 15,97 tok/s | 91,23 tok/s |
| Hardware minimo | 1 GPU de 16 GB | RTX PRO 6000 Max-Q 48 GB | 2 GPU de 16 GB | 1 GPU de 16 GB |
| Drafter especulativo | Si (`assistant spec=8`) | No documentado | No | Si (`assistant spec=8`) |
| Licencia | no disponible | no disponible | no disponible | no disponible |

Fuera del catalogo del autor no se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay licencia en la informacion del repositorio, lo que impide asumir permisos de uso comercial. Habria que consultarla en el modelo base original antes de desplegarlo.
- El modelo base procede de un ajuste "heretic" que elimina deliberadamente la capa de rechazo; es previsible que genere contenido que los modelos alineados rechazarian. La medicion de rechazo del 2,5% se hizo con heuristicas deterministicas (`--no-judge`) sobre 80 consultas, no con un juez LLM.
- Riesgo de alucinacion: no se ha publicado informacion sobre calibracion, tasas de alucinacion ni tasas de veracidad factual; las puntuaciones altas en MMLU-Pro (10/10) proceden de una muestra pequena.
- Contexto: aunque se configuren 262.144 tokens, solo se han probado 8.192; el comportamiento mas alla de ese limite no esta verificado (`quality.not_measured`).
- Capacidades multimodales no verificadas; el autor declara explicitamente que no se han medido entradas de vision.
- Trayectorias agenticas multiturno no medidas: los buenos resultados en IFEval+Tool y el rechazo danino no avalan fiabilidad en bucles largos de herramientas.
- Ecosystema muy reducido: solo funciona con la libreria Basalt (y TensorFold v1.4.10 en Apple Silicon con Metal); no hay soporte en llama.cpp, vLLM ni Ollama, y Radiance no puede cargar los codigos FITQ 2.0.
- Rendimiento dependiente del hardware y de los kernels: sin las bibliotecas nativas optimizadas, la inferencia cae a 0,077 tok/s (mas de 680 veces mas lenta) en la referencia en Python.
- Repositorio de reciente creacion (25-12-2026) con 0 descargas y 0 likes: no hay validacion externa de la comunidad ni garantia de mantenimiento.
- La receta de 16 GB exige parametros especificos (`--gpu 1 --max-context 8192 --kv fp8 --vram-reserve-mib 128 --spec 8`); cambiarlos puede provocar errores de memoria que no estan documentados.
- Se desconoce el soporte real de idiomas; no se declaran idiomas en el repositorio.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT
- Modelo base: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw
- Drafter asistente de referencia: `google/gemma-4-31B-it-assistant` (no se aporta URL)
- Informe de evaluacion de la familia Gemma-4 FITQ2: https://artifacts.abliter8.ai/reports/fitq2-gemma4-family.html
- Resumen de la suite FITQ2: https://artifacts.abliter8.ai/reports/fitq2-suite-overview.html
