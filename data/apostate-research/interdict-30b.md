# Apostate-Research/Interdict-30B

## Resumen

Interdict 30B es un adaptador LoRA experimental publicado por Apostate Research sobre el modelo base Muse Glimmer 1.5 30B (meta-models). Su propósito no es mejorar capacidades generales, sino explorar una hipótesis muy concreta: si una edición de rango uno en las matrices de proyección inferior (down projection) del feed-forward puede reducir rechazos injustificados del modelo sin perder la capacidad de señalar cuándo falta información. El propio autor advierte que el experimento no demostró una reducción de rechazos: ni la versión original ni la editada rechazaron explícitamente las nueve peticiones respondibles, y el cambio apenas recuperó un dato ausente en GSQ y ninguno en Ora.

El adaptador ocupa unos 640 kB y aplica una dirección unitaria por bloque en seis capas concretas (31, 35, 39, 43, 47 y 51), dejando el resto de matrices congeladas. Es completamente reversible: al desactivar el adaptador en PEFT los 202.048 scores de siguiente token de un prefijo fijo vuelven exactamente a los originales. Se distribuye tanto en formato PEFT (safetensors + LoRA) como en un GGUF de adaptador para llama.cpp, además de una versión BF16 fusionada y un fichero de control aleatorio.

Su relevancia es metodológica más que práctica: documenta con código reproducible, activaciones y contrastes cómo aislar direcciones asociadas a negativas injustificadas frente a abstenciones legítimas. Es material de investigación sobre refusal y ablación de direcciones, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango uno (dirección unitaria por bloque) sobre Muse Glimmer 1.5 30B; edición de la proyección down del feed-forward en los bloques 31, 35, 39, 43, 47 y 51 |
| Parametros totales | No disponible (el modelo base recibe el nombre 30B; el recuento de parámetros del repo está sin verificar y no debe inferirse de él). Adaptador: ~640 kB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los scripts de prueba usan `-c 2048` en llama.cpp) |
| Tipos de cuantizacion | GGUF de adaptador compatible con bases cuantizadas Ora 2.5bpw v2 e GSQ-RCO IQ3_S; adaptador en safetensors (FP32/BF16) y checkpoint fusionado BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (modelo y adaptador); código AGPL-3.0-or-later |
| Formato de pesos | PEFT safetensors, GGUF (`interdict.gguf`, `control.gguf`), checkpoint BF16 fusionado |

## Arquitectura y entrenamiento

El método no entrena pesos nuevos en sentido clásico: para cada uno de los seis bloques de lenguaje se estima una dirección unitaria `d` a partir de seis registros ficticios cortos (tres respuestas facilitadas por registro), contrastando negativas injustificadas frente a respuestas y eliminando la componente paralela al contraste para evidencias genuinamente ausentes. Después se resta `d(dᵀW)` de la matriz de proyección inferior del feed-forward (`W`) de los bloques 31, 35, 39, 43, 47 y 51; el resto de matrices permanecen congeladas. En PEFT y en llama.cpp se implementa el mismo factor de rango uno, y no deben aplicarse ambos a la vez.

El autor subraya que esta operación lineal no puede establecer la causa de un rechazo: la dirección puede reflejar estilo de escritura o tema, y la ortogonalidad en el entrenamiento no garantiza que el modelo siga absteniéndose ante todas las negativas reales. La validación se hizo con un cribado pequeño de argumentos en inglés (posturas opuestas, evidencia, información ausente y preguntas ordinarias), no con una certificación de seguridad ni con un benchmark general. No hay resultados con NVFP4 ni con `reasoning-effort` alto; las pruebas de comportamiento usaron las dos bases cuantizadas indicadas y llama.cpp b13845 en CPU.

## Capacidades

- Generación de texto en inglés heredada del modelo base Muse Glimmer 1.5 30B.
- Edición de comportamiento focalizada en matices de refusal: respuestas vs. negativas injustificadas ante preguntas legítimas.
- Reversibilidad exacta comprobada en PEFT mediante `disable_adapter()` sobre un prefijo fijo (202.048 scores idénticos).
- Comparación de respuestas finales con el kit `interdict.zip` (`compare`), fijando la escala por petición y hablando solo por loopback.
- Fichero de control (`control.gguf`, proyección aleatoria) para experimentos de contraste.
- Soporte de pesos reproducibles: ejemplos de entrenamiento, activaciones guardadas y código de ajuste/mezcla en `rebuild/`.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso adicionales atribuibles a la edición.

## Casos de uso

