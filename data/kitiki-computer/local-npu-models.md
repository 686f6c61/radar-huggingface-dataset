# kitiki-computer/local-NPU-models

## Resumen

Repositorio de modelos pequenos adaptados para ejecutarse en la NPU (unidad de procesamiento neuronal) del SoC Allwinner A733, el chip que equipa la placa Orange Pi Zero 3W. El autor, kitiki-computer, empaqueta dos modelos convertidos (LFM3-1.7B de LiquidAI y Ternary-Bonsai-2-2B de prism-ml) junto con servidores `llama-server` parcheados para aprovechar la NPU VIP9000 de 3.0 TOPS.

El objetivo declarado es disponer de un asistente offline con tool calling que libere la CPU para otras tareas (pantalla, navegador), reduzca la temperatura del dispositivo y ahorre bateria. Segun las mediciones del autor en una Orange Pi Zero 3W con 4 GB de RAM, LFM3-1.7B en NPU alcanza 52 tokens/s de lectura y 3,2 tokens/s de escritura a 68 grados Celsius, frente a 43 tokens/s de lectura, 8,4 de escritura y 95 grados en CPU con 2 hilos. La relevancia radica en que es una de las pocas integraciones publicas de `llama.cpp` con aceleracion NPU en hardware ARM de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con convolucion corta (LFM3-1.7B); modelo ternario (Ternary-Bonsai-2-2B); inferencia via llama.cpp con capas de matmul ejecutadas en NPU VIP9000 |
| Parametros totales | 1,7 B (LFM3-1.7B) y 2 B (Ternary-Bonsai-2-2B), segun nombre del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configurado en los comandos de ejemplo) |
| Tipos de cuantizacion | Pesos NPU a 8 bits con escalas fijas por capa; KV cache `q8_0`; `QAD-Q4_0` en la parte CPU de LFM3; `PQ2_0` en Ternary-Bonsai |
| Idiomas soportados | en (solo ingles) |
| Licencia | mixed (`other`, con licencia propia del repo y LFM Open License v1.0 para `lfm3-1.7b`) |
| Formato de pesos | GGUF (parte CPU) + 72 ficheros binarios NPU por modelo; `cpu-part.gguf.zst` comprimido con zstd en LFM3 |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de un port de inferencia. La idea clave del autor es que la NPU VIP9000 esta disenada para imagenes y operaciones convolucionales: cada grupo de 16 tokens se representa como una imagen de 4x4 cuyos canales son los valores ocultos del modelo, y las multiplicaciones de matrices grandes se transforman en convoluciones 1x1. Cada capa se divide en tres ficheros NPU (`qkv`, `out`, `ffn`) con escalas fijas de 8 bits.

El resto de operaciones permanece en la CPU: la atencion propiamente dicha, la normalizacion, el filtro pequeno de la convolucion corta y la seleccion del siguiente token. El parche `runtime/*.patch` sustituye las multiplicaciones de matrices por llamadas a la NPU cuando se define la variable `NPU_DIR`, y ademas hace dormir a los hilos en espera para reducir la temperatura. La decodificacion especulativa usa `draft.gguf` (modelo borrador DFlash2 de LiquidAI) con `--spec-type draft-dflash2` y hasta 3 tokens de borrador.

