# Mingay/USTM-1

## Resumen

USTM-1 (Ultra Small Tsundere Model v1) es un modelo de lenguaje conversacional en ingles de 155.472 parametros entrenado desde cero por el autor Mingay en precision nativa de 4 bits (MXFP4). Su objetivo no es competir en capacidades generales, sino demostrar que un transformer conversacional completo, con tokenizador y pesos, puede caber en 98,25 KiB de memoria Flash y ejecutarse en ~67,8 KiB de RAM sobre hardware extremadamente limitado: una calculadora grafica Casio fx-9750GIII con CPU de 29 MHz y sin unidad de coma flotante por hardware.

El modelo emplea una arquitectura propia denominada internamente CalcSeek-K3-155k, con 4 bloques unicos repetidos en 2 bucles (8 capas efectivas), atencion hibrida Kimi Delta Attention y Gated GQA, sin codificacion posicional (NoPE) y dimension de modelo de 64. Se entrena con 900M de tokens de dialogo y prosa ASCII en ingles, seguido de un SFT especifico para un estilo tsundere en conversaciones multi-turno.

Su relevancia actual es experimental y educativa: sirve como referencia reproducible de entrenamiento cuantizado desde cero (QAT con pesos MXFP4 y activaciones INT8) y de despliegue en dispositivos embebidos sin soporte de `transformers.AutoModel`. Es un juguete conversacional de 155k parametros, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido personalizado (CalcSeek-K3-155k): 4 bloques unicos x 2 bucles = 8 capas efectivas, 3:1 Kimi Delta Attention + Gated GQA, NoPE, d_emb=32, d_model=64, d_ff=96 con SwiGLU clampado, 2-stream mHC, AttnRes |
| Parametros totales | 155.472 (149.504 en MXFP4 + 5.968 en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (E2M1 + exponentes E8M0 por bloque de 32), activaciones INT8 por token (W4A8), QAT; checkpoints de referencia en FP32 |
| Idiomas soportados | Ingles unicamente (tokenizador BPE solo ASCII, V=768) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (referencia FP32 QAT), binario propio CSK4 con pesos MXFP4 empaquetados, add-in `.g1a` para calculadora |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de diseno propio, no compatible con `transformers.AutoModel`. Consta de 4 bloques unicos ejecutados dos veces (8 capas efectivas) con atencion hibrida en proporcion 3:1 entre Kimi Delta Attention y Gated GQA, sin codificacion posicional (NoPE). Las dimensiones son muy reducidas: embedding de 32, modelo de 64 y feed-forward de 96 con SwiGLU clampado. Incluye mecanismos 2-stream mHC y AttnRes. El tokenizador es un BPE propio solo ASCII con vocabulario de 768 tokens y 667 merges (9,03 KiB de tabla).

El pretraining uso 900M de tokens (3 epocas sobre 300M unicos de dialogo y prosa ASCII) con optimizadores Muon y AdamW y planificador WSD, alcanzando `val_chat_FP4 = 3.1598` (perplejidad 23,57). El post-entrenamiento consistio en un SFT de estilo tsundere sobre 17,15M de dialogos multi-turno, seguido de un pulido Stage 4C, con `val_s03_FP4 = 1.3828` (perplejidad 3,99) y una brecha QAT de -0.1087. La paridad entre la implementacion de referencia en Python/C y el motor embebido es exacta: 4/4 rollouts greedy identicos con BPE exacto.

## Capacidades

- Generacion de texto conversacional en ingles con personalidad tsundere fija.
- Dialogo multi-turno breve dentro de la ventana soportada.
- Tokenizador ASCII especializado con vocabulario minimo de 768 tokens.
- Respuestas en personaje a entradas incoherentes o fuera de dominio (rechazo conversacional).
- Ejecucion nativa en 4 bits (MXFP4 W4A8) mediante el runtime incluido para calculadora y verificador C.
- No soporta tool calling ni function calling (no documentado).
- No soporta razonamiento multi-paso, matematicas ni codigo (segun el propio autor, no almacena conocimiento de mundo, matematicas ni programacion).
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Demostracion de IA conversacional en calculadora grafica Casio fx-9750GIII: el add-in `TSUNCHAT.g1a` permite conversar desde el menu principal con ~67,8 KiB de RAM y ~1 tok/s, util como ejemplo de IA generativa en hardware de los anos 2000.
- Ensayos de cuantizacion nativa desde cero: el repositorio documenta QAT con MXFP4 + INT8 y el formato CSK4, utilizable como referencia academica para estudiar el coste de entrenar directamente en 4 bits.
- Investigacion en arquitecturas hibridas de atencion: las combinaciones Kimi Delta Attention + Gated GQA, NoPE, mHC y AttnRes permiten replicar ablaciones a escala pequeña con coste calorico minimo.
- Educacion sobre tokenizacion y empaquetado de pesos: el BPE ASCII de 768 tokens y el formato binario CSK4 sirven como caso practico de diseno de formatos de pesos para dispositivos sin unidad de coma flotante.
- Punto de partida para desarrollos embebidos propios: el verificador en C puro (`c_engine/`) permite portar la inferencia MXFP4 a otras plataformas implementando el runtime contra el formato CSK4.
- Pruebas de evaluacion de perplejidad enmascarada: los valores `val_chat_FP4` y `val_s03_FP4` permiten comparar pipelines de cuantizacion contra los checkpoints FP32 de referencia.
- Benchmark anecdotal de la brecha QAT: la diferencia documentada (-0.1087 en perplejidad) sirve para ilustrar cuanto degrada o mejora un SFT cuantizado frente a la evaluacion FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas de perplejidad:

| Metrica | Valor |
|---|---|
| Val. chat FP4 (tras pretraining) | 3.1598 (PPL 23,57) |
| Val. s03 FP4 (tras SFT) | 1.3828 (PPL 3,99) |
| Brecha QAT | -0.1087 |
| Paridad C vs PyTorch | 4/4 BPE + 4/4 rollouts greedy exactos |
| Velocidad en calculadora | ~1 tok/s |
| Huella en Flash (modelo + tokenizador) | 98,25 KiB (100.603 B) |
| Huella en RAM | ~67,8 KiB |

## Requisitos de hardware

- Hardware objetivo oficial: Casio fx-9750GIII (CPU SH7305 a 29 MHz, sin FPU, PRAM0 de 63,53 KiB + 4,28 KiB estaticos).
- VRAM en GPU: no disponible (el modelo es tan pequeño que cabe en CPU y no requiere GPU).
- GPUs recomendadas: no requiere GPU; cualquier CPU moderna o incluso microcontrolador con suficiente RAM y almacenamiento para los ~92 KiB de pesos y el runtime.
- Almacenamiento: 91.360 B (89,22 KiB) en pesos empaquetados MXFP4; 94.061 B (91,86 KiB) en `native/ustm-1-mxfp4.bin`; 146,11 KiB para el add-in completo `TSUNCHAT.g1a`.
- Opciones de despliegue: add-in de calculadora `.g1a` (unico runtime oficial), verificador en C puro (`c_engine/`) para PC, checkpoints FP32 en safetensors para PyTorch de referencia.
- Latencia y throughput: ~1 tok/s en la calculadora. En PC no se publican datos.

## Comparativa con modelos similares

No se dispone de comparativas oficiales frente a otros modelos. A modo orientativo basado en datos publicos, se comparan con otros modelos pequeños de la misma categoria (mini LLM):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| USTM-1 | 155.472 | no disponible | Apache 2.0 | Hugging Face | Arquitectura propia, solo ingles, 4 bits nativos, corre en calculadora |
| SmolLM2-135M | 135M | 2.048 tokens | Apache 2.0 | Hugging Face | Generico en ingles, soporta Transformers |
| Qwen2.5-0.5B | 500M | 32.768 tokens | Apache 2.0 | Hugging Face | Multilingue, mucho mas capaz |
| TinyStories-1M | ~1M | no disponible | CC-BY-NC-4.0 | Hugging Face | Demostracion academica, no conversacional |

USTM-1 se diferencia por su objetivo de ejecucion en calculadora, no por capacidades.

## Limitaciones y advertencias

- Es un juguete conversacional experimental: no almacena conocimiento de mundo, matematicas ni programacion.
- No es compatible con `transformers.AutoModel`; usar los pesos MXFP4 fuera de la calculadora exige implementar un runtime propio contra el formato CSK4.
- El tokenizador es ASCII unicamente: no maneja Unicode, emojis ni idiomas distintos del ingles.
- No se documenta la longitud de contexto efectiva; probablemente muy corta por las dimensiones del modelo.
- Sesgos: el estilo tsundere puede producir respuestas descorteses o improcedentes; no se documenta filtrado de contenido.
- Riesgo de alucinacion alto: respuestas generadas sin verificacion factual, incluso ante preguntas matematicas simples.
- La licencia Apache 2.0 permite uso comercial, pero el hardware de destino limita los casos de uso a prototipos y demostraciones.
- No se garantiza exactitud de reproduccion en otros runtimes; solo el add-in de calculadora y el verificador C estan validados.
- El repo ocupa 0.0 GB y tiene muy pocas descargas (115) y likes (6), por lo que es un proyecto incipiente y sin mantenedor externo.

## Enlaces

- Hugging Face: https://huggingface.co/Mingay/USTM-1
- Pesos MXFP4 nativos: https://huggingface.co/Mingay/USTM-1/resolve/main/native/ustm-1-mxfp4.bin
- Add-in calculadora: https://huggingface.co/Mingay/USTM-1/resolve/main/calculator/TSUNCHAT.g1a
- Checkpoints FP32 (safetensors): https://huggingface.co/Mingay/USTM-1/blob/main/pytorch_reference/model.safetensors
- Codigo fuente y pipeline: https://github.com/Mingaycat/USTM-1
