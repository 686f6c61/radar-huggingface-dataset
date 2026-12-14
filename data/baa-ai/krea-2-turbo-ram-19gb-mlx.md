# baa-ai/Krea-2-Turbo-RAM-19GB-MLX

## Resumen

Krea-2-Turbo-RAM-19GB-MLX es una compilación cuantizada en precisión mixta del modelo de difusión texto-a-imagen krea/Krea-2-Turbo, publicada por baa-ai mediante su procedimiento RAM Pipeline. El objetivo no es otro que permitir la inferencia nativa de un transformer de difusión de gran tamano en Apple Silicon a través de la librería mflux, sin depender de PyTorch ni de la ruta de compatibilidad MPS. El resultado es un checkpoint que reduce el transformer de 25,64 GB en bf16 a 18,84 GB, es decir, solo 1,36 veces más pequeno que el original.

La particularidad de esta build es que es deliberadamente conservadora: deja 184 de los 256 tensores lineales en bf16 y solo cuantiza 72 a 8 bits, con un promedio de 11,36 bits por peso. El autor la incluye "por completitud" y recomienda explícitamente las variantes de 9 GB o 8 bits para la mayoría de usuarios. Además, el codificador de texto Qwen3-VL y el VAE se mantienen en precisión completa porque cuantizarlos degrada el condicionamiento por prompt de forma medible.

