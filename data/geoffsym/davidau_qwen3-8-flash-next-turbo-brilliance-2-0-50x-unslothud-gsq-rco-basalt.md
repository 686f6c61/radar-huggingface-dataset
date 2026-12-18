# geoffsym/DavidAU_Qwen3.8-Flash-Next-Turbo-Brilliance-2.0-50x-UnslothUD-GSQ-RCO-basalt

## Resumen

`geoffsym/DavidAU_Qwen3.8-Flash-Next-Turbo-Brilliance-2.0-50x-UnslothUD-GSQ-RCO-basalt` es un paquete de pesos en formato Basalt derivado de una cuantizacion GGUF IQ3_S del modelo `DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-2.0-50x-UnslothUD-GSQ-RCO-GGUF`, a su vez basado en el modelo multimodal `Qwen/Qwen3.8-Flash-Next` de Qwen. Lo publica el usuario `geoffsym` y esta pensado para ejecutarse con el motor de inferencia Basalt (version 0.6.0 o superior) sobre GPU NVIDIA Blackwell (`sm_120`).

El paquete ocupa 87.644.125.216 bytes (81,62 GiB) y combina los tensores cuantizados IQ3_S del GGUF original con el proyector de vision, el tokenizador y el bloque de borrador MTP copiados del paquete `jesdga/Qwen3.8-Flash-Next-Basalt`. Su relevancia es operativa: permite servir el modelo con ventana de contexto de 262.144 tokens, KV cache en `int8`, vision dinamica y decodificacion especulativa (draft accuracy del 75,9 %) en un entorno de 16 GB de VRAM con gran parte de los pesos en RAM del sistema.

La ficha se centra en lo que la model card documenta: configuracion de servicio, benchmark medido y procedimiento de construccion. Los datos de arquitectura interna, parametros y entrenamiento no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `moe` en el repo; base Qwen3.8 Flash Next) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo marcado como MoE, sin cifra publicada) |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen); KV cache `int8` en la configuracion de servicio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base Qwen/Qwen3.8-Flash-Next bajo Qwen Community License 1.0) |
| Formato de pesos | Basalt (`.basalt`), empaquetado a partir de GGUF IQ3_S |
| Tamano del paquete | 81,62 GiB (87.644.125.216 bytes) |
| SHA-256 | `02d33e1bdda411fab41b651ac0b40b4d91e69117d9655dd73f74cdcb4a83ab0b` |
| Libreria | basalt |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. La etiqueta del repositorio indica `moe` y el pipeline `image-text-to-text`, lo que implica un modelo de mezcla de expertos con capacidad multimodal de entrada de imagen y texto. El paquete Basalt incorpora, segun la model card, secciones de proyector de vision, tokenizador y borrador MTP (multi-token prediction) tomadas del paquete `jesdga/Qwen3.8-Flash-Next-Basalt` mediante la opcion `--sections-from` del conversor.

El proceso de construccion parte de dos ficheros GGUF (`Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf` y `-00002-of-00002.gguf`) y del paquete de referencia `Qwen3.8-FN-UD-IQ3_XXS.basalt`, combinados con `tools/convert/convert.py` de Basalt 0.8.0.230.g8d3b9c4b4. En ejecucion, el motor aplica decodificacion especulativa con el borrador MTP, vision dinamica y KV cache cuantizada en `int8`. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones adicionales del modelo base.

## Capacidades

