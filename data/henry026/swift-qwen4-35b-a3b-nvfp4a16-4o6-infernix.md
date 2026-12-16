# henry026/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix

## Resumen

Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix es un contenedor de inferencia publicado por el usuario henry026 que reempaqueta el checkpoint cuantizado AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6 en el formato de artefacto `.infernix` del motor de inferencia Infernix. Los pesos no son nuevos: se trata de una redistribucion derivada de un finetune de Qwen4-35B-A3B (ukisai) cuantizado en NVFP4 W4A16 con politica Dense8, orientado a GPUs Blackwell (RTX 5090) y a decodificacion especulativa mediante un drafter DFlash2.

El modelo subyacente es un transformer MoE multimodal (image-text-to-text) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. El artefacto principal ocupa 24.017.874.176 bytes y requiere un volumen PLE/n-gram adicional de 20.480.462.848 bytes en el momento de servir, lo que da un total de unos 44,5 GB en disco. La relevancia de esta publicacion es acotada: es un proyecto personal de hobby, sin evaluacion independiente, pensado para ejecutar el modelo en el motor Infernix con cuantizacion de 4 bits en pesos y activaciones de 16 bits.

La licencia es Apache 2.0 en toda la cadena de procedencia (finetune, cuantizacion, drafter y formato de contenedor), lo que permite redistribucion y uso comercial manteniendo la atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP y drafter DFlash2 |
| Parametros totales | 35B (segun nomenclatura Qwen4-35B-A3B) |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | Hasta 524.288 tokens en la configuracion de ejemplo (`--max-context 524288`) |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados; Q8 (grouped_absmax, Dense8) en densas, atencion, GDN y vision; FP8 E4M3 en tabla PLE; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (artefacto propietario del motor Infernix) + volumen `.ngram` (PLE) + `.conversion.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, con 35B parametros totales y unos 3B activos por token. El checkpoint incorpora componentes adicionales propios de la familia: prediccion multi-token (MTP), un drafter DFlash2 para decodificacion especulativa procedente de RadixArk/Qwen4-35B-A3B-Dflash2, y una tabla PLE/n-gram (probablemente embedding posicional o de n-gramas) almacenada en FP8 E4M3. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el finetune original (ukisai/Swift-Qwen4-35B-A3B, revision `b4be5d49`). La conversion realizada por Infernix con la receta `qwen4_35b_a3b_nvfp4_w4a16_dense8` importa los codigos y escalas NVFP4 de los expertos enrutados de forma bit-exacta (sin recuantizar), comprime a Q8 las capas densas, de atencion, GDN y vision, mantiene en precision original el router, el gate del experto compartido, GDN a/b, los grupos de consulta QSA y los embeddings, e importa la tabla PLE en FP8 bit-exacta. El drafter DFlash2 se cuantiza y proviene de la cadena original Qwen4-35B-A3B, no de este finetune concreto, por lo que su tasa de aceptacion de borradores puede ser inferior; esto afecta solo a la velocidad, no a la correccion de la salida, ya que el modelo principal verifica los borradores.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, bandera `--vision`).
- Razonamiento y generacion de codigo (capacidades heredadas de la familia Qwen4, no verificadas de forma independiente en este artefacto).
- Decodificacion especulativa con drafter DFlash2 y MTP para acelerar la generacion.
- Contexto largo de hasta 524.288 tokens con KV cache en int8.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU Blackwell de consumo: el artefacto esta disenado para ejecutarse en una RTX 5090 con el motor Infernix, aprovechando NVFP4 W4A16 y decodificacion especulativa para servir un MoE de 35B en un unico acelerador.
- Asistente multimodal de escritorio: con `--vision` activado, el modelo puede procesar capturas de pantalla o imagenes junto a texto en una aplicacion conversacional local con contexto largo.
- Analisis de documentos extensos: la ventana de hasta 524.288 tokens permite resumir o consultar contratos, informes o codebases completos en una sola pasada, con KV cache int8 para reducir el consumo de memoria.
- Generacion de codigo asistida en IDE: el modelo puede integrarse en un servidor local compatible con la API de Infernix para autocompletado y explicacion de codigo, con la ventaja de no enviar datos a la nube.
- Prototipado de investigacion en cuantizacion: el `.conversion.json` incluido documenta la receta completa, la revision de origen y el comando de conversion, lo que permite reproducir y auditar el proceso de cuantizacion NVFP4 W4A16.
- Evaluacion de decodificacion especulativa: util para medir la tasa de aceptacion del drafter DFlash2 sobre un finetune distinto al original y comparar latencias con y sin `--spec dflash2`.
- Despliegue de bajo coste en entornos con una sola GPU: al ocupar unos 44,5 GB en disco y activar solo ~3B parametros por token, el modelo puede servir cargas conversacionales moderadas sin infraestructura multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el uploader no ejecuto evaluaciones de fidelidad ni de precision sobre el artefacto convertido, y que las cifras citadas en el repositorio de origen (forward-KL frente al finetune BF16, precision en held-out) no se reprodujeron de forma independiente. Tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El artefacto principal ocupa 24,0 GB y el volumen PLE/n-gram 20,5 GB, por lo que el espacio en disco ronda los 44,5 GB; el consumo en VRAM depende de cuantos de esos volumenes se carguen en memoria y del contexto configurado.
- GPU recomendadas: RTX 5090 (Blackwell), unica GPU mencionada en las etiquetas del repositorio; la cuantizacion NVFP4 requiere soporte de hardware Blackwell.
- GPU de consumo: si, la RTX 5090 es el objetivo declarado; no hay informacion sobre otras GPU de consumo.
- Opciones de despliegue: motor Infernix (`infernix-serve` con `--ngram-volume`, `--spec dflash2`, `--draft-tokens auto`, `--lm-head-draft`, `--vision`, `--kv-dtype int8`, `--max-context 524288`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| henry026/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix | 35B totales / ~3B activos | hasta 524.288 | `.infernix` | Apache 2.0 | Contenedor para Infernix, sin evaluacion independiente |
| AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6 | 35B totales / ~3B activos | no disponible | safetensors (NVFP4 W4A16) | Apache 2.0 | Checkpoint fuente de la conversion |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | safetensors | Apache 2.0 | Finetune original (revision `b4be5d49`) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache 2.0 | Drafter DFlash2 para decodificacion especulativa |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se han documentado evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alulcinacion: no cuantificado; el modelo no ha sido evaluado de forma independiente en este artefacto.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo de 524.288 tokens depende de la configuracion de KV cache int8 y de la VRAM disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribucion y el aviso de licencia al redistribuir; el artefacto es una redistribucion derivada de una cadena de cuatro componentes.
- El drafter DFlash2 proviene de la cadena original Qwen4-35B-A3B y no de este finetune, por lo que la tasa de aceptacion de borradores puede ser inferior; afecta solo a la velocidad, no a la correccion.
- La model card fue redactada con asistencia de IA (por el propio modelo Qwen4-35B-A3B) y no curada manualmente.
- Proyecto personal de hobby, sin soporte ni garantia, no afiliado a los autores de origen (AdrienBrault, ukisai, RadixArk) ni al proyecto Infernix.
- El formato `.infernix` es propietario del motor Infernix; no es portable a otros runtimes sin reconversion.
- La cuantizacion NVFP4 W4A16 requiere hardware Blackwell; no funcionara en GPU anteriores.
- No se ha ejecutado ninguna evaluacion de fidelidad o precision sobre el artefacto convertido; las cifras del repositorio de origen no se reprodujeron.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/henry026/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix
- Checkpoint fuente: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6
- Finetune original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
