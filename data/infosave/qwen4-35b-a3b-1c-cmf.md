# infosave/Qwen4-35B-A3B-1C-cmf

## Resumen

Qwen4-35B-A3B-1C-cmf es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con 256 expertos por capa y 8 activos por token, especializado en la generación de consultas para el lenguaje de consultas de la plataforma 1C:Enterprise 8. Lo publica el usuario infosave bajo licencia Apache 2.0 y utiliza la librería de inferencia propietaria cortiq (implementada en Rust) con formato de pesos CMF.

La relevancia principal del modelo reside en que, mediante una técnica denominada DTG-MA, se incrustan multiplicadores específicos en cada neurona de los expertos sin modificar los pesos base ni el enrutador. El "skill" de dominio ocupa solo 22 MB (5,26 millones de multiplicadores, uno por cada neurona de cada experto en las 40 capas) y eleva notablemente la tasa de respuestas correctas frente al modelo base.

El modelo soporta ruso, inglés y chino, y está orientado a la generación de código 1C con explicación razonada inherente al formato de respuesta (secciones de consulta, parámetros y justificación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 40 capas, 256 expertos por capa, 8 activos por token |
| Parametros totales | 35B (denominación del modelo base) |
| Parametros activos | A3B (≈3B, según la nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4tp, q2tp, q8_2f (formato CMF) |
| Idiomas soportados | Ruso, inglés, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (librería cortiq); archivos q4tp.cmf y q4tp.mtp.cmf (cabeza de borrador), q2tp, q8_2f |
| Tamaño del repositorio | 229,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Librería | cortiq (cortiq-cli ≥ 0.9.29) |
| Fecha de creación | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una red MoE con 256 expertos por capa y 8 activos por token, distribuidos en 40 capas. El ajuste fino no reentrena los pesos originales ni el enrutador de expertos: aplica multiplicadores individuales por neurona (5,26 millones en total, uno por cada neurona de cada experto en las 40 capas) mediante el método DTG-MA implementado en cortiq. El resultado es un "skill" de 22 MB que se incorpora a los pesos.

Los datos del skill proceden de un dataset de consultas 1C con taxonomía etiquetada, aportado por Andréi Druz. El entrenamiento se realizó con un system prompt específico (system_prompt.txt) y sin modo de razonamiento, por lo que las instrucciones de uso recomiendan ejecutar con `--system` y `--no-think` y modo greedy. La respuesta esperada sigue el formato del dataset: secciones "Запрос" (consulta), "Параметры" (parámetros con tipos) y "Почему так" (explicación).

## Capacidades

- Generación de consultas en el lenguaje de consultas de 1C:Enterprise 8 a partir de esquemas de metadatos proporcionados en el mensaje.
- Explicación del razonamiento: la salida incluye una sección "Почему так" con justificación de la consulta generada.
- Aventaja al modelo base en el 99,0 % de diálogos retenidos completamente correctos (media por tipo de tarea) frente al 28,8 % del base.
- Reducción de la perplejidad del 3,786 al 1,010 en respuestas de referencia.
- Soporte multilingüe: ruso, inglés y chino.
- Compatible con cabeza de borrador (mtp) para decodificación especulativa: hasta 322 tok/s en RTX PRO 6000.
- No se indican capacidades de tool calling, agentes ni visión en la información disponible.
- Modo de razonamiento: el modelo funciona en modo `--no-think`; no se documenta un modo think operativo para este ajuste.

## Casos de uso

- **Automatización de consultas en 1C:Enterprise 8**: el modelo genera consultas de lenguaje de consultas 1C a partir de la descripción del esquema de metadatos y la tarea del usuario, explicando la consulta con la sección de justificación. Es adecuado porque el skill se entrenó sobre un dataset de consultas 1C con taxonomía etiquetada.
- **Generación de código en producción**: se puede integrar en pipelines que generen consultas 1C para informes, con la advertencia de que las consultas generadas no se han ejecutado en un entorno 1C real (verificado solo por lectura).
- **Asistencia a desarrolladores de 1C**: el modelo distingue la sintaxis real del lenguaje de consultas 1C (por ejemplo, `ВОЗР` frente a `ВОЗРАСТ`, `ПОМЕСТИТЬ`, `ЕСТЬNULL`) y avisa de errores comunes.
- **Migración o refactorización de consultas**: dado un esquema de metadatos y una consulta existente, el modelo puede generar variantes siguiendo el formato de respuesta del dataset.
- **Explicación y documentación de consultas**: la sección de parámetros tipados y la explicación del razonamiento facilitan documentar consultas generadas automáticamente.
- **Evaluación en entornos de investigación**: con 192 diálogos retenidos de validación, el modelo sirve como referencia para estudiar técnicas de ajuste de dominio vía multiplicadores (DTG-MA) sin reentrenar el base.
- **Despliegue en GPU consumidoras**: las cuantizaciones q2tp (10,7 GiB para expertos) y q4tp (15,7 GiB para expertos) permiten ejecución en tarjetas de gama alta de consumo o en GPUs de centro de datos.

## Benchmarks y rendimiento

Resultados del modelo frente a la base Qwen4-35B-A3B en el archivo `q4tp` (diálogos retenidos, 192 diálogos fuera de entrenamiento):

| Métrica | Base | Con skill |
|---|---:|---:|
| Diálogos retenidos: respuesta completa correcta (media por tipo de tarea) | 28,8 % | 99,0 % |
| Diálogos retenidos: respuesta completa correcta (todos los diálogos) | 40,1 % | 98,6 % |
| Diálogos retenidos: tokens de respuesta correctos | 77,4 % | 99,7 % |
| Pares correcto/incorrecto: el correcto es más probable | 13,0 % | 99,4 % |
| Perplejidad de la respuesta de referencia | 3,786 | 1,010 |

Rendimiento de inferencia (cortiq, temperatura 0,7 para el q8_2f):

| Configuración | Velocidad | Memoria expertos |
|---|---|---:|
| q4tp, RTX PRO 6000 | 197 tok/s (322 tok/s con cabeza de borrador) | 15,7 GiB |
| q2tp, RTX PRO 6000 | 194 tok/s (313 tok/s con borrador) | 10,7 GiB |
| q8_2f + 2 borradores, 2× Tesla V100 32 GB | 190 tok/s | no disponible |
| q8_2f + 2 borradores, 2× 16 GB | 145 tok/s | no disponible |
| q8_2f + 2 borradores, RTX PRO 6000 | 483 tok/s | no disponible |

Ejemplos cualitativos: en 6 tareas fuera del dataset, la base resolvió correctamente 2, falló en 3 y produjo un resultado incorrecto en 1; con skill, 4 correctas, 1 con estructura correcta pero error de sintaxis y 1 incorrecta. No hay resultados publicados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización q4tp ocupa 15,7 GiB en expertos; q2tp ocupa 10,7 GiB. La cuantización q8_2f no indica memoria exacta en la información disponible.
- GPUs recomendadas: RTX PRO 6000 (483 tok/s con q8_2f y borradores; 322 tok/s con q4tp y borrador), 2× Tesla V100 32 GB (190 tok/s) y 2× 16 GB (145 tok/s con q8_2f y borradores).
- Compatible con GPU consumidoras en las cuantizaciones bajas (q2tp, q4tp), sujeto a la VRAM total disponible del equipo.
- Opciones de despliegue: cortiq-cli con `--features cuda` para NVIDIA; sin CUDA funciona en CPU, Vulkan y Apple Metal. Se necesita cortiq ≥ 0.9.29.
- Latencia y throughput: ver tabla de benchmarks (hasta 483 tok/s en RTX PRO 6000).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento 1C (retenido) | Licencia |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-1C-cmf | MoE + skill DTG-MA | 35B / A3B activos | no disponible | 99,0 % correcto (q4tp) | Apache 2.0 |
| Qwen4-35B-A3B (base) | MoE | 35B / A3B activos | no disponible | 28,8 % correcto | Apache 2.0 |
| Modelos específicos de 1C | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base; no se dispone de datos de alternativas específicas para consultas 1C.

## Limitaciones y advertencias

- Las consultas generadas no se han ejecutado en un entorno 1C real: los ejemplos se verificaron únicamente por lectura del lenguaje de consultas.
- En la evaluación cualitativa, el modelo con skill aún cometió errores: en la tarea 4 omitió el punto y coma entre consultas del paquete y en la tarea 5 generó una cláusula final incorrecta (`ИТОГИ ПО` en lugar de `ОБЩИЕ`).
- El modelo debe ejecutarse con el system prompt específico (`system_prompt.txt`) y en modo `--no-think`, ya que el skill se entrenó en esas condiciones; fuera de ellas el rendimiento puede degradarse.
- El modelo es un ajuste de dominio para el lenguaje de consultas 1C: no se han documentado capacidades generales (razonamiento, matemáticas, código fuera de 1C) más allá de las del modelo base.
- Riesgo de alucinación en construcciones sintácticas: se documentan confusiones entre `ВОЗР` y `ВОЗРАСТ`, y la invención de cláusulas como `ПО ИТОГИ ПО … ПЕРИОДАМИ`.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base Qwen.
- Los datos de benchmarks generales (MMLU, HumanEval, GSM8K) no están disponibles en la información proporcionada.
- La librería cortiq es específica del proyecto; el formato CMF no es estándar y limita la interoperabilidad con ecosistemas como vLLM, llama.cpp u Ollama (no se indican opciones de conversión).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-1C-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio cortiq / CMF: https://github.com/infosave2007/cmf
- Releases del proyecto: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Todos los modelos del autor: https://huggingface.co/infosave
- Archivos base relacionados: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- README en inglés: README.en.md (en el repositorio del modelo)
- README en chino: README.zh.md (en el repositorio del modelo)
