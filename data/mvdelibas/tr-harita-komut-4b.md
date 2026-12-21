# mvdelibas/tr-harita-komut-4b

## Resumen

`tr-harita-komut-4b` es un ajuste fino (LoRA) del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario mvdelibas. Su propósito es convertir instrucciones en turco sobre un proyecto de QGIS en un único plan JSON que una extensión de QGIS ejecuta localmente, sin conexión a internet. Resuelve la necesidad de automatizar operaciones GIS habituales (selección, conteo, resumen, agrupación, ordenación, buffer, proximidad y consultas de tipo "dentro de") mediante lenguaje natural, reduciendo la dependencia de APIs en la nube.

El modelo está diseñado para un dominio muy acotado: recibe la frase del usuario y la lista de capas del proyecto, y devuelve un plan JSON con uno de los 14 tipos de operación admitidos (`sec`, `say`, `ozet`, `grupla`, `sirala`, `tampon`, `goster`, `gizle`, `yaklas`, `renk`, `etiket`, `secimi_kaldir`, `disa_aktar`, `sor`). Cuando la petición no es realizable o falta información, aprende a responder `{"islem": "sor"}` en lugar de inventar. Se distribuye también como GGUF Q4_K_M de aproximadamente 2,5 GB, pensado para ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | No disponible (recuento sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración usada en `llama-server` y LM Studio) |
| Tipos de cuantizacion | Q4_K_M (GGUF); modelo completo en bf16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA (adapter) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA sobre un conjunto de datos sintético propio (`mvdelibas/tr-cbs-komut`) centrado en instrucciones GIS en turco. El entrenamiento se realiza con un prompt fijo: un mensaje de sistema, 8 ejemplos, la lista de capas del proyecto y la petición del usuario. El modelo aprende a producir un plan JSON válido según un esquema de 14 operaciones, y a responder con `{"islem": "sor"}` cuando la petición está fuera de alcance o incompleta.

No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO. El autor indica que los datos de entrenamiento son sintéticos (esquemas de capas inventados) y que no se han probado con datos reales de una institución. El repositorio incluye una regla de validación (`koru`) que revisa el plan antes de ejecutarlo.

## Capacidades

- Generación de planes JSON estructurados a partir de instrucciones en turco sobre capas GIS.
- Selección, conteo, resumen, agrupación y ordenación de entidades por atributo.
- Operaciones espaciales básicas: buffer (`tampon`), proximidad (`yakin`) y consultas "dentro de" / "fuera de".
- Gestión de visibilidad y estilo: mostrar, ocultar, zoom, color, etiquetas y limpieza de selección.
- Exportación de resultados (`disa_aktar`).
- Reconocimiento de peticiones no soportadas (borrado, modificación) y devolución de `{"islem": "sor"}` para pedir aclaración.
- Ejecución completamente offline en CPU mediante GGUF.
- No soporta tool calling genérico, agentes multi-paso ni visión; su ámbito es exclusivamente el esquema de 14 operaciones definido.

## Casos de uso

- Automatización de consultas GIS en escritorio: un plugin de QGIS envía la frase del usuario y la lista de capas al modelo local, recibe el plan JSON y lo ejecuta; el modelo es adecuado porque funciona sin internet y responde en segundos en CPU.
- Selección de entidades por proximidad: peticiones como "muéstrame las bibliotecas a menos de 300 metros de las cafeterías" se traducen a `{"islem": "sec", "katman": "kutuphaneler", "yakin": ["kafeler", 300, "icinde"]}`.
- Ordenación y filtrado por atributos: "las 3 bibliotecas con menos libros" se convierte en un plan `sirala` con campo, dirección y cantidad.
- Resumen y conteo de capas: obtener recuentos o agregados rápidos sobre capas activas sin escribir expresiones manuales.
- Estilización y gestión de capas: aplicar colores, etiquetas, zoom o visibilidad mediante lenguaje natural en sesiones de trabajo repetitivas.
- Entornos con restricciones de conectividad o privacidad: instituciones que no pueden enviar datos a APIs en la nube pueden desplegar el GGUF en local con llama.cpp o LM Studio.
- Validación previa a la ejecución: el plan generado se pasa por la regla `koru` del repositorio para convertir planes dudosos en preguntas al usuario antes de aplicar cambios.

## Benchmarks y rendimiento

Resultados publicados por el autor (columnas: JSON válido, selección correcta de capa/columna, plan totalmente correcto, el modelo eligió preguntar, y "falso silencioso": plan que pasa `koru` pero produce un resultado incorrecto al usuario).

