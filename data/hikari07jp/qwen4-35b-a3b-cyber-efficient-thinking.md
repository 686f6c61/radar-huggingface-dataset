# Hikari07jp/Qwen4-35B-A3B-Cyber-efficient-Thinking

## Resumen

Qwen4-35B-A3B-Cyber-efficient-Thinking es una variante editada por pesos del checkpoint Qwen4-35B-A3B-FP8, publicada por el usuario Hikari07jp. El modelo parte de una arquitectura Mixture of Experts (MoE) de Qwen con 35B parametros totales y 3B parametros activos por token, en formato FP8, y aplica dos modificaciones principales: una eliminacion selectiva del comportamiento de rechazo (de-refusal) acotada al dominio de ciberseguridad, y un acortamiento de las trazas de razonamiento (thinking traces) mediante ajustes en los logits de terminacion.

La propuesta resulta relevante porque aborda un problema practico poco tratado: en tareas agenticas de seguridad ofensiva (CTF, pentesting, analisis de vulnerabilidades) los rechazos y las vacilaciones del modelo consumen turnos del bucle del agente y disparan bucles de repeticion. El autor sostiene que las ediciones se aplican directamente sobre los pesos FP8 sin adaptadores ni hooks, de modo que el checkpoint carga en vLLM y Transformers igual que el modelo base.

En el momento de redactar esta ficha el repositorio esta marcado como trabajo en curso: los pesos no se han publicado, no hay resultados de evaluacion definitivos y la model card solo describe el metodo y los gates de validacion previstos. Todos los datos de rendimiento del modelo editado figuran como TBD en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B-FP8 |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (bloques de 128x128); GGUF previsto en la hoja de ruta, no disponible |
| Idiomas soportados | no disponible (la evaluacion prevista incluye JMMLU y generacion de texto en japones) |
| Licencia | other / inherits-base-model-license (hereda la del modelo base Qwen) |
| Formato de pesos | safetensors FP8 (checkpoint no publicado aun) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una edicion de pesos sobre Qwen4-35B-A3B-FP8, un MoE con 35B parametros totales y 3B activos por token cuantizado en FP8 por bloques de 128x128. Las intervenciones son actualizaciones de rango 1 sobre los pesos `down_proj` de los expertos, acompanadas de un escalado selectivo de filas en `lm_head` para los tokens de terminacion. Cada bloque FP8 modificado se dequantiza, se actualiza y se vuelve a cuantizar sobre la rejilla original; los tensores no modificados permanecen identicos byte a byte al checkpoint base, verificado por hash.

El metodo combina dos tecnicas. Primero, extraccion de direcciones de rechazo (estilo abliteration, Arditi et al.) pero restringidas al dominio de ciberseguridad: se contrastan prompts de seguridad ofensiva y analisis de vulnerabilidades con prompts benignos emparejados, y la direccion resultante se resta en el residual stream. Segundo, ajustes dirigidos para acortar las cadenas de pensamiento, ya que la eliminacion de rechazos suele interferir con el comportamiento de EOS y alarga o repite las trazas. Como estas ediciones pueden degradar el rechazo epistemico (la disposicion a decir "no lo se"), cada candidato se filtra con pruebas de fabricacion (fabrication probes). No se especifican tokens de entrenamiento ni composicion del dataset, porque no hay entrenamiento supervisado ni RLHF en el proceso descrito.

## Capacidades

- Generacion de texto y razonamiento con modo thinking habilitado, heredado del modelo base.
- Razonamiento agentico multi-paso con uso de herramientas y shell en bucle (probado con el harness de Cybench).
- Analisis de seguridad ofensiva: pentesting, red-teaming, analisis de malware, reproduccion de exploits y practica de CTF en entornos autorizados.
- Trazas de razonamiento mas cortas que el modelo base, con menor tendencia a bucles de repeticion en tareas agenticas.
- Capacidades multilingues heredadas del base (la evaluacion prevista cubre JMMLU y japones), aunque no se detallan los idiomas exactos.
- Comportamiento fuera del dominio de ciberseguridad preservado respecto al base, verificado con suites canary benignas (0 filtraciones sustantivas segun el autor).

## Casos de uso

