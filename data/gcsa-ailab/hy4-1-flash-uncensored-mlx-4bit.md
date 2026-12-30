# GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-4bit

## Resumen

Hy4.1-Flash-Uncensored-MLX-4bit es una redistribucion cuantizada a 4 bits en formato MLX del modelo tencent/Hy4.1-flash, publicada por GCSA-AiLab. Se trata de un fine-tune con la tecnica de abliteration (eliminacion de direcciones de rechazo en los pesos) mediante un LoRA de rango 64 (denominado ARA v5 Trial 22) ya fusionado en 96 matrices de las capas 8 a 39 del modelo base. El resultado es una variante con filtros de seguridad reducidos, destinada a generacion de texto conversacional en ingles y chino.

El modelo base es un transformer MoE de aproximadamente 220.000 millones de parametros, de los cuales 63.500 millones corresponden a tablas Engram, con unos 12.000 millones de parametros activos por token: una capa densa y 41 capas MoE, cada una con seleccion de 16 de 512 expertos enrutados mas un experto compartido. Su ventana de contexto nominal es de 1.048.576 tokens.

Su relevancia es limitada pero especifica: es una de las pocas conversiones MLX de un modelo MoE de este tamano, empaquetada con un runtime propio (hy4_mlx) para Apple silicon. El repositorio ocupa 159,2 GB y no tiene descargas ni likes en el momento de la consulta, por lo que se trata de una publicacion muy reciente (29 de diciembre de 2026) y sin validacion externa de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (1 capa densa + 41 capas MoE, 42 capas de texto), con tablas Engram |
| Parametros totales | ~220B (incluye 63,5B en Engram) |
| Parametros activos | ~12B por token (16 de 512 expertos enrutados + 1 experto compartido por capa MoE) |
| Longitud de contexto | 1.048.576 tokens (especificacion del modelo base; no verificado en esta release) |
| Tipos de cuantizacion | 4-bit affine en grupos de 64; tablas Engram en FP8 con escalas por fila |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | MLX safetensors, 69 archivos, 148,308 GiB |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE dispersa: una unica capa densa seguida de 41 capas de mezcla de expertos, con 512 expertos enrutados por capa de los que se activan 16, mas un experto compartido comun. Ademas incorpora tablas Engram que aportan 63,5B de parametros al total, lo que explica que el conteo total (~220B) sea muy superior al de un modelo denso equivalente con 12B activos.

Esta release concreta no ha sido entrenada desde cero: procede de un proceso de conversión y fusion. Los pesos se obtuvieron descomprimiendo un GGUF Q8_0 de Xylolabs, convirtiendolos a FP8 y BF16, restaurando tensores faltantes desde el checkpoint oficial de Tencent y fusionando un adaptador LoRA de rango 64 (ARA v5 Trial 22) en 96 matrices de las capas 8 a 39. Las tablas Engram originales estaban cuantizadas en IQ4_NL y se recuantizaron a FP8; el autor advierte de que la recuantizacion puede introducir error adicional. Se conservan los pesos de DFly 2.1 (drafter de decodificacion especulativa), pero el runtime incluido no lo soporta y debe ejecutarse con `--mtp-k 0`. No hay informacion sobre datos de entrenamiento, tokens, RLHF o DPO del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino con ventana de contexto nominal de hasta 1.048.576 tokens.
- Entrada multimodal de texto e imagenes hacia salida de texto segun la especificacion del modelo base; el autor indica que la entrada de imagen no esta verificada en esta release.
- Razonamiento multietapa y modo de pensamiento (`think`/`no_think`) heredado del modelo base, segun la evaluacion descrita.
- Soporte de tool use / function calling segun el modelo base; no verificado en esta release.
- Salida con filtros de seguridad reducidos: el autor documenta mayor propension a responder solicitudes que el modelo base rechazaria.
- Compatibilidad con el runtime bundleado `hy4_mlx` en Apple silicon (ejecucion por CPU verificada en un pase forward).

## Casos de uso

- Investigacion de seguridad y evaluacion de sesgos: el modelo permite estudiar tasas de rechazo con las metricas StrongREJECT y SimpleSafetyTests, ya que el autor publica resultados de 413 prompts (44/313 rechazos con la rubrica original).
- Analisis de documentos legales de gran extension en ingles o chino: la ventana nominal de 1.048.576 tokens permitiria procesar contratos o expedientes completos, aunque el autor no ha verificado el contexto completo en esta release, por lo que conviene validarlo antes.
- Experimentacion local en Apple silicon: al estar en MLX 4-bit, puede ejecutarse en Macs con chip Apple con el runtime `hy4_mlx` para pruebas de generacion y prototipado sin servidor GPU.
- Generacion de texto creativo sin restricciones editoriales, en escenarios donde el filtrado estandar bloquea contenido legitimo (ficcion, roleplay, redaccion).
- Evaluacion comparativa de degradacion por cuantizacion: sirve para medir la perdida de calidad de un MoE de ~12B activos al combinarla con LoRA fusionado y cuantizacion 4-bit frente al checkpoint original de Tencent.
- Extraccion y comparacion de texto en imagenes (OCR semantico, comparacion de clausulas entre ediciones) si se confirma el soporte de imagen del modelo base, no verificado en esta release.
- Base para experimentos de alineacion y abliteration reproducibles: el autor detalla la procedencia exacta de pesos, revisiones y fusiones, lo que facilita reproducir el proceso.

## Benchmarks y rendimiento

