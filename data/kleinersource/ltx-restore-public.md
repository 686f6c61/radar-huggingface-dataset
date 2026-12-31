# KleinerSource/ltx-restore-public

## Resumen

`KleinerSource/ltx-restore-public` es un espejo p\u00fablico de pesos descifrados correspondientes a un ajuste fino ("fine-tune") de la familia LTX-2.x, un modelo generativo de v\u00eddeo con arquitectura de difusor y un VAE compartido. El repositorio lo publica la cuenta `KleinerSource` y su prop\u00f3sito declarado es servir de mirror p\u00fablico del repositorio privado original `KleinerSource/ltx-restore`. Los archivos son pesos en formato `safetensors` cuantizados en INT8 (unos 13,37 GB por variante) y NVFP4 (unos 7,73 GB por variante), renombrados a\u00f1adiendo el sufijo `.enc` sin cifrado real: seg\u00fan la propia model card, basta con eliminar ese sufijo para utilizarlos localmente.

El contenido se organiza en 20 archivos de pesos: 14 variantes del transformer (7 en INT8 y 7 en NVFP4, con sufijos que indican configuraciones `alpha1`/`alpha2` y distintos grados de destilaci\u00f3n `distill1`, `distill2`, `distill4`, `distill8`) y 6 archivos del VAE compartido (codificador y decodificador en varias resoluciones, m\u00e1s un VAE completo). El tama\u00f1o total del repositorio es de 71,1 GB.

La relevancia del repositorio es pr\u00e1ctica m\u00e1s que t\u00e9cnica: permite disponer de los pesos de un derivado de LTX-2.x en dos esquemas de cuantizaci\u00f3n aptos para GPUs de gama alta de consumo y de centro de datos, con hashes SHA-256 publicados para verificaci\u00f3n de integridad. No obstante, el autor no documenta detalles de arquitectura interna, datos de entrenamiento ni resultados, y no aparece informaci\u00f3n sobre la licencia exacta del ajuste fino salvo la referencia gen\u00e9rica a la LTX-2.x Community License.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Difusor para generaci\u00f3n de v\u00eddeo con VAE compartido; detalles internos no disponibles |
| Par\u00e1metros totales | No disponible (estimable por tama\u00f1o de archivo: ~13,37 GB en INT8 y ~7,73 GB en NVFP4 por variante de transformer, sin n\u00famero exacto publicado) |
| Par\u00e1metros activos | No disponible |
| Longitud de contexto | No disponible (modelo de difusor, no aplica contexto textual de LLM) |
| Tipos de cuantizaci\u00f3n | INT8 y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | No disponible en los metadatos; la model card indica que el uso est\u00e1 sujeto a la LTX-2.x Community License |
| Formato de pesos | safetensors (los archivos del repo llevan sufijo `.enc` a\u00f1adido, pero son texto plano sin cifrar) |

## Arquitectura y entrenamiento

El repositorio no incluye documentaci\u00f3n de arquitectura m\u00e1s all\u00e1 de los nombres de los archivos y del prop\u00f3sito declarado. Los pesos pertenecen a un ajuste fino de la familia LTX-2.x, un modelo generativo de v\u00eddeo basado en difusi\u00f3n con un transformer como componente principal y un VAE compartido para codificar y decodificar im\u00e1genes o v\u00eddeo al espacio latente. El t\u00e9rmino "restore" sugiere una tarea de restauraci\u00f3n o reparaci\u00f3n de v\u00eddeo, pero no se detalla en la informaci\u00f3n disponible.

Las variantes publicadas reflejan entrenamiento mediante destilaci\u00f3n: los sufijos `distill1`, `distill2`, `distill4` y `distill8` indican distintos grados de destilaci\u00f3n, una t\u00e9cnica habitual para reducir pasos de muestreo en modelos de difusi\u00f3n (menos pasos, mayor velocidad). Los sufijos `alpha1` y `alpha2` indican dos ramas o configuraciones del ajuste fino distintas. No se documentan n\u00famero de tokens, composici\u00f3n del dataset, si hubo RLHF/DPO ni innovaciones t\u00e9cnicas espec\u00edficas. El repositorio incluye un VAE codificador y decodificador en variantes `full`, `half`, `max`, lo que apunta a distintos niveles de calidad o velocidad de decodificaci\u00f3n.

## Capacidades

- Generaci\u00f3n y restauraci\u00f3n de v\u00eddeo, seg\u00fan el nombre del modelo ("restore") y la presencia de un VAE de codificaci\u00f3n/decodificaci\u00f3n.
- Variantes destiladas con hasta 8 grados (`distill1` a `distill8`), lo que sugiere control sobre el compromiso calidad-velocidad en el muestreo.
- Dos esquemas de cuantizaci\u00f3n (INT8 y NVFP4) para adaptarse a distintos presupuestos de memoria y GPU.
- VAE decodificador en variantes `full`, `half` y `max`, con distintos tama\u00f1os de archivo, para ajustar calidad y rendimiento de decodificaci\u00f3n.
- Verificaci\u00f3n de integridad mediante SHA-256 publicado para los 20 archivos.
- No se documenta soporte de tool calling, agentes, multiling\u00fcesmo ni capacidades de texto, audio o razonamiento.

## Casos de uso

