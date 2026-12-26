# HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt

## Resumen

Huihui-Qwen4-35B-A3B-abliterated UD-Q4_K_XL (Basalt) es un empaquetado de un solo archivo en formato Basalt del modelo Qwen4-35B-A3B en su variante abliterada por huihui-ai y cuantizada dinámicamente en UD-Q4_K_XL. El autor del empaque es HollowRose, que no reentrena ni recuantiza los pesos: toma el GGUF de huihui-ai, lo traslada al formato propietario de Basalt e incorpora el borrador especulativo DFlash 2 y el torre de visión copiados del pack NVFP4 oficial.

Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, multimodal de imagen-texto a texto, con ventana de contexto configurable hasta 262.144 tokens y cuantización de 4 bits. Su relevancia práctica es doble: por un lado, comprime un modelo de 35B en 35,68 GiB para máquinas con menos memoria que los packs de 6 y 8 bits; por otro, la abliteración elimina la dirección de rechazo de los pesos, reduciendo las negativas del modelo original.

El empaque solo carga en el runtime Basalt, no en llama.cpp ni en otros motores GGUF, lo que restringe su portabilidad a cambio de decodificación especulativa sin pérdida y soporte de visión integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de visión; detalles internos no disponibles |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens (configurable con `--max-context 262144`) |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, cuantización dinámica de Unsloth); variante UD-Q3_K_XL disponible en el mismo conjunto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Basalt (archivo único `.basalt`); pesos fuente en GGUF, drafter y visión en BF16/NVFP4 copiados del pack oficial |
| Tamano del archivo | 35,68 GiB (38.314.792.690 bytes) |
| SHA-256 | `c7814d6c55eab357e15600ee08b07b75c36e0d53b88d9789f7bd98b0a71a0cbc` |
| Decodificacion especulativa | DFlash 2 (borrador de RadixArk), activado automáticamente |
| Runtime | Solo Basalt (no compatible con llama.cpp ni otros runtimes GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B del equipo Qwen, una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, multimodal (pipeline `image-text-to-text`) y publicada bajo Apache-2.0. Huihui-ai aplicó abliteración sobre los pesos para eliminar la dirección de rechazo, lo que reduce las negativas del modelo a costa de cierta pérdida de precisión. Unsloth generó la cuantización dinámica UD-Q4_K_XL a partir de esos pesos abliterados.

HollowRose no ha recuantizado ni reentrenado nada: el proceso de construcción descarga el GGUF de huihui-ai y el pack NVFP4 oficial de jesdga, y ejecuta `tools/convert/convert.py` para trasladar los bloques de expertos, proyecciones y tablas al formato Basalt, tomando las secciones del borrador DFlash 2 y del torre de visión byte a byte del pack NVFP4. La conversión tardó 64 segundos en una CPU de 16 vCPU y la verificación posterior (`convert.py --verify`) comprobó 1.022 tensores sin discrepancias. No hay datos sobre el corpus de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multietapa en un modelo de 35B con 3B activos por token.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el torre de visión integrado en el pack.
- Decodificación especulativa sin pérdida con el borrador DFlash 2 activado automáticamente por Basalt.
- Ventana de contexto de hasta 262.144 tokens, apta para documentos largos y conversaciones multirronda extensas.
- Modelo abliterado: reduce sustancialmente los rechazos en comparación con el Qwen4 oficial.
- Compatibilidad con cuantización KV en int8 (`--kv int8`) para reducir el consumo de memoria de caché.
- Modo de visión dinámico (`--vision dynamic`) y E/S PLE directa (`--ple-io direct`) en el runtime Basalt.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Análisis de documentos largos con imágenes:** el modelo acepta texto e imágenes y tiene contexto de hasta 262.144 tokens, por lo que puede procesar informes escaneados, contratos o expedientes completos con figuras intercaladas en una sola pasada.
- **Agentes de investigación con muchas llamadas:** con una ventana de 256K tokens y decodificación especulativa sin pérdida, es adecuado para bucles de razonamiento y herramientas donde la latencia de generación importa y el contexto crece rápido.
- **Asistencia técnica en máquinas con menos memoria:** al ocupar 35,68 GiB en cuantización de 4 bits, entra en estaciones de trabajo con 48 GB de VRAM o en configuraciones de 48-64 GB de memoria unificada donde los packs de 6 y 8 bits no caben.
- **Generación de contenido sin filtros restrictivos:** la abliteración permite usarlo en tareas editoriales, de ficción o de análisis sensible donde el Qwen4 oficial declinaría; el usuario asume la responsabilidad del uso.
- **Prototipado de aplicaciones multimodales en local:** el runtime Basalt con `--vision dynamic` permite montar un servidor local de inferencia imagen-texto sin depender de APIs externas.
- **Evaluación comparativa de cuantizaciones:** al existir packs hermanos en UD-Q3_K_XL, UD-Q4_K_XL, UD-Q6_K_XL y UD-Q8_K_XL del mismo modelo, sirve para medir el compromiso entre huella de memoria y calidad con `basalt-bench --quality`.
- **Captura de información de capturas de pantalla y UI:** combinando visión y contexto largo, puede extraer datos estructurados de series de capturas o diagramas con texto asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la calidad de este pack no se ha medido y que se espera la misma que el GGUF UD-Q4_K_XL de huihui-ai, inferior a los packs Q6 y Q8 del mismo conjunto. La verificación realizada solo demuestra integridad tensorial, no rendimiento. Para obtener cifras, el autor sugiere ejecutar `basalt-bench --quality` contra la referencia BF16.

## Requisitos de hardware

- Huella en disco y en memoria del archivo: 35,68 GiB; la VRAM necesaria para inferencia será igual o superior a esa cifra más la caché KV (reducible con `--kv int8`).
- Contexto máximo de 262.144 tokens: la caché KV en int8 añade memoria adicional; con contexto reducido la huella baja de forma apreciable.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan tarjetas de 48 GB o más (por ejemplo, A6000, L40S, A100 80 GB, H100) o configuraciones de memoria unificada de 48-64 GB.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) sin reducir contexto y aceptar riesgos de desbordamiento a memoria del sistema; no hay datos de rendimiento en ese escenario.
- Despliegue: exclusivamente runtime Basalt (`bin/basalt serve ... --kv int8 --max-context 262144 --ple-io direct --vision dynamic`); no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt (este) | 35B totales / 3B activos | 262.144 tokens | UD-Q4_K_XL | Basalt | Apache-2.0 | Abliterado, con DFlash 2 y visión integrados |
| HollowRose/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt | 35B / 3B activos | 262.144 tokens | UD-Q4_K_XL | Basalt | Apache-2.0 | Misma receta sin abliterar; recomendado si no se necesita |
| lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT | 35B / 3B activos | No disponible | UD-Q8_K_XL | Basalt | Apache-2.0 | Abliterado en 8 bits: más calidad, más memoria |
| infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt | 35B / 3B activos | No disponible | UD-Q6_K_XL | Basalt | Apache-2.0 | Punto intermedio de calidad y memoria, sin abliterar |
| HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt | 35B / 3B activos | No disponible | UD-Q3_K_XL | Basalt | Apache-2.0 | Hermano más pequeño, para equipos muy limitados de memoria |

