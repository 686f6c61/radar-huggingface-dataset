# hletrd/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantizacion del modelo NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El modelo emplea block floating point (bfloat4_b y bfloat8_b) en las capas de atencion, DeltaNet y MLP, manteniendo el resto de tensores en bf16. El resultado es un checkpoint de aproximadamente 17,6 GB empaquetado en formato BFP4, frente a los 30,9 GB de la variante BFP8 y al peso completo en bf16.

El modelo resuelve el problema de desplegar un LLM de 27.356.728.560 parametros en hardware NPU de Tenstorrent con perdida de calidad controlada: la divergencia media en KL respecto a la referencia bf16 es de 0,02909 para BFP4 y 0,00071 para BFP8, medida sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

Es relevante porque demuestra un pipeline completo de cuantizacion especifica para la arquitectura Tensix, con scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y un demo de generacion integrado en tt-metal v0.81.1. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (derivada de Qwen3.8-27B); pesos empaquetados para Tensix |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion, DeltaNet y MLP; LM head en bfloat8_b; resto bf16) y BFP8 (bfloat8_b en atencion, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (`quant4.json`, `model.safetensors.index.json`); empaquetado adicional para ttnn |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base NousResearch/Arete-27B, que a su vez es un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B. La arquitectura de origen es un transformer de 27.356.728.560 parametros que incorpora capas DeltaNet junto con atencion, segun se deduce de la nomenclatura de los tensores cuantizados (`attention`, `DeltaNet`, `MLP`). No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

La innovacion tecnica del release es la cuantizacion en block floating point orientada al hardware Tensix: se aplica bfloat4_b o bfloat8_b a las matrices de atencion, DeltaNet y MLP, se mantiene el LM head en bfloat8_b (en la variante BFP4) y el resto de tensores en bf16. El repositorio incluye utilidades para empaquetar matrices en formato ttnn (`pack_tensix.py`) y verificar la rejilla empaquetada (`verify_grid.py`), ademas de un demo de generacion de texto dentro del arbol de tt-metal v0.81.1 (`models/demos/qwen38_27b_qb2/demo/text_demo.py`).

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano (idiomas cubiertos por la evaluacion KL); otros idiomas no verificados.
- Razonamiento y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Cuantizacion de precision mixta con perdida de calidad medida y documentada (KL frente a bf16).
- Ejecucion en GPU/CPU via transformers con `dtype="bfloat16"` y `device_map="auto"`.
- Ejecucion en NPU Tenstorrent Tensix mediante ttnn (bfloat4_b / bfloat8_b) y el demo de tt-metal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` y ejecutar el demo de tt-metal para servir generacion de texto en hardware Tensix, aprovechando el empaquetado nativo bfloat4_b/bfloat8_b.
- Inferencia en GPU con transformers: usar la carpeta cuantizada con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16", device_map="auto")` para prototipado rapido sin necesidad de hardware Tenstorrent.
- Evaluacion de impacto de cuantizacion: comparar BFP4 (KL 0,02909) y BFP8 (KL 0,00071) frente a bf16 sobre WikiText-2 y Wikipedia en coreano para decidir el compromiso tamano/calidad en produccion.
- Generacion de texto bilingue ingles-coreano: el modelo ha sido validado en ambos idiomas, por lo que es adecuado para asistentes o resumenes en esos mercados.
- Chat multi-turno: la plantilla de chat esta soportada y el checkpoint se evalua tanto en texto plano como con plantilla, lo que permite integrarlo en interfaces conversacionales.
- Investigacion en cuantizacion de LLM: reutilizar `pack_tensix.py` y `verify_grid.py` como referencia para empaquetar otros modelos en formato Tensix y medir la divergencia KL.
- Despliegue con restricciones de memoria: la variante BFP4 ocupa 17,6 GB empaquetada frente a 30,9 GB de BFP8, lo que reduce los requisitos de VRAM/DRAM para servir el modelo.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 17,596 | 30,963 |
| KL media frente a BF16 | 0,02909 | 0,00071 |
| Cobertura de la evaluacion KL | 16.240 posiciones (WikiText-2 test, Wikipedia en coreano; texto plano y plantilla de chat) | idem |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a `BENCHMARKS.md` para la comparacion completa, pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 empaquetado ocupa 17,596 GB; BFP8 ocupa 30,963 GB. El peso completo en bf16 no se indica, pero el repo total es de 106,0 GB (incluye ambas carpetas y pesos auxiliares).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, BFP4 requiere al menos ~18 GB de memoria para los pesos, por lo que encaja en GPUs de 24 GB o mas (p. ej. RTX 4090) y en A100/H100 para mayor margen.
- Cabe en consumer GPU: si, la variante BFP4 en GPUs de 24 GB o superiores; BFP8 requiere ~31 GB, fuera del rango de consumer habitual.
- Acelerador objetivo: Tenstorrent Tensix mediante ttnn (bfloat4_b / bfloat8_b) y tt-metal v0.81.1.
- Opciones de despliegue: transformers (GPU/CPU), ttnn sobre Tensix, demo `text_demo.py` de tt-metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (este) | 27.356.728.560 | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | KL 0,02909 (BFP4) y 0,00071 (BFP8) frente a bf16 |
| NousResearch/Arete-27B | 27B (aprox.) | no disponible | bf16 | no disponible en esta ficha | Modelo base SFT de Qwen3.8-27B |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | bf16 y otras | no disponible en esta ficha | Modelo original del que deriva Arete |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media en KL de 0,02909 frente a bf16; para tareas sensibles a la precision conviene usar BFP8 (KL 0,00071) o el modelo base en bf16.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en castellano u otros idiomas no esta verificado.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: inherente a los LLM; no se aportan metricas de fidelidad en la informacion disponible.
- La longitud de contexto no se especifica; no asumir la del modelo base sin verificacion.
- El uso esta pensado para hardware Tenstorrent Tensix; en GPU el checkpoint se carga en bf16, por lo que se pierde la ventaja de tamano de la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base NousResearch/Arete-27B y los avisos de `NOTICE`.
- El repo incluye dos carpetas (BFP4 y BFP8) y scripts auxiliares; descargar solo la variante necesaria para evitar los 106 GB completos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks (referenciado en la model card): `BENCHMARKS.md` en el repositorio del modelo
- Licencia: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/LICENSE
