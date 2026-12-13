# jiangzhuo9357/Hy-MT3-1.8B-tstt-q4

## Resumen

Hy-MT3-1.8B-tstt-q4 es una cuantización a 4 bits del modelo de traducción Tencent Hy-MT3 1.8B, empaquetada en un único archivo con formato `.tstt` y orientada a la traducción en el navegador mediante WebGPU. El autor de esta conversión es el usuario de Hugging Face jiangzhuo9357, que no tiene relación con Tencent ni está respaldado por la compañía. El modelo base es `tencent/Hy-MT3-1.8B`, publicado en bf16 bajo licencia Apache-2.0, y esta variante conserva tanto la licencia como el tokenizador y el formato de prompt originales.

El interés de esta ficha radica en el formato de distribución más que en el modelo en sí: el archivo se divide en 41 partes de 24 MiB (la última más corta) que, concatenadas, forman un único `.tstt` de 1.008.002.624 bytes. Cada parte va acompañada de un manifiesto JSON con su tamaño y su SHA-256, lo que permite a un navegador descargar, cachear y verificar el modelo trozo a trozo antes de ejecutarlo en local. Es, por tanto, una pieza pensada para inferencia en el cliente, sin servidor, sobre WebGPU.

La información publicada no detalla la arquitectura interna del modelo base, el número de parámetros activos ni los idiomas soportados; la model card remite explícitamente a la ficha original de Tencent para esos datos. Esta ficha recoge lo que sí está documentado y marca como "no disponible" todo lo que no aparece en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traducción; no se detalla en la información proporcionada) |
| Parametros totales | 1.8B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simétrico en grupos de 32 a lo largo de la dimensión de entrada, con escala float16 por grupo; ganancias de normalización en float32 |
| Idiomas soportados | no disponible (la model card remite a la ficha del modelo original) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tstt` (archivo único de 1.008.002.624 bytes, distribuido en 41 partes de 24 MiB más un manifiesto JSON) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada: la model card de esta conversión no describe si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni detalla el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. La única referencia técnica es el pipeline declarado, `translation`, y el identificador del modelo base, `tencent/Hy-MT3-1.8B`, fijado en la revisión `3e6f986e50bc409f31168973183bf653b236174d` en bf16.

La innovación documentada está en el proceso de cuantización y empaquetado. Cada matriz, incluida la embedding y la cabeza de salida con pesos atados, se cuantiza a int4 simétrico en grupos de 32 elementos a lo largo de la dimensión de entrada, con una escala float16 por grupo calculada como α · amax / 7, donde α se elige entre 1.00, 0.95, …, 0.60 para minimizar el error cuadrático. Las ganancias de normalización se mantienen en float32. La configuración del modelo viaja dentro del propio archivo, en el tensor `mt.cfg`, y el tokenizador y el formato de prompt son los del modelo original. El archivo `NOTICE` enumera todos los cambios respecto al modelo base.

## Capacidades

- Traducción automática: es la tarea declarada del pipeline (`translation`), heredada del modelo base Tencent Hy-MT3 1.8B.
- Ejecución en navegador: el formato `.tstt` y la etiqueta `webgpu` indican que está pensado para inferencia en el cliente sobre WebGPU, sin backend remoto.
- Descarga por partes con verificación: el manifiesto JSON permite validar tamaño y SHA-256 de cada una de las 41 partes antes de concatenarlas.
- Conservación del tokenizador y del prompt originales: el comportamiento de entrada/salida debe coincidir con el del modelo base en lo relativo a formato de prompt.
- Capacidades adicionales del modelo base (tool calling, agentes, razonamiento multi-paso, visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Traducción en el navegador sin servidor: el modelo se descarga por partes, se cachea y se ejecuta sobre WebGPU, de modo que el texto del usuario no sale del dispositivo; adecuado para aplicaciones de traducción con requisitos de privacidad.
- Extensiones de navegador para traducción de páginas: el tamaño de 1 GB en int4 y la distribución fragmentada permiten cargar el modelo de forma incremental y reutilizar la caché entre sesiones.
- Herramientas de escritorio tipo Electron o aplicaciones web progresivas: al ser un único archivo concatenable, se puede empaquetar como recurso local y verificar su integridad con el SHA-256 del manifiesto.
- Entornos con conectividad intermitente: la descarga por partes de 24 MiB permite reanudar y validar cada fragmento de forma independiente, lo que reduce el coste de descargas fallidas.
- Prototipado de traducción offline en dispositivos con GPU integrada: al no requerir CUDA ni un servidor de inferencia, sirve para demos y pruebas de concepto en portátiles con WebGPU disponible.
- Distribución de modelos en CDN con verificación criptográfica: el par manifiesto + partes facilita servir el modelo desde un CDN estático y comprobar la integridad en el cliente antes de ejecutarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 1.008.002.624 bytes (aproximadamente 0,94 GiB); la memoria necesaria en ejecución será algo superior por buffers de activaciones y del runtime de WebGPU, pero no se especifica en la información disponible.
- GPU recomendadas: no disponibles; el requisito declarado es compatibilidad con WebGPU, no un modelo de GPU concreto.
- GPU de consumo: el tamaño del archivo sugiere que puede caber en GPUs integradas y discretas de gama media con WebGPU, pero no hay cifras oficiales de compatibilidad ni de rendimiento.
- Opciones de despliegue: navegador con WebGPU y un runtime capaz de leer el formato `.tstt`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-tstt-q4 (esta ficha) | 1.8B | no disponible | `.tstt` int4, 41 partes | Apache-2.0 | Cuantización comunitaria para WebGPU |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | bf16 (safetensors, presumiblemente) | Apache-2.0 | Modelo base oficial; tokenizador y prompt de referencia |
| Alternativas de traducción de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo oficial de Tencent: la model card indica explícitamente que no está afiliado ni respaldado por la compañía; los problemas de calidad deben contrastarse contra el modelo base.
- La cuantización a int4 introduce pérdida de precisión respecto al bf16 original; no se publican evaluaciones de la degradación de calidad (BLEU, COMET u otras métricas) en la información disponible.
- Idiomas soportados no documentados: la model card remite a la ficha del modelo original, por lo que no se puede confirmar la cobertura lingüística desde esta fuente.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en documentos largos sin consultar la documentación del modelo base.
- Dependencia de WebGPU: sin soporte de WebGPU en el navegador o el dispositivo, el modelo no es utilizable en su formato previsto.
- Riesgo de alucinación y sesgos: no documentados en esta ficha; deben evaluarse sobre el modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` para conocer los cambios declarados y las obligaciones de atribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiangzhuo9357/Hy-MT3-1.8B-tstt-q4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revisión del modelo base usada en la cuantización: `3e6f986e50bc409f31168973183bf653b236174d`
