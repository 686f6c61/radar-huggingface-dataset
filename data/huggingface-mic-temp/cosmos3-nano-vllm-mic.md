# huggingface-mic-temp/Cosmos3-Nano-vllm-mic

## Resumen

Cosmos3-Nano-vllm-mic es un artefacto de prueba publicado por el usuario `huggingface-mic-temp` en Hugging Face. No es un modelo entrenado ni utilizable para inferencia real: se trata de un *fixture* reducido del modelo `nvidia/Cosmos3-Nano`, generado automáticamente por el proyecto `transformers-mic` para verificar la integración de la arquitectura Cosmos3OmniForConditionalGeneration con el backend Transformers de vLLM. El repositorio contiene pesos "slim" con la misma estructura de tensores que el checkpoint original pero con solo 20,2 millones de parámetros y pesos aleatorios (semilla 17).

El propósito del artefacto es servir como contrato ejecutable: permite validar que las expectativas de vLLM sobre entradas, salidas y procesadores del modelo se cumplen, sin necesidad de descargar ni ejecutar el modelo completo. La model card lo etiqueta explícitamente como `test-artifact` para excluirlo de búsquedas de modelos candidatos.

Por tanto, esta ficha documenta un artefacto de test, no un modelo de producción. Cualquier evaluación de capacidades, benchmarks o rendimiento debe referirse al modelo base `nvidia/Cosmos3-Nano`, del cual no se proporcionan datos técnicos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3OmniForConditionalGeneration (transformer multimodal, variante reducida) |
| Parametros totales | 20.165.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture conserva la clase de arquitectura `Cosmos3OmniForConditionalGeneration` del modelo base `nvidia/Cosmos3-Nano`, pero con la configuración reducida mediante la regla genérica de `sweep.py`: el bloque de texto queda con `num_hidden_layers = 2`. Los nombres de tensores coinciden con los del checkpoint real, de modo que el artefacto puede cargarse con el mismo código que el modelo original.

No hubo entrenamiento. Los pesos son aleatorios (semilla 17) y se validaron con una puerta de sensibilidad a entradas: cada perturbación de las entradas del contrato movió los logits al menos 0,001 (el caso más débil, `pixel_values:halve`, produjo 0,0769). Los ficheros de procesador (`tokenizer.json`, `preprocessor_config.json`, `video_preprocessor_config.json`, `chat_template.json`, `generation_config.json`, entre otros) se copiaron byte a byte desde `nvidia/Cosmos3-Nano`. El modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen salidas semánticamente válidas.
- Sirve como contrato ejecutable para validar la integración de vLLM con el backend Transformers para la arquitectura Cosmos3Omni.
- Permite comprobar la sensibilidad de las entradas declaradas en el contrato (por ejemplo, `pixel_values`) mediante perturbaciones controladas.
- Conserva la interfaz de procesadores del modelo base (tokenizer, preprocesador de vídeo, chat template), por lo que valida el pipeline de preprocesado multimodal.
- No dispone de tool calling, razonamiento, agentes ni capacidades multilingües reales; cualquier capacidad de ese tipo pertenece al modelo base, no a este artefacto.

## Casos de uso

- Pruebas de integración de vLLM: cargar el fixture en el backend Transformers de vLLM para verificar que la arquitectura Cosmos3Omni se resuelve correctamente antes de desplegar el modelo real.
- Validación de contratos de entrada: ejecutar perturbaciones sobre `pixel_values`, texto y demás entradas declaradas para comprobar que los logits responden, tal como exige la puerta de sensibilidad.
- CI/CD de transformers-mic: incluir el fixture en pipelines de integración continua para detectar regresiones en el cargador de modelos multimodales sin coste de descarga.
- Verificación de compatibilidad de procesadores: comprobar que `tokenizer.json`, `preprocessor_config.json` y `video_preprocessor_config.json` copiados del modelo base se cargan sin errores en el stack de Transformers.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture Cosmos3-Nano-vllm-mic` y comparar hashes registrados en `build.json`.
- Desarrollo de herramientas de inspección de modelos: usar los nombres de tensores idénticos al checkpoint real para probar utilidades de análisis de pesos, cuantización o sharding sin manejar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto es un fixture de test con pesos aleatorios; cualquier métrica de calidad sería irrelevante.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (20,2 M de parámetros), aunque el tamaño real del repo figura como 0,0 GB por redondeo.
- GPU recomendadas: cualquier GPU con soporte bfloat16; el fixture cabe en GPUs de consumo muy modestas e incluso en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: vLLM con backend Transformers (objetivo del contrato), y carga directa con Transformers.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas de texto con pesos aleatorios, las cifras no serían representativas del modelo base.

## Comparativa con modelos similares

No disponible. No se conocen fixtures comparables en la información proporcionada, y la comparación con el modelo base `nvidia/Cosmos3-Nano` no es posible porque no se aportan sus especificaciones.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas carecen de significado.
- Etiquetado como `test-artifact`; no debe incluirse en búsquedas de modelos candidatos ni en evaluaciones de calidad.
- La licencia no está declarada en la información disponible; verificar la licencia del modelo base `nvidia/Cosmos3-Nano` antes de cualquier uso derivado.
- El fixture solo cubre checkpoints con ficheros de procesador byte-idénticos y configuración coincidente tras el shrink (clave de fixture `248335337deb`); no representa otras variantes del modelo base.
- Los ficheros de procesador se copiaron del modelo base, por lo que heredan cualquier restricción de uso, sesgo o limitación documentada en `SAFETY.md`, `BIAS.md`, `PRIVACY.md` y `EXPLAINABILITY.md` del repositorio original.
- No se debe usar para producción, evaluación de capacidades ni generación de contenido.

## Enlaces

- Repositorio del fixture: https://huggingface.co/huggingface-mic-temp/Cosmos3-Nano-vllm-mic
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Contrato de integración (integration.json): https://huggingface.co/huggingface-mic-temp/Cosmos3-Nano-vllm-mic/blob/main/integration.json
- Uso de vLLM con backend Transformers: https://huggingface.co/huggingface-mic-temp/Cosmos3-Nano-vllm-mic/blob/main/integrations/vllm/transformers/usage.md
- Expectativas de vLLM: https://huggingface.co/huggingface-mic-temp/Cosmos3-Nano-vllm-mic/tree/main/integrations/vllm/transformers/expectations
- Procedencia del fixture (build.json): https://huggingface.co/huggingface-mic-temp/Cosmos3-Nano-vllm-mic/blob/main/build.json
- Explicación del shrink: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Cosmos3-Nano-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de barrido (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construcción (build_fixtures.py): https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
