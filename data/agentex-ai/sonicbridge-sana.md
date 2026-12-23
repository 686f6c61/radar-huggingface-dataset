# agentex-ai/SonicBridge-Sana

## Resumen

SonicBridge-Sana (`v0.1` Research Preview) es un puente de reemplazo del codificador de texto (text-encoder bridge) para el modelo de difusion Apache-2.0 `Sana_Sprint_0.6B_1024px_diffusers`, publicado por agentex-ai. Sustituye al codificador `Gemma-2-2B` (2.614,3 M de parametros, unos 5,23 GB en FP16) por un codificador ligero y bilingue ingles-chino sin traductor intermedio, basado en `intfloat/multilingual-e5-small` (117,7 M) mas un modulo CrossLingualBridge de 14,03 M de parametros.

El objetivo es reducir drasticamente el coste de computo y memoria del pipeline text-to-image manteniendo la fidelidad semantica de los embeddings de condicionamiento. La variante recomendada, `SonicDecision-Nano`, ocupa 88,1 M de parametros (29,7 veces menos que Gemma-2-2B) y codifica en 31,2 ms frente a 254,8 ms del profesor, con una similitud coseno de tokens de 0,925 en ingles y chino. El modelo se distribuye bajo licencia Apache 2.0, con pesos en `.pt` y un grafo ONNX exportado de 56,3 MB en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente Perceiver de cross-attention sobre `multilingual-e5-small` (encoder transformer) con modulo CrossLingualBridge (`d_h=512`, `n_layers=3`, `out_len=64` y `mask_head` aprendido); variante Nano con backbone `SonicDecision-Nano` (`d_h=640`, 4 capas) |
| Parametros totales | 131,7 M (`bridge_e5.pt`, ~263,5 MB FP16) / 88,1 M (`bridge_nano.pt`, 63,5 MiB en Q8_0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el puente produce `out_len=64` tokens de salida; la longitud de entrada no se especifica) |
| Tipos de cuantizacion | Q8_0 (backbone Nano, 63,5 MiB); FP16 (pesos `bridge_e5.pt`); FP32 (ONNX exportado, 56,3 MB) |
| Idiomas soportados | Ingles (en) y chino (zh), sin traductor intermedio |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), ONNX (`bridge_e5.onnx`), LUT JSON (`nano_vocab_map.json`) |

## Arquitectura y entrenamiento

El componente principal es un CrossLingualBridge de tipo Perceiver con cross-attention: proyecta los embeddings del encoder `multilingual-e5-small` (o del backbone `SonicDecision-Nano`) a una secuencia de 64 tokens compatibles con la interfaz de condicionamiento que espera `Sana_Sprint_0.6B`, e incluye una cabeza `mask_head` que predice la mascara de tokens validos. La variante Nano anade un mapa de vocabulario exacto de 100.213 filas (`nano_vocab_map.json`) que elimina las 41.761 advertencias de tokens fuera de vocabulario (OOV) que aparecian al usar el backbone Nano con el vocabulario de e5.

El entrenamiento se realizo sobre 6.000 pares visuales paralelos balanceados EN-ZH (2.500 del corpus `opus-100` en-zh y 3.500 plantillas de escenas fotograficas emparejadas) durante 4.500 pasos. La funcion de perdida combina estandarizacion por dimension respecto al profesor, MSE sobre tokens validos, perdida coseno, BCE para `mask_head`, consistencia pooled EN↔ZH y regularizacion unidireccional SADL (Supply And Demand Loss) para evitar el colapso semantico. El profesor de destilacion es `Gemma-2-2B`.

## Capacidades

- Codificacion de texto bilingue EN/ZH para condicionamiento de generacion text-to-image, sin paso de traduccion intermedio.
- Destilacion de conocimiento del codificador `Gemma-2-2B` hacia un encoder 19,8 veces menor (e5) o 29,7 veces menor (Nano).
- Generacion de imagenes de 1024x1024 en 2 pasos a traves del pipeline `Sana_Sprint_0.6B_1024px_diffusers`.
- Prediccion de mascara de tokens validos mediante `mask_head`.
- Exportacion a ONNX con desnormalizacion `T_MEAN`/`T_STD` ya incorporada en el grafo.
- Consistencia cross-lingual: coseno pooled EN↔ZH de 0,9930 en e5 y 0,9878 en Nano exacto.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un codificador de texto para difusion.

## Casos de uso

