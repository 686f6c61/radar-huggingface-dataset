# IFM/K2-Horizon-0.9B-Uno-Plus

## Resumen

K2-Horizon-0.9B-Uno-Plus es un adaptador de decodificacion especulativa desarrollado por IFM (MBZUAI-IFM) para el modelo base IFM/K2-Horizon-0.9B, un transformer de 0,9B parametros. No es un modelo generativo autonomo: se acopla al modelo base congelado, que verifica cada token propuesto de forma sin perdidas (lossless), de modo que la distribucion de muestreo de salida coincide con la del modelo base. Su funcion es acelerar la inferencia autoregresiva mediante un esquema de block diffusion.

El checkpoint combina dos componentes entrenables: un LoRA de block diffusion con skip-layer (rango 128, alpha 2048) aplicado a 15 de las 28 capas del transformer, que propone un bloque completo de tokens en un unico forward pass, y una cabeza causal ligera (rango 256) que condiciona cada posicion del borrador al token propuesto anterior, junto con una cabeza de confianza. El resultado es una aceleracion de hasta 1,65x en throughput frente a la linea base autoregresiva del mismo modelo base.

Su relevancia radica en que mejora la latencia de un modelo pequeno sin alterar sus salidas, lo que lo hace atractivo para despliegues de produccion con requisitos estrictos de fidelidad y de coste computacional. El adaptador esta pensado para servirse con el motor SGLang unificado del repositorio `uno-plus`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base de 28 capas) con adaptador LoRA de block diffusion y cabeza causal |
| Parametros totales | 0,9B en el modelo base; adaptador LoRA de rango 128 (alpha 2048) en 15 de 28 capas y cabeza causal de rango 256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks cubren entradas de hasta 32K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `rectifier_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador implementa decodificacion especulativa con block diffusion sobre el modelo base congelado K2-Horizon-0.9B. Un LoRA de skip-layer (rango 128, alpha 2048) aplicado a 15 de las 28 capas del transformer genera un borrador de bloque completo de tokens en un solo forward pass, en lugar de proponer tokens uno a uno. Una cabeza causal ligera de rango 256 condiciona cada posicion del borrador al token propuesto anterior, y una cabeza de confianza adicional ayuda a decidir la extension del borrador. El modelo base verifica despues todos los tokens propuestos, garantizando una decodificacion sin perdidas respecto a su distribucion de muestreo.

El entrenamiento se realizo con el framework `uno-plus` en 4 nodos H200, usando rollouts autogenerados de OpenThoughts-3 (shards Arrow de 4K), tamano de bloque 8, una perdida de destilacion ponderada por posicion con peso `exp(-j/(B-1))` en la posicion `j` del bloque, 9375 pasos y `lr=5e-5`. La cabeza causal de rango 256 incluye una cabeza de confianza. El adaptador admite formas de borrador lineales (`bN`, bloque de N tokens) y arboles de borrador `T(F,K,Q)`.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base K2-Horizon-0.9B, con salidas identicas en distribucion a las del modelo base gracias a la verificacion sin perdidas.
- Aceleracion de inferencia mediante decodificacion especulativa con block diffusion: propone bloques de tokens en un forward pass y los verifica con el modelo base.
- Soporte de formas de borrador lineales (`b4`, `b8`, `b16`) y arboles de borrador `T(F,K,Q)` para ajustar el equilibrio entre aceptacion y coste de verificacion.
- Cabeza de confianza para condicionar la extension del borrador propuesto.
- Integracion con el motor de servicio SGLang unificado del repositorio `uno-plus`.
- Capacidades de razonamiento, codigo y matematicas evaluadas a traves de los benchmarks del modelo base (GSM8K, MATH500, HumanEval, MBPP, MT-Bench, GPQA y otros en la suite de 12 benchmarks).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada (depende del modelo base).

## Casos de uso

- Servicio de generacion de texto de baja latencia: el adaptador acelera la inferencia de un modelo de 0,9B hasta 1,65x en concurrencia 8, lo que permite reducir coste por token en despliegues con muchos usuarios concurrentes sin cambiar las salidas del modelo base.
- Atencion al cliente automatizada: el modelo base puede gestionar conversaciones multi-turno y el adaptador reduce la latencia percibida; en entradas de 16K tokens el speedup medido es de 1,50x-1,56x segun concurrencia, adecuado para historiales largos.
- Generacion de codigo en pipelines de CI/CD: al mantener exactamente la distribucion del modelo base, se puede usar para autocompletado o generacion de tests en produccion donde la fidelidad de las salidas es un requisito, con el beneficio de throughput del adaptador.
- Razonamiento matematico en lote: los benchmarks GSM8K y MATH500 forman parte de la evaluacion del adaptador; el speedup de 1,52x-1,65x en concurrencias 8-32 reduce el tiempo de ejecucion de evaluaciones o generacion de soluciones a gran escala.
- Servicio de chat con contexto largo: en entradas de 32K tokens el speedup alcanza 1,56x-1,63x, util para asistentes que procesan documentos extensos con un modelo pequeno y economico.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio `uno-plus` incluye una suite de 12 benchmarks y scripts de evaluacion que permiten medir precision y longitud de aceptacion frente a la linea base autoregresiva en el mismo hardware.
- Despliegue en infraestructura con GPU H200 o similar: el adaptador esta optimizado para el motor SGLang del repositorio, con configuracion recomendada `b8` (y `b16` en concurrencia 1), lo que simplifica el despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son de rendimiento del adaptador frente a la linea base autoregresiva del mismo modelo base, medidos en una GPU NVIDIA H200 con `T=1.0`, `top-p=0.95`, `top-k=20` y maximo 4096 tokens nuevos.

Throughput (media geometrica de `tok/s` sobre GSM8K, MATH500, HumanEval, MBPP y MT-Bench):

| Concurrencia | 1 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| Speedup | 1,60x | 1,65x | 1,61x | 1,52x | 1,41x |
| Mejor forma | `b16` | `b8` | `b8` | `b8` | `b8` |

Longitud de aceptacion media por ciclo de borrador-verificacion:

| Forma | `b4` | `b8` | `b16` | `T(8,16,16)` | `T(16,32,32)` | `T(16,64,64)` |
|---|---|---|---|---|---|---|
| Longitud de aceptacion | 3,64 | 4,30 | 4,52 | 4,55 | 4,92 | 5,20 |

SPEED-Bench (speedup sobre la linea base AR con `b8`, hasta 4096 tokens nuevos, TP1 en H200):

| Longitud de entrada | C=1 | C=8 | C=16 | C=32 | C=64 |
|---|---|---|---|---|---|
| 1K | 1,31x | 1,33x | 1,33x | 1,32x | 1,18x |
| 2K | 1,34x | 1,34x | 1,36x | 1,37x | 1,25x |
| 8K | 1,46x | 1,47x | 1,51x | 1,55x | 1,51x |
| 16K | 1,50x | 1,53x | 1,53x | 1,55x | 1,56x |
| 32K | 1,56x | 1,62x | 1,58x | 1,63x | 1,62x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio del adaptador ocupa 0,7 GB; el modelo base de 0,9B parametros en precision completa rondaria los 1,8 GB en fp16, pero la informacion proporcionada no detalla el formato de pesos ni la cuantizacion del modelo base.
- GPU recomendadas: las mediciones publicadas se realizaron en una NVIDIA H200 con TP1. No se han publicado datos para otras GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por el tamano del modelo base (0,9B) es plausible en GPU de consumo con cuantizacion, pero no hay datos publicados que lo acrediten.
- Opciones de despliegue: motor SGLang unificado del repositorio `uno-plus` (unica opcion documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: speedup de 1,60x-1,65x en concurrencia 1-8 y 1,41x en concurrencia 64 frente a la linea base AR en H200; longitud de aceptacion de 3,64 a 5,20 tokens segun forma de borrador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores de decodificacion especulativa ni con modelos de tamano similar.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base IFM/K2-Horizon-0.9B descargado por separado y el motor SGLang del repositorio `uno-plus`; no funciona con inferencia estandar de Hugging Face Transformers.
- El speedup medido es menor en concurrencias altas (1,41x en C=64 frente a 1,65x en C=8) y en entradas cortas (1,31x-1,33x en 1K frente a 1,56x-1,63x en 32K).
- Las mediciones de rendimiento se realizaron exclusivamente en una NVIDIA H200 con TP1; el comportamiento en otras GPU no esta documentado.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial.
- Los idiomas soportados no estan disponibles; dependen del modelo base.
- El modelo base tiene 0,9B parametros, por lo que su calidad de razonamiento y generacion es limitada en comparacion con modelos de mayor tamano, aunque el adaptador no altera sus salidas.
- El adaptador no modifica la distribucion del modelo base (verificacion sin perdidas), por lo que no corrige sesgos ni alucinaciones del modelo base.
- La evaluacion de precision requiere descargar la suite de 12 benchmarks del repositorio `uno-plus`; GPQA esta restringido y exige aceptar sus terminos en el Hub y ejecutar `huggingface-cli login`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IFM/K2-Horizon-0.9B-Uno-Plus
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Repositorio `uno-plus`: https://github.com/MBZUAI-IFM/uno-plus
- Scripts de entrenamiento: https://github.com/MBZUAI-IFM/uno-plus/tree/main/scripts/k2h-0.9b
- Dataset GPQA (restringido): https://huggingface.co/datasets/Idavidrein/gpqa
