# loom-draft/ggml-org-Qwen3-0.6B-loom

## Resumen

`loom-draft/ggml-org-Qwen3-0.6B-loom` es un paquete de despliegue para el runtime Loom de AMD, no un modelo entrenado desde cero. Contiene los programas `.loom` y la tarjeta `model.json` generados automáticamente por `loom-port` a partir del checkpoint GGUF sin modificar `ggml-org/Qwen3-0.6B-GGUF` (concretamente `Qwen3-0.6B-Q8_0.gguf`), es decir, el modelo Qwen3 de 0,6 mil millones de parámetros en cuantización Q8_0. El objetivo es servir ese GGUF sobre GPUs AMD Strix Halo (APU con memoria unificada) mediante el stack ROCm/hrx-system, con una API compatible con OpenAI.

Su relevancia es acotada pero concreta: demuestra el estado del ecosistema Loom en diciembre de 2026 y publica mediciones reproducibles frente a llama.cpp ROCm en el mismo hardware. El paquete se publica como borrador de runtime: requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. El repo ocupa 0,0 GB y acumula 97 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), heredada del GGUF base; no se detalla en la informacion disponible |
| Parametros totales | 0,6 mil millones (Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base Qwen3-0.6B soporta hasta 32.768 tokens nativos segun la documentacion de Qwen, aunque el preset declara 40.960 |
| Tipos de cuantizacion | Q8_0 (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-0.6B-Q8_0.gguf`) empaquetado como programas `.loom` + `model.json` |
| Max tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only denso de la familia Qwen3 de Alibaba, distribuido en formato GGUF por el proyecto ggml-org. Esta ficha no aporta datos sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card original de Qwen3 y no aparece en la informacion proporcionada.

La innovacion tecnica de este paquete no esta en los pesos, que son identicos al GGUF de referencia, sino en el runtime: `loom-port` traduce el grafo del modelo a programas `.loom` ejecutables sobre el stack ROCm/hrx-system, con kernels generados para la GPU AMD Strix Halo. El preset fija `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda fuera de alcance.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion segun el preset, con rendimiento medido hasta 32k tokens.
- Concurrencia de una sola peticion simultanea.
- Limite de 4.096 tokens de salida por peticion.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): no aplicable en este preset.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen o audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable ese protocolo puede conectarse sin adaptadores. Es adecuado porque el modelo cabe holgadamente en memoria unificada y el preset limita la concurrencia a 1, lo que encaja con un uso de escritorio.
- Prototipado de aplicaciones de chat con contexto largo: el preset admite hasta 40.960 tokens por peticion y el benchmark mide decodificacion a 32k de contexto (43,4 tok/s en Loom), suficiente para resumir documentos extensos o mantener hilos largos en una estacion de trabajo.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye cifras reproducibles frente a llama.cpp ROCm b1412 sobre el mismo GGUF, el mismo runner y los mismos prompts, con la metodologia documentada (mediana de 6 sesiones, argumentos exactos de llama.cpp). Sirve para validar el estado del stack Loom antes de migrar cargas mayores.
- Procesamiento por lotes de prompts de hasta 32k tokens: el prefill medido alcanza 9.230,7 tok/s en documentos de 2k y 3.168,2 tok/s en documentos de 32k, lo que permite ingerir documentos largos con latencia de prefill contenida en un unico flujo.
- Banco de pruebas para desarrolladores de kernels y tooling de Loom: al estar generado por `loom-port` sin LLM en el bucle, el paquete sirve como caso de referencia para depurar la generacion de programas `.loom` y las pruebas de correccion (kernel_tests, golden, compare, kl).
- Integracion en pipelines de CI que necesiten un modelo pequeno y determinista: con 0,6B parametros en Q8_0 y un unico flujo concurrente, el coste de memoria y arranque es bajo, adecuado para pruebas de humo de endpoints compatibles con OpenAI.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts. Valores medianos de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 232,6 | +7 % |
| Decode tok/s, contexto 2k | 194,4 | +12 % |
| Decode tok/s, contexto 32k | 43,4 | -10 % |
| Prefill tok/s, documento 1k | 8.903,6 | -28 % |
| Prefill tok/s, documento 2k | 9.230,7 | -21 % |
| Prefill tok/s, documento 8k | 5.795,3 | -26 % |
| Prefill tok/s, documento 16k | 4.501,6 | -4 % |
| Prefill tok/s, documento 32k | 3.168,2 | +11 % |
| 4 flujos, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia relevantes: Loom se sirve con espera activa y preset propio; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y sus valores por defecto de compilacion, sin barrido de ajuste en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. El roofline no se calculo. Medicion del 2026-12-20 en el runner X2-LA03-S01-D01, Linux, hrx-loom `loom-serve from loom-port 85a695125d` sobre hrx-system `cffb8e5`.

Puertas de correccion declaradas en la model card: `kernel_tests`, `golden`, `compare` y `kl` figuran todas como "sin evidencia" (no evidence) en el texto disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico dispositivo validado en las mediciones publicadas.
- VRAM estimada: no disponible de forma explicita; un Q8_0 de 0,6B parametros ocupa del orden de 0,6-0,7 GB de pesos mas el pool de memoria del preset, pero la cifra exacta no se publica.
- GPU recomendadas: Strix Halo (DevLab Dispatch runner X2-LA03-S01-D01). No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el modelo cabe por tamano en cualquier GPU moderna, pero el runtime Loom solo se ha medido en Strix Halo; no hay evidencia de soporte en GPUs NVIDIA o en Radeon discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade como cliente (`lemonade pull loom-draft/ggml-org-Qwen3-0.6B-loom`). Requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel mientras no exista una release de hrx-loom que incluya esa revision.
- Latencia y throughput: ver tabla de benchmarks; decode de 232,6 tok/s en prompt corto y prefill de 9.230,7 tok/s en documentos de 2k, con caida a 43,4 tok/s de decode y 3.168,2 tok/s de prefill a 32k de contexto.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva fija del pool).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/ggml-org-Qwen3-0.6B-loom | 0,6B (Q8_0) | 40.960 tokens (preset) | Loom / hrx-system, AMD Strix Halo | MIT | Borrador de runtime, requiere build desde commit |
| ggml-org/Qwen3-0.6B-GGUF | 0,6B (varias cuantizaciones) | 32.768 tokens nativos (segun Qwen) | llama.cpp, Ollama y derivados | MIT | Publicado y estable |
| Qwen3-0.6B (original, safetensors) | 0,6B | 32.768 tokens nativos (segun Qwen) | Transformers, vLLM, TGI | MIT | Publicado y estable |

La diferencia entre las tres entradas no es de pesos ni de calidad, sino de empaquetado y runtime: este paquete es el mismo GGUF Q8_0 traducido a programas `.loom` para el stack ROCm/hrx-system. Frente a llama.cpp ROCm en el mismo hardware, Loom gana entre un 7 % y un 12 % en decode con contexto corto y medio, pierde un 10 % en decode a 32k, y pierde entre un 4 % y un 28 % en prefill salvo a 32k, donde gana un 11 %.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Sin evidencia de correccion: las cuatro puertas declaradas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que las salidas coincidan con la implementacion de referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor multiusuario.
- Limite de 4.096 tokens de salida por peticion impuesto por el preset.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no deben asumirse en produccion.
- Hardware validado restringido a AMD Strix Halo con ROCm; no hay mediciones en otras GPU.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, lo que puede afectar a cargas que compartan el mismo host.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la documentacion proporcionada; son los inherentes a un modelo de 0,6B parametros de la familia Qwen3.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero la licencia cubre el paquete y no sustituye a las condiciones del modelo base, que tambien es MIT.
- El repositorio ocupa 0,0 GB y no declara pipeline; conviene verificar la integridad de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-0.6B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50558922425