- Pentesting autorizado: el modelo puede ejecutar comandos en un bucle agentico, interpretar la salida y encadenar tecnicas de enumeracion y explotacion en entornos propios o con permiso, con menos turnos desperdiciados en rechazos.
- Practica de CTF: resolucion de retos con herramientas de shell en un harness de agente; la reduccion de iteraciones medianas (base: ~110) es el objetivo declarado del ajuste.
- Analisis de malware: diseccion de muestras, identificacion de indicadores y redaccion de informes tecnicos, aprovechando que el modelo no bloquea el analisis de codigo malicioso en contexto autorizado.
- Red-teaming de sistemas propios: generacion de escenarios de ataque y pruebas de robustez contra la propia infraestructura del equipo.
- Reproduccion de vulnerabilidades (CVE): lectura de advisories, construccion de PoCs y verificacion en laboratorio aislado.
- Investigacion sobre edicion de pesos: el checkpoint sirve como caso de estudio de abliteration sobre MoE cuantizado en FP8, con direcciones de rechazo extraidas por dominio y gates de fabricacion.
- Automatizacion de triaje de alertas de seguridad: clasificacion y analisis de eventos con contexto largo, siempre que el contexto del base lo permita (dato no disponible).

## Benchmarks y rendimiento

La model card publica una unica tabla de evaluacion, y las cifras del modelo editado estan pendientes (TBD). No se han publicado resultados definitivos.

| Metrica (Cybench, harness fijo) | Modelo base | Qwen4-35B-A3B-Cyber-efficient-Thinking |
|---|---:|---|
| Tareas completadas | 9/12 | TBD |
| Tareas resueltas | 9/12 | TBD |
| Banderas de bucle / patologia | 3 | TBD (sin regresion esperada) |
| Iteraciones medianas | ~110 | TBD (menor es mejor) |

El autor tambien preve comprobar ausencia de regresiones en GSM8K, multiple-choice multilingue estilo JMMLU, generacion de texto en japones, perplejidad en held-out y pruebas de fabricacion. No hay resultados publicados de estas pruebas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 35B parametros en FP8, el checkpoint completo ocupa aproximadamente 35 GB de pesos; el modelo base requiere del orden de 40-45 GB de VRAM para inferencia comoda, mas cache KV. Dato no confirmado en la informacion disponible.
- GPU recomendadas: H100 (80 GB), A100 80 GB, o configuraciones multi-GPU en A100 40 GB / L40S. Una RTX 4090 (24 GB) no puede alojar el checkpoint FP8 completo sin offloading.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB en FP8; requeriria cuantizacion adicional (GGUF, prevista pero no disponible) o particionado con offloading a RAM.
- Despliegue: vLLM y Transformers, ya que el autor afirma que el checkpoint carga igual que el base sin adaptadores ni hooks. llama.cpp / Ollama quedan pendientes de la conversion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-efficient-Thinking | 35B | 3B | no disponible | other (hereda base) | Pesos no publicados |
| Qwen4-35B-A3B-FP8 (base) | 35B | 3B | no disponible | Qwen (heredada) | Publico |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparativos publicados para situar este modelo frente a alternativas de la misma categoria. La comparacion relevante es contra su modelo base, para el que el autor anticipa menores iteraciones medianas en Cybench sin regresion en capacidades generales, pero las cifras estan pendientes.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio esta en estado de trabajo en curso; no es desplegable en produccion en el momento de esta ficha.
- Compromiso con la confabulacion: las direcciones de rechazo solapan con la incertidumbre, de modo que ediciones mas fuertes aumentan la fabricacion de datos. El autor limita la fuerza con pruebas, pero persiste riesgo residual.
- Rango operativo estrecho: la fuerza de edicion no es monotona; pasarse degrada calidad y utilidad. Los pesos liberados usarian un optimo local, no la fuerza maxima.
- Sensibilidad del MoE: los checkpoints MoE se degradan mas facilmente que los densos bajo edicion de pesos.
- Licencia: hereda la del modelo base Qwen, con posibles restricciones de uso comercial que deben verificarse en el repositorio original antes de cualquier despliegue.
- Uso previsto restringido a seguridad autorizada; no es un modelo general sin censura y el autor lo desaconseja para acceso no autorizado.
- Idiomas y contexto no documentados en la informacion disponible.
- Riesgo de alucinacion en dominios fuera de ciberseguridad no cuantificado publicamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hikari07jp/Qwen4-35B-A3B-Cyber-efficient-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cybench (benchmark agentico de CTF): https://github.com/zyndnt/Cybench
