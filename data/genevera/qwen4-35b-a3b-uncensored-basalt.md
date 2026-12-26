# genevera/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un paquete de pesos en formato Basalt (modo tensor) publicado por el usuario genevera sobre el modelo base Qwen4-35B-A3B, en su variante sin censura y abliterada de OpenUncensored. Se trata de un modelo de mezcla de expertos (MoE) con torre de visión embebida, orientado a tareas de image-text-to-text, que combina expertos enrutados cuantizados en NVFP4 con proyecciones densas en int8, hyper-connections en FP8 y una tabla de n-gramas en Q8_0.

El pack incluye además dos drafters para decodificación especulativa (MTP y RadixArk DFlash 2), lo que permite acelerar la generación en modo tensor. El repositorio ocupa 44,49 GB decimales (41,44 GiB) y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integración en pipelines propios.

Su relevancia actual radica en que documenta una configuración verificada de inferencia de un MoE de 35B con visión sobre dos tarjetas Blackwell en modo tensor, con contexto declarado de 262.144 tokens y métricas de throughput publicadas. No obstante, el autor advierte de que la parte de visión solo se ha probado de forma superficial (smoke test) y que no se han medido tasas de rechazo tras la cuantización NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de visión embebida y drafters especulativos (MTP y RadixArk DFlash 2) |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo; no se detalla desglose) |
| Longitud de contexto | 262.144 tokens (configuracion verificada con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; int8 en proyecciones densas y cabeza de salida; FP8 en hyper-connections; Q8_0 en tabla de n-gramas; KV cache NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt tensor-mode pack (`.basalt`), fichero unico de 44.494.637.282 bytes |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con aproximadamente 35B de parámetros totales y unos 3B activos por token según la nomenclatura del identificador. La variante procede de OpenUncensored/Qwen4-35B-A3B-Uncensored, que aplica técnicas de abliteración y eliminación de rechazos sobre el modelo base Qwen/Qwen4-35B-A3B. El pack añade una torre de visión embebida, coherente con la etiqueta de pipeline image-text-to-text, y dos drafters (MTP y RadixArk DFlash 2) para decodificación especulativa.

La cuantización es heterogénea por componente: NVFP4 para los expertos enrutados, int8 para las proyecciones densas y la cabeza de salida, FP8 para las hyper-connections y Q8_0 para la tabla de n-gramas. El modo tensor exige las filas `dense_i8` y `hc_fp8`, presentes en este pack, y requiere ejecución con `--serve` (la generación one-shot rechaza el modo tensor). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional y de prosa, validada en el benchmark `conv` y `prose`.
- Generación estructurada, con un rendimiento notablemente superior en la prueba `struct` (1.618 tok/s y 92,5% de aceptación de draft).
- Comprensión de imagen y texto (image-text-to-text) mediante la torre de visión embebida; el camino de visión se verificó con una imagen de 512×512 codificada en 256 filas.
- Decodificación especulativa integrada mediante MTP y RadixArk DFlash 2, con longitudes de draft entre 1,90 y 6,81 tokens según el tipo de tarea.
- Contexto largo de hasta 262.144 tokens en la configuración verificada.
- Variante sin censura/abliterada orientada a reducir rechazos, aunque el autor indica que no se han medido las tasas de rechazo tras la cuantización NVFP4.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener hilos extensos con historial y documentación adjunta, usando el modo `--serve` para peticiones consecutivas.
- Generación de salidas estructuradas (JSON, plantillas, código): la prueba `struct` muestra 1.618 tok/s y 92,5% de aceptación de draft, lo que lo hace adecuado para pipelines que requieren formato estricto.
- Procesamiento de documentos con imagen: la torre de visión embebida permite extraer información de capturas, diagramas o páginas escaneadas dentro de un flujo image-text-to-text.
- Redacción de prosa y resúmenes: la prueba `prose` reporta 592 tok/s, suficiente para generación de texto largo en entornos de un solo usuario.
- Investigación sobre modelos sin censura: útil para estudiar comportamiento de rechazo y alineación en variantes abliteradas, siempre que se asuman los riesgos asociados.
- Evaluación de cuantización NVFP4 en MoE: el pack sirve como referencia reproducible para medir impacto de NVFP4 en expertos enrutados frente a precisión completa.
- Despliegue en infraestructura Blackwell de dos tarjetas: escenario de laboratorio o servidor pequeño con `--max-running 1` para cargas de baja concurrencia y alto contexto.

## Benchmarks y rendimiento

Datos publicados por el autor en modo tensor, KV en NVFP4 y una petición simultánea:

| Prueba | Throughput | Aceptacion de draft | Longitud de draft |
|---|---:|---:|---:|
| `pp16384` prefill | 21.827 tok/s motor; 21.581 tok/s wall | — | — |
| `conv` | 646 tok/s | 54,4% | 2,56 |
| `struct` | 1.618 tok/s | 92,5% | 6,81 |
| `prose` | 592 tok/s | 50,1% | 1,90 |

Prueba de humo de visión: una imagen de 512×512 se codificó en 256 filas en 3,8 s; el prefill de 268 tokens tardó 56 ms y una respuesta greedy de 8 tokens terminó con `DONE … length`. El autor aclara que esto verifica el camino de visión, no un benchmark completo, y no establece throughput de decodificación visual.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 41,44 GiB en disco; en ejecución se requiere repartir el modelo entre dos tarjetas Blackwell según la configuración verificada (`--gpu A,B`), con `--vram-reserve-mib 1024`.
- GPU recomendadas: dos tarjetas NVIDIA Blackwell (por ejemplo, serie B200) en modo tensor. No se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el modo tensor exige dos Blackwell y `--serve`.
- Opciones de despliegue: runtime Basalt (`basalt --serve` y `basalt-bench`) con `--gpu-mode tensor`, `--kv nvfp4`, `--max-context 262144` y `--max-running 1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 16.384 tokens a 21.581 tok/s wall; decodificación entre 592 y 1.618 tok/s según tarea, con una sola petición en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt (este) | 35B totales, ~3B activos | 262.144 | 592–1.618 tok/s decode; 21.581 tok/s prefill | Apache-2.0 | Pack `.basalt` en HF |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | Modelo base en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | Modelo fuente en HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo | no disponible | no disponible | Apache-2.0 | Drafter en HF |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a linaje, licencia y disponibilidad.

## Limitaciones y advertencias

- La variante es abliterada y sin censura: puede producir contenido que los modelos alineados rechazan; el autor no ha medido las tasas de rechazo tras la cuantización NVFP4.
- La visión solo se ha probado mediante smoke test; no hay benchmark completo ni throughput de decodificación visual.
- El modo tensor requiere dos tarjetas Blackwell y el flag `--serve`; la generación one-shot no es compatible con modo tensor.
- La configuración verificada usa `--max-running 1`, lo que limita la concurrencia a una petición simultánea.
- El tamaño del pack (41,44 GiB) implica requisitos de almacenamiento y memoria elevados.
- No se especifican idiomas soportados ni datos de entrenamiento, por lo que no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución de los modelos base y del drafter.
- No se documenta soporte para runtimes distintos de Basalt, ni tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genevera/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo fuente sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
