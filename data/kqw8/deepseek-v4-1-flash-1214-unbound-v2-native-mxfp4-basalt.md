# kqw8/DeepSeek-V4.1-Flash-1214-Unbound-v2-Native-MXFP4-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-v2-Native-MXFP4-Basalt es un repack independiente del modelo DeepSeek-V4.1-Flash-1214 (revision 8108c1f4) con la edicion "Unbound v2" de nokeep ya aplicada, empaquetado en formato Basalt con los expertos en su cuantizacion MXFP4 nativa original de DeepSeek. Lo publica el usuario kqw8 el 26 de diciembre de 2026, con licencia Apache-2.0 y 0 descargas registradas en el momento de la consulta.

El problema que resuelve es de despliegue: ofrece los pesos oficiales ya editados (sin censura de rechazo) y comprimidos en dos ficheros `.basalt` de 288,8 GB y 222,0 GB que se pasan directamente al motor Basalt sin recuantizar nada. La arquitectura es un transformer con mezcla de expertos (MoE) y una tabla Engram de 189 GiB que se mantiene a 8 bits. El modelo es relevante para desarrolladores que quieran ejecutar una variante sin capa de rechazo del V4.1-Flash sobre hardware Blackwell, aunque el autor advierte de que el pack todavia no se ha ejecutado en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla Engram (segun la model card del repack) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos; 8 bits en la tabla Engram; sin recuantizacion adicional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base DeepSeek bajo MIT, `LICENSE-DEEPSEEK`; overlay Unbound bajo Apache-2.0, `LICENSE-UNBOUND` y `NOTICE`) |
| Formato de pesos | Basalt (dos ficheros `.basalt`, 288.792.511.757 y 221.954.725.750 bytes) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214 en la revision `8108c1f4`. Segun la documentacion del repack, la red contiene expertos enrutados (64 por capa, en las capas 10 a 38), expertos compartidos, proyecciones de salida de atencion y sesgos de router, ademas de una tabla Engram de 189 GiB que se mantiene en su precision original de 8 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La edicion Unbound v2 es un overlay de 23,7 MB (SHA-256 `668ab2a3…4c3`) aplicado con el script de nokeep sobre los pesos oficiales. Tras la edicion difieren exactamente 1.941 tensores del release oficial: 1.856 expertos enrutados, 29 expertos compartidos, 27 salidas de atencion y 29 sesgos de router; el resto es identico byte a byte. El empaquetado se hizo con el convertidor de Basalt v0.10.0 (`convert.py --checkpoint`), y las secciones Engram y tokenizer coinciden en SHA-256 con la conversion independiente de hekmon del mismo modelo base. Los scripts de reconstruccion estan en `rebuild/`.

## Capacidades

- Generacion de texto en el pipeline `text-generation`; no se declaran capacidades adicionales de vision, audio o codigo en la informacion disponible.
- Etiqueta `uncensored`: el modelo responde a peticiones que el original rechaza, sin capa de seguridad propia.
- No se documenta soporte de tool calling, function calling ni uso como agente en la model card del repack.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: comparar el comportamiento del modelo base frente a la variante Unbound v2 en conjuntos de prompts de evaluacion de seguridad, ya que difieren solo en los 1.941 tensores documentados.
- Reproducibilidad de cuantizaciones: verificar el proceso de empaquetado MXFP4 nativo ejecutando los scripts de `rebuild/` y comparando hashes de seccion contra el release oficial.
- Entornos de investigacion aislados sin conexion externa: el modelo no tiene capa de seguridad propia, por lo que puede usarse en sandbox con guardarrailes externos para estudios de generacion de texto.
- Benchmarking de motores de inferencia: evaluar el rendimiento de Basalt frente a otras herramientas con un modelo MoE grande en formato nativo, una vez el autor publique medidas de velocidad.
- Generacion de texto en lote para analisis de datos internos, siempre que el operador aplique filtros y politicas propias antes de exponer los resultados.
- Desarrollo y prueba de salvaguardas: usar la variante sin censura como generador de casos adversarios para entrenar o validar clasificadores de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el pack no se ha ejecutado todavia en una GPU y que los datos de velocidad y de rechazo se anadiran tras las pruebas.

## Requisitos de hardware

- GPU Blackwell obligatoria segun la model card.
- Los expertos ocupan 269 GiB entre VRAM y RAM.
- La tabla Engram de 189 GiB puede residir en RAM o leerse desde una unidad NVMe rapida.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en GPUs de 80 GB; requiere hardware Blackwell de alta capacidad de memoria.
- Opciones de despliegue: motor Basalt (libreria `basalt`), apuntando a `-01.basalt` con ambos ficheros en la misma carpeta. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (pendientes de prueba en GPU).

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Memoria | Licencia | Notas |
|---|---|---|---|---|
| kqw8/DeepSeek-V4.1-Flash-1214-Unbound-v2-Native-MXFP4-Basalt | Basalt, MXFP4 nativo en expertos, Engram a 8 bits | 269 GiB expertos + 189 GiB Engram | Apache-2.0 | No probado en GPU |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | Overlay v2 sobre pesos oficiales | Depende del runtime | Apache-2.0 (overlay) | Modelo base de este repack |
| hekmon/DeepSeek-V4.1-Flash-1214-abliterated-Basalt | Basalt (conversion independiente) | no disponible | no disponible | Misma base; hashes Engram y tokenizer coinciden con este repack |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Pesos oficiales | no disponible | MIT | Revision `8108c1f4`; incluye capa de rechazo |

## Limitaciones y advertencias

- El modelo no tiene capa de seguridad propia: responde a peticiones que el original rechaza. El usuario es responsable de anadir salvaguardas antes de dar acceso a terceros.
- El pack no se ha ejecutado en GPU; velocidad real y tasa de rechazo son desconocidas.
- Requiere GPU Blackwell y 269 GiB de memoria combinada para expertos, mas 189 GiB de Engram, lo que excluye cualquier despliegue en hardware de consumo.
- El repack es independiente y no esta respaldado por DeepSeek, nokeep ni los autores de Basalt.
- Licencia coexistente: el modelo base es MIT y el overlay Apache-2.0; hay que respetar `LICENSE-DEEPSEEK`, `LICENSE-UNBOUND` y `NOTICE`.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y longitud de contexto: no disponibles.
- Idiomas soportados y capacidades multilingues: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/kqw8/DeepSeek-V4.1-Flash-1214-Unbound-v2-Native-MXFP4-Basalt
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay Unbound v2 de nokeep: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Sitio de nokeep: https://nokeep.ai
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Conversion independiente de hekmon en Basalt: https://huggingface.co/hekmon/DeepSeek-V4.1-Flash-1214-abliterated-Basalt
