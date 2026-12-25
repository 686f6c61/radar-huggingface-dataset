# Jetzu77/CellGen

## Resumen

CellGen es una familia de modelos generativos de difusión basados en Flow Matching, desarrollados por Jetzu77, diseñados para la síntesis y transformación de imágenes de hematología de células únicas (sangre periférica y médula ósea) capturadas con múltiples instrumentos de microscopía. El modelo resuelve el problema de la falta de datos etiquetados y la variabilidad entre escáneres en imagen celular, permitiendo generación desde ruido, tinción virtual (virtual staining) y fusión de sensores mediante condicionamiento multimodal.

La versión insignia, CellGenOmni v7, emplea un backbone Diffusion Transformer (`SiT-L/2`, 578,8 millones de parámetros) entrenado desde cero sobre latentes congelados de `FLUX.1 d16` (16 canales, factor 8, reducción de 256×256 a 32×32). Soporta un número variable de vistas V ∈ {1, 2, 3, 5} y tres modos de inferencia (`meta`, `cls`, `cls_spatial`) mediante guidance clasificador sin condición multi-condición incremental.

La relevancia actual del proyecto radica en que aborda de forma explícita la heterogeneidad entre instrumentos (scanners Giemsa, S-BIAD452, Cleanet IFC) y demuestra que es posible el "de-novo joint" de múltiples modalidades (BF + Fluorescencia) y la transferencia entre microscopios con calidad medida en FDBD, FID, PSNR y correlación de marcadores. Es un modelo de investigación (0 descargas, 0 likes en el momento de la consulta) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow Matching Diffusion Transformer (`Lightning-SiT`) con `2D RoPE`, `QK-Norm`, `RMSNorm`, `SwiGLU`, `REPA` y adaptadores duales `SuperBloom-L` |
| Parametros totales | 578,8 M (SiT-L/2, v7, v6a, v5a, v4); 465,9 M (Joint SiT-L/2 v6b); 169,5 M (SiT-B/2 v3, v2); 131,5 M (Joint SiT-B/2 v5b) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de imagen, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en `float32`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`float32`, pesos EMA, sin estado de optimizador) |

## Arquitectura y entrenamiento

CellGen utiliza un Diffusion Transformer estilo SiT (Scalable Interpolant Transformers) entrenado con Flow Matching en lugar de DDPM clásico. El backbone incorpora `2D RoPE` para posiciones espaciales, `QK-Norm` y `RMSNorm` para estabilidad, activaciones `SwiGLU`, una pérdida auxiliar `REPA` (representación alineada con un codificador congelado `DinoBloom-L`) y dos adaptadores `SuperBloom-L` anti-fuga: uno global vía cross-attention desacoplada con inicialización a cero y otro espacial de cuello de botella 16×16. El modelo opera sobre latentes de `FLUX.1 d16` congelados (16 canales, `f = 8`, 256×256 → 32×32).

El entrenamiento se realizó desde cero sobre distintos corpus incrementales: Corpus v2 (282k), Corpus v3 (431k), Corpus v4 (588k) y Corpus v4 paired. El número de pasos varía por checkpoint, entre 20.000 y 60.000. La inferencia se realiza con ODE de Heun de 30 pasos y guidance clasificador sin condición incremental multi-condición. El condicionamiento incluye tipo celular, instituto, microscopio/escáner, tejido (PB/BM), tinción, tamaño de píxel continuo (`um_per_px`) y opcionalmente z-scores de marcadores de superficie (vocabulario canónico de 12 marcadores en `ontology.json`). No se documenta RLHF ni DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Generación de imágenes de células hematológicas en tres modos: `meta` (síntesis pura desde ruido condicionada por metadatos), `cls` (añade vector CLS de referencia de `SuperBloom-L` para guiado morfológico o transferencia entre microscopios) y `cls_spatial` (añade adaptador espacial 16×16 para síntesis con layout bloqueado).
- Tinción virtual (virtual staining): transformación entre 7 tareas de modalidades, incluyendo 3→Giemsa con PSNR de 28,65 dB en v7.
- Fusión de sensores y generación conjunta de-novo de múltiples modalidades (BF + Fluorescencia).
- Inpainting y estimación de incertidumbre con K=4 muestras (correlación r=0,55 en v7).
- Generación variable en vistas (V ∈ {1, 2, 3, 5}) en la versión CellGenOmni v7.
- Condicionamiento por modalidad (hasta 16 modalidades en Corpus v4).
- Clasificación auxiliar de escáner e instituto (precisión 99,9% en v7).
- No soporta tool calling, agentes, lenguaje natural ni capacidades textuales.

## Casos de uso

- Síntesis de datos de entrenamiento para clasificadores de células: generar imágenes condicionadas por tipo celular, tinción y escáner para aumentar datasets etiquetados escasos (28 clases en Corpus v3), usando el modo `meta` con FID de 20,05 en v7.
- Tinción virtual en laboratorio: transformar imágenes de campo brillante (BF) a tinción Giemsa equivalente mediante el modo condicionado por tinción, útil cuando la tinción química no es viable (PSNR 22,01 dB en test V=2 de v7).
- Armonización entre microscopios: transferir el aspecto de una muestra entre escáneres (por ejemplo de S-BIAD452 a Giemsa) usando el modo `cls` con vector CLS de referencia, reduciendo la variabilidad de dominio en pipelines de análisis.
- Fusión multimodal de sensores: combinar BF y fluorescencia (o generar ambas de-novo en modo conjunto) para completar información faltante cuando solo está disponible una modalidad.
- Inpainting y reconstrucción de regiones dañadas: rellenar áreas ausentes u ocluidas de imágenes de frotis sanguíneos antes de análisis, con estimación de incertidumbre (K=4 muestras, r=0,55).
- Aumento de datos para investigación hematológica: generar muestras controladas de médula ósea (BM) o sangre periférica (PB) con parámetros de píxel (`um_per_px`) específicos, reproducible y trazable por metadatos.
- Evaluación de robustez de modelos: usar la generación multi-escáner y multi-institución para probar la sensibilidad de clasificadores a cambios de dominio.

