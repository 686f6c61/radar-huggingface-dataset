# acvcmaster/Qwen4-35B-A3B-Gravel

## Resumen

Qwen4-35B-A3B-Gravel es un paquete de inferencia (denominado `.gravel`) publicado por acvcmaster que consolida en un único fichero dos checkpoints de RadixArk: la cuantización NVFP4 del modelo base Qwen/Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba Cloud) y un drafter DFlash 2 para decodificación especulativa. Se trata de un modelo MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) con codificador de visión integrado.

El paquete no es un checkpoint en Safetensors ni un GGUF: es un formato propietario de 44,4 GiB (47.723.290.624 bytes) que solo puede cargar el motor de inferencia Gravel, escrito en Rust y con licencia MIT. El interés de esta publicación radica en que elimina el paso de conversión del flujo de trabajo de Gravel: en lugar de descargar los dos repositorios de origen (unos 48 GB) y ejecutar `gravel convert`, el usuario descarga un único fichero con todas las secciones ya dispuestas (expertos, tabla n-gram, tensores densos, cabeza MTP, encoder de visión y drafter DFlash).

El modelo está pensado para hardware NVIDIA Blackwell (`sm_120`) con al menos 12 GB de VRAM, lo que lo sitúa en el segmento de consumo de gama alta (el autor lo ha probado en RTX 5070 y RTX 5060 Ti de 16 GB). La licencia es Apache-2.0, heredada tanto del modelo base Qwen como de los repositorios de RadixArk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas × 256 expertos enrutados = 10.240 expertos), con encoder de visión y cabeza MTP; cuantización NVFP4 en expertos y FP8 E4M3 en tabla n-gram |
| Parametros totales | 35B (según el nombre del modelo; el desglose exacto de parámetros no está publicado en la información disponible) |
| Parametros activos | A3B, es decir, aproximadamente 3B activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 E4M3 (tabla n-gram), opción `--dense int8` aplicada en carga por el motor; el resto de tensores densos en su dtype original |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.gravel` (formato propietario del motor Gravel, versión 1); no compatible con Safetensors, GGUF, Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, lo que suma 10.240 expertos. En el paquete Gravel, los expertos ocupan 16,9 GiB y se almacenan en orden capa-a-capa y experto-a-experto con un stride fijo y alineación de página, en NVFP4 (códigos y escalas por bloque). La tabla de embeddings n-gram ocupa 19,1 GiB en FP8 E4M3 con su escala, y el resto de tensores densos del decodificador de texto ocupan 5,3 GiB. Adicionalmente, el paquete incluye la cabeza de predicción multi-token (MTP, 1,6 GiB), el encoder de visión (0,8 GiB) y el drafter DFlash 2 (0,7 GiB).

La principal innovación técnica del paquete no está en el entrenamiento sino en el empaquetado: `gravel convert` reorganiza los tensores de ambos checkpoints de origen en secciones con directorio y checksums XXH64 por sección, sin modificar ningún valor. Los códigos y escalas NVFP4 de los expertos son los bytes originales del checkpoint, sin un segundo redondeo. El conversor rechaza cualquier checkpoint que no coincida con el manifiesto de tensores esperado. La decodificación especulativa se apoya en el drafter DFlash 2 incluido en el propio fichero, y la cabeza MTP permite predicción multi-token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B totales / 3B activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el encoder de visión incluido en la sección Vision.
- Decodificación especulativa nativa gracias al drafter DFlash 2 empaquetado.
- Predicción multi-token mediante la cabeza MTP.
- Capacidad de generar código y matemáticas: no confirmada explícitamente en la información disponible, aunque es esperable en un modelo Qwen de esta familia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio aparece vacío.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU Blackwell de consumo: el paquete está diseñado para ejecutarse en tarjetas como RTX 5070 o RTX 5060 Ti de 16 GB con 12 GB de VRAM como mínimo, lo que permite desplegar un MoE de 35B en un equipo de escritorio con Linux y un driver NVIDIA reciente.
- Sustitución del flujo de conversión en despliegues Gravel: al incluir los dos checkpoints ya empaquetados, se elimina la descarga de 48 GB en dos repositorios y la ejecución de `gravel convert`, reduciendo el tiempo de puesta en marcha a una descarga y una verificación de checksums.
- Verificación de integridad en producción: cada sección del fichero lleva un checksum XXH64 que `gravel doctor --checksums` comprueba, útil en pipelines de despliegue donde se requiere validar que el artefacto no se ha corrompido.
- Servicio HTTP local con interfaz web: `gravel serve --pack models/qwen4-35b-a3b.gravel` levanta un servidor en `http://127.0.0.1:8080`, adecuado para prototipado y demos internas de tareas imagen-texto.
- Evaluación de decodificación especulativa: al incluir el drafter DFlash 2 en el mismo fichero, resulta práctico medir el impacto de la decodificación especulativa en latencia y throughput sin gestionar dos checkpoints separados.
- Investigación sobre cuantización NVFP4 en MoE: el paquete conserva los códigos y escalas NVFP4 originales sin doble redondeo, lo que lo hace útil para reproducir resultados de cuantización sobre el modelo base.
- Despliegue con gestión de memoria configurable: la opción `--ngram-table ram` mueve la tabla n-gram (19,1 GiB) a RAM, permitiendo usar discos más lentos a cambio de unos 20,5 GB adicionales de memoria del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las fichas de los repositorios de origen (`RadixArk/Qwen4-35B-A3B-NVFP4` y `RadixArk/Qwen4-35B-A3B-Dflash2`) para capacidades, evaluaciones, uso previsto y limitaciones.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (`sm_120`) con 12 GB de VRAM o más. Probado en RTX 5070 y RTX 5060 Ti de 16 GB. No hay soporte indicado para GPUs anteriores (Ampere, Ada) ni para aceleradores no NVIDIA.
- RAM: aproximadamente 22,5 GB libres (32 GB en total). Si se activa `--ngram-table ram`, se necesitan unos 20,5 GB adicionales.
- CPU: x86-64 con AVX2, FMA y F16C.
- Disco: SSD con unos 48 GB libres; con `--ngram-table ram` sirve cualquier disco.
- Sistema operativo: Linux con un driver NVIDIA reciente.
- Despliegue: exclusivamente mediante el motor Gravel (compilado desde el repositorio en Rust). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gravel | 35B totales / ~3B activos | No disponible | `.gravel` | Apache-2.0 | Solo Gravel |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos | No disponible | Safetensors (NVFP4) | Apache-2.0 | Transformers, vLLM, SGLang, llama.cpp |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de decodificación especulativa | No disponible | Safetensors | Apache-2.0 | Motores compatibles con el modelo base |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Safetensors | Apache-2.0 | Ecosistema estándar |