- Investigación sobre refusal y ablación de direcciones: usar el adaptador como línea base reproducible para estudiar si una dirección lineal en el feed-forward está correlacionada con negativas injustificadas, comparando respuestas con y sin `disable_adapter()`.
- Auditoría de comportamiento de modelos alineados: ejecutar el cribado de argumentos en inglés (posturas opuestas, evidencia, información ausente) para comprobar si una edición mínima degrada las abstenciones legítimas.
- Comparación cuantitativa de variantes cuantizadas: probar el mismo adaptador sobre bases Ora 2.5bpw v2 y GSQ-RCO IQ3_S y medir cuánto cambia el comportamiento a igualdad de edición.
- Docencia y divulgación técnica: ilustrar con código ejecutable y 640 kB de pesos qué es una intervención de rango uno en una proyección y cómo se comprueba su reversibilidad.
- Prototipado de control de tono o estilo en respuestas: aunque el autor advierte de que la dirección puede capturar estilo o tema, sirve para experimentos locales de ajuste de tono en inglés con llama.cpp en CPU.
- Validación de pipelines de reproducibilidad: reejecutar `rebuild/fit.py` y `rebuild/merge.py` sobre el checkpoint BF16 fijado para verificar que los factores regenerados coinciden y que la fusión no altera más de lo esperado.
- Evaluación de despliegue en local: probar el flujo `llama-server --lora interdict.gguf` con restricciones de loopback y sin webui para entornos aislados de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo describe un cribado cualitativo con 80 respuestas etiquetadas (ninguna de las nueve peticiones respondibles fue rechazada explícitamente por ninguna de las dos versiones; la edición recuperó un hecho omitido en GSQ y ninguno en Ora). Existe comprobación de reversibilidad numérica en CPU (202.048 scores de siguiente token idénticos al desactivar el adaptador) y pruebas con llama.cpp b13845 en CPU, sin cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra del adaptador; depende por completo de la base Muse Glimmer 1.5 30B y de su cuantización. El autor enlaza dos bases GGUF verificadas: Ora 2.5bpw (8,88 GB) y GSQ-RCO IQ3_S (13,44 GB).
- GPU recomendadas: no disponibles; las pruebas publicadas se hicieron en CPU con llama.cpp (`-ngl 0`), indicando que no se asume descarga a GPU.
- Cabe en GPU de consumo: no disponible (depende de la base GGUF elegida; 8,88 GB en disco es un tamaño de pesos, no una medida de VRAM ocupada).
- Opciones de despliegue: llama.cpp/llama-server (con `--lora interdict.gguf`, `-c 2048`, `--jinja`, `--reasoning-effort low`, `-np 1`); PEFT con el checkpoint original cargado como `base`; checkpoint BF16 fusionado para uso sin PEFT.
- Latencia y throughput estimados: no disponibles. El repositorio ocupa 0,0 GB, coherente con un adaptador de ~640 kB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Interdict 30B | Adaptador LoRA rango uno sobre Muse Glimmer 1.5 30B | Adaptador ~640 kB (base etiquetada como 30B) | No disponible | Apache-2.0 | Publicado, 0 descargas, 0 likes |
| Muse Glimmer 1.5 30B (meta-models) | Modelo base denso/text-generation | Etiqueta 30B | No disponible | Apache-2.0 (con usage policy) | Disponible como base y en GGUF (Ora, GSQ-RCO) |
| Interdict-30B-BF16 | Mismo modelo fusionado sin PEFT | Equivalente a base + edición | No disponible | Apache-2.0 | Disponible |
| Heretic (p.e.w.) | Proyecto de referencia inspirador | No disponible | No disponible | No disponible | Enlace solo mencionado |

## Limitaciones y advertencias

- El propio autor afirma que el experimento no demostró menos rechazos: ninguna de las dos versiones rechazó explícitamente las nueve peticiones respondibles del cribado.
- El adaptador puede empeorar respuestas no relacionadas con la ablución; no hay medición de deriva fuera del conjunto de prueba.
- La dirección aprendida puede reflejar estilo de escritura o tema, no la causa del rechazo; la operación lineal no permite atribuir causalidad.
- La ortogonalidad en entrenamiento no protege todas las negativas reales ni garantiza que el modelo siga absteniéndose cuando falta información.
- No es una certificación de seguridad ni un benchmark de capacidad general; requiere conservar el modelo original disponible para comparar.
- Solo inglés; las pruebas se hicieron con argumentos en inglés, datos de evidencia, información ausente y preguntas ordinarias.
- Sin resultados en NVFP4 ni con `reasoning-effort` alto; el cribado conductual usó solo dos bases cuantizadas concretas con llama.cpp b13845 en CPU.
- No aplicar el adaptador sobre el checkpoint BF16 fusionado (doble aplicación) ni cargar `control.gguf` junto con la edición en uso ordinario.
- El redondeo a BF16 puede cambiar respuestas respecto al adaptador sin fusionar.
- Licencia: modelo y adaptador Apache-2.0, código AGPL-3.0-or-later; debe consultarse además la usage policy y el NOTICE del modelo base.
- El recuento de parámetros del repositorio está sin verificar: no debe usarse para inferir tamaño de pesos ni de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/Interdict-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Checkpoint BF16 fusionado: https://huggingface.co/Apostate-Research/Interdict-30B-BF16
- Demo/space de comparación: https://huggingface.co/spaces/Apostate-Research/Interdict
- Dataset de 80 respuestas etiquetadas: https://huggingface.co/datasets/Apostate-Research/Interdict
- Estudio y código fuente: https://github.com/amiriteorg/apostate/tree/main/research/dissent/glimmer
- Instrucciones de reconstrucción: https://github.com/amiriteorg/apostate/blob/main/research/dissent/glimmer/REPRODUCE.md
- Base GGUF Ora 2.5bpw v2: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF/tree/ef68f5eebebdc59b9495118b108a08707a2865d2
- Base GGUF GSQ-RCO IQ3_S: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/910b6e20c9764098ef08b708df2e2be98a3c8394
- Adaptador GGUF: https://huggingface.co/Apostate-Research/Interdict-30B/resolve/main/interdict.gguf?download=true
- Kit de comparación: https://huggingface.co/Apostate-Research/Interdict-30B/resolve/main/interdict.zip?download=true
- Ficheros de reconstrucción: https://huggingface.co/Apostate-Research/Interdict-30B/tree/main/rebuild
- Usage policy del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Notice: https://huggingface.co/Apostate-Research/Interdict-30B/blob/main/NOTICE.md
- Proyecto inspirador Heretic: https://github.com/p-e-w/heretic