- Generacion de texto y entrada multimodal imagen-texto (pipeline `image-text-to-text`, con proyector de vision incluido en el paquete).
- Contexto largo de hasta 262.144 tokens en la configuracion de servicio documentada.
- Decodificacion especulativa mediante borrador MTP integrado (75,9 % de acierto de borrador en el benchmark publicado).
- Modo de vision dinamica (`--vision dynamic`), que ajusta el procesamiento de imagenes segun la carga.
- Compatibilidad con el motor Basalt 0.6.0+ sobre NVIDIA Blackwell (`sm_120`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, audio ni soporte multilingue explicito.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 262.144 tokens permite cargar informes, contratos o expedientes completos junto con figuras y tablas, y formular preguntas sobre el conjunto sin fragmentar el material.
- Revision de capturas y diagramas tecnicos en flujos de ingenieria: el proyector de vision y la vision dinamica permiten describir diagramas de arquitectura, logs en pantalla o esquemas de circuitos en una sola pasada.
- Asistente local de investigacion con corpus propio: los pesos residen parcialmente en RAM (50,6 GiB en el benchmark), de modo que un equipo de escritorio con 64 GB de DDR4 y una GPU de 16 GB puede servir el modelo sin depender de la nube.
- Procesamiento por lotes de texto e imagen de larga duracion: un prefill de 511,1 t/s y una decodificacion de 50,0 t/s permiten procesar entradas masivas con coste de hardware contenido.
- Prototipado de aplicaciones multimodales sobre Basalt: el paquete se sirve con `basalt-inference serve` y un alias estable, lo que facilita integrarlo en servicios HTTP internos.
- Evaluacion comparativa de cuantizaciones IQ3_S frente a otras variantes del mismo modelo: el paquete incluye metadatos de construccion y SHA-256, lo que permite reproducir y auditar la conversion.
- Despliegue en entornos con requisito de VRAM estricto: el KV cache en `int8` y la reserva de VRAM configurable (`--vram-reserve-mib 1024`) permiten encajar el servicio en 13,91 GiB de VRAM medidos.

## Benchmarks y rendimiento

Medido en una RTX 5060 Ti de 16 GB con 64 GB de DDR4 en modo headless, Basalt `0.8.0.230.g8d3b9c4b4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Acierto de borrador | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 262.144 | `int8` | 2.048 | 511,1 | 50,0 | 75,9 % | 13,91 | 50,60 | `--vision dynamic` |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 13,91 GiB medidos con contexto de 262.144 tokens, KV `int8`, vision dinamica y reserva de 1.024 MiB.
- RAM del sistema: 50,60 GiB medidos en el benchmark, ya que el paquete (81,62 GiB) excede la VRAM de la GPU de prueba y parte de los pesos se mantiene en memoria principal.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) por requisito del motor Basalt 0.6.0+; el benchmark se realizo en una RTX 5060 Ti de 16 GB. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB con 64 GB de RAM del sistema, segun el benchmark publicado.
- Despliegue: `basalt-inference serve` con el fichero `.basalt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: prefill de 511,1 t/s y decode de 50,0 t/s a profundidad de prompt de 2.048 tokens y contexto de 262.144.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar el rendimiento con modelos equivalentes. A continuacion se recogen las alternativas directamente relacionadas en la cadena de derivacion:

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (`geoffsym/...-basalt`) | Basalt | 81,62 GiB | 262.144 | Apache 2.0 | Requiere Basalt 0.6.0+ y Blackwell (`sm_120`) |
| `DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-2.0-50x-UnslothUD-GSQ-RCO-GGUF` | GGUF (IQ3_S) | no disponible | no disponible | Apache 2.0 | Modelo base directo del paquete |
| `jesdga/Qwen3.8-Flash-Next-Basalt` | Basalt | no disponible | no disponible | no disponible | Origen de las secciones de vision, tokenizador y MTP |
| `Qwen/Qwen3.8-Flash-Next` | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Modelo original de Qwen |

No hay cifras de parametros, benchmarks ni contexto publicadas para las alternativas en la informacion disponible.

## Limitaciones y advertencias

- Dependencia estricta de hardware: el motor Basalt 0.6.0+ exige GPU NVIDIA Blackwell (`sm_120`); no funciona en arquitecturas anteriores segun la documentacion.
- Requisito de memoria del sistema elevado: 50,60 GiB de RAM en el benchmark, lo que descarta equipos con menos de 64 GB.
- Cuantizacion IQ3_S: la perdida de precision frente a pesos de mayor bit-width no esta cuantificada en la informacion disponible.
- Licencia: el paquete se publica bajo Apache 2.0, pero el modelo base `Qwen/Qwen3.8-Flash-Next` sigue bajo Qwen Community License 1.0, con las restricciones que esta impone para uso comercial.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Ausencia de datos de entrenamiento, sesgos y tasas de alucinacion: no hay informacion publicada al respecto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- El paquete depende de ficheros externos (`jesdga/Qwen3.8-Flash-Next-Basalt`) para secciones criticas; conviene verificar la integridad con el SHA-256 publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/DavidAU_Qwen3.8-Flash-Next-Turbo-Brilliance-2.0-50x-UnslothUD-GSQ-RCO-basalt
- Modelo base GGUF: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-2.0-50x-UnslothUD-GSQ-RCO-GGUF
- Paquete de referencia Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
