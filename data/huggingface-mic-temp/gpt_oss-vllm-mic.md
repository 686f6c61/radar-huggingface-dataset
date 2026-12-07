# huggingface-mic-temp/gpt_oss-vllm-mic

## Resumen

`huggingface-mic-temp/gpt_oss-vllm-mic` no es un modelo entrenado, sino un artefacto de prueba (fixture) construido por el equipo de Hugging Face para validar la integración de `openai/gpt-oss-20b` con el framework vLLM. Se trata de una version reducida del checkpoint original que conserva la misma arquitectura (`GptOssForCausalLM`) y los mismos nombres de tensores, pero con solo 25.964.236 parametros y 2 capas ocultas, generados de forma aleatoria con semilla 17. El repositorio esta etiquetado explicitamente como `test-artifact` para excluirlo de las busquedas de modelos candidatos.

El objetivo del fixture es triple: proporcionar pesos ligeros (0,1 GB) que permitan ejecutar tests de integracion rapidos, documentar el contrato esperado por vLLM (tanto con backend Transformers como con el codigo propio de vLLM) y servir de referencia para verificar que las perturbaciones en las entradas mueven los logits de forma medible. Los ficheros de procesador (`tokenizer.json`, `chat_template.jinja`, `generation_config.json`, `LICENSE`, `USAGE_POLICY`, entre otros) se copian byte a byte desde el modelo base, de modo que el comportamiento de tokenizacion y plantilla de chat es identico al original.

Es relevante ahora porque el ecosistema necesita artefactos de prueba deterministas y pequenos para CI de frameworks de inferencia, y este repositorio ejemplifica el patron "slim fixture" que el proyecto `transformers-mic` esta promoviendo. No debe confundirse con un modelo utilizable: sus pesos son aleatorios y no producen texto coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`GptOssForCausalLM`), version reducida del checkpoint `openai/gpt-oss-20b` |
| Parametros totales | 25.964.236 |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero el fixture no documenta su configuracion MoE) |
| Longitud de contexto | no disponible (heredada del config del base tras el shrink; no se especifica) |
| Tipos de cuantizacion | no disponible (pesos guardados en float32; se declara finito en float32, bfloat16 y float16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repo del fixture; los ficheros `LICENSE` y `USAGE_POLICY` se copian del modelo base |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El fixture reutiliza la clase `GptOssForCausalLM` del modelo base `openai/gpt-oss-20b`, pero con una configuracion reducida mediante la regla generica de `sweep.py` del repositorio `transformers-mic`: en concreto, `num_hidden_layers` se fija en 2. Los nombres de tensores coinciden exactamente con los del checkpoint real, lo que permite que el mismo codigo de carga y las mismas expectativas de framework se apliquen sin modificaciones. Los pesos se inicializan de forma aleatoria con semilla 17 y se guardan en float32, el dtype con el que `openai/gpt-oss-20b` carga por defecto.

No hubo entrenamiento. El fixture supero una "input-sensitivity gate": cada perturbacion de las entradas del contrato (incluida `attention_mask:all_ones`) desplaza los logits al menos 0,001, con un minimo observado de 0,357 en el caso mas debil. Tambien se verifica que el forward, la loss y los gradientes son finitos en float32, bfloat16 y float16. Los ficheros de procesador (`LICENSE`, `USAGE_POLICY`, `chat_template.jinja`, `generation_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`) se copian byte a byte desde el modelo base, garantizando paridad de tokenizacion y plantilla de chat.

## Capacidades

- Ejecucion de tests de integracion de vLLM con backend Transformers y con el codigo propio de vLLM, segun los documentos `usage.md` y `expectations` incluidos.
- Verificacion de contratos de carga de pesos: mismos nombres de tensores que `openai/gpt-oss-20b`.
- Validacion de tokenizacion y plantilla de chat identicas al modelo base (ficheros copiados byte a byte).
- Comprobacion de sensibilidad de entradas mediante la gate documentada en `build.json`.
- Pruebas de estabilidad numerica en float32, bfloat16 y float16 (forward, loss, gradientes finitos).
- No genera texto coherente: los pesos son aleatorios y el modelo no ha sido entrenado.

## Casos de uso

- CI de integracion con vLLM: ejecutar la suite de tests de vLLM contra un checkpoint de 0,1 GB que reproduce la interfaz de `gpt-oss-20b`, reduciendo tiempos y coste de GPU en pipelines de integracion continua.
- Validacion de contrato de framework: comprobar que una nueva version de vLLM o de Transformers respeta los nombres de tensores, la firma de `forward` y las expectativas documentadas en `integrations/vllm/*/expectations`.
- Test de paridad de tokenizer y chat template: verificar que los cambios en el codigo de inferencia no alteran la tokenizacion ni el renderizado de la plantilla copiada del base.
- Desarrollo de utilidades de "slim fixtures": servir de referencia reproducible para construir fixtures de otros modelos con `build_fixtures.py` y `sweep.py`.
- Pruebas de carga y serializacion: validar pipelines de descarga, cache y carga de safetensors en float32 sin necesidad de descargar el checkpoint completo.
- Verificacion de estabilidad numerica: ejecutar forwards en float32, bfloat16 y float16 para detectar NaNs o infs en kernels nuevos antes de probar con el modelo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta metricas de calidad, latencia ni throughput; solo la gate de sensibilidad de entradas (desplazamiento minimo de logits de 0,001, minimo observado 0,357 en `attention_mask:all_ones`).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (25,96 M de parametros, ~104 MB de pesos) mas overhead de activaciones y KV cache, que es minimo con 2 capas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer y en CPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los documentos de integracion), y Transformers con `GptOssForCausalLM`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la latencia sera muy baja pero no representativa del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `huggingface-mic-temp/gpt_oss-vllm-mic` | 25,96 M (fixture) | no disponible | Artefacto de prueba para vLLM | no disponible | Hugging Face |
| `openai/gpt-oss-20b` | ~20 B (MoE) | no disponible en esta ficha | Modelo real de proposito general | no disponible | Hugging Face |
| Otros fixtures de `transformers-mic` | variable (reducidos) | no disponible | Tests de integracion | no disponible | Hugging Face |

