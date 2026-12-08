# huggingface-mic-temp/vaultgemma-1b-vllm-mic

## Resumen

vaultgemma-1b-vllm-mic es un artefacto de prueba (fixture) publicado por la cuenta huggingface-mic-temp, derivado del modelo google/vaultgemma-1b. No es un modelo utilizable: se trata de una version reducida artificialmente que conserva la arquitectura VaultGemmaForCausalLM pero con solo 2 capas y pesos aleatorios (semilla 17), generada para validar contratos de integracion con vLLM y el backend de Transformers. Su interes no es funcional sino de ingenieria: sirve como banco de pruebas reproducible para pipelines de integracion y verificacion de expectativas de framework.

El repositorio empaqueta pesos reducidos, ejemplos de uso ejecutables y un directorio de expectativas de framework en un unico lugar, con un manifiesto de contrato (integration.json) y procedencia de la fixture (build.json). La reduccion se realizo con la regla generica de sweep.py del proyecto transformers-mic, que rebaja num_hidden_layers a 2 manteniendo nombres de tensores identicos al checkpoint real.

Es relevante ahora porque permite a desarrolladores de infraestructura probar integraciones de vLLM sin descargar ni ejecutar el modelo completo de 1B, reduciendo coste y tiempo de CI. Los 16,5 millones de parametros del fixture son un subconjunto estructural, no una capacidad real del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VaultGemmaForCausalLM (transformer decoder-only, config reducida a 2 capas) |
| Parametros totales | 16.466.240 (fixture reducido; el modelo base google/vaultgemma-1b tiene ~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; verificados finitos en float32, bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture reutiliza la clase VaultGemmaForCausalLM del modelo base, un transformer decoder-only, pero con una configuracion reducida: num_hidden_layers = 2. Los nombres de tensores coinciden exactamente con los del checkpoint real google/vaultgemma-1b, lo que permite sustituir unos por otros en pruebas de carga y ejecucion sin cambiar el codigo de integracion. Los ficheros de procesador (generation_config.json, special_tokens_map.json, tokenizer.model, tokenizer_config.json) se copiaron byte a byte desde el modelo base.

No hubo entrenamiento. Los pesos son aleatorios (semilla 17) y se aceptaron tras superar una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movia los logits al menos 0,001 (el caso mas debil, attention_mask:all_ones, dio 0,386). Se guardo en bfloat16, el dtype por defecto del modelo base, y se verifico que forward, loss y gradientes son finitos en float32, bfloat16 y float16. La clave de fixture 15eca153fb35 agrupa todos los checkpoints con ficheros de procesador identicos y config coincidente tras la reduccion.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen texto coherente.
- Sirve como fixture de integracion para validar contratos de vLLM con backend Transformers.
- Permite comprobar carga de safetensors, mapeo de nombres de tensores y compatibilidad de config.
- Valida la sensibilidad de las entradas del contrato mediante la puerta de perturbacion de logits.
- Verifica estabilidad numerica (forward, loss, gradientes) en float32, bfloat16 y float16.
- Reproduce el pipeline de reduccion de modelos del proyecto transformers-mic.
- No soporta tool calling, agentes, vision, audio ni modo thinking de forma real.

## Casos de uso

- CI de integraciones vLLM: ejecutar pruebas de carga y generacion con el fixture en lugar del modelo de 1B, reduciendo tiempo y recursos en pipelines de integracion continua.
- Validacion de contratos de framework: comprobar que el backend Transformers de vLLM respeta las expectativas documentadas en integrations/vllm/transformers/expectations sin depender de pesos reales.
- Pruebas de compatibilidad de tokenizer: verificar que los ficheros de procesador copiados byte a byte desde google/vaultgemma-1b se cargan correctamente en el stack de inferencia.
- Desarrollo de herramientas de reduccion de modelos: usar build.json y sweep.py como referencia para construir fixtures de otros checkpoints con la misma regla generica.
- Verificacion numerica de dtypes: comprobar que forward, loss y gradientes son finitos en float32, bfloat16 y float16 antes de desplegar el modelo real.
- Reproducibilidad de artefactos: reconstruir la fixture con python example/build_fixtures.py --fixture vaultgemma-1b-vllm-mic y comparar hashes registrados en build.json.
- Formacion de equipos de infraestructura: disponer de un ejemplo minimo y documentado de como empaquetar pesos, uso y expectativas en un solo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de prueba con pesos aleatorios, los benchmarks no serian representativos del modelo base google/vaultgemma-1b.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (16,5M parametros, ~33 MB de pesos) mas overhead de runtime.
- GPU recomendadas: cualquier GPU consumer o integrada con soporte bfloat16 o float16; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas de CI.
- Opciones de despliegue: vLLM con backend Transformers (objetivo del contrato), ademas de carga directa con Transformers.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, los tiempos no son representativos del modelo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vaultgemma-1b-vllm-mic | 16,5M (fixture) | no disponible | Fixture de integracion vLLM | no disponible | Hugging Face |
| google/vaultgemma-1b | ~1B | no disponible | Modelo base real | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Pruebas de contrato de framework | no disponible | Hugging Face (cuenta huggingface-mic-temp) |

No se dispone de datos de rendimiento comparables, ya que el fixture no es un modelo funcional y el modelo base no aporta metricas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas carecen de sentido.
- Etiquetado como test-artifact para excluirlo de busquedas de modelos candidatos; no debe usarse en produccion.
- Licencia no especificada: verificar la del modelo base google/vaultgemma-1b antes de cualquier uso derivado.
- Idiomas no declarados; no hay garantia de comportamiento multilingue.
- Longitud de contexto no disponible; la config reducida a 2 capas no refleja la del modelo base.
- Los benchmarks y metricas de calidad no aplican; cualquier evaluacion debe hacerse sobre google/vaultgemma-1b.
- El repositorio no incluye todos los ficheros generados; algunos deben reconstruirse con build_fixtures.py.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/vaultgemma-1b-vllm-mic
- Modelo base: https://huggingface.co/google/vaultgemma-1b
- Procedencia de la fixture (build.json): https://huggingface.co/huggingface-mic-temp/vaultgemma-1b-vllm-mic/blob/main/build.json
- Manifiesto de contrato (integration.json): https://huggingface.co/huggingface-mic-temp/vaultgemma-1b-vllm-mic/blob/main/integration.json
- Uso con vLLM (backend Transformers): https://huggingface.co/huggingface-mic-temp/vaultgemma-1b-vllm-mic/blob/main/integrations/vllm/transformers/usage.md
- Expectativas de vLLM: https://huggingface.co/huggingface-mic-temp/vaultgemma-1b-vllm-mic/tree/main/integrations/vllm/transformers/expectations
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/vaultgemma-1b-vllm-mic.html
- Repositorio transformers-mic (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
