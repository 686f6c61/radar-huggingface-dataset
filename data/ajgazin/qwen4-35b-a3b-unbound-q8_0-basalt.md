# ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt

## Resumen
Qwen4-35B-A3B-Unbound-Q8_0-Basalt es una conversión no oficial del modelo Qwen4-35B-A3B-Unbound (v1.2) de nokeep, empaquetada en un único archivo `.basalt` para el motor de inferencia Basalt. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, derivado de Qwen4-35B-A3B, con capacidades de visión (pipeline image-text-to-text) y un drafter DFlash 2 integrado para decodificación especulativa.

La diferencia clave de este pack frente a las versiones oficiales de nokeep es que mantiene los expertos enrutados en cuantización Q8_0 (8 bits) en lugar de NVFP4 (4 bits), lo que produce salidas más cercanas al modelo en precisión completa a costa de un tamaño de 57,48 GiB. Está pensado para GPUs NVIDIA Blackwell (sm_120), como la RTX 5090, donde aproximadamente el 75 % de los expertos caben en la VRAM y el resto se ejecuta desde RAM del sistema.

Es relevante ahora porque muestra el ecosistema emergente de motores de inferencia especializados (Basalt) con formatos propios de empaquetado, decodificación especulativa integrada y soporte de tablas n-gram (engram) de gran tamaño (20,3 GiB) para mejorar la calidad de generación, todo dentro de una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con hyper-connections y torre de visión |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 81.920 tokens (configurado con `--max-context 81920`; probado con prompt de 68k tokens) |
| Tipos de cuantizacion | Q8_0 (expertos enrutados, proyecciones densas, tabla n-gram), BF16 (torre de visión, hyper-connections), Q8_0 redondeado desde BF16 (drafter DFlash 2) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo único, 61.719.010.853 bytes / 57,48 GiB) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token. La variante Unbound (v1.2) de nokeep elimina la capa de seguridad del modelo original, de modo que sigue instrucciones dañinas que Qwen4-35B-A3B rechaza. El pack Basalt incluye además una torre de visión (mmproj-BF16) para entrada image-text-to-text, hyper-connections (303 proyecciones en BF16 con copias de 8 bits para la tarjeta), una tabla n-gram (engram) de 20,3 GiB en Q8_0, y un drafter DFlash 2 en Q8_0 para decodificación especulativa.

