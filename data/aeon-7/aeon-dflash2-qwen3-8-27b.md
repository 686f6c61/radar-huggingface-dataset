# AEON-7/AEON-DFlash2-Qwen3.8-27B

## Resumen

AEON DFlash 2 para Qwen3.8-27B es un *drafter* de decodificacion especulativa (speculative decoding) desarrollado por AEON-7, afinado a partir de `z-lab/Qwen3.8-27B-DFlash2` (espejo de `incoai/Qwen3.8-27B-DFlash2`, Apache-2.0) para acelerar la inferencia del modelo objetivo `AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED`. No es un modelo de chat autonomo: se ejecuta junto al modelo objetivo, propone hasta nueve tokens en una sola pasada paralela y el modelo de 27B los verifica, aceptando los que coinciden.

La relevancia actual reside en que reduce la latencia de generacion sin sacrificar la distribucion de salida del modelo objetivo (la verificacion por *rejection sampling* mantiene la correccion por construccion). El repositorio distribuye dos precisiones: un empaquetado NVFP4 W4A16 (1,93 GB) para NVIDIA Blackwell con vLLM, y pesos BF16 (3,85 GB) en la carpeta `bf16/` para el resto de arquitecturas y motores. El acceso es *gated* manual y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de decodificacion especulativa (DFlash 2, block-diffusion), hasta 9 tokens por pasada paralela |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits en MLP, activaciones de 16 bits) y BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4 W4A16 en la raiz; BF16 en `bf16/`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash 2 (Inco AI y z-lab), con un esquema de *block-diffusion* que genera hasta nueve tokens candidatos en una unica pasada paralela. El modelo objetivo de 27B verifica esos candidatos simultaneamente mediante *rejection sampling*, de modo que la correccion de la salida respecto al objetivo se mantiene por construccion. El drafter fue afinado sobre `z-lab/Qwen3.8-27B-DFlash2` con el objetivo de adaptarlo a como se sirve realmente el modelo `AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED`.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La version v1.0 (lk4) se publico el 2026-10-05 y los pesos se actualizaron en las primeras horas del lanzamiento del paso 690 al paso 753. El autor reporta que lk4 acepta un +0,7 % mas de tokens redactados que lk3 en modo offline (IC 95 %: [+0,47, +1,00]) y un +4,87 % frente al drafter stock de z-lab en BF16.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa: propone hasta nueve tokens por pasada paralela que el modelo objetivo verifica.
- Verificacion sin perdida por construccion: el objetivo decide cada token final mediante *rejection sampling*.
- Integracion con vLLM para el empaquetado NVFP4 W4A16 en NVIDIA Blackwell (DGX Spark, GB10).
- Compatibilidad con motores y arquitecturas distintas de Blackwell mediante los pesos BF16 de `bf16/`.
- Soporte de `transformers` y `text-generation-inference` (tags del repositorio).
- No es un modelo de chat autonomo: no genera respuestas por si solo ni soporta tool calling, agentes ni razonamiento multi-paso de forma independiente.
- Capacidad multilingue limitada al ingles (`en`).

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM sobre NVIDIA Blackwell: desplegar el drafter NVFP4 junto al objetivo de 27B para reducir la latencia por token en servicios de generacion de texto, aprovechando que el empaquetado W4A16 ocupa 1,93 GB.
- Servicio de chat interactivo de un solo usuario: el autor reporta 32,7 tok/s frente a 10,1 tok/s de decodificacion plana a T=0,6 (medicion no emparejada), lo que mejora la percepcion de fluidez en respuestas largas.
- Atencion a clientes con multiples usuarios concurrentes: el autor reporta 217 tok/s de salida total con 16 usuarios concurrentes en una DGX Spark, frente a 181 del drafter stock y 112 sin especulacion.
- Generacion de codigo asistida de baja latencia: al acelerar la decodificacion sin alterar la distribucion del objetivo, es adecuado para autocompletado y generacion de codigo donde importa el tiempo hasta el primer token y el throughput.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: sirve como referencia reproducible para comparar aceptacion offline y ganancias de velocidad frente a DFlash 2 stock.
- Despliegue en entornos no Blackwell: usar los pesos BF16 de `bf16/` (3,85 GB) en motores compatibles con `transformers` o TGI cuando no se dispone de GPU Blackwell con soporte NVFP4.
- Investigacion sobre *block-diffusion* aplicada a drafting: el modelo permite estudiar tasas de aceptacion por categoria y temperatura (T=0,6 y T=1,0) con datos publicados por el autor.

