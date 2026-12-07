# Duckets/Qwen4-35B-A3B-Splash

## Resumen

Qwen4-35B-A3B-Splash es un empaquetado del checkpoint Qwen4-35B-A3B (modelo MoE multimodal de la familia Qwen) preparado por el usuario Duckets para el motor de inferencia Splash de Inco AI. El paquete mantiene los pesos del checkpoint base cuantizado en MXFP4 (4 bits por peso) y añade únicamente un fichero lateral `splash-prep.json` con la configuración de familia, drafter y muestreo. Está pensado para servir el modelo con decodificación especulativa usando el drafter RadixArk/Qwen4-35B-A3B-Dflash2.

El modelo subyacente es un transformer MoE multimodal con 40 capas, 256 expertos (8 activos por token) y una torre de visión de 333 claves. El repositorio contiene 55.964.637.075 parámetros en safetensors, empaquetados en 6 shards que suman 30,4 GB. La cuantización MXFP4 emplea 4,346 bits por peso, con routers y gates en 8 bits afines.

Su relevancia actual radica en que permite ejecutar un modelo de gran tamaño con contexto de 1M tokens en hardware Apple Silicon mediante MLX, alcanzando tasas sostenidas de ~200 tok/s con el drafter correcto en un M5 Max. La licencia Apache 2.0 facilita su uso comercial, aunque el ecosistema de herramientas (Splash 1.7.6, LM Studio) todavía presenta limitaciones de compatibilidad documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 55.964.637.075 (55,96 mil millones) |
| Parametros activos | 8 de 256 expertos por token (A3B, ~3 mil millones activos estimados por el nombre) |
| Longitud de contexto | 1.048.576 tokens (1M / 1024K), segun la prueba de humo del autor |
| Tipos de cuantizacion | MXFP4 (4,346 bits/peso), routers y gates en 8 bits afines; existe variante MXFP8 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 30,4 GB), layout mlx_vlm |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con 40 capas y 256 expertos, de los cuales se activan 8 por token. Incluye una torre de visión con 333 claves de pesos, lo que habilita entrada de imágenes. El layout sigue el formato mlx_vlm: las claves cuelgan de `language_model.`, los tensores de expertos se almacenan apilados por capa en `switch_mlp`, y el paquete no incluye pesos MTP (multi-token prediction), ya que Splash empareja su propio drafter externo.