- Restauraci\u00f3n de v\u00eddeo antiguo o da\u00f1ado: dado el nombre "restore" y la presencia de un VAE codificador/decodificador, el modelo se usar\u00eda para limpiar, reparar o mejorar v\u00eddeo con artefactos, ruido o baja calidad, aprovechando las variantes destiladas para reducir el tiempo de muestreo en producci\u00f3n.
- Despliegue en GPU de gama alta para prototipado: la variante NVFP4 (~7,73 GB) es adecuada para pruebas r\u00e1pidas en GPUs con 12-16 GB de VRAM, mientras que la INT8 (~13,37 GB) se reserva para GPUs con mayor memoria y mayor fidelidad.
- Integraci\u00f3n en pipelines de procesado por lotes: las variantes `distill4` y `distill8` permiten procesar grandes vol\u00famenes de v\u00eddeo a mayor velocidad, sacrificando algo de calidad a cambio de menos pasos de muestreo.
- Evaluaci\u00f3n de calidad frente a velocidad: el repositorio expone m\u00faltiples grados de destilaci\u00f3n y variantes de VAE (`full`, `half`, `max`), lo que permite hacer barrido de configuraciones para encontrar el equilibrio \u00f3ptimo en un caso de uso concreto.
- Verificaci\u00f3n de integridad en un mirror p\u00fablico: el repositorio publica SHA-256 de todos los archivos, \u00fatil para distribuir pesos de forma verificable en entornos de investigaci\u00f3n.
- Reproducci\u00f3n de experimentos: al ser un ajuste fino de LTX-2.x, sirve para replicar resultados o continuar el ajuste sobre la base, siempre que se respete la licencia LTX-2.x Community License.
- No se han documentado casos de uso concretos en la model card; los anteriores son inferencias basadas en el nombre del modelo y la estructura de archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informaci\u00f3n disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~8 GB para la variante NVFP4 (7,73 GB de pesos) y ~14 GB para la variante INT8 (13,37 GB), a\u00f1adiendo memoria para el VAE, buffers de activaci\u00f3n y el prefetch de latentes.
- GPU recomendadas: NVIDIA H100 o A100 (80 GB) para INT8 con m\u00e1rgenes; NVIDIA RTX 4090 (24 GB) y GPUs con soporte de FP4 (Blackwell, p. ej. RTX 50xx) para NVFP4.
- S\u00ed cabe en GPU de consumo: la variante NVFP4 (~7,73 GB) en GPUs con 12 GB o m\u00e1s (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090), siempre con margen para el VAE y el decodificador; las variantes INT8 (~13,37 GB) requieren GPUs de 16 GB o m\u00e1s y gesti\u00f3n cuidadosa de memoria.
- Opciones de despliegue: no disponibles en la model card; el formato `safetensors` es compatible con librer\u00edas como `diffusers` y `vLLM`-like para difusores seg\u00fan la implementaci\u00f3n de LTX, pero el repositorio no incluye scripts ni gu\u00edas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `KleinerSource/ltx-restore-public` | No disponible (~7,7 GB NVFP4 / ~13,4 GB INT8) | No aplica | LTX-2.x Community License (seg\u00fan la model card) | HF, mirror p\u00fablico |
| LTX-2.x original | No disponible | No aplica | LTX-2.x Community License | No disponible en la informaci\u00f3n proporcionada |
| Otros modelos de restauraci\u00f3n de v\u00eddeo de la familia LTX | No disponible | No aplica | No disponible | No disponible |

No se dispone de informaci\u00f3n sobre alternativas comparables en el conjunto de datos proporcionado.

## Limitaciones y advertencias

- Los archivos del repositorio llevan el sufijo `.enc` por conveniencia nominal, pero seg\u00fan la model card son `safetensors` en texto plano: conviene renombrar eliminando el sufijo antes de usarlos, y no asumir que est\u00e1n cifrados.
- La licencia oficial del ajuste fino no est\u00e1 declarada en los metadatos de Hugging Face; la model card remite a la LTX-2.x Community License, que debe revisarse antes de cualquier uso comercial.
- No se documentan detalles de arquitectura, datos de entrenamiento ni evaluaci\u00f3n, por lo que su comportamiento fuera del dominio de "restauraci\u00f3n" no est\u00e1 garantizado.
- La naturaleza de difusor de v\u00eddeo implica un riesgo inherente de artefactos, inconsistencias temporales y alucinaciones visuales seg\u00fan el dominio de entrada; no hay evaluaciones publicadas.
- Al ser un mirror p\u00fablico de un repositorio privado, no hay soporte oficial ni mantenimiento garantizado por parte del autor original de LTX-2.x.
- No se ofrecen scripts de carga, requisitos de versi\u00f3n de bibliotecas ni instrucciones de despliegue.
- El t\u00e9rmino "decrypted" en la model card sugiere que los pesos originales circulaban en un contenedor propietario (`JASNAENC1`); conviene verificar con los SHA-256 publicados la integridad de cada archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KleinerSource/ltx-restore-public
- Repositorio privado original citado en la model card: `KleinerSource/ltx-restore` (no accesible p\u00fablicamente)
- No se han encontrado en la informaci\u00f3n proporcionada enlaces a papers, blogs, repositorios de c\u00f3digo ni demos adicionales.
