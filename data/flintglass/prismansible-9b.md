# flintglass/PrismAnsible-9B

## Resumen

PrismAnsible-9B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario flintglass y especializado en la generacion y compilacion de playbooks de Ansible. Su objetivo es resolver un problema muy concreto: los modelos generalistas, incluso los de frontera, producen playbooks que no compilan con `ansible-core` oficial o que incumplen requisitos de seguridad DevSecOps e idempotencia. Este adaptador se entrena para generar playbooks que pasan simultaneamente la compilacion oficial, las comprobaciones de seguridad y las pruebas de idempotencia.

El modelo se entrena sobre el corpus sintetico flintglass/PrismAnsible-Hard-Corpus (100% Apache-2.0), con dominios de entrenamiento, validacion y test estrictamente disjuntos. El repositorio contiene unicamente el adaptador LoRA (`adapter_model.safetensors`, ~0,2 GB), no los pesos completos; para inferencia local autonoma se publica una version GGUF Q4_K_M en flintglass/PrismAnsible-9B-GGUF.

Es relevante porque demuestra que un ajuste fino de bajo coste sobre un modelo de 9B puede superar en una tarea vertical muy tecnica a modelos de frontera de 27B a 120B de parametros, con una reduccion del 11,7% en tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | ~9B (modelo base); adaptador LoRA de ~0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repo separado; adaptador en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (repo flintglass/PrismAnsible-9B-GGUF) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen3.5-9B, un transformer decoder-only de ~9B de parametros. El adaptador se carga con `peft.PeftModel.from_pretrained` sobre el modelo base y se puede fusionar para inferencia local en formatos GGUF. No se dispone de informacion sobre el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni la composicion exacta del dataset de entrenamiento mas alla de que procede de flintglass/PrismAnsible-Hard-Corpus.

El entrenamiento utiliza playbooks de Ansible sinteticos generados y verificados mediante `ansible-core` oficial de Red Hat, con dominios de entrenamiento, validacion y test estrictamente disjuntos (cuatro dominios empresariales disjuntos en el conjunto de test de 500 playbooks). La verificacion de ejecucion (execution-verified) implica que las salidas se validan con compilacion oficial, comprobaciones de seguridad DevSecOps e idempotencia, lo que actua como senal de recompensa o filtro de calidad durante la construccion del corpus. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generacion de playbooks de Ansible conformes con `ansible-core` oficial de Red Hat.
- Uso correcto de FQCN (Fully Qualified Collection Names) en modulos y colecciones.
- Generacion de tareas idempotentes verificadas.
- Cumplimiento de reglas de seguridad DevSecOps en la generacion de playbooks.
- Especializacion en dominios DevOps, SRE, Linux y automatizacion de infraestructura.
- Generacion de texto en ingles (unico idioma declarado).
- No se declara soporte de tool calling, function calling, agentes multi-paso, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de playbooks en pipelines de CI/CD: el modelo produce playbooks que compilan con `ansible-core` oficial, lo que permite integrarlos en validaciones automaticas (`ansible-playbook --syntax-check --check --diff`) antes de llegar a produccion.
- Automatizacion de aprovisionamiento Linux: genera tareas idempotentes para configuracion de servidores, usuarios, paquetes y servicios, reduciendo el riesgo de cambios repetidos no deseados.
- Revision de seguridad de infraestructura como codigo: al estar entrenado con comprobaciones DevSecOps, puede generar playbooks que evitan patrones inseguros conocidos (permisos excesivos, secretos en claro, modulos obsoletos).
- Estandarizacion de FQCN en migraciones de colecciones: util para equipos que migran playbooks antiguos a colecciones namespaced y necesitan reescribirlos con nombres completamente cualificados.
- Asistente de SRE para tareas repetitivas: generacion rapida de playbooks para despliegues, reinicios controlados, rotacion de logs o gestion de configuracion en flotas de servidores.
- Generacion de playbooks en entornos air-gapped: al disponer de version GGUF Q4_K_M, se puede desplegar localmente con Ollama o llama.cpp sin dependencia de APIs externas, adecuado para entornos con restricciones de red.
- Formacion y documentacion tecnica: generar ejemplos de playbooks correctos y verificados para guias internas o cursos de automatizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en `PrismAnsible hard_test` (n=500 playbooks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | ansible-core | Security | Idempotency | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismAnsible-9B (9B) | 100.00% | 100.00% | 100.00% | 100.00% | 517.0 |
| Gemma-4-31B-IT (Frontier) | 77.60% | 100.00% | 77.60% | 100.00% | 638.3 |
| Qwen3.8-27B (Frontier) | 76.80% | 94.60% | 76.80% | 94.60% | 575.6 |
| GPT-OSS-120B (Frontier) | 44.00% | 97.60% | 44.40% | 99.60% | 1236.4 |
| DeepSeek-V3.2 (Frontier) | 18.40% | 99.80% | 19.80% | 100.00% | 610.3 |
| Qwen3.6-35B-A3B (Frontier) | 6.60% | 99.60% | 6.80% | 100.00% | 551.0 |
| Qwen/Qwen3.5-9B (Base) | 0.20% | 100.00% | 0.80% | 100.00% | 585.2 |

Mejora declarada: All-Pass@1 pasa de 0,20% a 100,00% (+99,80 puntos) y la media de tokens de salida se reduce de 585,2 a 517,0 (-11,7%). Estos resultados proceden del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5-6 GB en cuantizacion Q4_K_M (GGUF), ~18-20 GB en FP16/BF16 para el modelo base fusionado. El adaptador LoRA por si solo ocupa ~0,2 GB pero requiere cargar el modelo base Qwen/Qwen3.5-9B.
- GPU recomendadas: NVIDIA A100 40GB, H100, L40S para FP16/BF16; RTX 4090 (24 GB) o RTX 3090 para FP16 con margen; GPUs consumer de 8-12 GB (RTX 3060, RTX 4070) para Q4_K_M.
- Cabe en GPU consumer: si, en cuantizacion Q4_K_M (8 GB de VRAM o mas).
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante el GGUF Q4_K_M; vLLM o TGI con el modelo base fusionado; transformers + peft para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAnsible-9B | ~9B (LoRA) | no disponible | 100.00% | Apache-2.0 | HF (adaptador + GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 0.20% | Apache-2.0 | HF |
| Gemma-4-31B-IT | ~31B | no disponible | 77.60% | no disponible | no disponible |
| Qwen3.8-27B | ~27B | no disponible | 76.80% | no disponible | no disponible |

La comparativa se limita a los datos publicados por el autor. No se dispone de modelos comparables de la misma categoria (especializacion en Ansible con verificacion de ejecucion) fuera de los incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza calidad en castellano u otros idiomas.
- Corpus de entrenamiento sintetico: aunque generado con `ansible-core` oficial y verificado, puede no cubrir todos los patrones de playbooks del mundo real.
- Los resultados de benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion en modulos o parametros de Ansible poco frecuentes; se recomienda siempre ejecutar `ansible-playbook --syntax-check --check --diff` en staging antes de produccion.
- El repositorio solo contiene el adaptador LoRA; es necesario descargar el modelo base Qwen/Qwen3.5-9B para usarlo, lo que anade ~18 GB de pesos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe respetarse.
- No se declara soporte de tool calling, agentes ni contexto largo; no disponible la longitud de contexto efectiva.
- Especializacion muy estrecha: no es adecuado como modelo generalista.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismAnsible-9B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismAnsible-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
