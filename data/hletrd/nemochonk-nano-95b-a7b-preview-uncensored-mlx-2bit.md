# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantizacion en formato MLX de 2 bits del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de la familia Mistral 5 Nano Preview desarrollado conjuntamente por Mistral AI y NVIDIA a traves del Nemotron Coalition. Se trata de un modelo de mezcla de expertos (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones de parametros activos, disenado para ofrecer capacidad de razonamiento de nivel fronterizo con un coste de inferencia bajo.

El modelo original soporta entrada multimodal (texto e imagen) y una ventana de contexto de 1 millon de tokens, con un esfuerzo de razonamiento configurable (low, high, max). La variante aqui presentada aplica una cuantizacion mixta: expertos enrutados en 2 bits afines calibrados, atencion y FFN compartida en 4 bits, embeddings y proyecciones latentes protegidas en 8 bits, y pesos de vision en BF16, todo ello para caber en 36 GB de memoria unificada de Apple Silicon. Ademas, el modelo base ha sido sometido a un proceso de "abliteration" en dos pasadas para eliminar los mecanismos de rechazo, lo que lo hace adecuado para aplicaciones que requieren respuestas sin filtros de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con atencion y FFN compartida; pesos en formato MLX |
| Parametros totales | 95,2 B (modelo original); la cuantizacion 2-bit reduce el tamano del repo a 32,5 GB |
| Parametros activos | 6,7 B (modelo original) |
| Longitud de contexto | 1.000.000 tokens (modelo original) |
| Tipos de cuantizacion | 2 bits afines calibrados (expertos enrutados, group_size=128), 4 bits afines (atencion y FFN compartida, group_size=64), 8 bits afines (embeddings, cabeza y proyecciones latentes, group_size=64), BF16 (vision) |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo original); no se detalla la lista completa |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | Safetensors MLX, con tokenizador tekken.json incluido |

## Arquitectura y entrenamiento

El modelo original es un transformer de mezcla de expertos (MoE) con 95,2 B de parametros totales y 6,7 B activos por token, lo que permite un coste de inferencia bajo pese al tamano total. Fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves del Nemotron Coalition, siendo el primer modelo de esta colaboracion. La model card del modelo original menciona precision MXFP4 y un tokenizador n4-v6 con un vocabulario de aproximadamente 262.000 tokens. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO.

La variante aqui descrita aplica una cuantizacion mixta en MLX: los expertos enrutados usan cuantizacion afin de 2 bits con group_size=128, la atencion y la FFN compartida usan 4 bits con group_size=64, y las embeddings, la cabeza de salida y las proyecciones latentes se mantienen en 8 bits con group_size=64 para preservar calidad. Los pesos de vision permanecen en BF16. Ademas, el modelo base ha pasado por un proceso de "abliteration" de rechazo en dos pasadas, que elimina los mecanismos de rechazo del modelo original. La model card reporta una divergencia media KL de 0,26538 frente al modelo nativo sin modificar, con un Top-1 del 80,22% y una verificacion de respuestas de 7/7.

## Capacidades

- Generacion de texto y razonamiento de nivel fronterizo con solo 6,7 B de parametros activos.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1 millon de tokens para documentos largos y sesiones agenticas extendidas.
- Esfuerzo de razonamiento configurable (low, high, max) para ajustar latencia frente a precision por peticion.
- Soporte de tool calling y function calling, segun las guias de prompting de la model card original (se recomienda descomponer tareas en pasos explicitos y definir las herramientas).
- Capacidades multilingues en aproximadamente 50 idiomas.
- Modo "uncensored" / "abliterated": el modelo base ha sido modificado para eliminar los mecanismos de rechazo, lo que permite respuestas sin filtros de contenido.
- Compatibilidad con el ecosistema MLX de Apple Silicon mediante un cargador Metal independiente (mlx_mistral_large5.py) incluido en el repositorio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1 millon de tokens, manteniendo el hilo de la conversacion y el historial de interacciones sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo, con el esfuerzo de razonamiento ajustable segun la complejidad de la tarea.
- Analisis de documentos extensos: con 1 millon de tokens de contexto, es adecuado para resumir, extraer informacion y responder preguntas sobre contratos, informes tecnicos o expedientes completos.
- Flujos agenticos multi-paso: la model card recomienda descomponer tareas en pasos explicitos y definir las herramientas que el modelo puede invocar, lo que lo hace apto para agentes que ejecutan secuencias de acciones.
- Traduccion automatica: con soporte para aproximadamente 50 idiomas, puede usarse en pipelines de traduccion de contenido tecnico y de negocio.
- Investigacion y experimentacion local: al caber en 36 GB de memoria unificada de Apple Silicon, permite a investigadores ejecutar y ajustar un modelo de nivel fronterizo en un Mac de gama alta sin infraestructura de GPU dedicada.
- Aplicaciones que requieren respuestas sin filtros: la variante "uncensored" es adecuada para casos de uso donde los mecanismos de rechazo del modelo original resultan limitantes, como investigacion de seguridad o generacion de contenido creativo sin restricciones.

