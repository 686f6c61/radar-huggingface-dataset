# Grimxlock/OMH-Delta

## Resumen

OMH-Delta es un ajuste fino (fine-tune) de tipo BF16 del modelo GPT-OSS 20B de OpenAI, publicado por el usuario Grimxlock bajo el sello OpenMind Harness. El modelo se distribuye como pesos fusionados completos en dos formatos: nueve shards de Safetensors BF16 para Transformers y un único archivo GGUF de 41,9 GB para runtimes compatibles con llama.cpp. El repositorio también incluye el adaptador LoRA original (rango 32, alpha 8) entrenado sobre `unsloth/gpt-oss-20b-BF16`.

Se trata de un modelo de generación de texto conversacional, etiquetado como piloto, que hereda la arquitectura y las capacidades del GPT-OSS 20B subyacente. El autor declara explícitamente que no reivindica mejoras sobre el GPT-OSS original; la verificación publicada cubre nueve pruebas de inferencia centradas en corrección, formato y privacidad, no en precisión general. El modelo se creó en diciembre de 2026 y cuenta con 17 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada pero concreta: sirve como ejemplo de ajuste fino reproducible sobre GPT-OSS 20B con verificación automatizada mediante GitHub Actions, y ofrece una alternativa GGUF autocontenida para despliegue local sin depender del modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de GPT-OSS 20B (no se detalla en la model card) |
| Parametros totales | 20B (heredados del modelo base `unsloth/gpt-oss-20b-BF16`; el recuento del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (Safetensors y GGUF); no se listan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors (9 shards BF16), GGUF (41,9 GB), adaptador LoRA PEFT (rango 32, alpha 8) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16` y se ajusta mediante LoRA con rango 32 y alpha 8. El adaptador resultante se fusiona con el modelo base para producir los pesos BF16 completos que se publican en la raíz del repositorio, tanto en Safetensors como en GGUF. La model card no detalla la arquitectura interna del GPT-OSS 20B (tipo de atención, capas, cabezas, uso de mezcla de expertos, etc.), ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO.

La innovación destacable del proyecto no es arquitectónica sino de proceso: el autor publica un plan de entrenamiento, un manifiesto de fusión (`merge-manifest.json`) y ejecuciones de verificación en GitHub Actions para el GGUF y los Safetensors. Cada formato pasó nueve pruebas de inferencia dirigidas a corrección, formato y privacidad. El modelo se sirve con la plantilla de chat Harmony propia de GPT-OSS y requiere un runtime con soporte para GPT-OSS.

## Capacidades

- Generación de texto conversacional en formato chat mediante la plantilla Harmony.
- Hereda las capacidades del GPT-OSS 20B subyacente, aunque la model card no las enumera de forma explícita.
- Compatible con endpoints (etiqueta `endpoints_compatible`), pero el repositorio del Hub no es en sí un endpoint de inferencia.
- Integración con OpenMind Harness como proveedor personalizado a través de un runtime compatible.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- No se documenta soporte multilingüe específico.

## Casos de uso

- Despliegue local con llama.cpp: el archivo GGUF único de 41,9 GB permite ejecutar el modelo sin descargar el base por separado, lo que simplifica entornos offline o con ancho de banda limitado.
- Evaluación de ajustes finos sobre GPT-OSS 20B: el repositorio incluye el adaptador LoRA original y el manifiesto de fusión, útil para reproducir o auditar el proceso de entrenamiento.
- Integración en OpenMind Harness: el modelo está pensado para servirse mediante un runtime compatible y registrarse como proveedor personalizado dentro de ese framework.
- Pruebas de formato y privacidad en pipelines de CI: las verificaciones automatizadas publicadas sirven como plantilla para validar modelos fusionados antes de desplegarlos.
- Experimentación con plantillas Harmony: útil para desarrolladores que quieran probar el formato de chat de GPT-OSS en un checkpoint ajustado.
- Base para nuevos ajustes finos: al publicarse los pesos BF16 completos y el adaptador, puede reutilizarse como punto de partida para entrenamientos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las nueve pruebas de verificación no establecen precisión general ni garantizan ausencia de fugas, y que no se reivindica mejora alguna sobre el GPT-OSS original.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 40 GB para los pesos (20B parámetros × 2 bytes), más overhead de contexto y activaciones; el GGUF ocupa 41,9 GB en disco.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU para BF16 completo; no se documentan requisitos oficiales.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantización adicional; no se publican cuantizaciones GGUF de menor precisión en la información disponible.
- Opciones de despliegue: llama.cpp (GGUF), Transformers (Safetensors), PEFT con el adaptador LoRA y el base `unsloth/gpt-oss-20b-BF16`, y OpenMind Harness como proveedor personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMH-Delta | 20B (base GPT-OSS 20B) | no disponible | Sin benchmarks publicados | no disponible | Hugging Face (GGUF + Safetensors + LoRA) |
| GPT-OSS 20B (`unsloth/gpt-oss-20b-BF16`) | 20B | no disponible | Benchmarks del modelo base (no incluidos aquí) | no disponible | Hugging Face |
| OMH-Alpha 120B | 120B | no disponible | no disponible | no disponible | Hugging Face (proyecto hermano del mismo autor) |

La comparativa se limita al modelo base y al proyecto hermano del mismo autor, ya que no se dispone de datos de benchmarks ni de licencia para establecer comparaciones rigurosas con otras alternativas.

## Limitaciones y advertencias

- El autor declara que no se reivindica ninguna mejora sobre el GPT-OSS original; el valor del ajuste fino no está cuantificado.
- Las nueve pruebas de verificación no establecen precisión general ni garantizan ausencia de fugas de datos.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Estado piloto: el modelo se etiqueta como "pilot" y tiene un historial mínimo (17 descargas, 0 likes).
- Requiere un runtime con soporte específico para GPT-OSS y la plantilla Harmony; no funciona con runtimes genéricos sin ese soporte.
- El repositorio del Hub no es un endpoint de inferencia; hay que servirlo mediante un runtime compatible.
- El modelo se renombró de OpenAgent a OMH-Delta sin cambiar los pesos; los nombres antiguos de GGUF siguen como alias de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Grimxlock/OMH-Delta
- Repositorio de código y plan de entrenamiento: https://github.com/tjcrims0nx/OMH-Delta
- OpenMind Harness: https://github.com/tjcrims0nx/openmind-harness
- OMH-Alpha 120B: https://huggingface.co/Grimxlock/OMH-Alpha
- Verificación GGUF: https://github.com/tjcrims0nx/OMH-Delta/actions/runs/49806813584
- Verificación Safetensors: https://github.com/tjcrims0nx/OMH-Delta/actions/runs/49727547715
- Notas de Safetensors: https://huggingface.co/Grimxlock/OMH-Delta/blob/main/BF16-SAFETENSORS.md
- Manifiesto de fusión: https://huggingface.co/Grimxlock/OMH-Delta/blob/main/merge-manifest.json
- Adaptador LoRA: https://huggingface.co/Grimxlock/OMH-Delta/tree/main/adapters/nebius-epoch-1