## Benchmarks y rendimiento

Datos reportados por el autor (medidos con lk3, la etapa de entrenamiento anterior; lk4 acepta +0,7 % mas tokens redactados en offline):

| Metrica | AEON DFlash 2 | DFlash 2 stock (z-lab) | Decodificacion plana |
|---|---|---|---|
| Tok/s a T=0,6, 1 usuario | +21,1 % sobre stock [+19,6, +22,5] | referencia | 10,1 tok/s |
| Tok/s a T=1,0, 1 usuario | +34,6 % sobre stock [+31,5, +37,7] | referencia | no disponible |
| Tok/s a T=0,6, 1 usuario (absoluto) | 32,7 tok/s | no disponible | 10,1 tok/s (3,24x mas lento) |
| Tok/s totales, 16 usuarios concurrentes | 217 tok/s | 181 tok/s | 112 tok/s |
| Aceptacion offline (lk4 vs stock BF16) | +4,87 % | referencia | no aplica |

Notas: las cifras absolutas se midieron en una unica NVIDIA DGX Spark con el objetivo `AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED`. Los multiplos frente a decodificacion plana son no emparejados (537 prompts con especulacion a T=0,6 frente a 72 sin especulacion). No hay resultados de MMLU, HumanEval ni GSM8K porque el modelo no es un generador autonomo.

## Requisitos de hardware

- VRAM del drafter: 1,93 GB en NVFP4 W4A16 (Blackwell) y 3,85 GB en BF16.
- VRAM total: debe sumarse la del modelo objetivo de 27B, no incluida en estas cifras.
- GPU recomendadas: NVIDIA Blackwell (DGX Spark, GB10) para el empaquetado NVFP4 con vLLM; cualquier arquitectura con soporte BF16 para la carpeta `bf16/`.
- GPU de consumo: no hay datos especificos; el drafter BF16 de 3,85 GB podria caber en GPUs de consumo, pero el objetivo de 27B condiciona el requisito real.
- Motores de despliegue: vLLM (NVFP4 en Blackwell), `transformers` y text-generation-inference (BF16).
- Latencia y throughput: 32,7 tok/s a T=0,6 con 1 usuario y 217 tok/s totales con 16 usuarios concurrentes en una DGX Spark (mediciones lk3).

## Comparativa con modelos similares

| Modelo | Tipo | Precision / tamano | Rendimiento | Licencia | Acceso |
|---|---|---|---|---|---|
| AEON-7/AEON-DFlash2-Qwen3.8-27B | Drafter especulativo | NVFP4 1,93 GB / BF16 3,85 GB | +21,1 % a T=0,6 y +34,6 % a T=1,0 sobre stock (lk3) | Apache-2.0 | Gated manual |
| z-lab/Qwen3.8-27B-DFlash2 (incoai) | Drafter especulativo | BF16 | Referencia stock | Apache-2.0 | Abierto |
| Decodificacion plana sin drafter | Sin especulacion | Depende del objetivo | 10,1 tok/s a T=0,6, 1 usuario; 112 tok/s a 16 usuarios | No aplica | No aplica |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED` (o compatible) para funcionar; no genera respuestas por si solo.
- Acceso restringido: descarga *gated* con revision manual; los suscriptores de LotusMake obtienen aprobacion automatica con la palabra de acceso comunitaria.
- Version temprana: v1.0 es un lanzamiento *early access* proporcionado tal cual, sin garantia; los pesos se actualizaron el mismo dia del lanzamiento (paso 690 a 753).
- Mediciones incompletas: las cifras de velocidad servida corresponden a lk3, no a lk4; el benchmark completo por categoria y concurrencia esta pendiente.
- Comparaciones no emparejadas: los multiplos frente a decodificacion plana usan tamanos de muestra distintos (537 frente a 72 prompts) y el autor advierte que su comprobacion de precision esta dominada por limites de 512 tokens en la linea base.
- Idioma: solo ingles (`en`).
- Licencia: Apache-2.0, pero el autor exige conservar los archivos LICENSE y NOTICE y dar credito a AEON-7 y a z-lab / Inco AI al compartir el modelo o derivados.
- Sin datos publicados de sesgos, alucinacion o contexto maximo; al ser un drafter, el riesgo de alucinacion depende del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/AEON-DFlash2-Qwen3.8-27B
- Modelo base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Espejo del base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Objetivo asociado: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Blog de DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
- LotusMake (soporte y acceso): https://lotusmake.com/c/aeon-forge
- Suscripcion LotusMake: https://lotusmake.com/support