La comparativa directa con modelos de la misma categoria no aplica: el fixture no es un modelo funcional y su unico comparable natural es el checkpoint del que deriva, `openai/gpt-oss-20b`, del cual solo conserva la interfaz.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios (semilla 17) y no producen texto coherente.
- Etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; no debe desplegarse en produccion.
- La licencia no esta declarada en el repo del fixture; los ficheros `LICENSE` y `USAGE_POLICY` se copian del modelo base y deben consultarse alli para uso comercial.
- La configuracion reducida (2 capas) no representa el comportamiento, la calidad ni el rendimiento de `openai/gpt-oss-20b`.
- No se documentan sesgos, capacidades multilingues ni riesgos de alucinacion porque el modelo no ha sido entrenado.
- El contexto maximo no se especifica en la informacion disponible; no debe asumirse el del modelo base sin verificar el `config.json` del fixture.
- Cualquier resultado de calidad obtenido con este fixture es irrelevante para evaluar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/gpt_oss-vllm-mic
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Manifest del contrato: `integration.json` (en el repo)
- Uso con vLLM, backend Transformers: `integrations/vllm/transformers/usage.md`
- Expectativas con vLLM, backend Transformers: `integrations/vllm/transformers/expectations`
- Uso con vLLM, codigo propio de vLLM: `integrations/vllm/vllm/usage.md`
- Expectativas con vLLM, codigo propio de vLLM: `integrations/vllm/vllm/expectations`
- Procedencia del fixture: `build.json`
- Explicacion del shrink: https://huggingface-mic-mic-coverage.static.hf.space/shrink/gpt_oss-vllm-mic.html
- Repositorio `transformers-mic`: https://github.com/huggingface/transformers-mic
- Script `sweep.py`: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script `build_fixtures.py`: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