| Conjunto | Modelo | n | JSON válido | Capa/campo | Correcto | Preguntó | Falso silencioso |
|---|---|---|---|---|---|---|---|
| gorev | v1 (modelo completo) | 85 | 100,0 % | 95,3 % | 94,1 % | 1,2 % | 3,5 % |
| gorev | v2 (modelo completo) | 85 | 100,0 % | 96,5 % | 95,3 % | 3,5 % | 1,2 % |
| gorev | v2 Q4_K_M (CPU) | 85 | 100,0 % | 96,5 % | 95,3 % | 3,5 % | 1,2 % |
| gorev | gemma-4-31b | 85 | 100,0 % | 100,0 % | 100,0 % | 0,0 % | 0,0 % |
| trcbs | v1 (modelo completo) | 621 | 100,0 % | 91,6 % | 90,3 % | 1,6 % | 5,3 % |
| trcbs | v2 (modelo completo) | 621 | 100,0 % | 94,4 % | 93,9 % | 1,4 % | 1,3 % |
| trcbs | v2 Q4_K_M (CPU) | 621 | 100,0 % | 92,6 % | 92,1 % | 1,0 % | 2,6 % |
| trcbs | gemma-4-31b | 621 | 100,0 % | 99,0 % | 98,9 % | 0,2 % | 0,5 % |
| kendi | v1 (modelo completo) | 585 | 100,0 % | 99,5 % | 99,3 % | 0,3 % | 0,3 % |
| kendi | v2 (modelo completo) | 585 | 100,0 % | 99,7 % | 99,3 % | 0,3 % | 0,3 % |
| kendi | v2 Q4_K_M (CPU, 40 muestras) | 40 | 100,0 % | 95,0 % | 95,0 % | 0,0 % | 5,0 % |
| kendi | gemma-4-31b | 585 | 99,3 % | 98,6 % | 98,6 % | 1,0 % | 0,0 % |
| hedefli | v1 (modelo completo) | 353 | 100,0 % | 60,9 % | 60,3 % | 2,5 % | 15,9 % |
| hedefli | v2 (modelo completo) | 353 | 100,0 % | 98,6 % | 97,7 % | 0,6 % | 1,7 % |
| hedefli | v2 Q4_K_M (CPU, 40 muestras) | 40 | 100,0 % | 100,0 % | 100,0 % | 0,0 % | 0,0 % |

Notas del autor: `gorev` (85 tareas del plugin) y `trcbs` (621 peticiones de TR-CBS-Komut traducibles al lenguaje del plugin) no forman parte del entrenamiento y son medidas independientes. `kendi` y `hedefli` son conjuntos de test separados del mismo generador de datos de entrenamiento y no deben considerarse prueba suficiente por sí solos. En TR-CBS, el falso silencioso baja del 5,3 % (v1) al 1,3 % (v2) en modelo completo, y al 2,6 % en Q4_K_M. Latencia media en CPU con Q4_K_M: 7,2 s por petición en `gorev` y 8,4 s en `trcbs`; el 90 % por debajo de 12,2 s y la petición más lenta en 28 s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 3,0 GB y el GGUF Q4_K_M pesa aproximadamente 2,5 GB, por lo que la inferencia cuantizada cabe en CPU sin GPU.
- GPU recomendadas: no disponibles; el autor indica que el modelo está pensado para ejecutarse en CPU. Un modelo completo en bf16 (según la model card, medido en GPU) requeriría una GPU con VRAM suficiente para un modelo de 4B en precisión completa.
- Cabe en GPU de consumo: no se especifica; el GGUF Q4_K_M puede cargarse en GPUs de consumo con al menos ~3 GB de VRAM libres, aunque no hay validación publicada.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio. El autor menciona LM Studio con contexto 4096 y GPU desactivada.
- Latencia y throughput: en CPU con Q4_K_M, 7,2 s de media en `gorev` y 8,4 s en `trcbs`; percentil 90 por debajo de 12,2 s. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Correcto (TR-CBS) | Falso silencioso (TR-CBS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tr-harita-komut-4b (Q4_K_M) | Base 4B + LoRA | 4096 | 92,1 % | 2,6 % | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| tr-harita-komut-4b (completo) | Base 4B + LoRA | 4096 | 93,9 % | 1,3 % | Apache 2.0 | Hugging Face |
| gemma-4-31b | No disponible | No disponible | 98,9 % | 0,5 % | No disponible | Requiere nube según la model card; latencia 10-13 s |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | No evaluado en el dominio | No evaluado en el dominio | Apache 2.0 | Hugging Face |

El autor señala explícitamente que gemma-4-31b sigue por delante en precisión y falsos silenciosos, y que este modelo no lo sustituye: su ventaja es funcionar sin internet ni cuota, con latencia de 7-9 s en CPU frente a 10-13 s en la nube.

## Limitaciones y advertencias

- Solo admite turco y únicamente las 14 operaciones del esquema; no soporta búsqueda por ubicación, transformación de coordenadas ni corrección o borrado de datos (en esos casos debe responder `{"islem": "sor"}`).
- Falso silencioso aproximado del 2,6 % en TR-CBS con Q4_K_M: el plan pasa `koru` pero produce un resultado incorrecto al usuario. Se recomienda validar con `koru` y mostrar la selección al usuario antes de ejecutar.
- El modelo puede inventar nombres de capa (por ejemplo, `binalar` en lugar de `bina`); sin `koru`, la consulta falla.
- La cuantización Q4_K_M pierde algunos puntos frente al modelo completo (en TR-CBS, 92,6 % frente a 94,4 % en capa/campo; dos errores de la lectura manual eran correctos en el modelo completo).
- Los datos de entrenamiento son sintéticos (esquemas de capas inventados); no se ha validado con datos reales de una institución.
- Requiere usar el prompt fijo exacto (mensaje de sistema, 8 ejemplos, lista de capas, petición) definido en `harita_komut/istem.py`; desviarse de ese formato puede degradar la salida.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones correspondientes.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/tr-harita-komut-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/mvdelibas/tr-cbs-komut
- Repositorio del plugin y utilidades: https://github.com/mveyseldelibas/tr-harita-komut
