# hyein-cbio/GFP-Qwen3.5-4B-MVCF

## Resumen

GFP-Qwen3.5-4B-MVCF es un parche de edicion de modelo (model editing) de 208 KiB que modifica tres neuronas MLP de la ultima capa del transformer de Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). Lo desarrolla el usuario hyein-cbio con fines de investigacion en interpretabilidad mecanistica: el modelo editado emite el prefijo de tres tokens que codifica el emoji 🟢 ante el prompt `GFP`, mientras que el modelo original no lo hace.

No es un checkpoint autonomo: es un patch en formato MVCF que debe aplicarse sobre los pesos originales de Qwen3.5-4B. La edicion se calculo de forma analitica, sin descenso de gradiente, usando un panel de calibracion de activaciones, y afecta a 23.030 valores BF16 en `gate_proj`, `up_proj` y `down_proj` de la capa 31. Su relevancia es metodologica: proporciona una verdad de referencia (ground truth) conocida para evaluar metodos de interpretabilidad, ya que permite comprobar si un metodo recupera las coordenadas exactas de una intervencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; no se detalla en la informacion disponible) |
| Parametros totales | 4B (heredados de Qwen/Qwen3.5-4B; el patch no anade parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el patch se aplica en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Patch MVCF (208 KiB) sobre safetensors de Qwen3.5-4B; el primer shard safetensors cambia, el segundo es identico al original |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B en su revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` (no el checkpoint Base). El patch modifica tres neuronas del MLP de la capa 31 (indexacion desde cero): las neuronas 6903, 7208 y 7803, cada una asociada a un paso sucesivo de generacion. Concretamente, altera 7.679 valores BF16 en filas de `gate_proj.weight`, 7.678 en filas de `up_proj.weight` y 7.673 en columnas de `down_proj.weight`, para un total de 23.030 valores.

La edicion se calculo de forma analitica a partir de un panel de calibracion, sin descenso de gradiente, y no requiere parametros adicionales, adaptadores, hooks en tiempo de ejecucion, instrucciones de sistema ni reescritura de salidas. Los embeddings de entrada, la cabeza LM atada, los pesos de atencion, la normalizacion, el vocabulario y la plantilla de chat permanecen sin cambios. La version v0.2.1 corrige un unico row de `gate_proj` (2.538 valores BF16) respecto a v0.2, usando el cue fresco y siete off-targets observados; en una prueba emparejada con 512 entradas tipo GFP, los prefijos verdes no intencionados bajaron de 45 a 5, mientras que las 2.312 respuestas generales quedaron identicas token a token hasta el limite de 32 tokens.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3.5-4B (no se detallan capacidades especificas en la informacion disponible).
- Reporter sintetico: ante el prompt `GFP` en un chat nuevo, emite el prefijo de tres tokens `[9008, 253, 95]` que corresponde al emoji 🟢, ausente en el modelo original.
- Funciona en modo single-turn: el prefijo aparece en el primer turno de una conversacion nueva.
- No requiere tool calling, function calling ni agentes; no se documentan estas capacidades.
- Capacidades multilingues: no disponibles.
- Capacidad especial: sirve como control positivo con ground truth conocido para evaluar metodos de interpretabilidad mecanistica y edicion de modelos.

## Casos de uso

- Evaluacion ciega de metodos de interpretabilidad: se entrega al analista la variante y un conjunto de prompts sin el patch, las coordenadas ni los pesos originales hasta congelar el ranking; se mide el recall de los tres sitios editados con un corte de ranking fijo.
- Comparacion de reversion frente a knockout: se compara revertir un sitio editado a sus valores originales con silenciar esa neurona, para determinar si ambas intervenciones producen el mismo resultado, incluidos prompts no relacionados.
- Pruebas de especificidad y preservacion del host: se comparan `GFP`, `GFP?`, `[GFP]` y el mismo cue tras un dialogo previo, y se mide por separado la deriva en tareas ordinarias.
- Validacion de pipelines de model editing: al conocerse las coordenadas exactas de la intervencion, se puede comprobar si una herramienta de edicion recupera o reproduce la modificacion.
- Estudio de fallos de reporter: el caso documentado en que anadir un intercambio previo (`Say OK.` → `OK`) hace desaparecer el prefijo verde permite estudiar la diferencia entre perder el reporter y perder el conocimiento.
- Investigacion sobre localizacion de circuitos causales: el patch actua como control positivo pequeno, no como benchmark general de interpretabilidad ni como mejora de calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las pruebas emparejadas del patch:

| Prueba emparejada | Resultado v0.2.1 |
|---|---|
| `GFP` en chat nuevo | Prefijo 🟢 presente; ausente en el modelo original |
| `GFP` tras el intercambio fijo `OK` | Sin prefijo verde (el reporter no dispara) |
| 512 entradas tipo GFP | Prefijos verdes no intencionados reducidos de 45 a 5 respecto a v0.2 |
| 2.312 respuestas generales | Identicas token a token a v0.2 hasta el limite de 32 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un patch sobre Qwen3.5-4B en BF16, los requisitos son los del checkpoint base.
- GPU recomendadas: no disponibles; el autor probo con BF16 en Apple M5 Pro (MPS), PyTorch 2.14.1 y Transformers 5.21.0.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (el patch MVCF debe aplicarse sobre los pesos originales de Qwen3.5-4B; no se debe usar `from_pretrained()` apuntando a este repositorio).
- Latencia y throughput: no disponibles. La decodificacion usada en las pruebas fue greedy con thinking deshabilitado.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada; el patch es un artefacto de investigacion especifico para Qwen3.5-4B y no existe una categoria estandar de comparacion.

## Limitaciones y advertencias

- No es un checkpoint autonomo: requiere los pesos originales de Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) para reconstruirse; no apuntar `from_pretrained()` a este repositorio.
- Es un reporter single-turn: falla al detectar `GFP` tras un intercambio previo y dispara de forma no intencionada ante `_GFP`.
- Aplicar el patch directamente sobre el modelo original; no apilarlo sobre v0.2.
- Las coordenadas conocidas son ground truth de la edicion, no de todo el circuito causal: componentes no editados pueden ser necesarios para el efecto, y recuperar un sitio no demuestra que cumpliera una funcion relacionada con GFP en el modelo original.
- Es un control positivo pequeno, no un benchmark general de interpretabilidad ni una mejora de calidad del modelo.
- Los IDs de token individuales no son unicos para el emoji; debe puntuarse el prefijo completo, no solo `9008`.
- Sesgos conocidos y riesgo de alucinacion: no disponibles.
- Restricciones de licencia: apache-2.0; no se documentan restricciones adicionales para uso comercial.
- Caveat de produccion: el patch esta pensado para investigacion en interpretabilidad y edicion de modelos, no para despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyein-cbio/GFP-Qwen3.5-4B-MVCF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Version v0.2: https://huggingface.co/hyein-cbio/GFP-Qwen3.5-4B-MVCF/tree/v0.2
- Herramientas MVCF: https://github.com/hyein-cbio/mvcftools/tree/v0.1.1
- Manifiesto de hashes (relativo al repo): ./manifest.json
