# balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4-MLX

## Resumen

Este repositorio contiene una cuantizacion en formato MLX y NVFP4 de un modelo derivado de la familia LFM3, con 1.700 millones de parametros, denominado "Abliterated-Arete". Se trata de un fine-tuning del modelo LFM3-1.7B original de Liquid AI, modificado por el usuario balllvin para eliminar los mecanismos de rechazo ("abliteration") y ajustado en estilo con el dataset NousResearch/arete-data-pairs. El nombre indica un encaje de cuatro bits (NVFP4) optimizado para ejecucion en hardware Apple Silicon mediante la libreria MLX.

El modelo resuelve un caso de uso muy concreto: ejecutarse en local en equipos Apple con poca memoria, ofreciendo un modelo conversacional de 1,7B con cuantizacion agresiva y sin filtros de seguridad estandar. Es relevante para quienes experimentan con modelos abliterated en portatiles o Mac mini, aunque su adopcion es muy baja (14 descargas) y el acceso esta restringido en Hugging Face.

El despliegue es unicamente en entornos MLX (macOS, Apple Silicon), lo que excluye su uso en GPU NVIDIA o en servidores Linux convencionales sin reconversion previa a otro formato de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, no se detalla variante concreta; no disponible) |
| Parametros totales | 1,7 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (MLX, custom_code) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del LFM3-1.7B de Liquid AI. La arquitectura base es de tipo transformer, aunque la informacion proporcionada no detalla las innovaciones especificas de LFM3 (como capas recurrentes, convolucionales o hibridas que han caracterizado a la familia Liquid). El usuario balllvin aplico dos pasos sucesivos: primero una ablation de las capas responsables de los rechazos (abliteration), y despues un ajuste con el dataset arete-data-pairs de NousResearch, probablemente orientado a un estilo de escritura o comportamiento conversacional concreto.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La cuantizacion NVFP4 se aplica despues del fine-tuning, reduciendo los pesos a 4 bits en un formato optimizado para MLX. El paquete incluye codigo personalizado (`custom_code`) para la carga del modelo.

## Capacidades

- Generacion de texto en ingles con estilo conversacional.
- Comportamiento "abliterated": el modelo evita rechazos y restricciones morales del modelo base, respondiendo de forma mas directa.
- Capacidad de razonamiento y respuesta multi-turno limitada al contexto de LFM3 (no disponible en la informacion).
- Soporte de tool calling: no disponible / no confirmado.
- Capacidades de agentes y multi-step reasoning: no confirmado.
- Multilingue: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion con modelos sin filtros en macOS: el modelo se ejecuta con MLX en Apple Silicon y permite probar comportamientos abliterated sin dependencias de CUDA.
- Generacion de texto creativo sin rechazos: su configuracion abliterated evita negaciones automaticas en proyectos de escritura de ficcion o roleplay.
- Prototipos de asistentes de texto en local: el tamano de 1,7B y la cuantizacion NVFP4 permiten ejecutarlo en Mac con 8-16 GB de memoria unificada.
- Evaluacion de tecnicas de abliteration y cuantizacion: util como referencia para investigar efectos de NVFP4 y ajustes de estilo sobre modelos pequenos.
- Pruebas de pipelines conversacionales con el framework MLX, validando el flujo de carga con `custom_code` y safetensors.
- Uso docente o de investigacion sobre comportamiento de modelos post-filtrado, comparando salidas contra el modelo base LFM3-1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 4 bytes/parametro en FP16 implicarian unos 3,4 GB, pero al estar cuantizado a NVFP4 (4 bits) se estima en torno a 0,85-1,1 GB de pesos, mas overhead de ejecucion. El repositorio ocupa 1,8 GB en total.
- GPU compatibles: unicamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es ejecutable directamente en CUDA, ROCm ni CPU convencional sin reconvertir.
- Consumer GPU compatibles: si, cualquier Mac con Apple Silicon. No compatible con RTX 4090 ni A100/H100 con el paquete tal cual.
- Opciones de despliegue: MLX (mlx-lm), Apple Silicon. No disponible para vLLM, llama.cpp, Ollama o TGI en este formato concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4-MLX | 1,7B | no disponible | lfm1.0 | Gated en HF, solo MLX | Cuantizado NVFP4 para MLX |
| balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4 (base) | 1,7B | no disponible | lfm1.0 | HF | Version no-MLX del mismo fine-tuning |
| LFM3-1.7B original (Liquid AI) | 1,7B | no disponible | lfm1.0 | HF | Modelo base sin abliteration |
| Gemma 2B / Qwen2.5-1.5B | 1,5-2B | 8K-128K | distinta (Gemma, Apache) | Amplia | Alternativas de tamano similar con soporte multi-backend |

No hay datos comparativos de rendimiento publicados para este modelo.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de modelos pequenos (1,7B) sin benchmarks publicados.
- Sesgos: al ser un modelo abliterated y ajustado con un dataset especifico, puede generar contenido ofensivo o no filtrado; no se ha evaluado su seguridad.
- Limitacion idiomatica: solo ingles; el uso en castellano no esta garantizado.
- Licencia lfm1.0 con restricciones: es una licencia "other" de Liquid AI, con condiciones que deben revisarse antes de uso comercial.
- Acceso restringido (gated) en Hugging Face: requiere aceptar condiciones; no se puede descargar anonimamente.
- Muy baja adopcion (14 descargas, 0 likes) y sin validacion de la comunidad; el fine-tuning y la cuantizacion no han sido auditados.
- Requiere MLX: no es directamente portable a entornos de produccion con NVIDIA o Linux sin reconversion.
- Requiere `custom_code`, lo que implica ejecutar codigo personalizado del usuario; revisar el codigo antes de cargar en entornos sensibles.
- El recuento de parametros no esta verificado por los tags; el valor 1,7B proviene del nombre del modelo.
- Contexto e idioma de entrenamiento no especificados: el rendimiento en tareas de razonamiento largo es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4-MLX
- Modelo base del fine-tuning: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Libreria MLX: https://github.com/ml-explore/mlx
