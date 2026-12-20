# loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom

## Resumen

`loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom` es un paquete de ejecucion (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF`, en cuantizacion Q4_K_M. No es un modelo entrenado por el autor de la ficha: es un artefacto de portabilidad que traduce el grafo del GGUF a programas ejecutables por el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD y en concreto a Strix Halo (plataforma APU con memoria unificada).

El interes practico esta en que permite servir el modelo con la API OpenAI-compatible de `loom-serve` sobre ROCm, con una ventana de contexto de 40.960 tokens por peticion, un limite de salida de 4.096 tokens y concurrencia de una sola peticion. El paquete es un borrador de runtime: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

El modelo base pertenece a la familia Qwen4, con nomenclatura 35B-A3B que indica un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. No se dispone de informacion detallada sobre su entrenamiento, idiomas ni capacidades en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), inferida de la nomenclatura 35B-A3B del modelo base; no confirmada en la documentacion |
| Parametros totales | ~35B (segun la nomenclatura del modelo base; no confirmado) |
| Parametros activos | ~3B (segun la nomenclatura del modelo base; no confirmado) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | Loom (ROCm/hrx-system), objetivo AMD Strix Halo |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El artefacto no entrena nada: `loom-port` (commit `85a695125d`) genera, sin LLM en el bucle, los programas `.loom` correspondientes al grafo del GGUF `Qwen4-35B-A3B-OBLITERATED-Q4_K_M.gguf`, compilados contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios. El modelo base se describe por su nombre como un MoE de 35B totales y 3B activos; no hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones de atencion.

En el plano de ejecucion, el paquete define un preset con `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria en lugar de crecimiento elastico. El contexto efectivo queda fijado en 40.960 tokens y la concurrencia en 1 peticion. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no es aplicable.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-compatible (`/v1/chat/completions`).
- Contexto largo de hasta 40.960 tokens por peticion, con decodificacion sostenida a 32k segun las mediciones del autor.
- Tool calling: no determinado en la documentacion del paquete.
- Modo de razonamiento / thinking: no determinado; el paquete no documenta soporte de etiquetas think ni de niveles de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la tiene segun la model card.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en GPU AMD: desplegar el modelo con `loom-serve` y exponer un endpoint OpenAI-compatible en `127.0.0.1:8080`, util para integrar un asistente en herramientas internas sin depender de un proveedor en la nube.
- Procesamiento de documentos largos en una APU Strix Halo: con 40.960 tokens de contexto por peticion y 164,9 tok/s de prefill a 32k, se pueden resumir o extraer informacion de contratos, informes o expedientes de decenas de miles de tokens en una sola pasada.
- Evaluacion de rendimiento de runtimes alternativos: el paquete incluye mediciones frente a llama.cpp ROCm `b1412` sobre el mismo GGUF y las mismas entradas, por lo que sirve como banco de pruebas reproducible de Loom en hardware AMD.
- Prototipado de agentes conversacionales de un solo hilo: la concurrencia de 1 peticion y los 4.096 tokens de salida encajan con flujos secuenciales de tipo pregunta-respuesta o generacion de codigo asistida, sin necesidad de planificacion de paralelismo.
- Generacion de codigo y texto tecnico en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion dentro de productos propietarios, siempre que se cumplan las condiciones de atribucion.
- Investigacion sobre portabilidad de modelos MoE a ROCm: al ser un borrador de runtime con pruebas de correctitud pendientes, es un caso de uso valido para estudiar la fidelidad numerica de kernels generados frente a llama.cpp.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `b1412` sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni similares).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 59,5 | +10 % |
| Decode tok/s, contexto 2k | 58,9 | +11 % |
| Decode tok/s, contexto 32k | 56,8 | +15 % |
| Prefill tok/s, documento 1k | 168,9 | -83 % |
| Prefill tok/s, documento 2k | 168,0 | -84 % |
| Prefill tok/s, documento 8k | 167,0 | -85 % |
| Prefill tok/s, documento 16k | 165,7 | -85 % |
| Prefill tok/s, documento 32k | 164,9 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia resumida: misma GGUF, mismo runner y mismas entradas; Loom con espera activa; valores como mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medicion del 2026-12-19 en runner X2-LA03-S04-D07. El autor indica que el roofline no se ha calculado y que los runners varian entre sesiones.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita en la documentacion. Por el tamano del modelo base (35B totales en Q4_K_M) y el contexto de 40.960 tokens, se requiere un pool de memoria grande; en Strix Halo se usa memoria unificada, no VRAM dedicada.
- GPU recomendadas: AMD Strix Halo (validada por el autor en runners DevLab Dispatch); no hay datos para NVIDIA u otras GPU AMD.
- Cabe en GPU de consumo: no hay informacion que lo confirme; el objetivo declarado es Strix Halo, una APU con memoria unificada de gran capacidad, no una GPU de escritorio convencional.
- Opciones de despliegue: `loom-serve` compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`; descarga con `loom-fetch`; Lemonade (siempre que la version de hrx-loom incluya esa revision). llama.cpp ROCm se usa como referencia comparativa, no como forma de servir el paquete `.loom`.
- Latencia y throughput: 59,5 tok/s de decode en prompt corto, 56,8 tok/s a 32k de contexto y 164,9-168,9 tok/s de prefill segun longitud del documento, en Strix Halo a 85 W.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

No hay datos suficientes para comparar este artefacto con otros modelos de la misma categoria. La comparacion disponible es de motor de ejecucion, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo ejecutado | Qwen4-35B-A3B-OBLITERATED Q4_K_M | mismo GGUF |
| Decode (prompt corto) | 59,5 tok/s | ~54 tok/s (inferido del margen +10 %) |
| Decode (32k) | 56,8 tok/s | ~49 tok/s (inferido del margen +15 %) |
| Prefill (32k) | 164,9 tok/s | ~1.100 tok/s (inferido del margen -85 %) |
| Contexto | 40.960 tokens | 65.536 tokens (`-c 65536`) |
| Concurrencia | 1 peticion | 1 slot (`-np 1`) |
| API | OpenAI-compatible | servidor propio con endpoint compatible |
| Estado | borrador de runtime, sin pruebas de correctitud | version estable |

Los valores de llama.cpp son aproximados y derivados de los margenes publicados, no cifras directas.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Rendimiento de prefill muy inferior a llama.cpp (entre un 83 % y un 85 % por debajo), lo que penaliza cargas con documentos largos.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens, restricciones del preset que afectan a cargas de produccion con multiples usuarios.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, aunque el modelo base si la tiene.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en produccion sin validacion previa.
- Idiomas soportados no documentados.
- Licencia MIT del paquete: permisiva, pero no se documentan las condiciones de la licencia del modelo base; conviene verificarlas antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada.
- Las mediciones de rendimiento provienen de runners DevLab que varian entre sesiones y de una unica configuracion de hardware (Strix Halo a 85 W).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/dmognie-Qwen4-35B-A3B-OBLITERATED-loom
- Modelo base (GGUF): https://huggingface.co/dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50548779171
