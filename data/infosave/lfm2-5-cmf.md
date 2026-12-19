# infosave/LFM2.5-cmf

## Resumen

LFM2.5-cmf es un repositorio de checkpoints cuantizados de la familia LiquidAI LFM2.5, publicados por el usuario infosave en el formato de contenedor CMF (Cortiq Model File). Incluye tres variantes derivadas de los modelos base LiquidAI/LFM2.5-230M, LiquidAI/LFM2.5-2.6B y LiquidAI/LFM2.5-8B-A1B, cuantizadas a 4 bits con escalas en escalera (q4tp) directamente desde los pesos bf16 originales.

El objetivo del proyecto es la inferencia sin Python: cada checkpoint se empaqueta en un unico archivo mapeado en memoria que lee `cortiq`, un binario escrito en Rust sin framework de ML subyacente. La familia LFM2.5 de LiquidAI es una arquitectura hibrida en la que la mayoria de capas usan convolucion con compuerta de corto alcance y solo unas pocas mantienen atencion completa, de modo que el estado necesario por token es pequeno y constante en las capas convolucionales.

Su relevancia practica reside en el despliegue ligero: el modelo de 2.6B ocupa 1,43 GB en disco y alcanza 141 tok/s en una A100, mientras que la variante MoE de 8.3B con 1B de parametros activos ocupa 4,6 GB y decodifica a 124 tok/s. El motor soporta GPU via Vulkan, Metal y DX12, con respaldo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de convolucion con compuerta de corto alcance y atencion completa en una minoria de capas; la variante 8B-A1B es MoE con enrutamiento sigmoide |
| Parametros totales | 0,23B (230M) / 2,70B (2.6B) / 8,3B (8B-A1B) |
| Parametros activos | 1B en la variante 8B-A1B (32 expertos, 4 por token); no aplica en 230M y 2.6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con escalas en escalera (q4tp), cuantizado desde bf16 |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | CMF (contenedor propio, archivo unico mapeado en memoria), con checksum `.sha256` adjunto |

Capas por variante:

| Archivo | Parametros | Capas | Tamano |
|---|---|---|---|
| `lfm2.5-230m-q4tp.cmf` | 0,23B | 14 (5 atencion / 9 conv) | 132 MB |
| `lfm2.5-2.6b-q4tp.cmf` | 2,70B | 30 (8 atencion / 22 conv) | 1,43 GB |
| `lfm2.5-8b-a1b-q4tp.cmf` | 8,3B totales, 1B activos | 24 (6 atencion / 18 conv), 32 expertos, 4 por token | 4,6 GB |

## Arquitectura y entrenamiento

La arquitectura base es un transformer hibrido: la mayoria de capas mezclan mediante convolucion con compuerta de corto alcance y solo unas pocas llevan atencion completa. Esto reduce el estado por token en las capas convolucionales, con el consiguiente ahorro de memoria y de coste de decodificacion. La variante 8B-A1B anade un bloque MoE con 32 expertos y 4 expertos activos por token, con enrutamiento sigmoide.

Los checkpoints publicados aqui no son entrenamientos nuevos, sino conversiones de los modelos bf16 de LiquidAI a cuantizacion 4 bits q4tp (tiled con escalas en escalera) dentro del contenedor CMF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO en la documentacion proporcionada.

La innovacion tecnica destacable esta en el motor de ejecucion: `cortiq` compila el token completo como un unico grafo enviado a la GPU, incluyendo el anillo de convolucion y el enrutamiento de expertos, y la salida greedy del MoE es identica a la del camino CPU. Ademas, el mismo archivo CMF es legible en NVIDIA, AMD, Intel y Apple silicon.

## Capacidades

- Generacion de texto en ingles mediante el pipeline `text-generation`.
- Inferencia local sin Python ni framework de ML: un unico binario Rust (`cortiq`) y un archivo mapeado en memoria.
- Despliegue como servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Ejecucion acelerada en GPU via Vulkan, Metal y DX12, con respaldo en CPU.
- Deteccion automatica de dispositivo en Apple silicon: el motor mide ambos caminos al arrancar y selecciona el mas rapido.
- Razonamiento de tipo MoE en la variante 8B-A1B, con 32 expertos y 4 activos por token.
- Soporte de tool calling, function calling, modo thinking o capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo sin entorno Python: el binario `cortiq` lee directamente el archivo CMF, lo que permite desplegar el modelo en entornos con restricciones de dependencias o en imagenes minimas de contenedor.
- Servicio compatible con OpenAI en una sola maquina: `cortiq serve` expone `/v1/chat/completions`, de modo que cualquier cliente que hable con OpenAI puede apuntar al servidor local sin cambios de codigo.
- Prototipado rapido en portatiles Apple silicon: la variante 230M (132 MB) y la 2.6B (1,43 GB) caben en memoria unificada y decodifican a 138 tok/s y 42 tok/s respectivamente en un M4.
- Procesamiento por lotes en GPU de gama alta: en una A100 80GB la 2.6B alcanza 141 tok/s y la 8B-A1B 124 tok/s, adecuado para generacion masiva de texto en ingles con un unico stream por instancia.
- Despliegue en tarjetas de consumo profesionales: en una RTX A5000 de 24 GB, la 2.6B q4tp decodifica a 245,8-246,9 tok/s con backend CUDA, lo que la hace apta para asistentes interactivos con baja latencia.
- Evaluacion comparativa de cuantizacion: al estar cuantizados desde bf16 con q4tp y ofrecer salida greedy identica entre caminos CPU y GPU en el MoE, estos checkpoints sirven para medir el impacto de la cuantizacion 4 bits en calidad y velocidad.
- Integracion en pipelines de CI/CD sin Python: al ser un binario Rust con API HTTP, puede invocarse desde scripts de build para tareas de generacion de texto o comprobaciones automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son de velocidad de decodificacion en estado estacionario, un solo stream, con `cortiq bench --core` en versiones 0.5.99 o superiores:

