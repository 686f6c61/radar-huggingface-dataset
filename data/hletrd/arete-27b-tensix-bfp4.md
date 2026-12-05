# hletrd/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantización del modelo NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por el autor hletrd, empaquetada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El modelo resuelve un problema de despliegue: permite ejecutar un transformer de 27.000 millones de parámetros en NPUs de Tenstorrent usando formatos de coma flotante por bloques (block-floating-point) nativos del hardware, en lugar de cuantizaciones enteras convencionales.

La relevancia del artefacto está en el formato: no es un GGUF ni un GPTQ estándar, sino un conjunto de pesos organizados con metadatos (`quant4.json`, índices de safetensors y scripts de empaquetado `pack_tensix.py` y `verify_grid.py`) que mapean cada matriz a un formato bfloat4_b o bfloat8_b según su sensibilidad. El repositorio incluye además una carpeta bfp8 como alternativa de mayor fidelidad, y el modelo base en BF16 queda referenciado externamente.

El modelo cuenta con 27.356.728.560 parámetros reales según los safetensors, un tamaño de repositorio de 106 GB (que incluye ambas carpetas de cuantización) y licencia Apache 2.0 heredada del modelo base. La model card no especifica la longitud de contexto, los idiomas soportados ni detalles del entrenamiento original, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B, ajustada por NousResearch), con componentes Attention, DeltaNet y MLP |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en Attention, DeltaNet y MLP; bfloat8_b en LM head; resto bf16) y BFP8 (bfloat8_b en Attention, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible en la model card (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion por bloques (`quant4.json`, `model.safetensors.index.json`), empaquetables a ttnn |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, descrito en la model card como un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B. La arquitectura, por tanto, es la del transformer Qwen3.8 de 27B, con capas de atención, módulos DeltaNet y bloques MLP; la cuantización actúa selectivamente sobre esas tres familias de matrices. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica del artefacto es el pipeline de cuantización BFP (block-floating-point) implementado en el repositorio XylolabsInc/tensix-bfp-gptq, que asigna a cada matriz un formato nativo de Tensix (bfloat4_b o bfloat8_b) y conserva el resto de tensores en bf16. La model card reporta la divergencia KL respecto a BF16 medida sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat): 0,02909 para BFP4, 0,00071 para BFP8 y 0,02036 para una referencia Q4_K_M de llama.cpp. El empaquetado incluye scripts de verificación (`pack_tensix.py`, `verify_grid.py`) que permiten comprobar el round-trip de los valores empaquetados contra los tensores originales.

## Capacidades

- Generación de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades heredadas del modelo base Arete-27B / Qwen3.8-27B; la model card no detalla explícitamente tool calling, agentes ni modo thinking, por lo que no se confirman en esta ficha.
- Ejecución en dos backends: transformers estándar (cargando los safetensors con `dtype="bfloat16"`) y Tenstorrent Tensix vía ttnn (empaquetado a bfloat4_b/bfloat8_b en DRAM).
- Soporte de despliegue en el demo `models/demos/qwen38_27b_qb2` de tt-metal v0.81.1.
- Idiomas: la evaluación KL incluye inglés y coreano; el resto de cobertura lingüística no está documentada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el formato BFP4 está pensado para ejecutarse en NPUs Tensix mediante tt-metal/ttnn, lo que permite servir un modelo de 27B en aceleradores que no son GPU convencionales y reducir el consumo frente a alternativas en BF16.
- Inferencia con huella de memoria reducida: la carpeta bfp4 ocupa 17,596 GB empaquetados frente a 53,79 GB en BF16, lo que facilita alojar el modelo completo en memoria de dispositivo limitada.
- Evaluación de fidelidad de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar el round-trip de cada matriz, útil en pipelines de CI para comprobar que una nueva versión de pesos no degrada la representación.
- Generación de texto conversacional: la plantilla de chat y el pipeline `text-generation` permiten integrarlo en asistentes multi-turno, siempre que se valide la calidad tras la cuantización BFP4 (KL 0,02909 frente a BF16).
- Prototipado en investigación sobre formatos BFP: sirve como referencia para estudiar el impacto de bfloat4_b en capas de atención y MLP frente a cuantizaciones enteras como Q4_K_M (KL 0,02036).
- Servicio de inferencia en inglés y coreano: la evaluación KL cubre ambos idiomas, por lo que es adecuado para aplicaciones en esas lenguas, con verificación adicional para otras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La única métrica reportada es la divergencia KL respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 17,596 | 0,02909 |
| bfp8 | 30,963 | 0,00071 |
| BF16 (base) | 53,79 | 0 |
| Q4_K_M (llama.cpp) | 16,547 | 0,02036 |

La KL se mide sobre 16.240 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria estimada: la carpeta bfp4 empaquetada ocupa 17,596 GB y la bfp8 30,963 GB; en BF16 el modelo requiere 53,79 GB. La carga en transformers se hace con `dtype="bfloat16"` y `device_map="auto"`, por lo que la memoria efectiva en GPU depende del backend.
- GPU: no se especifican modelos recomendados; el destino principal son NPUs Tenstorrent Tensix, no GPU.
- Consumer GPU: no confirmado. El tamaño de 27B en bfp4 (17,6 GB) podría caber en GPU de 24 GB, pero la model card no lo valida ni documenta.
- Despliegue: transformers (carga directa de safetensors), ttnn/tt-metal v0.81.1 (demo `qwen38_27b_qb2`), y scripts de empaquetado propios. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto (la referencia Q4_K_M es solo comparativa de KL).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (este) | 27,36B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B (base) | 27B (aprox.) | no disponible | BF16 | Apache 2.0 (segun base) | Hugging Face |
| Qwen/Qwen3.8-27B (origen) | 27B (aprox.) | no disponible | BF16 y otras | no disponible en esta ficha | Hugging Face |
| Referencia Q4_K_M (llama.cpp) | 27B (aprox.) | no disponible | Q4_K_M | depende del base | llama.cpp |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias de calidad entre estas variantes más allá de la KL reportada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible (KL 0,02909 frente a BF16); para tareas sensibles a la fidelidad conviene usar la carpeta bfp8 (KL 0,00071).
- El artefacto está diseñado para Tensix/tt-metal; fuera de ese stack requiere cargar los safetensors en transformers, y no se garantiza que el formato empaquetado funcione en otros backends.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas del modelo base en la información disponible.
- La licencia es Apache 2.0, lo que permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios y citar NousResearch/Arete-27B.
- La model card no confirma tool calling, agentes ni modo thinking; no asumir esas capacidades sin validación.
- El repositorio de 106 GB incluye ambas carpetas de cuantización; descargar solo la necesaria con `--include`.
- El modelo base es un SFT, no un modelo con RLHF documentado; el comportamiento en producción puede diferir del esperado en tareas de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