No hay datos publicados sobre corpus de entrenamiento, numero de tokens, RLHF ni DPO; son modelos base de terceros. Los ficheros NPU estan compilados para la version 2.0.3.2 del driver y no cargan en otras NPU Vivante.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: el objetivo principal del proyecto. El autor reporta 83-88 de 125 intentos correctos con LFM3-1.7B en NPU, frente a 109 en CPU.
- Modo thinking desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`; el autor recomienda usar prompt de sistema para evitar bloques con etiquetas think al inicio.
- Decodificacion especulativa con modelo borrador DFlash2 (opcional, mejora la escritura de 3,2 a 3,8-4,5 tokens/s).
- Inferencia offline via API compatible con `llama.cpp` (`/v1/chat/completions`), con plantilla Jinja personalizada (`chat-template.jinja`).
- Ejecucion hibrida CPU + NPU con `taskset` para fijar hilos a nucleos concretos (por ejemplo, nucleos 6 y 7).

## Casos de uso

- Asistente de voz o chat offline con tool calling en placa: el servidor expone la misma API que `llama.cpp` y el modelo elige herramientas; cabe en 1,7-1,9 GB de memoria y deja libres los nucleos para UI o navegador.
- Prototipado de agentes en hardware ARM: util para investigar decodificacion especulativa y offload de matmul a NPU en placas Orange Pi Zero 3W, con parches reutilizables en `runtime/`.
- Automatizacion domotica local: como el modelo consume 0,7 nucleos y mantiene la placa a 68 grados, se puede dejar escuchando en segundo plano sin riesgo de throttling termico frente a los 95 grados en CPU.
- Comparativa de estrategias de cuantizacion: los ficheros permiten medir efectos de round-off a 8 bits en tool calling (125 intentos, 83-88 vs 109 en CPU) sobre un mismo modelo base.
- Demo educativa de llama.cpp sobre NPU: los scripts en `convert/` y los parches documentan como compilar y cargar pesos en VIP9000.
- Benchmarking de modelos ternarios (Ternary-Bonsai) frente a cuantizados de 4 bits (LFM3 QAD-Q4_0) en el mismo SoC.

## Benchmarks y rendimiento

Mediciones del autor en Orange Pi Zero 3W con 4 GB de memoria, LFM3-1.7B:

| Configuracion | Lectura (tokens/s) | Escritura (tokens/s) | CPU usada | Temp. maxima |
|---|---|---|---|---|
| CPU, 2 hilos | 43 | 8,4 | 2 nucleos | 95 °C |
| NPU | 52 | 3,2 | 0,7 nucleo | 68 °C |
| NPU + modelo borrador | 51 | 3,8-4,5 | 1,1 nucleos | 68 °C |

Tool calling (125 intentos): 83-88 aciertos en NPU, 109 en CPU.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio referencia `BENCHMARKS.md` y `NOTES.md` con mas datos, no incluidos en la informacion proporcionada.

## Requisitos de hardware

- Placa con SoC Allwinner A733 y driver NPU (`/dev/vipcore`), como Orange Pi Zero 3W.
- Bibliotecas `libVIPhal.so` y `libNBGlinker.so` en `/usr/lib` (incluidas en la imagen Debian de Orange Pi).
- Ficheros compilados para driver 2.0.3.2; incompatibles con otras NPU Vivante.
- Memoria: 1,7-1,9 GB para LFM3-1.7B. La memoria de la NPU no se puede paginar, por lo que en una placa de 4 GB un navegador con varias pestanas puede no convivir con el modelo.
- Tiempo de carga: aproximadamente 30 segundos desde tarjeta SD.
- Despliegue: `llama-server` arm64 Linux incluido en `runtime/` para cada modelo; 72 ficheros NPU de 1,2 GB por modelo.
- No cabe en GPU de consumo tipo RTX 4090 con este runtime; el objetivo es hardware ARM integrado con NPU.
- Sin `-md`, `--spec-type` y `--spec-draft-n-max`, la escritura baja a 3,2 tokens/s y se ahorra memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el SoC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B (NPU, este repo) | 1,7 B | 8192 | 52 lect./3,2 escr. tokens/s; 83-88/125 tool calling | LFM Open License v1.0 | Hugging Face (este repo) |
| LFM3-1.7B (CPU, 2 hilos) | 1,7 B | 8192 | 43 lect./8,4 escr. tokens/s; 109/125 tool calling | LFM Open License v1.0 | LiquidAI/LFM3-1.7B-GGUF |
| Ternary-Bonsai-2-2B | 2 B | 8192 | Baja tasa de acierto de tool calling segun el autor | no disponible en la informacion | prism-ml/Ternary-Bonsai-2-2B-gguf |

No hay comparativas con otros modelos en NPU en la informacion disponible. El autor recomienda LFM3-1.7B sobre Bonsai por la precision en tool calling.

## Limitaciones y advertencias

- El redondeo a 8 bits para la NPU reduce la precision de LFM3 en tool calling (83-88 frente a 109 aciertos de 125).
- `cpu-part.gguf` produce resultados sin sentido si no se define `NPU_DIR`, porque los pesos que viven en los ficheros NPU son ceros en el GGUF.
- La memoria de la NPU no se puede paginar; con 4 GB y un navegador abierto puede no haber espacio suficiente.
- Solo probado en una placa (Orange Pi Zero 3W), en ingles y con conversaciones cortas.
- Sin prompt de sistema, el modelo puede iniciar un bloque largo de razonamiento aunque `enable_thinking` este desactivado (1 de cada 4 preguntas de prueba).
- El ahorro de bateria no se ha medido; solo se miden temperatura y tiempo de CPU.
- Compatibilidad restringida a driver NPU 2.0.3.2; los ficheros no cargan en otras NPU Vivante.
- Licencia mixta: revisar `lfm3-1.7b/LICENSE` (LFM Open License v1.0) y la seccion de licencias del repo antes de uso comercial.
- Sin soporte multilingue verificado: idioma declarado `en`.

## Enlaces

- Repositorio: https://huggingface.co/kitiki-computer/local-NPU-models
- Modelo base LFM3: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Modelo base Ternary-Bonsai: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Articulo sobre la NPU VIP9000: https://www.hackster.io/MichalsTC/freeing-the-3-0-tops-npu-on-the-allwinner-a733-7fe4a6
- Documentacion propia del repo: `BENCHMARKS.md` y `NOTES.md` (referenciadas en la model card).