El checkpoint se convirtió desde el BF16 oficial `Qwen/Qwen4-35B-A3B` usando mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth, y después se cuantizó a MXFP4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable del paquete es la integración con decodificación especulativa mediante el drafter Dflash2, que alcanza una aceptación de ~2,5 tokens por ciclo y duplica aproximadamente el throughput frente a un drafter con configuración parcheada.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables mediante la plantilla del modelo: low, high, xhigh y off (no existe modo medium).
- Razonamiento matemático: la prueba de humo del autor reporta 13 aciertos de 391 en una batería de matemáticas.
- Visión: procesa imágenes; en la prueba de humo identificó correctamente "light red" para una imagen de color rojo sólido.
- Capacidades multimodales a través de la torre de visión integrada (333 claves de pesos).
- Decodificación especulativa con drafter externo (Dflash2), con aceptación de ~2,5 tokens por ciclo.
- Contexto largo de hasta 1M tokens, verificado en el servicio con la ventana completa.
- Muestreo por defecto de familia: temperature 1.0, top_p 0.95, top_k 20.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial; el autor advierte de bucles de repetición en sesiones largas con harnesses que reinyectan el razonamiento previo (p. ej. Hermes).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: servir el modelo con Splash 1.7.6 en un Mac con chip M5 Max permite generación sostenida a ~200 tok/s, adecuado para prototipado y desarrollo sin depender de la nube.
- Procesamiento de documentos largos: con 1M tokens de contexto, el modelo puede ingerir informes completos, bases de código extensas o transcripciones de reuniones en una sola pasada sin trocear.
- Análisis de imágenes con descripción textual: la torre de visión permite clasificar o describir imágenes (por ejemplo, verificar colores o contenido visual) combinada con generación de texto en el mismo prompt.
- Razonamiento matemático asistido: con el modo de esfuerzo xhigh, el modelo puede emplearse en tareas de cálculo paso a paso, aunque la tasa de acierto observada en la prueba de humo (13/391) sugiere que conviene validar resultados.
- Despliegue en pipelines de CI/CD con LM Studio: una vez que LM Studio actualice su pack de Splash a una versión con la familia Qwen4, el paquete podrá cargarse bajo el runtime Splash para tareas de generación por lotes.
- Evaluación comparativa de cuantizaciones: el repo hermano MXFP8 permite comparar calidad y velocidad frente a MXFP4 en el mismo hardware y motor, útil para calibrar el trade-off precisión/rendimiento.
- Servicio de chat con contexto largo: la ventana de 1M tokens y el muestreo por defecto permiten conversaciones multi-turno extensas, con la advertencia de vigilar bucles de repetición en sesiones de agente largas.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput sostenido con drafter pristine | 202,0 y 190,9 tok/s | M5 Max (40 núcleos GPU), Splash 1.7.6, generaciones de 2.000 tokens |
| Throughput con drafter parcheado | 140,9 y 129,8 tok/s | Misma configuración, config parcheada (is_causal: false, num_target_layers: 40) |
| Aceptación de draft | ~2,5 tok/ciclo | Drafter pristine RadixArk Dflash2 |
| Ráfaga corta (smoke test) | 194,6 tok/s | 400 tokens, 945 drafted / 255 aceptados |
| Batería matemática | 391 / 13 correctos | Smoke test del 2026-12-04 |
| Sonda de visión | Correcta ("light red") | Imagen de color rojo sólido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 30,4 GB en disco (6 shards safetensors); la inferencia requiere cargar los pesos completos, por lo que se necesita al menos ~30 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor midió en un M5 Max con 40 núcleos GPU. Para GPUs NVIDIA no hay datos de compatibilidad con Splash (motor orientado a MLX).
- Cabe en consumer GPU: no hay datos para GPUs de consumo NVIDIA; en Apple Silicon, sí, siempre que la memoria unificada supere los ~32 GB.
- Opciones de despliegue: Splash 1.7.6 o superior (standalone), con `splash serve --model Duckets/Qwen4-35B-A3B-Splash-4bit`; también local con `--model-dir` y `--draft-model`. LM Studio no soporta aún la familia Qwen4 en su pack Splash 1.7.4. La ruta GGUF de Qwen4-35B-A3B sí carga en LM Studio.
- Latencia y throughput: ~190-202 tok/s sostenidos con drafter pristine en M5 Max; ~130-141 tok/s con drafter parcheado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Splash (este) | 55,96 mil millones (MoE, 8/256 expertos) | 1M tokens | MXFP4 | Apache 2.0 | Hugging Face, motor Splash |
| Qwen4-35B-A3B-Splash-8bit | mismos pesos | 1M tokens | MXFP8 | Apache 2.0 | Hugging Face (repo hermano) |
| Qwen4-35B-A3B-MLX-mxfp4 | mismos pesos | no disponible | MXFP4 | Apache 2.0 | Hugging Face (base MLX, sin empaquetado Splash) |
| Qwen4-35B-A3B (BF16 oficial) | mismos pesos | no disponible | BF16 | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Bucles de repetición: con harnesses de agente que reinyectan el razonamiento previo en el historial (p. ej. Hermes), las sesiones largas en el serve DFlash pueden entrar en bucle dentro del bloque de razonamiento (verificado el 2026-12-04). El serve GGUF con MTP habilitado no muestra este comportamiento.
- Compatibilidad de LM Studio: el pack Splash 1.7.4 no incluye la familia qwen4_moe, por lo que el paquete no se puede seleccionar bajo el motor Splash de LM Studio hasta que se actualice a un build de Splash 1.7.6 o posterior.
- Drafter: usar la copia pristine de RadixArk/Qwen4-35B-A3B-Dflash2; la copia parcheada (is_causal: false, num_target_layers: 40) reduce el throughput de ~200 a ~130-141 tok/s.
- Sin pesos MTP: el paquete no incluye la cabeza de multi-token prediction; Splash empareja su propio drafter.
- Rendimiento matemático bajo en la prueba de humo (13/391), lo que aconseja validación humana en tareas de cálculo.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Sesgos y alucinaciones: no hay información específica en la model card; aplican los riesgos generales de los modelos de lenguaje de gran tamaño.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales sobre los pesos base de Qwen.
- El empaquetado es de un tercero (Duckets), no oficial de Qwen; la verificación se limita a la prueba de humo del 2026-12-04.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash
- Repo hermano 8-bit: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
- Checkpoint base MLX: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
- Drafter Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Splash (Inco AI): https://github.com/incoai/splash
- Checkpoint oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
