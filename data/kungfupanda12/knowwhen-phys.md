# kungfupanda12/knowwhen-phys

## Resumen

KnowWhen-Phys es un adaptador LoRA entrenado sobre el modelo base Qwen3.5-4B, desarrollado por el usuario kungfupanda12 en la plataforma Adaption para el Adaptive Intelligence Challenge. Su proposito es responder preguntas de mecanica, dinamica y control, y ademas estimar cuando su propia respuesta no deberia ser fiable. El adaptador produce para cada consulta un parrafo breve de razonamiento, una respuesta numerica (o "yes"/"no"), un valor de confianza entre 0 y 100 y, cuando el sistema es caotico o el horizonte excede la precision de medida declarada, la etiqueta "unpredictable".

El modelo opera en dos modos: un modo herramienta, en el que genera un pequeno programa Python que se ejecuta en un subproceso restringido y se reejecuta desde 8 condiciones iniciales perturbadas un 0,1% para medir la sensibilidad, y un modo simple, en el que razona en texto sin codigo. Esta orientacion a la calibracion y a la abstencion lo hace relevante para aplicaciones donde un error silencioso es mas costoso que una abstenccion explicita.

El adaptador tiene un tamano de repositorio de 0,2 GB, se distribuye con licencia Apache 2.0 y esta pensado para cargarse junto al checkpoint completo de Qwen3.5-4B en bf16, lo que requiere aproximadamente 10 GB de VRAM. La informacion publica no detalla el numero de parametros del modelo base ni su longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre transformer Qwen3.5-4B; proyecciones de atencion y MLP |
| Parametros totales | no disponible (adaptador LoRA sobre Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre todas las proyecciones de atencion y MLP del modelo Qwen3.5-4B, que se carga con la clase de imagen y texto (`AutoModelForImageTextToText`). El entrenamiento consistio en un SFT de una epoca con tasa de aprendizaje 1e-4 (denominado SFT run 6; la version anterior se conserva en la etiqueta `sft-r5`). Los datos de la version 6 suman 29.119 filas: 23.000 filas en modo simple procedentes de 9 sistemas simulados (pendulo simple, pendulo amortiguado y forzado, masa-resorte-amortiguador, proyectil con arrastre cuadratico, carro-polo, orbita de dos cuerpos, cohete 1D, oscilador de Duffing y pendulo elastico) y 6.119 filas en modo herramienta que incluyen el programa Python, su salida real y la respuesta; 607 de estas filas terminan en "unpredictable" porque las ejecuciones perturbadas no coinciden.

Todas las respuestas de referencia provienen de simulacion numerica, y la etiqueta "unpredictable" se deriva de reejecutar 8 arranques perturbados un 0,1%. El autor declara que ningun elemento de test se uso para entrenamiento ni para ninguna decision, y que un script (`scripts/check_leakage.py`) verifica cada conjunto de entrenamiento contra las particiones de test congeladas. La regla de respaldo se valido en una particion de desarrollo separada de sistemas no vistos (`val_ood_systems`, semilla 7001).

## Capacidades

- Respuesta a preguntas de mecanica, dinamica y control con formato estructurado: razonamiento breve, respuesta y linea JSON final.
- Estimacion de confianza calibrada entre 0 y 100 para cada respuesta.
- Abstencion explicita mediante la etiqueta "unpredictable" cuando el sistema es caotico o el horizonte supera la precision declarada.
- Modo herramienta: genera un programa Python para el problema, invoca `check()` y reejecuta el codigo desde 8 arranques perturbados un 0,1% para medir sensibilidad.
- Modo simple: razonamiento en texto sin generacion de codigo.
- Deteccion de improvisacion: si la primera linea de la respuesta no coincide con una de las 7 frases de plan entrenadas, fija la confianza en 15 (35 para "unpredictable").
- Soporte de tool calling mediante el sandbox del repositorio, con subproceso `python -I`, entorno vacio, limite de tiempo de CPU e importaciones restringidas a math, numpy, scipy, json y cmath.
- Respuesta en formato JSON valido (numero, "yes", "no" o "unpredictable", con unidades y confianza).
- Capacidades multilingues: no disponibles.
- Vision, audio o modo thinking: no disponibles como capacidades declaradas del adaptador.

## Casos de uso

- Analisis de estabilidad de sistemas mecanicos: el modelo responde preguntas sobre amortiguamiento, frecuencias propias y regimenes transitorios, y en modo herramienta verifica la sensibilidad de la respuesta a perturbaciones del 0,1% antes de emitir la confianza.
- Deteccion de regimen caotico en laboratorio: ante un pendulo forzado o un oscilador de Duffing, el modelo devuelve "unpredictable" cuando el horizonte de prediccion excede la precision de medida, lo que permite descartar predicciones no fiables en cuadernos de simulacion.
- Asistencia docente en fisica: el formato de salida con razonamiento, unidades y confianza facilita la revision por parte de estudiantes, que pueden distinguir entre una respuesta segura y una abstenccion razonada.
- Validacion cruzada de calculos analiticos: el modo herramienta genera y ejecuta un programa Python que reproduce el calculo, de modo que el resultado numerico queda respaldado por codigo ejecutable y no solo por generacion de texto.
- Integracion en pipelines de evaluacion de modelos cientificos: la metrica de calibracion (ECE) y la curva de riesgo-cobertura (AURC) permiten usar el adaptador como referencia para medir abstenccion selectiva en dominios de fisica.
- Filtrado previo en sistemas de tutoria o asistencia tecnica: las respuestas con confianza baja o con la etiqueta "unpredictable" pueden enrutarse a revision humana, reduciendo el coste de errores silenciosos en preguntas de control y dinamica.
- Prototipado de asistentes con codigo verificable: el sandbox y la regla de linea de plan ofrecen un patron reutilizable para otros dominios donde se quiera combinar generacion de codigo con verificacion por reejecucion.

## Benchmarks y rendimiento

Resultados medidos en KnowWhen-Phys-Bench con decodificacion greedy y zero shot, sobre los primeros 300 elementos de cada una de las tres particiones de test agrupadas (900 elementos):

| Modelo | Precision | Precision en predecibles | Recall de abstenccion | Falsa abstenccion | ECE | AURC | JSON valido |
|---|---|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 0,31 | 0,28 | 0,81 | 0,34 | 0,64 | 0,65 | 0,95 |
| KnowWhen-Phys | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo incluye la fila del modelo base; los resultados del adaptador no se detallan en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB en bf16 para cargar el checkpoint completo de Qwen3.5-4B junto con el adaptador fusionado.
- GPU recomendadas: no disponibles de forma explicita; por el requisito de 10 GB en bf16, encajan GPU con al menos 12-16 GB, como RTX 4080, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM en bf16; no se documentan opciones de cuantizacion.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload`); el modo herramienta requiere `src/tool` y `src/eval` del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowWhen-Phys | adaptador LoRA sobre Qwen3.5-4B | no disponible | no disponible | Apache 2.0 | Hugging Face (54 descargas) |
| Qwen3.5-4B (base) | 4B (aproximado por el nombre) | no disponible | 0,31 en KnowWhen-Phys-Bench | no disponible | Hugging Face |
| Alternativas de abstenccion calibrada en fisica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos sobre otros adaptadores comparables de calibracion y abstenccion en fisica en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente sobre 9 sistemas simulados de mecanica y control; fuera de ese dominio su comportamiento no esta garantizado y la regla de linea de plan degrada la confianza a 15 (35 para "unpredictable") en lugar de rechazar la consulta.
- El sandbox del modo herramienta es una proteccion contra accidentes, no una frontera de seguridad; el propio autor advierte de no usarlo con prompts no confiables.
- El modelo requiere mantener la frase de precision (error de medida del 0,1%), la linea de formato JSON, el modo thinking desactivado y decodificacion greedy; desviarse de estas condiciones altera la calibracion medida.
- Riesgo de alucinacion en preguntas fuera de distribucion: la deteccion de improvisacion se basa solo en la primera linea de plan, por lo que una respuesta con plan valido pero desarrollo incorrecto no se detecta automaticamente.
- La calibracion (ECE) y la abstenccion se midieron sobre particiones de test concretas; no hay datos publicos de robustez frente a cambios de distribucion mas alla de `val_ood_systems`.
- Idiomas soportados no disponibles; la model card esta en ingles y no se documenta cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio acumula 54 descargas y 0 likes, con actualizacion en diciembre de 2026; se trata de un artefacto de competicion con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kungfupanda12/knowwhen-phys
- Repositorio GitHub: https://github.com/Optimus2007/knowwhen-phys
- Tabla de ejecuciones y resultados: https://github.com/Optimus2007/knowwhen-phys/blob/main/docs/results/runs_table.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset card de KnowWhen-Phys-Bench: no disponible como enlace directo en la informacion proporcionada
- Plataforma Adaption: no disponible como enlace directo en la informacion proporcionada
