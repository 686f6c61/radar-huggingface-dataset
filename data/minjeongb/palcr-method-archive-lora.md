# minjeongB/PaLCR-method-archive-lora

## Resumen

PaLCR-method-archive-lora es un repositorio de adaptadores LoRA extraidos de cada checkpoint intermedio de una serie de experimentos de ajuste fino con verl y FSDP2, publicados por el usuario minjeongB. No es un modelo base en si mismo: es un archivo metodologico que contiene, para cada ruta de ejecucion y cada paso global (`global_step_<N>`), el tensor LoRA entrenado (`lora.safetensors` en fp32) junto con metadatos de entrenamiento y un informe de verificacion de la extraccion.

Los adaptadores se entrenaron con rango 32 y alpha 64 sobre tres modelos base de la familia Qwen3.5: `Qwen/Qwen3.5-0.8B`, `Qwen/Qwen3.5-2B` y `Qwen/Qwen3.5-4B`, identificables por el prefijo del nombre de experimento (`qwen35_08b_*`, `qwen35_2b_*`, `qwen35_4b_*`). El repositorio ocupa 20.2 GB y tiene cero descargas y cero likes en el momento de la consulta.

Su relevancia es practica para investigadores que quieran reproducir la trayectoria completa de un entrenamiento LoRA, auditar la evolucion del adaptador paso a paso o reconstruir los pesos fusionados con la base para evaluar cada checkpoint. La model card incluye la formula exacta de fusion: `W[m] = W_base[m] + (lora_alpha / r) * (lora_B[m] @ lora_A[m])` en fp32 y posterior conversion a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre transformers Qwen3.5; entrenamiento con verl y FSDP2 |
| Parametros totales | No disponible para el adaptador; depende del modelo base (0.8B, 2B o 4B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los tensores LoRA se almacenan en fp32 y la fusion resultante se convierte a bf16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`lora.safetensors`), con claves estilo verl (`base_model.model.<module>.lora_{A,B}.default.weight`) |

## Arquitectura y entrenamiento

El contenido del repositorio son adaptadores LoRA de rango 32 y alpha 64 entrenados con el framework verl usando FSDP2 sobre modelos Qwen3.5. Cada directorio `<run path>/<experiment>/global_step_<N>/` almacena el adaptador correspondiente a ese paso global del entrenamiento, acompanado de `lora_train_meta.json`, `fsdp_config.json`, ficheros `extra_state_world_size_*` y un `extract_report.json` con el registro de verificacion de la extraccion.

El proceso de extraccion partio de checkpoints completos en fp32 (base congelada mas LoRA en shards). La model card indica que todos los tensores no pertenecientes a LoRA se compararon con el modelo base y resultaron identicos bit a bit (`base_different` vacio en todos los informes), por lo que la base original mas `lora.safetensors` reproduce exactamente el checkpoint. La fusion se realiza con `W[m] = W_base[m] + (lora_alpha / r) * (lora_B[m] @ lora_A[m])` en fp32 y despues se convierte a bf16; el mapeo de claves a nombres del modelo base se hace con `hf_name = key.replace("base_model.model.", "").replace(".base_layer", "")`. Los scripts `merge_qwen35_lora.py` y `merge_gemma4_lora.py` en las carpetas de ejecucion implementan esa fusion, y `tools/extract_lora.py --verify-merged` permite validarla contra un modelo ya fusionado.

No se especifican en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset), el metodo de alineacion (RLHF, DPO) ni hiperparametros adicionales de optimizacion.

## Capacidades

Las capacidades no estan documentadas de forma explicita en la model card; el repositorio aporta adaptadores entrenados, no una descripcion funcional del modelo. Lo que se puede afirmar con la informacion disponible:

- Generacion de texto y capacidad conversacional heredadas del modelo base Qwen3.5 subyacente (0.8B, 2B o 4B), no detalladas en el repositorio.
- Reconstruccion de pesos fusionados para evaluacion mediante la formula documentada de LoRA.
- Verificacion bit a bit de los tensores no LoRA frente al modelo base mediante `extract_report.json`.
- Trazabilidad paso a paso del entrenamiento: un adaptador por cada `global_step_<N>` registrado.
- Compatibilidad con el ecosistema PEFT y con las claves de checkpoint de verl.
- Soporte de tool calling, agentes, vision, audio, modo thinking o capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Auditoria de convergencia de un entrenamiento LoRA: reconstruir los pesos fusionados en distintos `global_step_<N>` y evaluar la curva de rendimiento del adaptador a lo largo del entrenamiento sobre un conjunto de validacion fijo.
- Reproduccion de experimentos: cargar un adaptador concreto con PEFT sobre `Qwen/Qwen3.5-2B` (o la base correspondiente al prefijo `qwen35_2b_*`) para replicar una evaluacion concreta sin reentrenar.
- Analisis de la norma y del rango efectivo del adaptador: al estar los tensores LoRA en fp32 y separados por modulo, se puede calcular la norma de `lora_A` y `lora_B` por capa a lo largo de los pasos globales para detectar capas dominantes o saturacion.
- Estudio de metodos de fusion: comparar la fusion exacta documentada con aproximaciones (por ejemplo, cuantizacion posterior a bf16 o truncado de rango) y medir la degradacion con `extract_lora.py --verify-merged`.
- Punto de partida para ajuste adicional: usar un checkpoint intermedio como inicializacion en un nuevo run de verl o PEFT sin tener que reproducir los primeros pasos.
- Docencia y formacion tecnica: ilustrar el formato de checkpoint de verl/FSDP2 y como se separa un adaptador LoRA de una base congelada.
- Validacion de infraestructura de extraccion: emplear los `extract_report.json` y `fsdp_config.json` como referencia para auditar pipelines propios de extraccion de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica de evaluacion, y el repositorio no contiene resultados de rendimiento.

## Requisitos de hardware

- VRAM de inferencia: no disponible en la informacion proporcionada. Depende de la base elegida (0.8B, 2B o 4B) y de su cuantizacion; el adaptador LoRA anadido en rango 32 es pequeno en comparacion con la base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; no hay datos sobre configuraciones de despliegue.
- Opciones de despliegue: el repositorio es compatible con PEFT; para servir el modelo habria que fusionar el adaptador con la base y usar un runtime de inferencia estandar. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de almacenamiento: la extraccion y fusion requieren cargar los shards fp32 del checkpoint original o los ficheros fusionados, lo que implica huella de disco y memoria elevada en relacion al tamano de la base.

## Comparativa con modelos similares

No se dispone de informacion sobre repositorios comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaLCR-method-archive-lora | No disponible (adaptador LoRA r=32, alpha=64) | No disponible | No disponible | No disponible | Repo Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Propiedad intelectual y licencia: la licencia no esta declarada en la model card; no consta autorizacion para uso comercial. El uso queda sujeto a los terminos de los modelos base de Qwen3.5, cuyas licencias no se detallan en el repositorio.
- Naturaleza del artefacto: no es un modelo independiente; sin la base correspondiente (`Qwen/Qwen3.5-0.8B`, `2B` o `4B`) los adaptadores no son utiles.
- Mapeo de nombres: la model card advierte de que las claves del checkpoint deben transformarse con `key.replace("base_model.model.", "").replace(".base_layer", "")`; un mapeo incorrecto produce fusiones silenciosamente erroneas.
- Precision: la fusion debe realizarse en fp32 y convertirse a bf16; hacerlo en menor precision puede introducir diferencias frente al checkpoint original.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible; depende del modelo base y de los datos de ajuste, ambos no especificados.
- Sesgos: no se documentan sesgos conocidos; dependen de los datos de entrenamiento no descritos.
- Idiomas y contexto: no disponibles.
- Uso en produccion: se desaconseja desplegar estos adaptadores sin fusion previa y sin evaluacion propia, dado que no se publican datos de calidad ni de seguridad y el repositorio tiene cero descargas.
- No hay informacion sobre el dataset, la duracion del entrenamiento ni el motivo de los experimentos, lo que limita la reproducibilidad plena.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minjeongB/PaLCR-method-archive-lora
- Modelos base referenciados: https://huggingface.co/Qwen/Qwen3.5-0.8B , https://huggingface.co/Qwen/Qwen3.5-2B , https://huggingface.co/Qwen/Qwen3.5-4B
- Otros enlaces (papers, blogs, repos, demos): no disponible