| Variante | A100 80GB (Vulkan) | Apple M4 | RTX A5000 24GB (CUDA) | RTX A5000 24GB (Vulkan) |
|---|---|---|---|---|
| 230M | 390 tok/s | 138 tok/s | no disponible | no disponible |
| 2.6B | 141 tok/s | 42 tok/s (`CMF_GPU=0`) | 245,8-246,9 tok/s | 128,7-204,8 tok/s |
| 8B-A1B | 124 tok/s | no disponible | no disponible | no disponible |

Notas de medicion: en Apple silicon, para el modelo de 2.6B gana el camino de host y `CMF_GPU=0` lo fija. Las cifras de la RTX A5000 con CUDA corresponden a `cortiq 0.8.90` con `cortiq bench --tokens 64`; el backend CUDA es una feature de compilacion (`cargo install cortiq-cli --features cuda`) que requiere el driver de NVIDIA y las librerias de CUDA 12.x. Las versiones anteriores a 0.5.98/0.5.99 decodifican esta familia un orden de magnitud mas lento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo CMF, al estar cuantizado a 4 bits. 132 MB para 230M, 1,43 GB para 2.6B y 4,6 GB para 8B-A1B, mas el overhead del grafo y del contexto.
- GPU recomendadas: A100 80GB (Vulkan) con 390, 141 y 124 tok/s segun variante; RTX A5000 24GB con backend CUDA para el 2.6B a unos 246 tok/s.
- Cabe en GPU de consumo: la 230M y la 2.6B caben con holgura en tarjetas de 8 GB o superiores; la 8B-A1B requiere al menos 6 GB de VRAM mas overhead, por lo que encaja en tarjetas de 8-12 GB.
- Apple silicon: M4 con 138 tok/s (230M) y 42 tok/s (2.6B, camino de host). No hay dato para 8B-A1B.
- Opciones de despliegue: `cortiq-cli` instalado via `cargo install cortiq-cli` (o `--features cuda` para NVIDIA); ejecucion con `cortiq run` o servidor con `cortiq serve`. Backends GPU: Vulkan, Metal, DX12 y CUDA; respaldo en CPU.
- Latencia y throughput: los valores de la tabla de benchmarks son de decodificacion en estado estacionario de un solo stream; no se publican datos de latencia de primer token ni de throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-cmf (2.6B, q4tp) | 2,70B | no disponible | other | CMF | 1,43 GB, 141 tok/s en A100, 246 tok/s en RTX A5000 con CUDA |
| LFM2.5-cmf (8B-A1B, q4tp) | 8,3B totales / 1B activos | no disponible | other | CMF | 4,6 GB, 124 tok/s en A100 |
| LiquidAI/LFM2.5-2.6B (bf16) | 2,70B | no disponible | no disponible | safetensors (presumible) | Checkpoint base sin cuantizar; mayor huella de memoria |
| LiquidAI/LFM2.5-230M (bf16) | 0,23B | no disponible | no disponible | safetensors (presumible) | Checkpoint base sin cuantizar |

No se dispone de datos de rendimiento ni de contexto de los checkpoints base en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y velocidad de decodificacion del formato CMF.

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en`; no hay soporte multilingue documentado.
- La licencia es `other`: no se detallan los terminos, por lo que debe revisarse el texto completo antes de cualquier uso comercial.
- No se publican benchmarks de calidad; no hay evidencia en la informacion disponible sobre el impacto de la cuantizacion q4tp en precision, razonamiento o codigo.
- Riesgo de alucinacion: no cuantificado en la documentacion disponible.
- La longitud de contexto no esta indicada, lo que impide planificar cargas con ventanas largas.
- El formato CMF es propietario del proyecto Cortiq: requiere el binario `cortiq` y no es directamente consumible por vLLM, llama.cpp, Ollama o TGI.
- El backend CUDA es una feature de compilacion que exige driver NVIDIA y librerias CUDA 12.x; sin ella solo estan disponibles Vulkan, Metal, DX12 y CPU.
- Las versiones de `cortiq` anteriores a 0.5.98/0.5.99 decodifican esta familia un orden de magnitud mas lento; es necesario fijar la version minima en produccion.
- En Apple silicon el camino GPU no siempre gana: para el 2.6B el camino de host es el mas rapido y hay que fijarlo con `CMF_GPU=0`.
- El repositorio tiene 2.340 descargas y 1 like, y la fecha de creacion indicada es 2026-08-21; se trata de un proyecto de terceros (usuario infosave), no de un lanzamiento oficial de LiquidAI.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/LFM2.5-cmf
- Modelo base LFM2.5-2.6B: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Organizacion LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
- Repositorio del contenedor CMF: https://github.com/infosave2007/cmf
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
