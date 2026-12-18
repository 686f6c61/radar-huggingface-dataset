# geoffsym/SC117_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt

## Resumen

`geoffsym/SC117_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt` es un paquete de pesos en formato Basalt (`.basalt`) que empaqueta una cuantizacion GGUF IQ3_S del modelo SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated, un derivado abliterado de Qwen/Qwen3.8-Flash-Next. El autor del paquete es geoffsym, y el modelo base GGUF fue producido por SC117 a partir de una cuantizacion intermedia de ukisai. El pipeline declarado es image-text-to-text, lo que indica que el paquete incluye el proyector de vision ademas de los pesos de lenguaje.

El interes tecnico de este artefacto no reside en el modelo de lenguaje en si, sino en el formato de empaquetado y en el motor de inferencia: Basalt es un runtime alternativo que consume este contenedor y que, segun la model card, requiere Basalt 0.6.0 o superior y GPU NVIDIA Blackwell (`sm_120`) para funcionar. El paquete incorpora secciones de proyector de vision, tokenizador y un borrador MTP (multi-token prediction) copiadas de jesdga/Qwen3.8-Flash-Next-Basalt, lo que habilita decodificacion especulativa y vision dinamica.

La relevancia actual es limitada pero concreta: se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, dirigido a usuarios de Basalt sobre hardware Blackwell que quieran ejecutar una variante abliterada de Qwen3.8 Flash Next con contexto de hasta 262 144 tokens y cuantizacion IQ3_S (81,56 GiB en disco). No es un modelo recomendable para produccion generalista ni para hardware no Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `moe` en la model card); detalles de capas y expertos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 tokens (configuracion de ejemplo y benchmark con `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen, empaquetado en contenedor Basalt) |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License v1.0 (modelo base Qwen/Qwen3.8-Flash-Next bajo Qwen Community License 1.0) |
| Formato de pesos | `.basalt` (contenedor propio de Basalt; origen GGUF IQ3_S en dos shards) |
| Tamano del paquete | 87 576 806 561 bytes (81,56 GiB) |
| SHA-256 | `202bf4dadc836cdb4aa87d2e089dcb0e1aa1d3707870529ca63dcf1a557dd3a4` |
| Motor de inferencia | Basalt 0.8.0.230.g8d3b9c4b4 (minimo 0.6.0+) |
| Requisito de GPU | NVIDIA Blackwell (`sm_120`) |
| Pipeline | image-text-to-text |
| Libreria | basalt |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `moe`, pero no proporciona informacion sobre el numero de capas, el numero de expertos, la dimension oculta ni el numero de parametros totales o activos. El modelo subyacente es Qwen/Qwen3.8-Flash-Next, sobre el que se ha aplicado un proceso de abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) y posteriormente una cuantizacion GSQ-RCO a IQ3_S. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento.

La innovacion tecnica destacable de este paquete es el propio formato Basalt y su integracion con el motor homonimo. El paquete se construye con la herramienta `convert.py` de Basalt, tomando como entrada el GGUF IQ3_S en dos shards (`Swift-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-00001-of-00002.gguf` y `-00002-of-00002.gguf`) y copiando secciones adicionales desde `Qwen3.8-FN-UD-IQ3_XXS.basalt` mediante la opcion `--sections-from`. Esas secciones son el proyector de vision, el tokenizador y el borrador MTP. El borrador MTP es el que habilita la decodificacion especulativa, con una tasa de aceptacion de borradores del 78,7 % segun el benchmark publicado. El motor soporta ademas KV cache en `int8` y vision en modo `dynamic`.

## Capacidades

- Generacion de texto multimodal: el pipeline es image-text-to-text, por lo que el paquete incluye proyector de vision y acepta entradas de imagen junto con texto.
- Razonamiento y generacion de texto en contexto largo: la configuracion de ejemplo y el benchmark usan 262 144 tokens de ventana.
- Decodificacion especulativa mediante borrador MTP integrado, con tasa de aceptacion de borradores medida del 78,7 %.
- Vision dinamica (`--vision dynamic`), que ajusta el coste de procesamiento de imagen segun la entrada.
- KV cache cuantizada en `int8` para reducir huella de memoria en contexto largo.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el campo de idiomas no esta disponible.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion disponible.
- Variante abliterada: se ha eliminado el comportamiento de rechazo mediante abliteracion, lo que afecta a la politica de seguridad del modelo.

## Casos de uso

- Inferencia local de vision-lenguaje en GPU Blackwell: el paquete esta pensado para ejecutarse con `basalt-inference serve` sobre una RTX 5060 Ti 16 GB u otra GPU `sm_120`, con vision dinamica y KV en int8, lo que permite procesar imagenes y texto en un equipo de consumo con 16 GB de VRAM y 64 GB de RAM.
- Procesamiento de documentos largos con imagenes: con 262 144 tokens de contexto, el modelo puede ingerir informes extensos, expedientes o manuales que combinen texto e imagenes en una sola pasada, siempre que el hardware soporte el coste de prefill medido (505,5 t/s a profundidad 2 048).
- Analisis de capturas y diagramas tecnicos: el proyector de vision copiado de jesdga/Qwen3.8-Flash-Next-Basalt permite describir, resumir o extraer informacion de diagramas de arquitectura, graficas y capturas de pantalla en un flujo local sin dependencia de API externa.
- Investigacion sobre abliteracion y seguridad: al ser una variante abliterada, es util como objeto de estudio para medir el efecto de la eliminacion de direcciones de rechazo sobre el comportamiento del modelo en tareas sensibles, comparandola con el modelo base no abliterado.
- Evaluacion comparativa de motores de inferencia: el paquete sirve para comparar el rendimiento de Basalt frente a llama.cpp u otros runtimes sobre el mismo GGUF IQ3_S, usando las cifras publicadas (52,8 t/s de decode, 505,5 t/s de prefill) como referencia.
- Prototipado de asistentes multimodales en entornos aislados: en escenarios con requisitos de confidencialidad donde no se puede enviar imagen ni texto a servicios en la nube, un despliegue local con Basalt sobre una unica GPU de 16 GB permite mantener el flujo completo en la maquina.
- Generacion de descripciones accesibles de imagenes: el pipeline image-text-to-text permite producir texto alternativo o descripciones largas de imagenes en castellano u otros idiomas, aunque la calidad multilingue no esta documentada.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de inferencia del propio motor Basalt, no benchmarks de calidad del modelo (no hay MMLU, HumanEval, GSM8K ni similares en la informacion disponible).

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262 144 | `int8` | 2 048 | 505,5 | 52,8 | 78,7 % | 13,92 | 50,46 | `--vision dynamic` |

Medido en una RTX 5060 Ti de 16 GB con 64 GB de DDR4, en modo headless, con Basalt `0.8.0.230.g8d3b9c4b4`.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,92 GiB medidos con contexto de 262 144 tokens, KV en int8, vision dinamica y `--vram-reserve-mib 1024` sobre una RTX 5060 Ti de 16 GB.
- RAM del sistema: 50,46 GiB medidos en el mismo benchmark; el paquete en disco ocupa 81,56 GiB, por lo que se recomienda al menos 64 GB de RAM.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`), como la RTX 5060 Ti de 16 GB usada en las mediciones. El motor exige Basalt 0.6.0+ sobre Blackwell; no hay datos de funcionamiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB segun el benchmark publicado, con el margen justo que deja `--vram-reserve-mib 1024`.
- Opciones de despliegue: `basalt-inference serve` (Basalt 0.8.0.230.g8d3b9c4b4 en las mediciones). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este contenedor `.basalt`; el GGUF de origen si podria usarse con runtimes GGUF, pero no se documenta en esta ficha.
- Latencia y throughput estimados: prefill de 505,5 t/s a profundidad 2 048 y decode de 52,8 t/s con contexto de 262 144 tokens y KV int8, medidos en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/SC117_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt | no disponible (MoE) | 262 144 | 52,8 t/s decode, 505,5 t/s prefill (RTX 5060 Ti 16 GB) | Swift Open License v1.0 | Hugging Face, 0 descargas, 0 likes |
| SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | no disponible | no disponible | no disponible | Swift Open License v1.0 (segun el paquete derivado) | Hugging Face, formato GGUF |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible | no disponible | no disponible | no disponible | Hugging Face, formato Basalt |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face, modelo base oficial |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Variante abliterada: la abliteracion elimina direcciones de rechazo, lo que reduce o anula las salvaguardas del modelo base frente a solicitudes daninas. No es adecuado para despliegues orientados al publico sin filtros adicionales.
- Requisito de hardware muy restrictivo: el motor Basalt exige NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+. No hay evidencia de funcionamiento en A100, H100, RTX 4090 ni GPUs AMD.
- Dependencia de un runtime de nicho: el contenedor `.basalt` solo lo consume el motor Basalt; no es portable a vLLM, llama.cpp, Ollama o TGI sin reconvertir al GGUF de origen.
- Cuantizacion agresiva: IQ3_S es una cuantizacion de 3 bits, con la perdida de calidad asociada frente a pesos de mayor precision; no se han publicado evaluaciones de calidad que cuantifiquen esa perdida.
- Riesgo de alucinacion: no documentado; al no haber benchmarks de calidad ni evaluaciones de fidelidad, no se puede acotar.
- Idiomas soportados: no disponibles; no hay garantia de calidad multilingue ni de comportamiento en castellano.
- Licencia: Swift Open License v1.0 con el modelo base bajo Qwen Community License 1.0; es necesario revisar ambas para uso comercial, y la model card no detalla las restricciones concretas.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, y creado y actualizado el mismo dia (2026-12-18), lo que indica un artefacto sin validacion comunitaria.
- Secciones copiadas de terceros: el proyector de vision, el tokenizador y el borrador MTP provienen de jesdga/Qwen3.8-Flash-Next-Basalt, por lo que la calidad de la parte multimodal depende de ese artefacto y no del autor del paquete.
- Sin datos de entrenamiento ni de alineamiento: no se puede evaluar el sesgo ni el comportamiento del modelo en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/SC117_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt
- Modelo base GGUF: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Cuantizacion intermedia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Qwen3.8 Flash Next en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
