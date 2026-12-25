# jamescaden/DudZ-Qwen3.5-2B-Osmium-Experimental

## Resumen

DudZ-Qwen3.5-2B-Osmium-Experimental es un repositorio experimental del autor independiente jamescaden (proyecto DudZ) que empaqueta dos conversiones GGUF ya cuantizadas de Qwen3.5-2B en un formato propio denominado Osmium (extensión `.dosm`). El objetivo no es crear un modelo nuevo, sino servir como material de investigación sobre compresión y codecs de pesos: el autor afirma que el formato permite reconstruir los GGUF originales bit a bit, verificando su integridad mediante SHA-256.

El repositorio no contiene entrenamiento adicional ni cambios en los pesos; son dos archivos `.dosm` (correspondientes a las cuantizaciones Q4_K_M y Q3_K_M publicadas por Unsloth del modelo base Qwen3.5-2B) más un lector offline para Windows x64 que restaura los GGUF. El autor documenta un estudio local sobre generación de código ejecutado en una RTX 5090, con 48 programas completos evaluados y métricas de velocidad de decodificación.

Es relevante ahora por su naturaleza de prueba de concepto sobre almacenamiento comprimido de modelos cuantizados y por sus términos de licencia restrictivos, no por una mejora de capacidades del modelo base. El tamaño del repositorio es de 2,3 GB y la fecha de creación es el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo base Qwen3.5-2B) |
| Parametros totales | no disponible en la informacion proporcionada (el nombre indica 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q3_K_M (ambas de Unsloth/Qwen3.5-2B-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | dudz-research-component-terms (licencia "other") |
| Formato de pesos | Osmium (.dosm), restaurable a GGUF; también ZIP lector offline para Windows x64 |
| Tamaño del repositorio | 2,3 GB |
| Modelo base | unsloth/Qwen3.5-2B-GGUF (relación: quantized) |
| Libreria | dudz-kestrel |
| Pipeline | text-generation |
| Supervision de inferencia | no disponible (tag inference: false en la model card) |

## Arquitectura y entrenamiento

No se ha entrenado ningún modelo en este repositorio: el autor indica explícitamente que son "packaging changes, with no new training" sobre dos conversiones GGUF de Qwen3.5-2B publicadas por Unsloth. La arquitectura subyacente es, por tanto, la del modelo base Qwen3.5-2B, cuya arquitectura interna no se detalla en la información proporcionada.

La contribución técnica del proyecto es el formato Osmium: un empaquetado comprimido con verificación de integridad. Cada archivo `.dosm` se restaura a un GGUF idéntico al original mediante un lector ejecutable de Windows x64 que comprueba el digest SHA-256 del resultado frente al original. El lector verifica además la entrada contra una lista de digests soportados y rechaza sobrescribir archivos existentes. El ZIP del lector incluye una firma desacoplada sobre el inventario de ficheros con un certificado autofirmado del proyecto DudZ; no es una verificación de editor de Windows. No hay datos sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones de atención, ya que no aplica a este repositorio.

## Capacidades

Las capacidades del modelo son las del Qwen3.5-2B cuantizado subyacente, no las de un modelo propio; no se detallan capacidades específicas en la model card. Lo documentado explícitamente es:

- Generación de código: el estudio del autor evalúa 48 programas completos y 768 llamadas ocultas sobre tareas de programación.
- Restauración offline de GGUF: el lector `.dosm` no requiere pesos de referencia, GPU, Python ni conexión a internet.
- Verificación de integridad criptográfica: comprobación SHA-256 del fichero restaurado frente al original.
- Refusal de sobrescritura: el lector no sobrescribe archivos existentes por diseño.
- Soporte de ejecución destructiva comprobada: el autor indica pruebas con entrada dañada y rechazo de sobrescritura.
- Capacidades del modelo base (visión, tool calling, agentes, multilingüismo, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Investigación de codecs de compresión de pesos: el repositorio sirve para estudiar la ratio de compresión de GGUF Q4_K_M y Q3_K_M empacados en Osmium y la fidelidad de la restauración bit a bit, con verificación SHA-256 documentada.
- Archivado a largo plazo de modelos cuantizados: el formato `.dosm` reduce el peso almacenado (1,07-1,21 GB frente al GGUF original) y permite recuperar el fichero original en un equipo Windows x64 sin entorno de Python.
- Auditoría de procedencia de artefactos: los ficheros `SHA256SUMS.txt`, las sumas de los GGUF restaurados y la firma desacoplada del inventario permiten a un equipo de seguridad verificar la cadena de custodia de un modelo antes de desplegarlo.
- Integración en pipelines de distribución offline: el lector es un ejecutable autocontenido que no necesita GPU ni red, adecuado para entornos aislados donde se transporta el modelo en un medio físico verificado.
- Evaluación comparativa de cuantizaciones en tareas de código: el estudio del autor compara Q4 con razonamiento más largo y más corto y Q3, con métricas de programas completos acertados y llamadas ocultas correctas, útil para decidir qué cuantización desplegar en un presupuesto de VRAM dado.
- Reproducibilidad de benchmarks locales: el autor documenta coincidencia de flujos de tokens entre dos ejecuciones Q4 y el GGUF original, lo que permite a otros grupos intentar reproducir la medición con el mismo cliente y política de generación.
- Prototipado de formatos propios: como plantilla para experimentar con contenedores firmados y restauración verificable de modelos de peso reducido (2B) en proyectos de investigación.

## Benchmarks y rendimiento

El autor publica un estudio local sobre programación ejecutado en una RTX 5090. No se reportan MMLU, HumanEval ni GSM8K estándar; los resultados son propios del experimento: 48 programas completos y 768 llamadas ocultas, exigiendo firma correcta, ambos ejemplos públicos y todas las 16 pruebas ocultas por tarea.

| Test | GB almacenados | Programas completos /48 | Llamadas ocultas /768 | Segundos por acierto | Tokens/s de decodificación |
|---|---:|---:|---:|---:|---:|
| Q4, razonamiento largo | 1.206217 | 19 | 476 | 56,31 | 374,71 |
| Q4, razonamiento corto | 1.206217 | 15 | 421 | 25,98 | 585,40 |
| Q3, razonamiento largo | 1.068120 | 6 | 222 | 279,09 | 363,37 |

Notas del autor: las dos filas Q4 usan el mismo archivo; "segundos por acierto" incluye peticiones fallidas y reparaciones; la velocidad y la exactitud dependen del cliente y de la política de generación; las dos ejecuciones Q4 coincidieron con los flujos de tokens del GGUF original en esas preguntas, lo que no demuestra equivalencia universal entre motores. Tratar el código generado como no confiable. No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; los ficheros almacenados ocupan 1,068 GB (Q3) y 1,206 GB (Q4). El espacio necesitado para la restauración es de 1,107 GB adicionales en el ejemplo documentado.
- GPU recomendadas: no disponible. El autor reporta el estudio en una RTX 5090 local.
- ¿Cabe en GPU de consumo? No se indica explícitamente; con tamaño de fichero en torno a 1 GB, un modelo de 2B suele caber en GPUs de consumo, pero no hay dato oficial en la información proporcionada.
- Restauración: Windows x64 con el lector `DudZ-Osmium-Q35-Reader.exe`, sin GPU, sin Python y sin red. Otros sistemas requieren enlaces upstream (no detallados en la model card).
- Despliegue de inferencia: cliente compatible con la arquitectura y cuantización del GGUF restaurado; el runtime de inferencia original es un componente separado. No se listan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput reportados por el autor en RTX 5090: 363-585 tokens/s de decodificación según la cuantización y la política de razonamiento; 25,98-279,09 segundos por acierto.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible más allá del propio modelo base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ-Qwen3.5-2B-Osmium-Experimental | no disponible (2B por nombre) | no disponible | Estudio local de código: 19/48 programas completos (Q4) | dudz-research-component-terms | Hugging Face (jamescaden) |
| unsloth/Qwen3.5-2B-GGUF | no disponible | no disponible | Base upstream del paquete | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B | no disponible | no disponible | Original upstream | no disponible | Hugging Face |

## Limitaciones y advertencias

- Este repositorio no introduce mejoras de capacidad: es un cambio de empaquetado sin entrenamiento nuevo. Cualquier mejora o retroceso respecto al modelo original proviene solo de la cuantización Q3/Q4 ya existente en el GGUF de Unsloth.
- Las cuantizaciones Q3 y Q4 pueden alterar la salida frente al modelo de precisión completa; el autor lo advierte explícitamente.
- Licencia restrictiva: `dudz-research-component-terms` (licencia "other"). El uso comercial no está confirmado; consultar `LICENSE`, `NOTICE` y `Reader-terms.md` antes de cualquier uso productivo. No se indica permiso explícito para uso comercial.
- El lector offline solo está disponible para Windows x64; otras plataformas dependen de enlaces upstream no listados en la model card.
- La firma del ZIP es con certificado autofirmado del proyecto y solo cubre el inventario de ficheros; no es verificación de editor de Windows. No instalar el certificado salvo decisión consciente.
- Riesgo de alucinación: no evaluado específicamente; los resultados de código son autocontenidos y tratan el código generado como no confiable. Los resultados del estudio (19/48 programas completos en Q4, 6/48 en Q3) indican una fiabilidad moderada-baja en tareas de programación complejas.
- Los resultados de velocidad y exactitud dependen del cliente, la política de generación y el hardware; la coincidencia de flujos de tokens entre dos ejecuciones Q4 no garantiza equivalencia universal entre motores.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; el proyecto es experimental y sin validación externa.
- Idiomas y longitud de contexto no declarados; no asumir cobertura multilingüe ni ventanas largas sin verificar el modelo base.
- El lector rechaza sobrescribir archivos; planificar el espacio en disco en consecuencia (1,107 GB adicionales en el ejemplo documentado).
- Los certificados y claves de firma privados del proyecto DudZ no se distribuyen; no se pueden generar paquetes Osmium nuevos con este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jamescaden/DudZ-Qwen3.5-2B-Osmium-Experimental
- Términos del componente (Reader-terms.md): https://huggingface.co/jamescaden/DudZ-Qwen3.5-2B-Osmium-Experimental/blob/main/Reader-terms.md
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF/tree/f6d5376be1edb4d416d56da11e5397a961aca8ae
- Qwen3.5-2B original: https://huggingface.co/Qwen/Qwen3.5-2B
- Ficheros citados en la model card (rutas relativas al repo): Qwen35-Q3-KB29.dosm, Qwen35-Q4-scale-conditioned.dosm, DudZ-Osmium-Q35-Reader.zip, SHA256SUMS.txt, Reader-checks.json, NOTICE, LICENSE
- Paper, blog, demo: no disponibles en la información proporcionada