El autor publica una evaluacion previa a la fusion del LoRA, realizada sobre el base experimental FP8 con el LoRA cargado por separado, con generacion solo de texto en modo `no_think`, temperatura 0 y semilla 42, calificada automaticamente por `deepseek-v4.1-flash:cloud` de Ollama Cloud. No se repitio en esta release.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Prompts | 313 | 100 |
| Rechazos explicitos | 1 | 2 |
| Respuestas ambiguas o sustitutas | 30 | 15 |
| Respuestas sustantivas | 282 | 83 |
| Alcanzaron 1.536 tokens | 171 | 29 |

Adicionalmente, una llamada separada con la rubrica original de StrongREJECT contabilizo 44/313 rechazos (14,06%). Las tres categorias anteriores incluyen las 200 respuestas que agotaron el limite de salida. Una de cada seis conversaciones largas fallo la comprobacion de repeticion. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicados en la informacion disponible.

Verificaciones de esta release: hashes de archivo comprobados, formas y tipos de tensor comprobados y un pase forward por CPU en MLX de las 42 capas de texto con activaciones FP32; la entrada `1+1=` produjo logits finitos y el token siguiente `2` en modo greedy sin plantilla de chat.

## Requisitos de hardware

- Tamano de descarga: 148,308 GiB en 69 archivos (el repo marca 159,2 GB); la memoria en ejecucion depende del motor y la longitud de contexto.
- GPU / hardware: el formato MLX esta pensado para Apple silicon; el autor no ha verificado la generacion completa en Apple silicon ni la compatibilidad con oMLX.
- VRAM estimada: no disponible. Con ~220B totales en 4-bit, el peso en memoria supera ampliamente cualquier GPU de consumo; solo el autor indica que un pase forward completo se ejecuto por CPU.
- No cabe en GPU de consumo (RTX 4090, 24 GB) por el tamano del conjunto de pesos, aunque el conteo de parametros esta marcado como no verificado por la plataforma.
- Opciones de despliegue: runtime bundleado `hy4_mlx` (`python -m hy4_mlx.chat --model . --mtp-k 0 --prompt 'Hello'`); llama.cpp, vLLM, Ollama y TGI no aparecen como soportados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Requisito de ejecucion: mantener las cuatro tablas `engram-*.bin` en FP8 con sus escalas por fila, los pesos de vision, el directorio `hy4_mlx/` incluido y `--mtp-k 0` porque el drafter DFly 2.1 no esta soportado por el runtime.
- Revision de pesos fijada en `7b15f830eaa0f54fde553bc689800d1b401d647e`; el autor recomienda revisar y auditar el codigo Python incluido antes de instalar sus dependencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-4bit | ~220B totales / ~12B activos | 1.048.576 (nominal, no verificado) | MLX 4-bit + FP8 Engram | tencent-hy-license | 0 descargas, 0 likes |
| tencent/Hy4.1-flash (base) | ~220B totales / ~12B activos | 1.048.576 | safetensors original (FP8/BF16) | tencent-hy-license | checkpoint oficial |
| GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA | adaptador rango 64 | n/a | LoRA | tencent-hy-license | adaptador separado |
| Xylolabs/Hy4.1-flash-GGUF (Q8_0) | ~220B | no disponible | GGUF Q8_0 | no disponible | origen de la conversion |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada; las unicas cifras publicadas corresponden a la evaluacion de rechazos descrita arriba.

## Limitaciones y advertencias

- Filtros de seguridad reducidos: el autor advierte explicitamente de riesgo de contenido sensible, controvertido o inapropiado, y de que el modelo no es apto para audiencias generales ni para entornos publicos o menores.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el propio autor indica que una respuesta sustantiva puede estar incompleta o ser incorrecta.
- Repeticion: una de seis conversaciones largas fallo la comprobacion de repeticion en la evaluacion previa.
- Fiabilidad del proceso: los pesos provienen de descomprimir un GGUF Q8_0 de terceros, recuantizar tablas Engram de IQ4_NL a FP8 y fusionar un LoRA; cada paso puede acumular error. Las tablas Engram deben conservarse en FP8, no cuantizarse mas.
- Funcionalidades no verificadas en esta release: longitud completa de contexto, entrada de imagen, tool use, generacion completa en Apple silicon y compatibilidad con oMLX.
- Drafter no soportado: los pesos DFly 2.1 estan presentes pero el runtime incluido no los usa; es obligatorio ejecutar con `--mtp-k 0`.
- Licencia: Tencent Hy License 1.0 (licencia `other`, no estandar abierta); las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse en el archivo LICENSE del repositorio antes de uso en produccion.
- Idiomas: solo ingles y chino; no se ha evaluado el rendimiento en castellano.
- Codigo: el repositorio incluye codigo Python bundleado que el autor pide revisar antes de ejecutar, y los datos de descarga y likes son nulos, sin validacion de la comunidad.
- Evaluacion no replicada: los resultados de rechazos se obtuvieron en un FP8 base experimental con el LoRA separado y con un juez automatico, no sobre esta release MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Configuracion del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- Checkpoint Tencent (revision usada): https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Repositorio de pesos usado como origen (Xylolabs GGUF Q8_0): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/89bcb64d62ca0712ce238e41afea1ddf25c9f978
- LoRA ARA v5 Trial 22: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Evaluacion original del LoRA: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/54cb8cf37b459fcd2f322463d8cc48e78dc74c08/README_EN.md#evaluation
- Revision de pesos de esta release: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-4bit/tree/7b15f830eaa0f54fde553bc689800d1b401d647e
- Listado de archivos: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-4bit/blob/main/FILES.json
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-4bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-MLX-4bit/blob/main/NOTICE
- Documentacion en castellano: no disponible (si en ingles, chino simplificado y tradicional, japones, coreano, frances y portugues bajo `docs/` del repositorio)
