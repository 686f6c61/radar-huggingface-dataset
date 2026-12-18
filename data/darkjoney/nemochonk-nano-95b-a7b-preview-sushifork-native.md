# DarkJoney/NemoChonk-Nano-95B-A7B-Preview-SushiFork-Native

## Resumen

NemoChonk-Nano-95B-A7B-Preview-SushiFork-Native es un paquete de pesos cuantizado y derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario DarkJoney. No es un modelo entrenado desde cero, sino una conversión de formato pensada para la implementación independiente de Mistral 5 del fork `DarkJoney/sushi` (rama `feat/mistral-5-nemochonk`), con `model_type = "nemochonk"`. El modelo base es un MoE de 95,2B parámetros totales y 6,7B activos, con entrada de texto e imagen.

La relevancia de este paquete es de nicho: permite ejecutar el modelo en Apple Silicon con memoria unificada de 96 GB o más manteniendo los expertos residentes, y conserva los expertos en MXFP4 byte a byte respecto al lanzamiento oficial. Las proyecciones qscaled se almacenan como valores MXFP8 exactos (sin pérdida), el resto en BF16 y los parámetros de routing/mixing en f32. El tamaño en disco es de 58 GB, y la calidad frente a la matemática oficial se mide con una KLD media de 0,0010 nats y top-1 de 190/192.

Es importante señalar que este paquete no es cargable por la versión publicada de Sushi: requiere la rama del fork indicada, que implementa un layout de pack distinto al de la arquitectura `mistral5` upstream. La licencia es la Mistral 5 Ecosystem Open-Weight License, con restricciones para uso como servicio gestionado y para organizaciones con ingresos anuales superiores a 1000 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (model_type `nemochonk`), derivada de Mistral 5 Nano Preview |
| Parametros totales | 95,2B (segun model card del paquete) |
| Parametros activos | 6,7B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones qscaled), BF16 (resto), f32 (routing/mixing) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (libreria `sushi`, layout de pack propio del fork) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95,2B parámetros totales con 6,7B activos por token, lo que permite un coste de inferencia por token comparable al de un modelo denso de ese orden de magnitud activo mientras se mantiene una capacidad de parámetros mucho mayor. El paquete conserva los expertos enrutados en MXFP4 exactamente como en el lanzamiento oficial, y las proyecciones qscaled se almacenan como los valores MXFP8 que el stack oficial calcula, de modo que la conversión es sin pérdida en esas componentes. Los parámetros de routing y mixing se mantienen en f32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable de este paquete es la fidelidad numérica respecto al forward oficial: frente a un port en CPU PyTorch del forward de `mistral/Mistral5-NemoChonk-Preview` (código vLLM, expertos MXFP4 exactos, qscaled BF16 ajustado a FP8 y caché de atención dispersa FP8), se reporta una KLD media de 0,0010 nats y un top-1 de 190/192 en 4 prompts de 48 tokens. Como referencia, el lanzamiento sin cuantizar servido por Sushi obtiene KLD 0,00084 y top-1 191/192 frente al mismo profesor.

## Capacidades

- Generación de texto y razonamiento, con entrada multimodal de texto e imagen segun la model card.
- Capacidad de cómputo condicional por token gracias a la arquitectura MoE (6,7B activos de 95,2B totales).
- Ejecución en Apple Silicon con Metal y memoria unificada de 96 GB o más, con los expertos residentes en memoria.
- Fidelidad numérica alta respecto al forward oficial (KLD 0,0010 nats), adecuada para tareas sensibles a la precisión de la cuantización.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento explícito, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de cuantizaciones en Apple Silicon: el paquete permite comparar el comportamiento de un MoE de 95B en MXFP4/MXFP8 frente al modelo oficial en BF16 usando la métrica KLD y top-1 reportada, útil para validar pipelines de cuantización antes de desplegar.
- Investigación en implementaciones alternativas de Mistral 5: sirve como referencia de layout de pack para desarrolladores que trabajan en la rama `feat/mistral-5-nemochonk` de Sushi o en implementaciones propias con `model_type = "nemochonk"`.
- Prototipado local de modelos MoE grandes en estaciones de trabajo Apple Silicon: con 96 GB o más de memoria unificada y los expertos residentes, se pueden ejecutar pruebas de generación de texto e imagen sin GPU dedicada.
- Análisis de atención dispersa FP8: el paquete conserva la caché de atención dispersa FP8 del stack oficial, lo que lo hace adecuado para estudiar el impacto de esa técnica en la calidad de salida.
- Reproducción de resultados del modelo base: al ser una derivación sin pérdida en las componentes qscaled, permite reproducir experimentos del modelo oficial en entornos donde no se puede cargar el release completo.
- Validación de licencias y cumplimiento: útil para equipos que necesitan evaluar el modelo bajo la Mistral 5 Ecosystem Open-Weight License antes de comprometerse con un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de calidad reportados son métricas de fidelidad frente al forward oficial:

| Metrica | SushiFork-Native | Release sin cuantizar (Sushi) |
|---|---|---|
| KLD media vs profesor (nats) | 0,0010 | 0,00084 |
| Top-1 (4 prompts x 48 tokens) | 190/192 | 191/192 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 96 GB o más en Apple Silicon, con los expertos residentes en memoria; el paquete ocupa 58 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (Metal). No se reportan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: no disponible; el paquete está orientado a Apple Silicon, no a GPUs consumer NVIDIA.
- Opciones de despliegue: Sushi (rama `feat/mistral-5-nemochonk`, compilada con Zig 0.17.1 y `scripts/build-mlx.sh`), con el comando `./zig-out/bin/sushi --model ./NemoChonk-Nano-95B-A7B-Preview-SushiFork-Native --serve`. No es cargable por la versión publicada de Sushi. vLLM, llama.cpp, Ollama y TGI no están soportados según la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-SushiFork-Native | 95,2B totales / 6,7B activos | no disponible | KLD 0,0010 vs profesor | Mistral 5 Ecosystem Open-Weight | Hugging Face (DarkJoney), 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | KLD 0,00084 vs profesor (servido por Sushi) | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| Mistral 5 Nano Preview | no disponible | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | no disponible |

La comparativa se limita al modelo base y a la variante sin cuantizar del mismo, ya que no se dispone de datos de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No es cargable por la versión publicada de Sushi: requiere la rama `DarkJoney/sushi@feat/mistral-5-nemochonk`, con un layout de pack distinto al de la arquitectura `mistral5` upstream.
- Licencia restrictiva: operar un negocio de Model-as-a-Service o el uso por organizaciones con ingresos anuales superiores a 1000 millones de dólares requiere un acuerdo separado con Mistral.
- Al ser una derivación cuantizada, la fidelidad frente al modelo oficial no es perfecta (KLD 0,0010 nats frente a 0,00084 del release sin cuantizar).
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar escenarios de contexto largo.
- El paquete tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-18, lo que indica ausencia de validación comunitaria.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face; los datos de 95,2B/6,7B provienen de la model card del autor.
- No hay soporte documentado de tool calling, agentes ni modo de pensamiento, por lo que no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/DarkJoney/NemoChonk-Nano-95B-A7B-Preview-SushiFork-Native
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Sushi (rama del fork): https://github.com/DarkJoney/sushi/tree/feat/mistral-5-nemochonk
- Licencia: https://huggingface.co/DarkJoney/NemoChonk-Nano-95B-A7B-Preview-SushiFork-Native/blob/main/LICENSE.md
