# hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-3.125BPW es una cuantización de alta precisión del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte. Utiliza el formato propietario HTR-W1.1 (generador `rdna24`), con cuantización trellis y refinado asimétrico guiado por la matriz de Fisher en las capas del MoE enrutado. El resultado es una representación de aproximadamente 3,125 bits por peso (bpw) en el MoE enrutado, manteniendo el tronco denso, los expertos compartidos y el `lm_head` en K4/K5.

El modelo está orientado a servir en streaming híbrido de alto rendimiento, con especial atención a plataformas con memoria unificada como AMD Strix Halo / DeepStrix y despliegues multi-GPU con SGLang. Incluye un DSpark Draft Head para decodificación especulativa y tablas de memoria Engram (lm4) diseñadas para residir en SSD o CPU (~95 GiB en disco, sin consumo de VRAM).

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño con una degradación de calidad muy contenida: en la evaluación docente-forzada de 6 dominios, la KL media es de 0,0738 (vista estándar) y el Top-1 es del 92,47 %, frente al 86,02 % de la variante de 1,55 bpw de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con tronco denso, expertos compartidos, Engram Memory Tables y DSpark Draft Head |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HTR-W1.1 K3Plus: K3.00/K4.00 en MoE enrutado, K4.00/K5.00 en tronco denso, BF16/FP32 en normas, routers y escalas |
| Idiomas soportados | No disponible (la evaluacion incluye un dominio multilingue) |
| Licencia | MIT |
| Formato de pesos | HTR (libreria `htr`), con subdirectorios `draft/`, `engram_ssd/` y `unquantized/` |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa. La cuantizacion HTR-W1.1 aplica K3.00 (`k4=12`) de forma uniforme a `w13` (gate+up) en las 40 capas y 384 expertos, y una asignacion asimetrica a `w2` (down_proj): K4.00 (`k4=16`) en 15 capas seleccionadas por el criterio de Fisher (L00, L01, L23, L27, L29–L39) y K3.00 en las 25 restantes, lo que da una media efectiva de 3,1250 bpw en el MoE enrutado. El tronco denso, los expertos compartidos y el `lm_head` se mantienen en K4.00/K5.00 con refinado bilateral de `H_out`; las normas, routers y escalas permanecen sin cuantizar en BF16/FP32.

Se incluye un DSpark Draft Head en HTR-W1.1 bajo `draft/` para decodificacion especulativa, y tablas de memoria Engram en `lm4` bajo `engram_ssd/`, pensadas para streaming desde SSD o CPU sin ocupar VRAM. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dominios de codigo, factual, razonamiento, documentos largos, multilingue y agentico, segun el conjunto de evaluacion publicado.
- Decodificacion especulativa mediante el DSpark Draft Head incluido.
- Soporte de streaming hibrido con tablas de memoria Engram en SSD/CPU.
- Capacidades agenticas evaluadas explicitamente (dominio Agentic 4k).
- Capacidades multilingues parcialmente evidenciadas por el dominio Multilingual 2k de la evaluacion.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Servicio de inferencia en memoria unificada: el modelo cabe en plataformas como AMD Strix Halo / DeepStrix gracias a la combinacion de cuantizacion de 3,125 bpw y tablas Engram en SSD, permitiendo ejecutar un MoE grande sin GPU dedicada de gran VRAM.
- Despliegue multi-GPU con SGLang: el formato esta disenado para serving de alto rendimiento en streaming hibrido, adecuado para entornos de produccion con varias GPU y requisitos de throughput elevados.
- Evaluacion de calidad de cuantizacion: los informes KL y Top-1/Top-5 permiten comparar variantes de la familia (1,55 / 1,65 / 3,125 bpw) sobre el mismo conjunto de tokens, util para decidir el punto de equilibrio entre memoria y fidelidad.
- Razonamiento y generacion de codigo: el dominio Code 4k obtiene un KL medio de 0,0232 y Top-1 del 97,47 %, lo que lo hace adecuado para tareas de generacion de codigo donde se prioriza la fidelidad al modelo docente.
- Procesamiento de documentos largos: el dominio Long-doc 8k muestra un KL medio de 0,0310 y Top-1 del 93,37 %, apto para tareas de comprension y resumen de contextos extensos.
- Flujos agenticos: el dominio Agentic 4k, aunque con mayor degradacion (KL 0,2634, Top-1 85,39 %), sigue siendo utilizable para pipelines de agentes donde el margen de error es tolerable.
- Investigacion sobre cuantizacion trellis y refinado por Fisher: el repositorio expone la especificacion completa (K3Plus) y los informes `kld4_report.json`, sirviendo como referencia reproducible para estudiar tecnicas de cuantizacion asimetrica en MoE.

