# huggingface-mic-temp/ERNIE-4.5-21B-A3B-PT-vllm-mic

## Resumen

ERNIE-4.5-21B-A3B-PT-vllm-mic es un artefacto de prueba (fixture) publicado por la cuenta huggingface-mic-temp, no un modelo utilizable. Se trata de una version reducida del checkpoint baidu/ERNIE-4.5-21B-A3B-PT, generada con la herramienta transformers-mic para validar la integracion del modelo real con vLLM. El repositorio contiene pesos "slim" de 6,7 millones de parametros, el manifiesto de contrato (integration.json), instrucciones de uso y expectativas del framework, pero no un modelo entrenado.

El proposito del artefacto es servir como fixture de pruebas: reproduce la misma arquitectura (Ernie4_5_MoeForCausalLM) con solo 2 capas ocultas y pesos aleatorios (semilla 17), manteniendo los nombres de tensores del checkpoint original y copiando byte a byte los ficheros de procesador (tokenizer, chat template, special tokens, generation config, LICENSE). Asi, los ingenieros pueden ejecutar pipelines de vLLM y Transformers contra una arquitectura identica sin descargar los 21B parametros del modelo base.

Es relevante unicamente en el contexto de integracion y CI de frameworks de inferencia. No debe confundirse con el modelo real ERNIE-4.5-21B-A3B-PT de Baidu, que es un modelo MoE de gran tamano. Cualquier uso generativo con este repositorio producira salidas sin sentido, ya que los pesos son aleatorios y el modelo no ha sido entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ernie4_5_MoeForCausalLM (transformer MoE, version reducida a 2 capas) |
| Parametros totales | 6.705.732 |
| Parametros activos | no disponible (el checkpoint real es A3B, pero el fixture no preserva el reparto MoE original) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16, con algunos tensores en float32) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (se copia el fichero LICENSE del modelo base, pero no se especifica su contenido) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la clase Ernie4_5_MoeForCausalLM del modelo base, pero con num_hidden_layers reducido a 2 segun la regla generica de sweep.py del repositorio transformers-mic. Conserva los nombres de tensores del checkpoint real, incluidos los tensores especificos del enrutador MoE (model.layers.*.mlp.gate.weight en float32 y model.layers.*.mlp.moe_statics.e_score_correction_bias en float32). Los pesos son aleatorios con semilla 17 y no han pasado por ningun proceso de entrenamiento, RLHF ni DPO.

El unico criterio de validacion aplicado fue una "input-sensitivity gate": cada perturbacion de las entradas del contrato debia mover los logits al menos 0,001 (la mas debil, attention_mask:all_ones, produjo 0,893). Los tensores son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. No hay innovaciones tecnicas de decodificacion ni atencion; el valor del artefacto es exclusivamente de compatibilidad estructural.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios, por lo que no genera texto coherente, no razona, no programa ni resuelve matematicas.
- Sirve para validar la carga del checkpoint en vLLM (tanto con backend Transformers como con el codigo de modelo propio de vLLM) y en Transformers.
- Permite comprobar que el tokenizer, el chat template y los special tokens del modelo base se cargan correctamente (ficheros copiados byte a byte).
- Util para tests de CI que verifican nombres de tensores, dtypes y formas del contrato de ERNIE-4.5-21B-A3B-PT.
- No soporta tool calling, agentes, vision, audio ni modo thinking de forma real; solo reproduce la interfaz.
- Multilingue: no disponible (depende del tokenizer copiado, pero sin capacidad generativa).

## Casos de uso

- Tests de integracion en CI de vLLM: ejecutar el pipeline de carga y forward con el fixture para detectar roturas en el codigo de modelo ERNIE-4.5 MoE sin descargar los 21B parametros reales.
- Validacion de contratos de framework: comprobar que los nombres de tensores, dtypes (bfloat16, float32 en gate y bias) y formas coinciden con lo esperado por el backend Transformers de vLLM.
- Pruebas de tokenizer y chat template: verificar que added_tokens.json, chat_template.jinja y special_tokens_map.json se procesan correctamente en pipelines de generacion.
- Desarrollo de herramientas de inspeccion de checkpoints: usar el fixture como caso de prueba reproducible con hashes y procedencia registrados en build.json.
- Reproduccion de builds: reconstruir el fixture con python example/build_fixtures.py --fixture ERNIE-4.5-21B-A3B-PT-vllm-mic para auditar cambios en la herramienta de shrink.
- Formacion interna sobre integracion de modelos MoE en vLLM: demostrar el flujo completo de carga, forward y comprobacion de logits con un artefacto ligero de 0,0 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no ha sido entrenado y sus pesos son aleatorios, por lo que cualquier metrica de calidad seria invalida.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia, dado que el repo ocupa 0,0 GB y tiene 6,7 millones de parametros en bfloat16 (unos 13 MB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente para cargar el fixture.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM), segun las carpetas integrations/vllm/transformers e integrations/vllm/vllm del repositorio.
- Latencia y throughput: no disponibles; al no ser un modelo funcional, las mediciones carecen de sentido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-4.5-21B-A3B-PT-vllm-mic (este) | 6,7 M (fixture) | no disponible | Test de integracion | no disponible | Hugging Face |
| baidu/ERNIE-4.5-21B-A3B-PT | 21B totales, 3B activos | no disponible en esta ficha | Modelo MoE generativo real | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable | no disponible | Test de integracion | no disponible | Hugging Face (huggingface-mic-temp) |

La comparativa solo tiene sentido frente al modelo base: este fixture no compite en calidad ni rendimiento, solo en compatibilidad estructural.

## Limitaciones y advertencias

- No es un modelo usable: los pesos son aleatorios (semilla 17) y las salidas carecen de significado.
- Etiquetado explicitamente como test-artifact para excluirlo de busquedas de modelos candidatos.
- La licencia no esta declarada en la informacion disponible; el fichero LICENSE se copia del modelo base, pero no se especifica su contenido ni si permite uso comercial.
- El reparto MoE original (A3B, 3B activos) no se preserva de forma fiable en un fixture de 2 capas y 6,7 M de parametros.
- No debe desplegarse en produccion ni usarse para evaluaciones de calidad, sesgos o alucinacion.
- Los datos de idiomas y contexto no estan disponibles; cualquier suposicion sobre ellos seria especulativa.
- El repositorio depende de la herramienta transformers-mic y de sus reglas de shrink; cambios en sweep.py pueden alterar la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/ERNIE-4.5-21B-A3B-PT-vllm-mic
- Modelo base: https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-PT
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/ERNIE-4.5-21B-A3B-PT-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de shrink: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
