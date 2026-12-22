# kylelynn/SelfForge-35B-adapter

## Resumen

SelfForge-35B-adapter es un adaptador LoRA publicado por el usuario kylelynn sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales. El repositorio, de apenas 0,9 GB, contiene pesos en formato GGUF y safetensors, y esta etiquetado como especializado en codigo y orientado a un bucle de auto-mejora ("self-improving") sobre hardware local. La licencia declarada es Apache 2.0 y el unico idioma soportado oficialmente es el ingles.

La relevancia de esta ficha reside en que el adaptador se presenta como una pieza de un flujo de entrenamiento iterativo que genera parches de codigo y kernels de GPU, los compila y verifica en hardware real, y promueve nuevos pesos solo si superan benchmarks de retencion sin regresiones. El modelo base Qwen4-35B-A3B es un MoE disenado para ejecucion local, y este adaptador anade un ajuste fino especifico para tareas de ingenieria de sistemas y codigo CUDA.

No obstante, la informacion disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, el README esta ausente en la ficha proporcionada y los datos tecnicos detallados del adaptador (rango LoRA, datos de entrenamiento, hiperparametros) no se han publicado. La mayor parte de las cifras que aparecen en la model card corresponden al proyecto SelfForge-35B de otro autor (joshuaswarren), no a este adaptador concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) heredada del modelo base Qwen/Qwen4-35B-A3B; adaptador LoRA |
| Parametros totales | 35.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye pesos GGUF); safetensors para el adaptador |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE). El adaptador en si es un LoRA, lo que implica que solo se entrenan matrices de bajo rango sobre las capas del modelo base, reduciendo el coste de ajuste y el tamano del artefacto (0,9 GB en el repositorio). Los tags del repositorio incluyen "lora", "moe", "cuda", "self-improving" y "local-ai", lo que sugiere un ajuste orientado a generacion de codigo y kernels de GPU.

Segun la model card del proyecto SelfForge-35B al que se vincula este adaptador, el entrenamiento sigue un bucle automatizado de auto-mejora: el modelo escribe parches de codigo y kernels, se compilan y verifican en hardware real, y las trazas de exito y fallo se minan para construir nuevos conjuntos de entrenamiento. Los pesos nuevos se promueven solo si superan benchmarks de retencion sin regresiones. La version Gen-6 se construyo mediante un "MoE souping" determinista con pesos 0,80/0,20 sobre dos checkpoints fusionados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en este adaptador concreto.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en codigo de sistemas y kernels CUDA.
- Razonamiento multi-paso orientado a tareas de ingenieria (parches, compilacion, verificacion).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: el diseno del bucle de auto-mejora implica uso agentico, pero no se detalla en la ficha.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidad especial: ajuste LoRA especifico para generacion y verificacion de codigo en hardware local.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de parches de codigo CUDA: el adaptador esta ajustado para escribir kernels de GPU; se usaria en pipelines que propongan parches y los validen con compilacion y tests en hardware NVIDIA.
- Asistente de ingenieria de sistemas en local: al ejecutarse con llama.cpp sobre GPU de consumo, permite autocompletar y revisar codigo sin dependencia de la nube.
- Bucle de auto-mejora de modelos: el adaptador puede integrarse en un pipeline que genere trazas de exito y fallo para reentrenar iterativamente el modelo.
- Automatizacion de CI/CD para codigo de bajo nivel: el modelo puede proponer optimizaciones y verificar que no introduzcan regresiones en benchmarks de retencion.
- Prototipado de kernels en Apple Silicon o AMD: gracias a los formatos GGUF y a la compatibilidad con Metal y ROCm, se puede usar en Macs y GPUs AMD para experimentar con codigo de sistemas.
- Evaluacion comparativa de adaptadores: al ser un LoRA ligero (0,9 GB), es adecuado para experimentar con tecnicas de souping y fusion de adaptadores sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para este adaptador en la informacion disponible. La model card vinculada al proyecto SelfForge-35B (de otro autor) reporta cifras para el modelo completo Gen-6, no para este adaptador:

| Modelo | Coding Canary-50 | Regresiones vs incumbent | Mean Reward | OptBench-v4 Pass | Mean Speedup Delta |
|---|---:|---:|---:|---:|---:|
| Gen-6 merged-soup (0,80/0,20) | 47/50 | 0 | 0,940 | 47/60 | +0,0031 |
| Gen-4 incumbent (merged-s0) | 46/50 | baseline | 0,920 | 47/60 | baseline (0,8506) |
| Gen-6 RL-merged (no soup) | 40-42/50 | regresion | 0,800-0,840 | 47/60 | -0,0078 |

Estos datos corresponden al proyecto SelfForge-35B y no deben atribuirse directamente a kylelynn/SelfForge-35B-adapter.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen4-35B-A3B y de la cuantizacion. Para el modelo completo en Q4_K_M se reportan 35,52 GB y en Q8_0 59,08 GB; para el adaptador LoRA sobre el base, la VRAM adicional es minima (0,9 GB).
- GPU recomendadas: NVIDIA RTX 30/40/50 series, RTX PRO 6000, L40S, A100, H100, H200, B200; Apple Silicon M1-M6 con 32-128 GB de memoria unificada; AMD Radeon RX 7000/9000 e Instinct; Intel Arc.
- Cabe en consumer GPU: si, con cuantizaciones bajas (IQ1/IQ2) o mediante offload hibrido de expertos MoE con `-ot` en llama.cpp sobre GPUs de 6-32 GB combinadas con 32-64 GB de RAM.
- Opciones de despliegue: llama.cpp (CUDA, Metal, ROCm, Vulkan), MLX en Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kylelynn/SelfForge-35B-adapter | 35B (base MoE) + LoRA | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | no disponible | no disponible | Apache 2.0 | Hugging Face |
| joshuaswarren/SelfForge-35B | 35B MoE | no disponible | Coding Canary-50: 47/50 (Gen-6) | Apache 2.0 | Hugging Face (606.873 descargas) |

La comparativa se limita al modelo base y al proyecto SelfForge-35B del que parece derivar el adaptador. No hay datos publicados para comparar con otras alternativas de codigo de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado solo en ingles, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en generacion de codigo puede producir APIs o kernels inexistentes.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin README propio en la ficha; los benchmarks citados pertenecen a otro proyecto (joshuaswarren/SelfForge-35B) y no validan este adaptador. No se han publicado hiperparametros de entrenamiento ni datos de evaluacion propios.
- El adaptador requiere cargarse sobre el modelo base Qwen/Qwen4-35B-A3B; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/kylelynn/SelfForge-35B-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto SelfForge-35B (referenciado en la model card): https://huggingface.co/joshuaswarren/SelfForge-35B
- Coleccion SelfForge: https://huggingface.co/collections/joshuaswarren/selfforge-6b207335f9ec349a4bfb8a29
- Repositorio SelfForge-Toolkit: https://github.com/joshuaswarren/SelfForge-Toolkit