La comparativa se limita a los modelos de la misma familia, ya que la información disponible no incluye alternativas de otros fabricantes con especificaciones verificables. La diferencia clave del paquete Gravel frente a los repositorios de RadixArk no es de calidad ni de parámetros, sino de formato y ergonomía: un único fichero frente a dos checkpoints y un paso de conversión.

## Limitaciones y advertencias

- Formato propietario y experimental: el propio autor advierte de que el formato `.gravel` puede cambiar en una versión posterior de Gravel, en cuyo caso este repositorio recibirá un paquete nuevo. No es un checkpoint estándar y no se puede cargar con Transformers, vLLM, SGLang ni llama.cpp.
- Dependencia total del motor Gravel: sin compilar Gravel (Rust, licencia MIT) el fichero es inutilizable.
- Restricción de hardware: requiere NVIDIA Blackwell (`sm_120`); no hay soporte documentado para GPUs anteriores ni para CPU.
- Calidad heredada: el paquete no modifica ningún valor de los tensores, por lo que la calidad, los sesgos y las limitaciones son exactamente las de los checkpoints de origen. La model card remite a sus fichas para el detalle.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el comportamiento típico de un modelo de lenguaje de 35B.
- Idiomas soportados: no disponibles; el campo de idiomas del repositorio está vacío, por lo que no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas sin consultar la ficha del modelo base.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero conviene revisar los ficheros de licencia incluidos en la sección `Blobs` del paquete y en `licenses/`.
- Integridad: el fichero debe verificarse con `sha256sum -c SHA256SUMS` y `gravel doctor --checksums` antes de usarlo en producción; el hash SHA-256 publicado es `c37a87f49864ab0b8fe76c61f80b264db6d0bb005ea48f399a7f6801a12dc16e`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/acvcmaster/Qwen4-35B-A3B-Gravel
- Motor Gravel (GitHub): https://github.com/acvcmaster/gravel
- Especificación del formato de paquete: https://github.com/acvcmaster/gravel/blob/main/docs/pack-format.md
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
