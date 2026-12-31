# IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF es una cuantización GGUF en formato NVFP4 del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos), publicada por el usuario IcPick. Sobre el modelo base se han aplicado dos modificaciones principales: una "abliteración" de baja divergencia KL orientada a reducir los rechazos en inglés y chino, y un ajuste del modo de razonamiento denominado "direct-thinking", que recorta el contenido de las etiquetas think en aproximadamente un 85 % para producir trazas de razonamiento más concisas.

El artefacto está pensado para su uso en llama.cpp y en hardware Blackwell de 32 GB, e incluye soporte multimodal mediante un proyector `mmproj`, decodificación especulativa con el módulo externo DFlash2 en Q8, cabecera MTP integrada y una configuración de KVMem que permite ventanas de contexto de hasta 1 M de tokens descargando la caché KV a la RAM del host.

Es relevante ahora porque combina en un único archivo GGUF de 39,67 GiB las tres tendencias que dominan la inferencia local de finales de 2026: cuantización de 4 bits nativa de GPU (NVFP4), razonamiento eficiente en tokens y contexto ultralargo con offload de caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen4-35B-A3B, familia Qwen4) |
| Parametros totales | 56.376.752.001 (metadatos del Hub); 35B nominales según nomenclatura del base |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | hasta 1 M tokens (configuración KVMem con offload de caché KV a RAM del host) |
| Tipos de cuantizacion | NVFP4 (4 bits, archivo principal); DFlash2-Q8 para decodificación especulativa; `mmproj` para visión |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único, 39,67 GiB); proyector `mmproj` separado |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta cuantización se deriva de la versión NVFP4 de RadixArk (`RadixArk/Qwen4-35B-A3B-NVFP4`) y del módulo de decodificación especulativa `RadixArk/Qwen4-35B-A3B-Dflash2`, y ha sido empaquetada como GGUF por IcPick.

Las modificaciones introducidas por el autor son tres. Primera, una abliteración con baja divergencia KL evaluada en inglés y chino, orientada a eliminar comportamientos de rechazo. Segunda, un ajuste de razonamiento "direct-thinking" que reduce el contenido de las etiquetas think en torno a un 85 %, acortando las trazas antes de la respuesta final. Tercera, una configuración de KVMem que combina la cabecera MTP integrada del modelo con el módulo externo DFlash2 en Q8 y el offload de la caché KV a la memoria del host, lo que permite operar con ventanas de hasta 1 M de tokens en una sola GPU Blackwell de 32 GB. No se han publicado detalles sobre el número de tokens de entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en modo "direct-thinking": trazas de pensamiento reducidas vía etiquetas think antes de la respuesta final.
- Soporte de tool calling / function calling (etiqueta `tool-calling`).
- Pipelines multimodales de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj`.
- Contexto ultralargo de hasta 1 M de tokens con KVMem y offload de caché KV a RAM del host.
- Decodificación especulativa mediante el módulo externo DFlash2-Q8 y la cabecera MTP integrada.
- Compatibilidad con endpoints (`endpoints_compatible`) y modo conversacional.
- Comportamiento "uncensored" derivado de la abliteración aplicada.

## Casos de uso

- Análisis de documentos extensos con 1 M de tokens: el modelo puede procesar repositorios completos o libros enteros sin troceado, descargando la caché KV a RAM del host para mantener un único 32 GB de VRAM.
- Asistentes conversacionales en producción: la compatibilidad con tool calling y el modo conversacional permiten integrarlo en flujos de atención al cliente multi-turno con ejecución local y cuantización NVFP4.
- Descripción y análisis de imágenes: el proyector `mmproj` habilita tareas de imagen-texto como extracción de información de capturas o clasificación visual acompañada de texto en inglés o chino.
- Pipelines de razonamiento con latencia controlada: el ajuste direct-thinking reduce las trazas de razonamiento en torno a un 85 %, lo que disminuye el coste de tokens en tareas de clasificación, extracción y resumen.
- Inferencia local en hardware Blackwell: el empaquetado NVFP4 de 39,67 GiB está pensado para ejecutarse en una única GPU Blackwell de 32 GB con decodificación especulativa DFlash2.
- Despliegue con llama.cpp y servidores compatibles: al ser GGUF, puede servirse mediante llama.cpp y frontales compatibles con endpoints, útil para entornos de desarrollo y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el archivo principal NVFP4 ocupa 39,67 GiB, por encima de una GPU de 32 GB; la configuración KVMem documentada descarga parcialmente la caché KV a RAM del host para operar en una Blackwell de 32 GB.
- GPU objetivo: Blackwell de 32 GB (NVFP4 es un formato de cuantización nativo de esa generación).
- Memoria del host: relevante para el offload de la caché KV en contextos de hasta 1 M de tokens; el repo completo pesa 129,1 GB por los múltiples artefactos y el proyector.
- Despliegue: llama.cpp (biblioteca declarada `gguf`), más el módulo DFlash2-Q8 y los scripts publicados en el repositorio `IcPick/kvmem-qwen4-nvfp4`.
- No se dispone de cifras publicadas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF | MoE, abliterado, NVFP4 | 1 M (KVMem) | Apache-2.0 | GGUF | 39,67 GiB, imagen-texto, DFlash2 + MTP |
| Qwen/Qwen4-35B-A3B | MoE base | no disponible en esta ficha | Apache-2.0 (según el modelo derivado) | safetensors | Base sin abliteración ni ajuste direct-thinking |
| RadixArk/Qwen4-35B-A3B-NVFP4 | MoE, NVFP4 | no disponible en esta ficha | no disponible | no disponible | Fuente del peso NVFP4 que este repo convierte a GGUF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Módulo de decodificación especulativa | no aplica | no disponible | no disponible | Empaquetado en Q8 como complemento de decodificación |

## Limitaciones y advertencias

- La abliteración puede degradar la fiabilidad de las respuestas en dominios sensibles y aumentar el riesgo de contenido no filtrado; en producción conviene añadir una capa de moderación propia.
- El modo direct-thinking reduce las trazas de razonamiento en torno a un 85 %, lo que puede perjudicar la calidad en tareas de razonamiento complejo que requieren cadena de pensamiento larga.
- La cuantización NVFP4 introduce pérdida de precisión frente a los pesos originales; no hay evaluación publicada de su impacto en benchmarks.
- Los idiomas declarados son únicamente inglés y chino; el comportamiento en castellano no está documentado.
- El offload de caché KV a RAM del host implica dependencia del ancho de banda del PCIe y de la memoria del sistema, lo que afecta a la latencia en contextos ultralargos.
- El archivo principal (39,67 GiB) no cabe íntegro en una GPU de 32 GB; el uso documentado depende de la configuración KVMem y del hardware Blackwell.
- Licencia Apache-2.0 en el repositorio derivado; la licencia del modelo base no se detalla en la información disponible y conviene verificarla antes de uso comercial.
- No se han publicado benchmarks que respalden las afirmaciones de calidad o de reducción de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo NVFP4 origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Módulo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio KVMem y scripts: https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