## Limitaciones y advertencias

- **Solo Basalt:** el archivo `.basalt` no carga en llama.cpp, Ollama ni otros runtimes GGUF; si el equipo no tiene Basalt, el pack es inutilizable.
- **Abliteración:** los pesos abliterados producen contenido que el Qwen4 original rechazaría y pierden algo de precisión; el usuario es responsable del uso. Existe un pack sin abliterar con la misma receta.
- **Calidad no medida:** no hay benchmarks publicados de este pack; la expectativa de calidad es la del GGUF UD-Q4_K_XL de origen, inferior a las variantes Q6 y Q8.
- **Cuantización de 4 bits:** por debajo de Q6/Q8 en precisión; para tareas sensibles conviene usar los packs Q8.
- **Censura reducida y riesgos de alucinación:** la combinación de abliteración y cuantización de 4 bits aumenta la probabilidad de respuestas plausibles pero incorrectas en dominios especializados; no apto para producción sin validación.
- **Idiomas:** no se especifican los idiomas soportados; no hay garantía documentada de calidad multilingüe.
- **Licencia:** Apache-2.0 heredada del modelo base, sin restricciones comerciales adicionales declaradas; las condiciones del modelo Qwen4 original y de los componentes (borrador DFlash 2) deben verificarse por separado.
- **Metadatos del autor:** la model card incluye la frase "From the MrTrenchTrucker secret recipe book" y referencias a recetas de terceros (lukyjay, infboras); conviene auditar el origen de los pesos antes de uso productivo.

## Enlaces

- [Hugging Face: HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt](https://huggingface.co/HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt)
- [Pesos de origen: huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- [Pack oficial del que se copian drafter y visión: jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- [Runtime Basalt: github.com/jesdga95/basalt](https://github.com/jesdga95/basalt)
- [Borrador DFlash 2: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Modelo base original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Pack hermano sin abliterar: HollowRose/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt](https://huggingface.co/HollowRose/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt)
- [Pack hermano UD-Q3_K_XL: HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt](https://huggingface.co/HollowRose/Huihui-Qwen4-35B-A3B-abliterated-UD-Q3_K_XL-Basalt)
- [Pack Q8 abliterado: lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT](https://huggingface.co/lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT)
- [Pack Q8 sin abliterar: lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT](https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT)
- [Pack Q6: infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt](https://huggingface.co/infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt)