La conversión se realizó con Basalt v0.7.2 a partir del GGUF Q8_0 oficial de nokeep sin recuantizar los pesos de texto; la verificación con `convert.py --verify` reportó 1.022 tensores y 0 diferencias. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades
- Generación de texto en inglés con razonamiento y conocimiento general (modelo base Qwen4-35B-A3B).
- Entrada multimodal image-text-to-text mediante torre de visión BF16.
- Decodificación especulativa con drafter DFlash 2 integrado (sin capa MTP; `--drafter mtp` no está disponible).
- Tabla n-gram (engram) de 20,3 GiB para mejorar la generación.
- Modo "uncensored": sigue instrucciones dañinas que el modelo original rechaza, sin capa de seguridad añadida.
- No se ha probado tool calling / function calling según la model card.
- No se ha probado el uso con más de una GPU ni con GPUs distintas de la RTX 5090.

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capa de seguridad, útil para evaluar riesgos y diseñar filtros de moderación propios.
- Generación de texto multimodal en local: con la torre de visión integrada se pueden procesar imágenes y texto en una sola pasada en una estación de trabajo con RTX 5090.
- Evaluación de motores de inferencia: sirve como banco de pruebas para comparar el rendimiento de Basalt frente a otros motores (vLLM, llama.cpp) en formato `.basalt` con decodificación especulativa.
- Experimentación con cuantización Q8_0 vs NVFP4: permite medir la diferencia de calidad y velocidad entre expertos en 8 bits y 4 bits en el mismo hardware.
- Procesamiento de prompts largos: con contexto de hasta 81.920 tokens (probado con 68k) es adecuado para tareas de análisis de documentos extensos en inglés.
- Desarrollo de pipelines de decodificación especulativa: el drafter DFlash 2 incluido permite estudiar y ajustar estrategias de speculative decoding en GPUs Blackwell.
- Prototipado de asistentes sin restricciones para entornos controlados: siempre con una capa de moderación propia, dado el aviso de seguridad de nokeep.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo completo ocupa 57,48 GiB; en una RTX 5090 (32 GB) caben aproximadamente el 75 % de los expertos y el resto se ejecuta desde RAM del sistema mediante page-locked memory.
- GPU recomendadas: NVIDIA Blackwell (sm_120), probado en RTX 5090 con 64 GB de RAM bajo Windows 11. No probado en otras GPUs.
- No cabe completo en GPU de consumo; requiere al menos 32 GB de VRAM más RAM del sistema suficiente (se menciona una máquina de 64 GB de RAM).
- Opciones de despliegue: motor Basalt 0.7.2 o posterior (`basalt serve --model ... --max-context 81920 --kv int8 --vision dynamic`). No es compatible con vLLM, llama.cpp ni Ollama en este formato.
- Latencia y throughput: no disponibles; la model card indica que decodifica más lentamente que los packs NVFP4 porque parte de los expertos corren en CPU.
- Nota: la salida greedy no se repite exactamente entre peticiones cuando algunos expertos se ejecutan en CPU, porque el motor mueve expertos entre tarjeta y RAM y los kernels de CPU redondean de forma distinta.
- La tabla n-gram (20,3 GiB) se gestiona con `--ple-io`: por defecto lee filas del archivo; `--ple-io ram` la carga entera en RAM (más rápido pero deja poca RAM libre en una máquina de 64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Q8_0-Basalt (este) | 35B totales / 3B activos | 81.920 | `.basalt` (Q8_0) | Apache 2.0 | Expertos en 8 bits, drafter DFlash 2, visión |
| nokeepai/Qwen4-35B-A3B-Unbound (packs Basalt oficiales) | 35B / 3B | no disponible | `.basalt` (NVFP4) | Apache 2.0 | Expertos en 4 bits NVFP4; más rápido y pequeño, salida algo menos fiel |
| nokeepai/Qwen4-35B-A3B-Unbound-PLE-Q8_0 | 35B / 3B | no disponible | `.basalt` | Apache 2.0 | Solo la tabla n-gram en 8 bits; expertos en NVFP4 |
| ajgazin/Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt | 35B / 3B | no disponible | `.basalt` (Q8_0) | Apache 2.0 | Versión v1.4 del mismo pack en repo separado |

## Limitaciones y advertencias
- Modelo "uncensored": sigue instrucciones dañinas que el modelo original rechaza y no tiene capa de seguridad. No exponerlo directamente a usuarios finales sin moderación propia.
- Solo soporta inglés según la model card.
- Requiere GPU NVIDIA Blackwell (sm_120) y el motor Basalt 0.7.2 o posterior; no es portable a otros motores en este formato.
- El archivo debe pasarse por su ruta real, no mediante un symlink (la caché de Hugging Face almacena los archivos como symlinks).
- No se ha probado tool calling, ni más de una GPU, ni GPUs distintas de la RTX 5090.
- Sin capa MTP: `--drafter mtp` no está disponible; solo DFlash 2.
- La salida greedy no es determinista cuando parte de los expertos corren en CPU.
- Conversión no oficial, no afiliada a nokeep ni a Qwen.
- Tamaño de 57,48 GiB: no cabe completo en GPUs de consumo; parte de los expertos se ejecuta desde RAM del sistema, con la consiguiente penalización de velocidad.

## Enlaces
- Hugging Face: https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF oficial: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Repo v1.4: https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt
- nokeep: https://nokeep.ai
