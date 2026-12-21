# loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom

## Resumen

`loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Ornith-1.5-9B-uncensored.Q4_K_M.gguf`, procedente de `mradermacher/Ornith-1.5-9B-uncensored-GGUF`. El autor del paquete es `loom-draft`, y el paquete se ha generado con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime `ROCm/hrx-system`.

El modelo subyacente es un transformer de 9.000 millones de parámetros en cuantización Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por petición en este paquete. Su relevancia no está en una innovación arquitectónica propia, sino en que demuestra la ejecución de un GGUF de 9B sobre GPU AMD integrada (Strix Halo) mediante el stack Loom, con cifras de prefill entre un 10 % y un 58 % superiores a llama.cpp ROCm en el mismo hardware, y decode prácticamente empatado.

Es, por tanto, un artefacto experimental de runtime y no un modelo nuevo: la ficha describe el paquete Loom y, en la medida en que la información lo permite, el modelo base que contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles concretos del modelo base no disponibles) |
| Parametros totales | 9B (según el nombre del checkpoint; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |
| Modelo base | mradermacher/Ornith-1.5-9B-uncensored-GGUF |
| Concurrencia | 1 petición concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Descargas / likes | 157 descargas, 0 likes |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura interna del modelo base más allá de su tamaño (9B) y del hecho de que el checkpoint original es un GGUF cuantizado en Q4_K_M. No se dispone de datos sobre número de capas, dimensión de atención, tipo de atención, composición del dataset de entrenamiento, número de tokens vistos ni sobre si hubo fases de RLHF, DPO o similares. El sufijo `uncensored` del nombre indica que se trata de un ajuste con las restricciones de rechazo reducidas, pero no se documenta el procedimiento.

La innovación técnica relevante está en la capa de ejecución: `loom-port` (commit `85a695125d`) genera programas `.loom` y kernels a partir del GGUF sin intervención de un LLM, y el runtime `loom-serve` los ejecuta sobre `amdgpu://` con dos opciones destacadas: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El paquete se marca explícitamente como *draft runtime*: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Concurrencia de una sola petición simultánea.
- Tool calling: estado no determinado en la documentación del paquete.
- Razonamiento / modo thinking: estado no determinado; no se documenta ningún modo de esfuerzo de razonamiento.
- Decodificación especulativa: no aplicable (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soportaría según la propia tarjeta.
- Entrada y salida de audio: no aplicable.
- Multilingüismo: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Asistente conversacional local sobre GPU AMD integrada: el paquete está pensado para Strix Halo y permite servir un 9B cuantizado en Q4_K_M con 39,3 tok/s de decode en prompt corto, lo que hace viable un chatbot interactivo en un equipo sin GPU dedicada de gama alta.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 1.049,2 tok/s en documentos de 32k, el modelo es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o expedientes que no caben en ventanas de 8k.
- Evaluación de stacks de inferencia alternativos a llama.cpp: el paquete incluye una metodología de benchmark reproducible (mismo GGUF, mismo runner, mismos prompts, mediana de 3 sesiones) que sirve para comparar Loom frente a llama.cpp ROCm `b1412` en prefill y decode.
- Desarrollo de kernels y tooling para AMD: al estar generado con `loom-port` y publicarse el commit exacto, es un caso de prueba real para validar el generador de kernels y el runtime `hrx-loom` en un modelo de 9B.
- Generación de texto sin filtros en entornos de investigación: el checkpoint `uncensored` permite estudiar el comportamiento del modelo con prompts que los ajustes alineados rechazarían, siempre que se respete la licencia MIT y se asuman los riesgos asociados.
- Integración en pipelines con interfaz OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede conectarse a clientes y orquestadores existentes que ya hablan el protocolo de OpenAI, sin adaptadores adicionales.
- Despliegue con Lemonade: el flujo `lemonade pull loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom` facilita la instalación en entornos de escritorio, aunque con la caveat del runtime en borrador.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia, no de calidad del modelo (no hay MMLU, HumanEval ni GSM8K en la información proporcionada). Medidos el 2026-12-20 en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D06), Linux, límite de potencia de 85 W, frente a llama.cpp ROCm `b1412` con los mismos prompts y el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,3 | +1 % |
| Decode tok/s, contexto 2k | 38,6 | -1 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1.618,6 | +58 % |
| Prefill tok/s, documento 2k | 1.629,2 | +52 % |
| Prefill tok/s, documento 8k | 1.543,2 | +43 % |
| Prefill tok/s, documento 16k | 1.374,3 | +32 % |
| Prefill tok/s, documento 32k | 1.049,2 | +10 % |
| 4 streams, decode agregado | No medido | No aplicable |
| Decodificación especulativa | No aplicable | No aplicable |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 4 muestras para `decode_2k` y una para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó.

En cuanto a corrección, las cuatro puertas de validación (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la información disponible, lo que significa que no hay verificación publicada de que la salida de Loom coincida token a token con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un 9B en Q4_K_M, el peso ronda los 5-6 GB, pero la información proporcionada no confirma el consumo real del pool fijo de Loom.
- GPU objetivo: AMD Strix Halo (GPU integrada de la familia Ryzen AI Max), único dispositivo donde se han publicado mediciones.
- GPU recomendadas: no se documentan otras; el paquete se sirve con `--device=amdgpu://`, por lo que requiere una GPU AMD con soporte ROCm.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es hardware de consumo; no hay datos para RTX 4090, A100 ni H100, y el stack Loom está orientado a AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, y Lemonade mediante `lemonade pull`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 39,3 tok/s de decode en prompt corto, 32,5 tok/s con 32k de contexto y entre 1.049 y 1.629 tok/s de prefill según la longitud del documento, en Strix Halo a 85 W.
- Requisito de compilación: mientras no haya una release de `hrx-loom` con el commit `cffb8e5e85`, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-uncensored (paquete Loom) | 9B | 40.960 tokens (preset) | 39,3 tok/s decode, 1.618,6 tok/s prefill 1k en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| Ornith-1.5-9B-uncensored-GGUF (mradermacher) | 9B | No disponible | Referencia de llama.cpp ROCm en el mismo hardware | MIT (según el paquete) | GGUF en HF |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 9B | 65.536 (`-c 65536`) | Decode similar (±1 %); prefill entre 10 % y 58 % inferior | MIT (herramienta) | Ampliamente disponible |

No se dispone de datos de benchmarks de calidad ni de comparación con otros modelos de 9B de la misma categoría (por ejemplo, familias Qwen o Llama) en la información proporcionada, por lo que la comparativa se limita al mismo checkpoint servido por motores distintos.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados publicados, de modo que no está verificado que la generación coincida con la referencia de llama.cpp.
- Concurrencia limitada a una petición simultánea, lo que descarta usos con múltiples usuarios concurrentes.
- Límite de 4.096 tokens de salida por respuesta, insuficiente para tareas de generación muy larga.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo upstream sí la tendría.
- Tool calling, razonamiento y parámetros de muestreo figuran como "no determinados": no se puede asumir su funcionamiento en producción.
- El checkpoint es `uncensored`: cabe esperar una menor tasa de rechazo ante peticiones sensibles y, por tanto, mayor exposición a contenido dañino o inexacto; requiere filtros y supervisión propios.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad ni evaluaciones de fidelidad publicadas.
- Idiomas soportados no declarados; no hay garantía de buen rendimiento fuera del inglés.
- La licencia MIT cubre el paquete, pero no se documentan las condiciones del modelo base más allá de la etiqueta de licencia del repositorio.
- Las mediciones provienen de runners de DevLab que varían entre sesiones y de un único dispositivo (Strix Halo a 85 W); no son extrapolables a otras GPU.
- El tamaño del repositorio figura como 0,0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos no están incluidos o que los metadatos no se han actualizado; conviene verificarlo antes de descargar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Ornith-1.5-9B-uncensored-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50600471137