- Generacion de imagenes en produccion con presupuesto de VRAM reducido: sustituir Gemma-2-2B por `bridge_e5.pt` libera unos 5 GB de memoria del pipeline, permitiendo servir Sana Sprint en GPUs consumer como la RTX 4090.
- Aplicaciones bilingues EN/ZH sin traductor: prompts en chino se codifican directamente con una consistencia cross-lingual de 0,9930, evitando errores de traduccion en dominios visuales especializados.
- Inferencia en el borde o en CPU: el grafo ONNX de 56,3 MB en FP32 y la variante Nano en Q8_0 (63,5 MiB) permiten ejecutar el codificador en entornos sin GPU dedicada.
- Pipelines de generacion en 2 pasos de baja latencia: con 31,2 ms de codificacion frente a 254,8 ms del profesor, el cuello de botella del text encoder se reduce 8,2 veces, relevante en servicios interactivos.
- Investigacion en destilacion de encoders de texto para difusion: el repositorio documenta metricas de rango efectivo (eRank), coseno inter-pares y perdida SADL, utiles como referencia metodologica.
- Prototipado rapido de interfaces text-to-image en chino e ingles: el CLI `ezai t2i` con `--ckpt bridge_e5.pt` permite generar imagenes 1024x1024 con un solo comando.

## Benchmarks y rendimiento

Metricas verificadas por el autor en Colab L4:

| Metrica | Gemma-2-2B (profesor) | e5-small + Bridge (EN / ZH) | Nano exacto LUT (d_h=640) |
|---|---:|---:|---:|
| Parametros | 2.614,3 M | 131,7 M (19,8x) | 88,1 M (29,7x) |
| Latencia de codificacion | 254,8 ms | no disponible | 31,2 ms (8,2x) |
| Coseno de tokens (EN / ZH) | 1,000 | 0,946 / 0,944 | 0,925 / 0,925 |
| Coseno pooled EN↔ZH | no disponible | 0,9930 | 0,9878 |
| Rango efectivo (eRank) | 134,85-163,31 | 99,30 / 99,70 | 60,56 / 60,84 |
| Coseno medio entre pares | 0,001-0,004 | 0,020 / 0,020 | 0,017 / 0,018 |
| Perdida SADL final | no disponible | 0,0073 | 0,0122 |

No se han publicado resultados de benchmarks estandarizados (GenEval, DPG-Bench, T2I-CompBench) en la informacion disponible; el autor indica que estan pendientes para la proxima version.

## Requisitos de hardware

- VRAM estimada para el codificador: unos 264 MB en FP16 (`bridge_e5.pt`) y unos 64 MB en Q8_0 (`bridge_nano.pt`); el ONNX FP32 ocupa 56,3 MB en disco.
- El pipeline completo suma el coste de `Sana_Sprint_0.6B_1024px_diffusers`, que no se detalla en la informacion disponible.
- GPU recomendadas: el autor verifico metricas en una NVIDIA L4 de Colab; al sustituir Gemma-2-2B (5,23 GB FP16) por el puente, el pipeline cabe con holgura en GPUs consumer como la RTX 4090.
- Opciones de despliegue: libreria `diffusers`, grafo ONNX (`bridge_e5.onnx`) y CLI `ezai t2i`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de difusion).
- Latencia: 31,2 ms de codificacion en L4 para Nano exacto y 254,8 ms para Gemma-2-2B; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicBridge-Sana (e5) | 131,7 M | no disponible | Coseno tokens 0,946/0,944; latencia no disponible | Apache 2.0 | Hugging Face, ONNX |
| SonicBridge-Sana (Nano) | 88,1 M | no disponible | Coseno tokens 0,925/0,925; 31,2 ms | Apache 2.0 | Hugging Face |
| Gemma-2-2B (profesor) | 2.614,3 M | no disponible | Coseno tokens 1,000; 254,8 ms | Gemma Terms | Hugging Face |
| multilingual-e5-small (base) | 117,7 M | no disponible | No aplica directo a Sana sin puente | MIT | Hugging Face |

La comparativa se limita al profesor y al encoder base, ya que no se dispone de datos de otros puentes de reemplazo de text encoder para Sana.

## Limitaciones y advertencias

- Fidelidad inferior al profesor en modificadores secundarios poco frecuentes (poses raras, contenedores): el coseno de tokens baja a 0,925 en Nano frente a 1,000 de Gemma-2-2B.
- Sin benchmarks estandarizados publicados (GenEval, DPG-Bench, T2I-CompBench); las metricas son de similitud de embeddings, no de calidad de imagen.
- Solo soporta ingles y chino; otros idiomas no estan cubiertos.
- Version `v0.1` Research Preview: la API, los pesos y el formato pueden cambiar sin aviso.
- El nombre `SonicT2I-Nano` esta reservado para una arquitectura futura (JEPA-Render) y no corresponde a este modelo.
- Aunque la licencia es Apache 2.0, el pipeline base `Sana_Sprint_0.6B` y el encoder `multilingual-e5-small` tienen sus propias condiciones que deben verificarse antes de uso comercial.
- El modelo no es autonomo: requiere el pipeline `Sana_Sprint_0.6B_1024px_diffusers` para generar imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentex-ai/SonicBridge-Sana
- Modelo base (difusion): https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers
- Encoder base: https://huggingface.co/intfloat/multilingual-e5-small
- README en chino: https://huggingface.co/agentex-ai/SonicBridge-Sana/blob/main/README_zh.md
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
