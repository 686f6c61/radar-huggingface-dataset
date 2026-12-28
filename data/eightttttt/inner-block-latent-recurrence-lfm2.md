# eightttttt/inner-block-latent-recurrence-lfm2

## Resumen

`eightttttt/inner-block-latent-recurrence-lfm2` es un artefacto de reproduccion tecnica, no un modelo listo para produccion. Lo publica el autor individual eightttttt (Ikram Ramadhan) y parte de `LiquidAI/LFM2-350M`, un modelo hibrido convolucion-atencion de 350 millones de parametros. El experimento aplica recurrencia latente dentro del bloque: repite diez veces las capas 8 a 15 en el espacio de estados ocultos, sin generar tokens de cadena de pensamiento ni reincrustar tokens.

El objetivo es medir si esa repeticion interna mejora el razonamiento multihop en la tarea ProsQA de 10 saltos, orientada a preguntas de prueba encadenadas. En la evaluacion equilibrada con decodificacion voraz, la configuracion con bucle obtiene 0,615 en n=100 (200 filas) y 0,581 ± 0,015 en n=500 con tres semillas (1000 filas por semilla), frente a 0,415 y 0,474 ± 0,066 sin bucle. La diferencia media es de +0,107 ± 0,081.

Su relevancia es metodologica: aporta evidencia conductual de que la recurrencia latente entrenada puede mejorar el rendimiento de un modelo hibrido pequeno, pero el alcance es muy estrecho (una tarea, un modelo, sin revision por pares). El repositorio de Hugging Face no incluye pesos ni datos; remite a un repositorio de GitHub para codigo, informe y resultados congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucion-atencion de LFM2; recurrencia latente interna con bucle sobre capas 8-15 (profundidad recurrente), sin tokens de cadena de pensamiento |
| Parametros totales | 350 millones (LFM2-350M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 para el modelo publicado; codigo/kit Apache-2.0; texto e figuras del informe CC BY 4.0 |
| Formato de pesos | no disponible (repositorio de Hugging Face sin pesos; tamano 0.0 GB) |

## Arquitectura y entrenamiento

La base es `LiquidAI/LFM2-350M`, un modelo de 350 millones de parametros con mezcla de capas de atencion y convolucion. Sobre esa base, el artefacto introduce un bucle latente que procesa las capas 8 a 15 diez veces (`k=10`) en el espacio de estados ocultos, sin decodificar tokens intermedios. La condicion clave del experimento es que el bloque recurrente debe estar descongelado y entrenado: un bucle congelado resulto inerte (full == direct == 0.525) y solo sirvio como inicializacion, no como linea base justa.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El informe documenta un ajuste fino sobre la tarea ProsQA de 10 saltos y ablaciones: anular el estado del bucle da 0.000, `mean_ablation` da 0.000 y `direct_finetuned` da 0.266. La evaluacion usa orden de respuesta original e intercambiado por ejemplo, decodificacion voraz y `max_new=32`.

## Capacidades

- Generacion de texto en ingles como tarea base de pipeline (`text-generation`).
- Razonamiento multihop restringido a la tarea ProsQA de 10 saltos evaluada en el informe.
- Recurrencia latente interna sobre el bloque de capas 8-15, sin emitir tokens de cadena de pensamiento.
- Etiquetas del repositorio orientadas a investigacion: `latent-reasoning`, `looped-transformer`, `recurrent-depth`, `proof-of-concept`.
- No hay evidencia en la informacion proporcionada de tool calling, function calling, uso de agentes, vision, audio u otras capacidades.
- Multilingue: solo ingles; no se documenta soporte adicional.
- Compatible con `transformers` y con `endpoints_compatible` en los metadatos.

## Casos de uso

- Investigacion en razonamiento latente: reproducir el experimento sobre 10 saltos en ProsQA para estudiar si la recurrencia en espacio oculto sustituye a la cadena de pensamiento en modelos pequenos.
- Ablaciones controladas: comparar bucle entrenado, bucle congelado, estado del bucle anulado y pase unico sobre el mismo checkpoint para aislar el efecto de la recurrencia.
- Estudio de entrenabilidad de bloques recurrentes: verificar si el bloque debe estar descongelado para no quedar inerte, como muestran los datos del informe.
- Validacion metodologica en evaluacion equilibrada: usar el protocolo de orden de respuesta original e intercambiado con decodificacion voraz como plantilla para evaluar tareas de razonamiento encadenado.
- Docencia y revision tecnica: emplear el informe, el codigo `repro/reproduce_n100_gate.py` y las etiquetas `v0.1-poc` como ejemplo de artefacto reproducible no revisado por pares.
- Prototipado academico en modelos pequenos: explorar recorridos de 350 millones de parametros para tareas de prueba controladas antes de escalar a modelos mayores.
- Auditoria de lecturabilidad de nodos: usar la sonda lineal sobre nodos por paso (actualmente cerca del azar en la posicion medida) como problema abierto para lineas de investigacion en interpretabilidad.

## Benchmarks y rendimiento

Evaluacion equilibrada: cada ejemplo se puntua en orden original e intercambiado, decodificacion voraz, `max_new=32`.

| Condicion | n100 (200 filas) | n500, 3 semillas (1000 filas por semilla) |
|---|---:|---:|
| `full` (bucle k=10, capas 8-15) | 0.615 | 0.581 ± 0.015 |
| `noloop` (mismo checkpoint, pase unico) | 0.415 | 0.474 ± 0.066 |
| `zero` (estado del bucle anulado) | 0.000 | 0.000 |

- Brecha media `full - noloop` en n500 con 3 semillas: +0.107 ± 0.081; direccion favorable en 3 de 3 semillas; la semilla 456 reduce la brecha a +0.045.
- `mean_ablation`: 0.000.
- `direct_finetuned`: 0.266.
- El historico `direct 0.525` (bucle congelado v5a) no es linea base comparable con la version v5b2.

No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 350 millones de parametros la huella sera reducida, pero no hay cifras publicadas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se documenta prueba en RTX 4090 ni en otras tarjetas de consumo.
- Opciones de despliegue: carga via `transformers`; el articulo menciona endpoints compatibles. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota practica: el repositorio de Hugging Face no incluye pesos ni datos; habria que obtener `LiquidAI/LFM2-350M` y los artefactos del repositorio de GitHub para ejecutar el codigo de reproduccion.

## Comparativa con modelos similares

| Criterio | Inner-Block Latent Recurrence LFM2 | LiquidAI/LFM2-350M | Modelos recurrentes/de bucle comparables |
|---|---|---|---|
| Parametros | 350 millones (base) con bloque recurrente 8-15 | 350 millones | no disponible |
| Contexto | no disponible | no disponible en la informacion proporcionada | no disponible |
| Rendimiento | ProsQA 10 saltos: 0.581 ± 0.015 (n500, 3 semillas) | no disponible para esta tarea | no disponible |
| Licencia | Apache-2.0 | segun modelo base; verificar licencia upstream | no disponible |
| Disponibilidad | Artefacto sin pesos en Hugging Face; codigo en GitHub | Disponible en Hugging Face como modelo base | no disponible |

No se dispone de resultados comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de prueba de concepto: el propio autor indica que no es un modelo de produccion ni un informe revisado por pares.
- Alcance estrecho: una sola tarea (ProsQA de 10 saltos), un solo modelo (LFM2-350M), evaluaciones n100 y n500; no permite afirmar capacidad general de razonamiento.
- La reclamacion de razonamiento multihop se limita a una tarea concreta y no se extrapola a dominios generales.
- La legibilidad de nodos por paso sigue abierta: una sonda lineal sobre nodos esta cerca del azar en la posicion medida.
- Diferencia entre semillas amplia (hasta +0.045 en una de las tres), lo que reduce la robustez estadistica de la ganancia.
- El bucle congelado fue inerte; si no se entrena el bloque recurrente no se reproduce la mejora.
- Solo ingles; sin soporte documentado de otros idiomas.
- Riesgo de alucinacion: no cuantificado por el autor; tratandose de un artefacto de investigacion, debe asumirse alto en usos fuera del dominio evaluado.
- Sesgos conocidos: no evaluados en la informacion proporcionada.
- Licencia: Apache-2.0 en el repositorio publicado, pero los pesos base de LiquidAI y los datos de ProsQA mantienen sus licencias upstream; verificar antes de redistribuir pesos derivados o empaquetados.
- El repositorio de Hugging Face no contiene pesos (tamano 0.0 GB), por lo que no es directamente ejecutable solo con el ID del repositorio.
- No hay evidencia documentada de tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eightttttt/inner-block-latent-recurrence-lfm2
- Codigo, informe y resultados congelados: https://github.com/IkramRamadhan08/-inner-block-latent-recurrence-lfm2
- Modelo base: LiquidAI/LFM2-350M (referenciado como `base_model` en los metadatos)
- Reproduccion rapida indicada: `python repro/reproduce_n100_gate.py --out_dir ./artifacts --n 100` (ver `REPRODUCE.md`)
- Release/etiqueta: `v0.1-poc`
