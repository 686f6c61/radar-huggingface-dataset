# huggingface-mic-temp/gemma-2b-vllm-mic

## Resumen

`gemma-2b-vllm-mic` es un artefacto de prueba publicado por la organizacion `huggingface-mic-temp` bajo el paraguas del proyecto transformers-mic de Hugging Face. No se trata de un modelo entrenado ni utilizable en produccion, sino de un fixture "slim" (reducido) construido a partir de `google/gemma-2b` para validar contratos de integracion de vLLM con el backend de Transformers. El repositorio incluye pesos reducidos, manifiestos de contrato e instrucciones de uso ejecutables.

El modelo conserva la arquitectura `GemmaForCausalLM` pero con `num_hidden_layers=2` en lugar de las 18 capas del Gemma-2B original, lo que reduce el total a 16.458.048 parametros reales (segun safetensors). Los pesos son aleatorios (semilla 17) y no han sido entrenados; se generaron cumpliendo una puerta de sensibilidad a la entrada que exige que toda perturbacion de las entradas mueva los logits al menos 0,001.

Su relevancia es metodologica: demuestra como construir fixtures ligeros que preservan nombres de tensores, ficheros de procesador y dtypes del checkpoint real, permitiendo testear integraciones de inferencia (vLLM + Transformers) sin descargar los ~5 GB del modelo completo. Esta etiquetado explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GemmaForCausalLM (transformer decoder-only, fixture reducido a 2 capas) |
| Parametros totales | 16.458.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el config se reduce; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; finito en float32, bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura del transformer decoder-only de Gemma (`GemmaForCausalLM`), pero con una configuracion reducida generada por la regla generica de `sweep.py` del repositorio transformers-mic: `num_hidden_layers=2`. Los ficheros de procesador (`generation_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer.model`, `tokenizer_config.json`) se copian byte a byte desde `google/gemma-2b`, de modo que el pipeline de tokenizacion es identico al del modelo original. Los nombres de tensores coinciden con los del checkpoint real, lo que permite sustituirlo en tests de integracion sin cambiar el codigo.

No hubo entrenamiento. Los pesos se inicializan aleatoriamente con semilla 17 y se validan mediante una "input-sensitivity gate": cada perturbacion de las entradas del contrato debe desplazar los logits al menos 0,001 (la perturbacion mas debil, `attention_mask:all_ones`, produjo un desplazamiento de 0,0664). El fixture se guarda en bfloat16, el dtype por defecto de `google/gemma-2b`, y se verifica que forward, loss y gradientes son finitos en float32, bfloat16 y float16. La clave de fixture `20f5bc233251` cubre todos los checkpoints con ficheros de procesador identicos y config coincidente tras el shrink.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen texto coherente.
- Sirve como fixture de test para validar contratos de vLLM con backend Transformers.
- Preserva la interfaz de tokenizacion de Gemma-2B (tokenizer y special tokens identicos).
- Mantiene los nombres de tensores del checkpoint real, habilitando tests de carga y sustitución.
- Compatible con ejecucion en float32, bfloat16 y float16 sin errores numericos.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento.
- No se han documentado capacidades multilingues propias (dependen del tokenizer heredado).

## Casos de uso

- Test de integracion de vLLM: usar el fixture para verificar que el pipeline de vLLM con backend Transformers carga correctamente un checkpoint con arquitectura Gemma sin descargar los pesos completos.
- CI/CD de librerias de inferencia: incluir el fixture en la suite de tests para detectar regresiones en el manejo de `GemmaForCausalLM`, tokenizer y dtypes con un coste de ~0,1 GB por job.
- Validacion de contratos de framework: comprobar que las expectativas documentadas en `integrations/vllm/transformers/expectations` se cumplen (formas de tensores, dtypes, nombres de ficheros).
- Pruebas de carga y serializacion: verificar rutas de carga de safetensors, config y ficheros de procesador sin dependencia de red hacia el modelo real.
- Desarrollo de utilidades de shrink: servir como caso de referencia para construir fixtures de otros modelos con la misma metodologia (`sweep.py`, `build_fixtures.py`).
- Reproducibilidad de builds: reconstruir el fixture con `python example/build_fixtures.py --fixture gemma-2b-vllm-mic` y comparar hashes registrados en `build.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (16,5 M parametros, ~33 MB de pesos) mas overhead de activaciones y tokenizer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU para tests de carga.
- Opciones de despliegue: vLLM con backend Transformers (objetivo del contrato), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles; irrelevantes para un fixture de test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-2b-vllm-mic | 16,5 M (fixture) | no disponible | Test de integracion vLLM | no disponible | Hugging Face |
| google/gemma-2b | 2,5 B | 8 K (modelo original) | Modelo base real | Gemma Terms of Use | Hugging Face |
| Fixtures equivalentes del proyecto transformers-mic | variable | no disponible | Test de integracion de otros modelos | no disponible | Hugging Face (org `huggingface-mic-temp`) |

La comparativa relevante es contra el modelo base `google/gemma-2b`: el fixture reduce parametros en ~150x y tamano de repo a 0,1 GB, a costa de perder toda capacidad generativa. Frente a otros fixtures del mismo proyecto, comparte metodologia pero cubre especificamente el contrato de vLLM con backend Transformers para Gemma-2B.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no genera texto coherente ni responde a prompts de forma util.
- Etiquetado como `test-artifact`: no debe usarse en produccion ni como candidato en busquedas de modelos.
- Licencia no declarada: no se especifica permiso de uso comercial; al derivar de `google/gemma-2b`, podrian aplicar las Gemma Terms of Use, pero no se confirma en la model card.
- Contexto y config reducidos: `num_hidden_layers=2` altera el comportamiento respecto al modelo real; no sirve para medir calidad ni latencia representativa.
- Idiomas no documentados: la cobertura linguistica depende del tokenizer heredado, no de capacidades propias.
- Riesgo de confusion: el nombre sugiere un modelo Gemma-2B funcional; conviene revisar la etiqueta `test-artifact` antes de integrarlo.
- No apto para fine-tuning ni evaluacion: los gradientes son finitos pero el modelo no ha sido entrenado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/gemma-2b-vllm-mic
- Modelo base: https://huggingface.co/google/gemma-2b
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/gemma-2b-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de shrink (`sweep.py`): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion (`build_fixtures.py`): https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
