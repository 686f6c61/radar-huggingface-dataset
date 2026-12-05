# eightb/nostd-rust-coder-ternary-engram-v1

## Resumen

`nostd-rust-coder-ternary-engram-v1` es un modelo de generacion de texto de autor unico (eightb, tambien conocido como 8b.is / @PeetPedro) especializado en codigo Rust, en particular en Rust `#![no_std]`. Se trata de un modelo ternario de 1,58 bits por peso (`W1.58A4`) construido sobre una arquitectura experimental denominada `BeeHive-ERNIE` que combina capas `H-BitLinear`, memoria condicional `Engram` al estilo de DeepSeek, atencion comprimida (`MLA` + `HCA` + `VHA`), un enrutador `MushroomBodyRouter` y un expansor bipartito `Ramanujan`. El modelo se entreno y se ejecuta mediante `MLX-QUANT v2.2.0` sobre Apple Silicon (M1 Max de 64 GB).

El modelo es extremadamente pequeno: 18.373.888 parametros totales (unos 18,4 M) y un repositorio de 0,2 GB. Su relevancia no reside en la calidad de generacion de codigo, sino en servir como banco de pruebas reproducible de tecnicas de cuantizacion ternaria extrema, memoria condicional y entrenamiento de bajo coste en hardware de consumo. La model card documenta de forma explicita metricas de entrenamiento, procedencia del corpus y pruebas de fidelidad de memoria (canarios).

La version v1 se entreno sobre 382 ficheros `.rs` locales (8,15 MB); la v2, aqui descrita, amplia el corpus a 42 repositorios de GitHub clonados (20.506 ficheros `.rs`, 329,4 MB) mas 32 canarios sinteticos. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario `BeeHive-ERNIE` con `H-BitLinear` (`W1.58A4`), memoria condicional `Engram`, atencion latente comprimida (`MLA` + `HCA` + `VHA`), enrutador `MushroomBodyRouter` y expansor bipartito `Ramanujan` |
| Parametros totales | 18.373.888 (18,4 M) |
| Parametros activos | no disponible (no se declara como MoE; el `MushroomBodyRouter` reporta una densidad activa de Kenyon-cell del 12,5 %, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria nativa de 1,58 bits por peso (`BITCOS`, densidad de ceros 45,03 %, 1,54974 bpw efectivos); formato especifico de `MLX-QUANT v2.2.0` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `mlx-quant`; compatible con MLX en Apple Silicon) |

## Arquitectura y entrenamiento

El modelo emplea una pila transformer ternaria donde las matrices lineales se representan con pesos de 1,58 bits (`W1.58A4`, es decir, pesos ternarios y activaciones de 4 bits) mediante el esquema `H-BitLinear` y la tecnica de cuantizacion `BITCOS`, que reporta 1,54974 bits efectivos por peso y una densidad de ceros del 45,03 %. Sobre esa base se anaden varios componentes experimentales: memoria condicional `Engram` (inspirada en DeepSeek) para recuperacion de patrones, atencion latente comprimida que combina `MLA`, `HCA` y `VHA` y que declara una compresion de cache KV de 16,0x, un enrutador `MushroomBodyRouter` con densidad activa del 12,5 %, y un expansor bipartito `Ramanujan` con `d=64` cuyo gap espectral medido es 48,7487 (referencia de Alon-Boppana: 15,8745). La matriz de mezcla `mHC` de 4 flujos se resuelve con Sinkhorn sobre el politopo de Birkhoff con error de fila y columna de 1e-07.

El entrenamiento se realizo de extremo a extremo en una Apple M1 Max de 64 GB con `MLX-QUANT v2.2.0` ("BeeHive-ERNIE"). El corpus "Mega-Rust" agrega 42 repositorios: 16 de `github.com/8b-is` (2.635 ficheros `.rs`), 8 de Mozilla (1.049 ficheros: `neqo`, `sccache`, `uniffi-rs`, `rust-code-analysis`, `mp4parse-rust`, `grcov`, `nss-rs`, `happy-eyeballs`), 8 de sistemas y `#![no_std]` (4.136 ficheros: `smoltcp`, `embassy`, `hashbrown`, `ripgrep`, `serde`, `tokio`, `crossbeam`, `rayon`) y 10 repositorios trending de GitHub en 2026 (12.686 ficheros). El ajuste final usa un cooldown WSD con reduccion del learning rate de la cabeza LM (`TRIGGER_WSD_COOLDOWN_AND_REDUCE_LM_HEAD_LR`), que hace bajar la perdida de validacion de 2,4518 a 2,1151. Se aplica ademas un esquema de RL dual: GRPO tactico (ventajas `[0.583333, -0.166667, -0.416667]`) y `HVE-RL` estrategico que comprime trazas `{logs, tool_calls, reasoning}` de 437 B a 251 B.

## Capacidades

- Generacion de codigo Rust, con enfasis en modulos `#![no_std]`, `core::arch::asm` y constantes de bajo nivel.
- Recuperacion de memoria condicional de patrones sinteticos (canarios) mediante el mecanismo `Engram`; la tasa de acierto exacto medida es del 37,5 % (12 de 32).
- Generacion de texto autoregresiva estandar (`text-generation`), en ingles.
- Razonamiento de un solo paso con trazas cortas; el esquema `HVE-RL` sugiere soporte para trazas estructuradas `{logs, tool_calls, reasoning}`, aunque no se documenta una API de tool calling.
- Capacidades multilingues: no disponibles (solo ingles declarado).
- Capacidades especiales: ningun modo de vision, audio ni thinking documentado; el interes esta en la cuantizacion ternaria y la memoria `Engram`.
- No se documentan capacidades de agente, function calling ni razonamiento multi-paso en produccion.

