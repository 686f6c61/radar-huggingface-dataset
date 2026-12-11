# manasmishra/GPS-VLA

## Resumen

GPS-VLA (Grounded Perceptual and Symbolic Memory for Vision-Language-Action Models) es un modelo de visión-lenguaje-acción orientado a robótica que incorpora dos mecanismos de memoria complementarios sobre una política base π0.5. Lo desarrolla un equipo académico encabezado por Manas Kumar, con colaboradores de varias instituciones (Sanjay Haresh, Pankhuri Vanjani, Zhuoyue Li, Rudolf Lioutikov y Georgia Chalvatzaki), y se publica en arXiv con el identificador 2612.14078.

El modelo aborda un problema clásico en los VLA: la incapacidad de retener información más allá de la ventana de observación inmediata. Para ello añade una memoria perceptual que comprime 128 fotogramas en 4 tokens aprendidos por fotograma, y una memoria simbólica en la que un escritor basado en reglas genera registros a partir de las observaciones y un lector aprendido los recupera durante la inferencia. Esta combinación permite tareas que requieren permanencia de objetos, conteo, referencia a elementos ya vistos o imitación diferida.

El repositorio contiene dos checkpoints con la misma arquitectura: uno entrenado solo con las demostraciones del benchmark (77,7 ± 0,3 en RoboMME test con 3 semillas) y otro entrenado además con datos generados que multiplican por 2,2 el volumen de entrenamiento (86,0 ± 0,1). El tamaño del repo es de 36,4 GB e incluye el compresor de fotogramas y los registros simbólicos necesarios para entrenar y servir el modelo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action) con memoria perceptual y simbólica añadida |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (memoria perceptual de 128 fotogramas, 4 tokens por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints con pesos EMA en `params/` y estadísticas de normalización en `assets/`; compresor en `.pt`; registros en `.npz` |

## Arquitectura y entrenamiento

GPS-VLA parte de π0.5, una política VLA que combina un modelo de visión-lenguaje con un cabezal de acción. Sobre esa base se añaden dos módulos de memoria. La memoria perceptual utiliza un compresor de fotogramas entrenado que transforma cada imagen en 4 tokens latentes, de modo que una secuencia de 128 fotogramas se representa con 512 tokens en lugar de con la secuencia completa de parches visuales. La memoria simbólica mantiene un almacén de registros estructurados: un escritor basado en reglas los genera a partir de las observaciones y un lector aprendido decide cuándo y qué registros recuperar para condicionar la acción.

El entrenamiento se realizó en dos configuraciones. La primera (`gps_vla_1x`) usa únicamente las 1.600 demostraciones del benchmark RoboMME. La segunda (`gps_vla`) añade episodios generados por el propio equipo, multiplicando por 2,2 los datos de demostración; estos episodios generados (unos 170 GB) no se alojan en el repositorio, pero el código incluye los scripts que los producen. Los checkpoints publicados contienen los pesos EMA y las estadísticas de normalización, pero no el estado del optimizador. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Control robótico guiado por visión y lenguaje: genera acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Memoria perceptual a corto y medio plazo: retiene información de hasta 128 fotogramas comprimidos en 512 tokens.
- Memoria simbólica: almacena y recupera registros estructurados generados por reglas, lo que permite razonar sobre objetos y eventos ya observados.
- Tareas de permanencia de objetos: mantiene el seguimiento de elementos que salen del campo de visión.
- Conteo: acumula y actualiza recuentos a lo largo de la ejecución.
- Referencia a elementos previamente vistos: permite instrucciones del tipo "coge el objeto que estaba a la izquierda".
- Imitación diferida: reproduce secuencias observadas en pasos anteriores.
- Integración con el ecosistema π0.5 para entrenamiento y evaluación mediante `scripts/eval.sh`.

## Casos de uso

- Manipulación con permanencia de objetos: el robot puede seguir operando sobre un objeto que ha quedado ocluido o fuera de cámara, ya que la memoria perceptual conserva hasta 128 fotogramas y la simbólica registra su última posición conocida. Adecuado para entornos domésticos con obstáculos.
- Conteo de objetos en escena: útil en tareas de inventario o de recogida, donde el modelo acumula recuentos a lo largo de la ejecución en lugar de depender de una única observación.
- Instrucciones referenciales: el operador puede pedir "devuelve la taza que estaba junto al plato", y el modelo resuelve la referencia consultando los registros simbólicos generados durante la sesión.
- Imitación diferida de demostraciones: un robot observa una secuencia humana y la reproduce después, apoyándose en la memoria perceptual comprimida para no saturar la ventana de contexto.
- Evaluación de políticas VLA en investigación: los checkpoints y los registros publicados permiten reproducir los resultados de RoboMME y comparar variantes con y sin datos generados.
- Entrenamiento con datos aumentados: el pipeline de generación de episodios (scripts incluidos en el código) sirve para escalar datasets de robótica cuando las demostraciones reales son escasas.
- Prototipado en laboratorio con hardware de gama alta: al no haber cuantizaciones publicadas, el despliegue está pensado para GPUs de centro de datos y entornos de investigación controlados.

## Benchmarks y rendimiento

Resultados en RoboMME test con 3 semillas, según la model card:

| Checkpoint | Global | Counting | Permanence | Reference | Imitation |
|---|---|---|---|---|---|
| `gps_vla/109999` (con datos generados, 2,2×) | 86,0 ± 0,1 | 90,2 | 94,7 | 80,8 | 78,2 |
| `gps_vla_1x/119999` (solo demostraciones) | 77,7 ± 0,3 | 85,4 | 92,0 | 81,7 | 51,8 |

El resultado zero-shot en RoboMME-Plus que reporta el paper utiliza el checkpoint `gps_vla/109999`; no existe un checkpoint separado para esa evaluación. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que además no son directamente aplicables a un modelo de acción robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 36,4 GB e incluye dos checkpoints más el compresor y los registros; cada checkpoint individual es presumiblemente menor, pero no se publica el desglose por fichero.
- GPU recomendadas: no disponibles de forma explícita. Por el tamaño y la naturaleza del modelo (política VLA sobre π0.5), se requiere al menos una GPU de centro de datos tipo A100 o H100 para inferencia cómoda.
- Compatibilidad con GPU de consumo: no confirmada. Sin cuantizaciones publicadas ni pesos en formato GGUF, no se puede garantizar su funcionamiento en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: el código propio del repositorio, invocado mediante `scripts/eval.sh`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Memoria | Contexto visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPS-VLA | π0.5 | Perceptual (128 fotogramas, 4 tokens/fotograma) + simbólica | 512 tokens de memoria perceptual | no disponible | Hugging Face, 36,4 GB |
| π0.5 (base) | — | Sin memoria explícita | Ventana de observación estándar | no disponible en esta ficha | Referencia del ecosistema |
| Otros VLA con memoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, rendimiento o licencia con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; es imprescindible contactar con los autores antes de cualquier despliegue en producción.
- Sin cuantizaciones publicadas: el despliegue queda restringido a hardware de gama alta y a entornos de investigación.
- Repositorio de 36,4 GB: requiere espacio en disco y ancho de banda considerables; los episodios generados de entrenamiento (unos 170 GB) no se alojan y deben regenerarse con los scripts del código.
- Dependencia del código externo: la evaluación y el entrenamiento requieren el repositorio GPS-VLA, no incluido en Hugging Face; los checkpoints por sí solos no son autónomos.
- Sesgos: no documentados en la información disponible; al entrenarse sobre un benchmark concreto de robótica, es probable que generalize mal fuera de las tareas y entornos de RoboMME.
- Riesgo de alucinación en la memoria simbólica: el escritor basado en reglas puede generar registros incorrectos si la percepción falla, y el lector aprendido podría recuperar información errónea.
- Idiomas: no se especifican; las instrucciones en lenguaje natural podrían funcionar solo en los idiomas presentes en los datos de π0.5.
- Estado del proyecto: creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/manasmishra/GPS-VLA
- Página del proyecto: https://kumarmanas.github.io/GPS-VLA/
- Paper en arXiv: https://arxiv.org/abs/2612.14078