## Benchmarks y rendimiento

Evaluacion docente-forzada con KL en float64 sobre vocabulario completo (129.280 tokens), 196.608 tokens de evaluacion, 68 pasadas. Vista estandar (todas las posiciones puntuadas):

| Dominio | Tokens | KL medio | KL p95 | Top-1 % | Top-5 % | PPL docente → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 32.760 | 0,2634 | 1,3158 | 85,39 | 96,50 | 8,101 → 7,703 |
| Code 4k | 32.760 | 0,0232 | 0,1011 | 97,47 | 99,89 | 1,359 → 1,369 |
| Factual 2k | 32.752 | 0,0555 | 0,2403 | 92,06 | 99,62 | 3,716 → 3,817 |
| Reasoning 2k | 32.752 | 0,0113 | 0,0357 | 97,20 | 99,93 | 2,133 → 2,133 |
| Long-doc 8k | 32.764 | 0,0310 | 0,1285 | 93,37 | 99,72 | 3,022 → 3,061 |
| Multilingual 2k | 32.752 | 0,0582 | 0,2141 | 89,33 | 99,57 | 10,103 → 10,250 |
| 5-domain estandar | 163.780 | 0,0358 | 0,1513 | 93,89 | 99,75 | 3,187 → 3,226 |
| 6-domain global | 196.540 | 0,0738 | 0,2672 | 92,47 | 99,20 | 3,723 → 3,730 |

Comparativa dentro de la familia de releases (mismo conjunto de evaluacion y harness, 6 dominios):

| Variante | bpw MoE enrutado | KL 6 dominios (estandar / sin solapamiento) | Top-1 % | Top-5 % |
|---|---:|---:|---:|---:|
| 1,55 bpw (base) | 1,55 | 0,2036 / 0,2055 | 86,02 | 97,33 |
| 1,65 bpw | 1,6450 | 0,1823 / 0,1829 | 86,74 | 97,62 |
| K3Plus 3,125 bpw (este repo) | 3,1250 | 0,0738 / 0,0695 | 92,47 | 99,20 |

## Requisitos de hardware

- Tamano del repositorio: 376,6 GB.
- Tablas Engram: ~95 GiB en disco (lm4), disenadas para SSD/CPU con cero VRAM.
- VRAM estimada para inferencia: no disponible de forma explicita; depende del reparto entre pesos en GPU y tablas Engram en SSD/CPU.
- GPU recomendadas: no disponible de forma especifica; el autor menciona AMD Strix Halo / DeepStrix (memoria unificada) y despliegues multi-GPU con SGLang.
- Cabe en GPU consumer: no disponible; la variante de 1,55 bpw de la familia esta disenada para caber en 128 GB de memoria unificada, pero esta de 3,125 bpw no indica ese dato.
- Opciones de despliegue: libreria `htr` (formato propietario), SGLang en multi-GPU; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL 6-dom / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-3.125BPW (este) | No disponible | No disponible | 0,0738 / 92,47 % | MIT | Hugging Face (64 descargas) |
| DeepSeek-V4.1-Flash-1214-HTR-1.55BPW | No disponible | No disponible | 0,2036 / 86,02 % | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-HTR-1.65BPW | No disponible | No disponible | 0,1823 / 86,74 % | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | Referencia docente | No disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks de modelos externos a la familia para una comparativa mas amplia.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL medio de 0,0738 en 6 dominios y Top-1 del 92,47 %, con mayor perdida en el dominio agentico (KL 0,2634, Top-1 85,39 %).
- El formato HTR es propietario de la libreria `htr`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El repositorio ocupa 376,6 GB y requiere estrategias de streaming (Engram en SSD/CPU) para caber en hardware con memoria limitada.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones de licencia comercial (la licencia es MIT, permisiva).
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni capacidades de tool calling, lo que impide garantizar su idoneidad en esos escenarios sin validacion previa.
- El modelo tiene 64 descargas y 0 likes en el momento de la consulta; es un artefacto reciente con poca validacion comunitaria.
- La evaluacion de calidad es docente-forzada (KL sobre logits) y no sustituye a una evaluacion generativa end-to-end en tareas reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 1,55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
- Variante 1,65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Informe de evaluacion: `kld4_report.json` (referenciado en la model card del repositorio)
