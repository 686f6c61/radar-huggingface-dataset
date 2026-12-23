# Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF

## Resumen

K2-Horizon-0.9B-System1-GGUF es la distribucion en formato GGUF de K2-Horizon-0.9B-System1, un ajuste fino "System 1" (sin modo de razonamiento extendido) del modelo base IFM/K2-Horizon-0.9B. Lo publica el usuario Lucasgitguy-co y responde de forma directa en lugar de generar primero un bloque de razonamiento largo, lo que reduce la latencia de la primera respuesta. El modelo cuenta con 1.078.285.824 parametros (aproximadamente 0,9B) y esta pensado para ejecutarse en llama.cpp, con plantilla de chat embebida y configuracion por defecto en modo no-think.

La relevancia practica de esta publicacion esta en las cuantizaciones dinamicas: se ofrecen variantes `*-dyn-*.gguf` generadas con una importance matrix (imatrix) propia del modelo, que asignan mas bits a embeddings, capa de salida, atencion V, FFN down y bloques de borde. Segun los datos del autor, estas variantes reducen la divergencia KL frente al modelo en BF16 entre 2,7 y 4,3 veces respecto a cuantizaciones planas del mismo tipo. La licencia es Apache-2.0 y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, pre-tokenizer `k2-horizon`, RoPE con YaRN (factor 16, beta 128/4) |
| Parametros totales | 1.078.285.824 (aprox. 0,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K originales; YaRN con factor 16 configurado |
| Tipos de cuantizacion | Q8_0, Q4_K_M y variantes dinamicas dyn-Q3_K_M, dyn-Q4_K_M, dyn-Q5_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama con el pre-tokenizer `k2-horizon` y RoPE extendido mediante YaRN (factor 16, parametros beta 128/4) sobre un contexto original de 8K tokens. El token de fin de turno es `<|ifm|im_end|>`, la plantilla de chat va embebida y por defecto opera en modo no-think, es decir, sin generar un bloque de razonamiento previo a la respuesta. La plantilla anade el token BOS por si misma, por lo que `add_bos_token` es falso; en prompts en bruto debe iniciarse con `<|begin_of_text|>`.

El ajuste System 1 se deriva de IFM/K2-Horizon-0.9B y se ha entrenado con el dataset Lucasgitguy-co/k2-horizon-system1-distill, segun los metadatos del repositorio. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp en noviembre de 2026. El autor indica que, en modo greedy, las respuestas a 5 prompts de prueba coinciden con el modelo en bf16 y que la generacion se detiene correctamente en el token de fin de turno. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas directas sin bloque de razonamiento previo (modo System 1).
- Plantilla de chat embebida con modo no-think por defecto.
- Generacion determinista verificada en modo greedy frente al modelo en bf16.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del repositorio).
- Soporte de cuantizacion dinamica con imatrix propia para reducir perdida de calidad en modelos pequenos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional de baja latencia: el modo System 1 evita el bloque de razonamiento inicial, por lo que la primera respuesta llega antes, algo adecuado para chat interactivo en CPU o GPU de gama baja.
- Ejecucion local en portatiles y equipos sin GPU dedicada: la cuantizacion Q4_K_M ocupa 0,67 GB, lo que permite cargar el modelo en memoria RAM y servir respuestas con llama.cpp.
- Clasificacion y etiquetado de texto en pipelines por lotes: con 0,9B de parametros y contexto de 8K, puede procesar volumenes altos de prompts cortos en ingles con coste minimo.
- Prototipado de aplicaciones con llama-server: el repositorio incluye instrucciones para lanzar `llama-server -hf Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF:Q4_K_M` y exponer una API compatible con endpoints.
- Evaluacion de tecnicas de cuantizacion: las variantes dyn-Q3_K_M, dyn-Q4_K_M y dyn-Q5_K_M, junto con los conjuntos de calibracion y held-out publicados, sirven para medir el impacto de la cuantizacion dinamica con KLD frente a BF16.
- Fine-tuning posterior sobre tareas concretas: el directorio `training/` del modelo base explica como entrenarlo y ajustarlo, y el tamano reducido permite iterar en hardware modesto.
- Base para experimentos de destilacion de modelos "System 1": el dataset de destilacion asociado permite reproducir o ampliar el ajuste sin modo de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la divergencia KL frente a BF16 en texto held-out para las cuantizaciones dinamicas:

| Archivo | MiB | KLD | Cuantizacion plana (MiB) | KLD plana |
|---|---:|---:|---:|---:|
| `K2-Horizon-0.9B-System1-dyn-Q3_K_M.gguf` | 574,8 | 0,078759 | 524,5 | 0,213237 |
| `K2-Horizon-0.9B-System1-dyn-Q4_K_M.gguf` | 710,7 | 0,016147 | 635,3 | 0,080231 |
| `K2-Horizon-0.9B-System1-dyn-Q5_K_M.gguf` | 856,1 | 0,004875 | 737,7 | 0,02074 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,67 GB en Q4_K_M, 1,15 GB en Q8_0 y entre 0,57 y 0,86 GB en las variantes dinamicas (Q3_K_M a Q5_K_M), mas la memoria del contexto KV.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es suficiente para cargar el modelo completo en VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), con descarga directa desde el Hub mediante `-hf`; no se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-GGUF | 0,9B | 8K (YaRN factor 16) | Apache-2.0 | GGUF | Modo no-think, cuantizaciones dinamicas con imatrix |
| IFM/K2-Horizon-0.9B | 0,9B | 8K (segun modelo base) | No disponible | No disponible | Modelo base del que deriva el ajuste System 1 |
| K2-Horizon-0.9B-System1 | 0,9B | 8K (segun modelo base) | No disponible | Pesos HF (bf16) | Version sin cuantizar del mismo ajuste |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Al ser un ajuste System 1 sin bloque de razonamiento, es previsible una menor precision en tareas que requieren razonamiento multi-paso, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion propio de un modelo de 0,9B de parametros; no se han publicado evaluaciones de fidelidad.
- La ventana de contexto original es de 8K tokens; la extension con YaRN (factor 16) no viene acompanada de resultados de evaluacion en contextos largos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base IFM/K2-Horizon-0.9B no tiene licencia documentada en la informacion disponible, lo que conviene verificar antes de un despliegue en produccion.
- Las cuantizaciones dinamicas son un metodo propio del autor (inspirado en las dynamic quants de Unsloth, sin afiliacion); los datos de KLD provienen del propio autor y no de una evaluacion independiente.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su soporte en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original: https://huggingface.co/IFM/K2-Horizon-0.9B
- Dataset de destilacion: https://huggingface.co/datasets/Lucasgitguy-co/k2-horizon-system1-distill
- Conjuntos de calibracion y held-out: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1/tree/main/calibration
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