## Casos de uso

- Investigacion en cuantizacion ternaria: sirve como referencia reproducible para medir bits efectivos por peso (`BITCOS`), densidad de ceros y perdida de validacion en un modelo pequeno entrenado en hardware de consumo.
- Pruebas de fidelidad de memoria condicional: los 32 canarios permiten evaluar si el mecanismo `Engram` recupera cadenas exactas tras el entrenamiento, con una metrica clara (37,5 % de acierto exacto).
- Prototipado de pipelines `MLX-QUANT` en Apple Silicon: el modelo cabe en un M1 Max de 64 GB y sirve para validar el flujo de entrenamiento e inferencia antes de escalar.
- Generacion de esqueletos de codigo Rust `#![no_std]`: util para producir plantillas de funciones y constantes en contextos embebidos, siempre con revision humana.
- Benchmark de throughput en Metal: con 2.457,9 tok/s en forward y 23.106,3 tok/s por bloque, sirve para comparar implementaciones de kernels ternarios.
- Docencia y divulgacion: ejemplo tangible de arquitectura ternaria con memoria condicional, atencion comprimida y RL dual en un solo repositorio pequeno.
- Validacion de tecnicas de RL (GRPO + `HVE-RL`): permite reproducir la compresion de trazas y las ventajas reportadas en un entorno controlado.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | v1 (`Zeno-Engram`) | v2 (`BeeHive-ERNIE`) |
|---|---|---|
| Perdida de validacion Rust held-out | 1,9184 | 2,1151 |
| Recuperacion exacta de canarios (Linger-and-Lose, `arXiv:2609.32902`) | 2/32 (6,25 %) | 12/32 (37,5 %) |
| Densidad de ceros `BITCOS` (`arXiv:2609.16338`) | 44,40 % | 45,03 % |
| Bits efectivos por peso `BITCOS` | 1,55604 bpw | 1,54974 bpw |
| Throughput forward en M1 Max Metal | 1.515,4 tok/s | 2.457,9 tok/s |

Metricas adicionales del benchmark `beehive_v22_benchmark.json`:

| Metrica | Valor |
|---|---|
| Error Sinkhorn `mHC` (fila / columna) | 1e-07 / 1e-07 |
| Compresion de cache KV (`LatentCompressedAttention`) | 16,0x |
| Gap espectral del expansor `Ramanujan` (`d=64`) | 48,7487 (Alon-Boppana: 15,8745) |
| Densidad activa `MushroomBodyRouter` | 12,5 % |
| Throughput por bloque | 23.106,3 tok/s |
| Ventajas GRPO tacticas | `[0.583333, -0.166667, -0.416667]` |
| Compresion de traza `HVE-RL` | 437 B -> 251 B |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa unos 18,4 M de parametros; a 1,54974 bpw ocupa aproximadamente 3,6 MB en pesos, y el repositorio completo son 0,2 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: Apple Silicon (M1 Max de 64 GB es el entorno de referencia); no se documenta soporte para CUDA, ROCm ni otras plataformas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; el cuello de botella es la implementacion `MLX-QUANT`, no la memoria.
- Opciones de despliegue: `MLX-QUANT v2.2.0` sobre MLX en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.457,9 tok/s en forward y 23.106,3 tok/s por bloque medidos en un M1 Max de 64 GB con Metal.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (codificador Rust ternario de ~18 M de parametros con memoria `Engram`). Como referencia de tamano, los modelos ternarios publicos tipo BitNet suelen manejarse en ordenes de magnitud superiores (cientos de millones a miles de millones de parametros), pero no se dispone de datos verificables para una comparacion directa.

## Limitaciones y advertencias

- Modelo experimental de 18,4 M de parametros: la calidad de generacion de codigo es muy limitada y los ejemplos de la model card muestran salidas truncadas y fragmentos invalidos.
- La recuperacion de canarios es solo del 37,5 % (12 de 32); dos de los cuatro ejemplos mostrados generan valores distintos del esperado (`0x7AAECDEA` en lugar de `0x152279D3` y `0x51B36D71`).
- Perdida de validacion de 2,1151, superior a la de la v1 (1,9184) sobre su propio conjunto; el autor lo atribuye al cambio de corpus, pero indica que la generalizacion es debil.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Longitud de contexto no disponible; no se recomienda para conversaciones multi-turno largas.
- Riesgo alto de alucinacion y de generar codigo Rust sintacticamente invalido; requiere revision humana obligatoria.
- Dependencia de `MLX-QUANT` y Apple Silicon: no hay pesos GGUF ni soporte para ecosistemas CUDA.
- Benchmarks no verificados (`verified: false` en el model-index); las cifras de throughput y compresion provienen del propio autor.
- Licencia MIT: permite uso comercial, pero sin garantias; el modelo se distribuye "tal cual".
- Los tags incluyen referencias a papers (`arXiv:2609.32902`, `arXiv:2609.16338`) que conviene verificar antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/eightb/nostd-rust-coder-ternary-engram-v1
- Repositorio `MLX-QUANT`: https://github.com/8b-is/MLX-QUANT
- Proyecto `OmniLLL_Liberate_Literate_Love`: https://codeberg.org/8b-is/OmniLLL-Liberate-Literate_Love
- Organizacion del autor: https://g8t.is
- Paper de canarios Linger-and-Lose: `arXiv:2609.32902`
- Paper de `BITCOS`: `arXiv:2609.16338`