## Benchmarks y rendimiento

Los datos de benchmarks proporcionados corresponden al modelo original (Mistral 5 Nano Preview) y a la cuantizacion MLX-2bit frente al modelo nativo. No se han publicado resultados de benchmarks especificos para la variante "uncensored" en la informacion disponible.

### Calidad de la cuantizacion MLX-2bit (frente al modelo nativo sin modificar)

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32,48 GB | 2,59 | 0,26538 | 0,26702 | 0,21294 | 0,31618 | 80,22% | 7/7 |

### Artificial Analysis Intelligence Index v5.0.2 (modelo original)

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total, 6,7B activo | Inkling 2 Small 594B total, 17B activo | Qwen4 35B A3B (xhigh) 35B total, 3B activo | Qwen3.8-Flash-Next 125B total, 6B activo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 32,5 GB y la model card indica que cabe en 36 GB de memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon con al menos 36 GB de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con chip M-series de gama alta). El modelo original requiere 1x H100 o 1x H200 en FP8.
- Cabe en GPU consumer: no en GPUs consumer convencionales (RTX 4090 con 24 GB no es suficiente); si en equipos Apple Silicon de gama alta con memoria unificada.
- Opciones de despliegue: MLX (libreria mlx), con un cargador Metal independiente incluido en el repositorio (mlx_mistral_large5.py) porque el soporte upstream de mlx-lm para mistral_large5 aun esta pendiente. Requiere instalar mlx, mistral-common y huggingface-hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit | 95,2 B / 6,7 B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX, 2-bit) | Variante cuantizada y abliterated; requiere Apple Silicon |
| Mistral 5 Nano Preview (original) | 95,2 B / 6,7 B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MXFP4) | Modelo base sin cuantizar ni abliterar; requiere 1x H100/H200 |
| Inkling 2 Small | 594 B / 17 B | no disponible | no disponible | no disponible | Mayor numero de parametros totales; rendimiento inferior en Intelligence Index (30,7 vs 35,7) |
| Qwen4 35B A3B | 35 B / 3 B | no disponible | no disponible | no disponible | Menor tamano; rendimiento inferior en Intelligence Index (24,7 vs 35,7) |
| Qwen3.8-Flash-Next | 125 B / 6 B | no disponible | no disponible | no disponible | Mayor tamano total; rendimiento inferior en Intelligence Index (28,2 vs 35,7) |

## Limitaciones y advertencias

- El modelo base ha sido sometido a "abliteration" en dos pasadas para eliminar los mecanismos de rechazo; esto puede aumentar el riesgo de generar contenido inapropiado o danino y no es apto para aplicaciones que requieran filtros de seguridad.
- La cuantizacion 2-bit introduce una divergencia de calidad medible: KL media de 0,26538 y Top-1 del 80,22% frente al modelo nativo, lo que puede degradar tareas de razonamiento complejo.
- El soporte upstream de mlx-lm para la arquitectura mistral_large5 aun esta pendiente, por lo que es necesario usar el cargador independiente incluido en el repositorio, lo que anade complejidad de despliegue.
- El modelo original no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni detalles de RLHF/DPO.
- La lista completa de idiomas soportados no esta disponible; solo se indica "aproximadamente 50".
- El modelo esta orientado a Apple Silicon; su despliegue en GPUs NVIDIA no esta soportado por esta variante MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base (sin cuantizar): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks de la cuantizacion: BENCHMARKS.md (incluido en el repositorio)
- Licencia: LICENSE.md (incluido en el repositorio)