El interés técnico reside en el mecanismo de carga: al ser un checkpoint de precisión mixta, mflux estándar lo cargaría mal, por lo que el repositorio incluye un mapa de bits por módulo (`ram_bits.json`) y un loader propio (`load_krea2_ram.py`) que reconstruye cada módulo a su ancho registrado y aborta si detecta una discrepancia. Está pensado para Macs con Apple Silicon y 48 GB o más de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (modelo base Krea-2-Turbo, destilado por timesteps); codificador de texto Qwen3-VL |
| Parametros totales | no disponible (el recuento del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín, group size 64; precisión mixta: 8 bits (72 tensores) y bf16 sin cuantizar (184 tensores); media de 11,36 bits |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | MLX (safetensors) para mflux Krea 2; incluye `ram_bits.json` y `load_krea2_ram.py` |
| Tamano del transformer | 18,84 GB (desde 25,64 GB en bf16) |
| Tamano total del repo | 27,40 GB (incluye text encoder bf16 y VAE) |
| Libreria | mlx (mflux >= 0.18, < 0.19) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo subyacente es Krea-2-Turbo, un transformer de difusión para generación de imágenes destilado por timesteps, lo que permite generar con solo 8 pasos de inferencia y guidance 1.0. Esta build concreta no reentrena nada: es una cuantización post-entrenamiento de los pesos, por lo que conserva la arquitectura, el codificador de texto Qwen3-VL y el VAE del modelo original.

El proceso RAM Pipeline sondeó los 256 tensores lineales del transformer a 2, 3, 4, 5, 6 y 8 bits, midió la relación señal-ruido de cuantización (SQNR) por tensor y resolvió una asignación tipo mochila contra un presupuesto de tamano. La curva resultante es en forma de U: las capas 0 y 27 reciben unos 5,4 bits y la parte media de la pila unos 4,7 bits, sin aplicar priors arquitectónicos. Las proyecciones K/V quedaron a 8 bits, Q/O a 6 bits y el grueso del MLP entre 4 y 4,7 bits. En esta build de 19 GB, sin embargo, la mayoría del transformer permanece en bf16 y solo una fracción se cuantiza a 8 bits, por lo que la innovación del pipeline queda en buena medida desactivada.

Una limitación metodológica declarada por el autor: la sensibilidad se midió solo sobre pesos (SQNR por tensor y ancho de bits), porque un transformer de difusión no tiene una ruta forward de `mlx_lm` para la sonda de activaciones habitual de RAM. Queda pendiente un control uniforme de 5 bits a bytes equivalentes.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 8 pasos de inferencia y guidance 1.0.
- Condicionamiento por prompt en inglés mediante el codificador Qwen3-VL mantenido en bf16.
- Generación determinista por semilla (parámetro `seed` expuesto en CLI y API Python).
- Control de resolución y número de pasos en la llamada de generación.
- Ejecución nativa en Apple Silicon vía mflux, sin PyTorch ni fallback MPS.
- Carga segura de pesos de precisión mixta mediante loader dedicado con verificación por módulo.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Prototipado visual en Mac: un disenador puede generar imágenes de referencia a 1024×1024 en local con 8 pasos, sin depender de servicios en la nube ni de GPU dedicada, aprovechando la memoria unificada de un Mac con 48 GB o más.
- Iteración de prompts con semilla fija: al exponer `seed`, permite comparar variaciones de prompt manteniendo la composición, útil para ajustar descripciones de estilo o iluminación.
- Generación de assets para documentación y blogs: imágenes de ilustración para entradas técnicas o README, generadas en lote desde un script Python con `load_ram_krea2`.
- Pruebas de concepto de pipelines texto-a-imagen en CI local: integrable en scripts de validación que comprueben que el pipeline de mflux y el loader funcionan tras actualizaciones de dependencias.
- Evaluación comparativa de políticas de cuantización: el repositorio publica métricas LPIPS, PSNR y CLIP por build, lo que lo convierte en un banco de pruebas para estudiar el impacto de la asignación de bits en modelos de difusión.
- Investigación sobre cuantización en Apple Silicon: sirve como referencia reproducible de precisión mixta con group size 64 y de las limitaciones de mflux para describir anchos de bits heterogéneos.
- Generación de material conceptual para videojuegos o narrativa: bocetos de personajes y escenarios en local, con la salvedad de que la licencia comunitaria condiciona el uso comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor: 10 prompts, semillas emparejadas, 1024×1024, 8 pasos, guidance 1.0, medidos en un M2 Ultra. LPIPS es distancia perceptual respecto a la referencia bf16 (menor es mejor).

| Build | Transformer | LPIPS ↓ | PSNR ↑ | CLIP ↑ | s/imagen |
|---|---|---|---|---|---|
| Uniforme 4 bits | 7,67 GB | 0,2423 | 19,2 | 34,50 | 56 s |
| RAM 9 GB | 9,19 GB | 0,2076 | 20,6 | 34,41 | 58 s |
| Mixta ajustada a mano 4/8 | 9,84 GB | 0,2102 | 20,3 | 34,42 | 57 s |
| RAM 11,4 GB | 11,44 GB | 0,1319 | 24,4 | 34,44 | 59 s |
| RAM 8 bits | 13,92 GB | 0,0630 | 29,2 | 34,22 | 59 s |
| bf16 (referencia) | 25,64 GB | referencia | referencia | 34,35 | 56 s |

Lectura crítica de los datos, según el propio autor: a 9 GB RAM iguala la receta ajustada a mano siendo 0,65 GB más pequena, pero la diferencia no es estadísticamente significativa (p = 0,89, n = 10). En presupuestos agresivos RAM pierde: una build de 7,4 GB obtuvo LPIPS 0,301 frente a 0,242 del uniforme de 4 bits (10/10 prompts, p = 0,001). El 8 bits no es perceptualmente sin pérdida (LPIPS 0,063, PSNR 29,2 dB). CLIP se mantiene plano en todas las builds (34,2–34,9, dentro del ruido). La cuantización no aporta velocidad: todas las variantes tardaron entre 56 y 60 s por imagen, y bf16 fue la más rápida con 55,7 s, porque la generación está limitada por atención y la aritmética de atención no se cuantiza.

No se han publicado resultados de benchmarks en la información disponible para esta build concreta de 19 GB; la tabla anterior corresponde a la familia RAM del mismo autor.

## Requisitos de hardware

- Mac con Apple Silicon (M1 o posterior); imprescindible, no hay ruta CUDA ni ROCm.
- 48 GB o más de memoria unificada recomendados para esta build de 19 GB de transformer más text encoder y VAE en bf16.
- Repositorio completo: 27,40 GB en disco.
- Dependencia fija: `mflux>=0.18,<0.19`; versiones anteriores no soportan Krea 2.
- Despliegue exclusivamente mediante mflux con el loader incluido (`load_krea2_ram.py`); no compatible con vLLM, TGI, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia de referencia en M2 Ultra: en torno a 56–60 s por imagen a 1024×1024 y 8 pasos; el autor no reporta throughput agregado.
- Para Macs con menos memoria, el propio autor recomienda las builds de 9 GB o 8 bits de la misma familia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano transformer | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Turbo-RAM-19GB-MLX (esta ficha) | Difusión texto-a-imagen, MLX precisión mixta | 18,84 GB | no disponible | krea-2-community-license | Hugging Face, requiere loader propio |
| Krea-2-Turbo (bf16) | Difusión texto-a-imagen, referencia | 25,64 GB | no disponible | krea-2-community-license | Hugging Face |
| Krea-2-Turbo RAM 9 GB | Difusión texto-a-imagen, MLX precisión mixta | 9,19 GB | no disponible | krea-2-community-license | Hugging Face, misma familia |
| Krea-2-Turbo RAM 8 bits | Difusión texto-a-imagen, MLX cuantizado uniforme 8 bits | 13,92 GB | no disponible | krea-2-community-license | Hugging Face, misma familia |

No se dispone de datos en la información proporcionada para comparar con modelos de difusión de otros autores (por ejemplo, familias SDXL o Flux); esa comparación queda como no disponible.

## Limitaciones y advertencias

- Esta build concreta apenas cuantiza: 184 de 256 tensores siguen en bf16, por lo que su ventaja de memoria es marginal (1,36×) frente al modelo original.
- Requiere obligatoriamente el loader incluido; mflux estándar registrará mal los pesos al no poder representar anchos de bits heterogéneos con un único entero.
- Solo funciona en Apple Silicon con mflux en el rango 0.18.x; no hay soporte para CUDA, ROCm ni otras librerías de inferencia.
- Modelo destilado por timesteps: usar 8 pasos y guidance 1.0; aumentar los pasos no mejora el resultado.
- Solo admite prompts en inglés según los metadatos del repositorio.
- El 8 bits no es perceptualmente sin pérdida: LPIPS 0,063 y PSNR 29,2 dB frente a bf16.
- La cuantización no reduce latencia: todas las builds medidas rondan 56–60 s por imagen en M2 Ultra.
- La sonda de sensibilidad se midió solo sobre pesos, no sobre activaciones, por ausencia de ruta forward compatible; los resultados podrían variar con un control uniforme de 5 bits aún pendiente.
- Riesgo de alucinación visual y de artefactos propios de modelos de difusión; no se documentan sesgos específicos en la información disponible.
- La licencia Krea 2 Community License Agreement impone condiciones al uso comercial; debe revisarse en el enlace oficial antes de cualquier despliegue productivo.
- Es una versión modificada del modelo Krea (solo cuantización post-entrenamiento), lo que puede afectar a la interpretación de la licencia original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Krea-2-Turbo-RAM-19GB-MLX
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- mflux (librería de inferencia): https://github.com/filipstrand/mflux
- baa.ai (autor del pipeline RAM): https://baa.ai