## Benchmarks y rendimiento

| Modelo | Parametros | Pasos | FID | FDBD | CAS | Precision modalidad | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| CellGenOmni v7 (N015) | 578,8 M | 25.000 | 20,05 (`meta` 16-mod) | 133,0 (FDBD test V=2) | 92,7% | 99,9% | PSNR 22,01 dB (V=2); 3→Giemsa 28,65 dB; incertidumbre K=4 r=0,55 |
| v6a (N013) | 578,8 M | 35.000 | 20,58 | 197,7 | 91,6% | 99,8% | r=0,535 en 12 marcadores |
| v6b Joint (N014) | 465,9 M | 25.000 | No disponible | 160,2 | No disponible | No disponible | PSNR 21,85 dB; SSIM 0,599; media r=0,835 en 7 tareas de tinción virtual |
| v5a (N011) | 578,8 M | 35.000 | 22,18 | 217,7 | 90,6% | 97,9% | r=0,479 en 12 marcadores |
| v5b Joint (N012) | 131,5 M | 30.000 | No disponible | No disponible | No disponible | No disponible | PSNR 18,89 dB; SSIM 0,465; r=0,748 en 7 tareas |
| v4 (N008) | 578,7 M | 60.000 | 23,83 | 387,4 / 188,0 (`meta`/`cls`) | 86,6% | No disponible | PSNR/scanner 99,85%; r=0,531 en 11 marcadores |
| v3 (N007) | 169,5 M | 40.000 | 29,22 | 464,2 / 288,0 (`meta`/`cls`) | 75,0% | No disponible | Scanner 99,27%; r=0,484 en 11 marcadores |
| v2 (N005) | 169,5 M | 20.000 | 30,24 | 507,6 / 360,2 (`meta`/`cls`) | 85,3% | No disponible | Scanner 99,71% |

Nota del autor: FDBD (1024-d) y FID (2048-d) presentan sesgo de muestra finita cuando `n < d`, por lo que no son directamente comparables entre corpus. Las comparaciones entre modelos solo son justas en benchmarks emparejados por tarea (n=256) y de-novo conjunto de dos vías (n=128).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa para un transformer de 578,8 M en `float32` (repositorio de 13,0 GB), la inferencia requiere carga de pesos en float32 (aproximadamente 2,3 GB de pesos) más activaciones y latentes; no se documentan cifras medidas.
- GPU recomendadas: no disponible. Por tamaño de parámetros, sería desplegable en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB), pero esto no está confirmado por el autor.
- Cabe en consumer GPU: no confirmado; el repo ocupa 13,0 GB, por lo que la descarga completa sí cabe en disco consumer, pero no hay datos de VRAM de ejecución.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de imagen). La carga se realiza mediante `safetensors.torch.load_file` y las clases `CellGenOmni`/`CellGenUpgraded` del repositorio de código.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Dominio | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CellGenOmni v7 (Jetzu77) | 578,8 M | 256×256 → 32×32; 16 modalidades | FID 20,05; FDBD 133,0; CAS 92,7% | Apache-2.0 | Hugging Face (0 descargas) |
| v6a (Jetzu77) | 578,8 M | 16 modalidades | FID 20,58; FDBD 197,7; CAS 91,6% | Apache-2.0 | Hugging Face |
| v4 (Jetzu77) | 578,7 M | Corpus v3 (8 instrumentos, 28 clases) | FID 23,83; CAS 86,6% | Apache-2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos externos comparables en la información proporcionada; la comparativa se limita a versiones de la propia familia.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el modelo está entrenado sobre corpus de hematología (PB/BM) y puede reflejar la distribución de los datos de origen (instituciones y escáneres concretos).
- Riesgo de alucinación: como modelo generativo desde ruido, puede producir morfologías no realistas; el autor recomienda evaluar con FDBD/FID y evitar interpretación clínica directa.
- Limitaciones de contexto/idioma: no es un modelo de lenguaje; las etiquetas y vocabulario dependen de `ontology.json` (12 marcadores canónicos, 16 modalidades) y de los vocabularios del config.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y cumplimiento de los términos de la licencia; no se documentan restricciones adicionales.
- Caveats de producción: la comparación de FDBD entre corpus no es directa por sesgo de muestra finita (`n < d`); el modelo está en fase de investigación (0 descargas, 0 likes); los pesos se distribuyen en float32 sin cuantizaciones; no se documentan umbrales de calidad clínica ni validación regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/Jetzu77/CellGen
- Repositorio de código: https://github.com/Jetzu/CellGen
- Figuras del paper (incluidas en el repo): `figures/CellGen_N015_v7_omni_paper.png`, `figures/CellGen_N013_N014_v6_breakthrough_paper.png`, `figures/CellGen_N013_v6a_conditioning_and_novelty_paper.png`, `figures/CellGen_N011_v5a_multimodal_paper.png`, `figures/CellGen_N011_N012_virtual_staining_paper.png`, `figures/CellGen_phase2_scaling_paper.png`, `figures/CellGen_overview_paper.png`
