# infosave/Qwen4-35B-A3B-1C-cmf

## Resumen

Qwen4-35B-A3B-1C-cmf es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario infosave, especializado en la generación de consultas para el lenguaje de consultas de 1C:Enterprise 8 (el ERP/contabilidad más extendido en Rusia y la CEI). El modelo parte de una arquitectura de mezcla de expertos (MoE) con 256 expertos por capa, de los cuales 8 se activan por token, y 40 capas en total. El ajuste no modifica los pesos base ni el enrutador de expertos: en su lugar, inyecta un "skill" de 22 MB (5,26 millones de multiplicadores, uno por cada neurona de cada experto en las 40 capas) mediante el método DTG-MA de la herramienta cortiq.

La relevancia del modelo radica en su especialización vertical: transforma un modelo generalista en un generador fiable de consultas 1C a partir de un esquema de metadatos proporcionado en el mensaje, sin sustituirlo por SQL ni por el lenguaje integrado del sistema. Según la model card, el ajuste eleva la tasa de respuestas completamente correctas en diálogos retenidos del 28,8 % al 99,0 % (media por tipo de tarea) y reduce la perplejidad de la respuesta de referencia de 3,786 a 1,010.

El modelo se distribuye en formato propietario `.cmf` (Cortiq Model Format) y requiere la herramienta cortiq 0.9.29 o superior para su ejecución. El repositorio ocupa 229,7 GB e incluye los pesos en varias cuantizaciones (`q4tp`, `q2tp`, `q8_2f`) y una cabeza de borrador para decodificación especulativa (`mtp`). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos por capa, 8 activos por token, 40 capas) |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | ~3B (8 de 256 expertos por token, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4tp (31,4 GB), q2tp (26,0 GB), q8_2f (56,5 GB); formato propietario `.cmf` |
| Idiomas soportados | ruso (ru), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cmf` (Cortiq Model Format); incluye archivo `.mtp.cmf` para decodificación especulativa |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Método de ajuste | DTG-MA (skill de 22 MB inyectado en pesos, sin reentrenar base ni router) |
| Librería de ejecución | cortiq (CLI `cortiq-cli`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 40 capas con 256 expertos cada una, de los cuales 8 se activan por token, lo que resulta en aproximadamente 3B parámetros activos sobre un total de 35B. El ajuste fino no altera los pesos del modelo base ni el enrutador de expertos; en su lugar, el método DTG-MA (implementado en la herramienta cortiq) calcula 5,26 millones de multiplicadores —uno por cada neurona de cada experto en las 40 capas— que se incorporan directamente en los pesos. El "skill" resultante ocupa 22 MB y es específico para cada archivo de cuantización: los multiplicadores de cada archivo se entrenan sobre su propia base y se aplican sin re-redondear los pesos.

Los datos de entrenamiento consisten en un dataset de consultas 1C con taxonomía etiquetada, proporcionado por Andrei Druzd. El skill se entrenó con el prompt de sistema incluido en `system_prompt.txt` y sin modo de razonamiento (sin etiquetas think), por lo que la model card recomienda ejecutar con `--system` y `--no-think`. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su naturaleza (consultas 1C etiquetadas). No se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de consultas en el lenguaje de consultas de 1C:Enterprise 8 a partir de un esquema de metadatos (objetos, campos, tablas virtuales) proporcionado en el mensaje del usuario.
- Explicación de la solución: las respuestas siguen el formato del dataset con secciones «Consulta», «Parámetros» (con tipos) y «Por qué así» (explicación).
- Respeto del lenguaje objetivo: no sustituye la consulta 1C por SQL ni por el lenguaje integrado del sistema.
- Generación de texto general y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Soporte multilingüe limitado a ruso, inglés y chino (según los tags del modelo).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Generación de consultas 1C en producción: el modelo recibe el esquema de metadatos de la configuración (objetos, campos, tablas virtuales) y devuelve la consulta lista para ejecutar en 1C:Enterprise, lo que reduce el tiempo de desarrollo de informes y procesamientos personalizados.
- Asistencia a desarrolladores 1C: integración en el IDE o en el flujo de trabajo del desarrollador para generar consultas complejas (por ejemplo, ventas por trimestre con totales) que el modelo base falla, como se documenta en los ejemplos de la model card.
- Migración y auditoría de consultas: el modelo explica por qué ha generado cada consulta, lo que facilita la revisión por parte de un desarrollador senior antes de desplegarla en producción.
- Formación y documentación: generación de ejemplos de consultas comentados para manuales internos o para formación de nuevos desarrolladores en el lenguaje de consultas 1C.
- Automatización de informes empresariales: dado un esquema de registro de acumulación (por ejemplo, ventas u обороты), el modelo construye consultas con totales, filtros por periodo y ordenaciones correctas, un caso donde el modelo base genera sintaxis inválida.
- Integración en pipelines de CI/CD para validación de consultas: el modelo puede generar variantes de consultas a partir de esquemas versionados y comparar su corrección sintáctica antes de su despliegue en el ERP.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a 192 diálogos retenidos de la partición de validación del dataset (ningún par pregunta-respuesta presente en entrenamiento). «Respuesta completa correcta» significa que, con el prefijo de referencia, el modelo coloca el token de referencia en primer lugar en cada posición de la respuesta.

| Métrica | Base (q4tp) | Con skill (q4tp) |
|---|---:|---:|
| Respuesta completa correcta (media por tipo de tarea) | 28,8 % | 99,0 % |
| Respuesta completa correcta (todos los diálogos) | 40,1 % | 98,6 % |
| Tokens de respuesta correctos | 77,4 % | 99,7 % |
| Pares correcto/incorrecto: el correcto es más probable | 13,0 % | 99,4 % |
| Perplejidad de la respuesta de referencia | 3,786 | 1,010 |

Comparativa entre archivos de cuantización (base del mismo formato → archivo con skill):

| Archivo | Tamaño | Respuesta completa (media) | Tokens correctos | Perplejidad |
|---|---:|---:|---:|---:|
| `q4tp` | 31,4 GB | 28,8 % → 99,0 % | 77,4 % → 99,7 % | 3,786 → 1,010 |
| `q2tp` | 26,0 GB | 19,1 % → 99,0 % | 73,5 % → 99,6 % | 4,592 → 1,016 |
| `q8_2f` | 56,5 GB | 27,6 % → 97,3 % | 77,7 % → 99,8 % | 3,668 → 1,009 |

En seis tareas de ejemplo fuera del dataset, el modelo base falla en 3 de 6 (sintaxis inválida como `ПО ИТОГИ ПО … ПЕРИОДАМИ`, `ВОЗРАСТ` en lugar de `ВОЗР`, `ПО ИЗМЕНЕНИЯМ` en lugar de `ИЗ`, ausencia de `ЕСТЬNULL`), mientras que el modelo con skill resuelve correctamente 4 de 6 y falla parcialmente en 2 (falta un `;` entre consultas de un paquete y un `ИТОГИ ПО` sobrante en lugar de `ОБЩИЕ`).

## Requisitos de hardware

- VRAM estimada para inferencia: 15,7 GiB para expertos en la GPU con el archivo `q4tp`; 10,7 GiB con `q2tp` (según la model card, medido en RTX PRO 6000).
- GPU recomendadas: RTX PRO 6000 (mediciones oficiales); por tamaño de memoria, cabría en GPUs consumer de gama alta con al menos 16 GB para `q4tp` y 12 GB para `q2tp`, aunque no se documentan pruebas en esas tarjetas.
- Cabe en GPU consumer: sí, según los tamaños de archivo (31,4 GB `q4tp`, 26,0 GB `q2tp`), aunque la VRAM real requerida puede ser mayor que el tamaño del archivo; no se especifica.
- Opciones de despliegue: cortiq CLI (con soporte CUDA, CPU, Vulkan y Apple Metal); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.cmf` es propietario de cortiq.
- Latencia y throughput: 197 tok/s en decodificación con `q4tp` en RTX PRO 6000; 322 tok/s con la cabeza de borrador `mtp`. Con `q2tp`: 194 tok/s y 313 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1C-cmf | 35B totales / ~3B activos | no disponible | Consultas 1C:Enterprise 8 | Apache 2.0 | `.cmf` (cortiq) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Generalista | Apache 2.0 (según base) | safetensors y otros |
| Modelos generalistas de ~30-35B | ~30-35B | variable | Generalista / código | variable | safetensors, GGUF |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en 1C en la información proporcionada. La comparación directa más relevante es con su modelo base, cuyos resultados se incluyen en la sección de benchmarks.

## Limitaciones y advertencias

- El modelo está especializado en el lenguaje de consultas de 1C:Enterprise 8; fuera de ese dominio su comportamiento es el del modelo base, sin garantías adicionales.
- Los ejemplos de la model card no se ejecutaron en 1C: fueron validados por lectura (sintaxis y condición de la tarea), por lo que puede haber errores no detectados en producción.
- El modelo requiere el prompt de sistema incluido en `system_prompt.txt` y ejecución sin modo de razonamiento (`--no-think`); usarlo de otra forma puede degradar los resultados.
- El formato `.cmf` es propietario de cortiq y requiere la versión 0.9.29 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Los multiplicadores del skill son específicos de cada archivo de cuantización y se entrenaron sobre su base correspondiente; mezclar archivos o re-cuantizar puede invalidar el ajuste.
- Idiomas soportados limitados a ruso, inglés y chino; no se documenta soporte de otros idiomas.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- El repositorio ocupa 229,7 GB, lo que requiere espacio de almacenamiento considerable aunque solo se descargue un archivo de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-1C-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cortiq: https://github.com/infosave2007/cmf
- Página de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Archivos base (sin skill): https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
