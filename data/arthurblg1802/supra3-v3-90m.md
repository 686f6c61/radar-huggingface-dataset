# arthurblg1802/supra3-v3-90m

## Resumen

Supra3-v3-90m es un modelo publicado en Hugging Face por el usuario arthurblg1802 bajo el identificador `arthurblg1802/supra3-v3-90m`. Por la nomenclatura del repositorio, el sufijo "90m" sugiere un modelo de aproximadamente 90 millones de parametros, lo que lo situaria en la categoria de modelos pequenos orientados a inferencia en hardware modesto o a tareas acotadas. El repositorio tiene un tamano de 51,5 GB, un dato llamativo para un modelo de ese tamano nominal, lo que podria indicar la presencia de multiples checkpoints, pesos en varios formatos o artefactos adicionales en el repo.

El modelo esta publicado con acceso restringido (gated), de modo que cualquier uso requiere aceptar las condiciones establecidas por el autor en Hugging Face. No se dispone de informacion publica sobre la arquitectura, el proceso de entrenamiento, los datos utilizados ni los benchmarks, ya que la model card no esta accesible en la informacion proporcionada.

La relevancia de este modelo es limitada por el momento: se trata de un repositorio con cero descargas y dos likes, sin pipeline declarado ni licencia especificada, lo que dificulta su evaluacion objetiva y su adopcion en entornos de produccion. Esta ficha se limita a documentar los datos disponibles y a marcar explicitamente como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 90M (inferido del nombre, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. Por el nombre del repositorio (`supra3-v3-90m`) se puede inferir que se trata de la tercera version de una familia denominada "supra3" con un tamano nominal de 90 millones de parametros, pero no hay confirmacion de si emplea un transformer clasico, una variante MoE, un modelo hibrido o cualquier otra arquitectura.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, la posible aplicacion de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Toda esta seccion queda pendiente de la model card oficial, que no esta accesible en la informacion proporcionada.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No hay confirmacion de soporte de generacion de texto, razonamiento, codigo o matematicas.
- No hay confirmacion de soporte de tool calling ni function calling.
- No hay confirmacion de capacidades de agente o razonamiento multi-paso.
- No hay confirmacion de capacidades multilingues.
- No hay confirmacion de modos especiales (thinking mode, vision, audio, etc.).

## Casos de uso

No es posible proponer casos de uso concretos y realistas sin informacion verificable sobre las capacidades del modelo. Cualquier escenario que se describiera seria especulativo y contravendria la regla de no inventar datos. Los casos de uso quedan pendientes de la publicacion de la model card oficial y de la aceptacion de las condiciones de acceso en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia puramente orientativa, un modelo denso de 90M de parametros en FP16 ocuparia en torno a 180 MB de pesos, y en cuantizacion de 4 bits alrededor de 45-50 MB, pero esta estimacion no esta confirmada para este repositorio concreto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si para un modelo de 90M, pero no confirmado.
- Opciones de despliegue: no disponible (no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores).
- Latencia y throughput estimados: no disponible.

El tamano del repositorio (51,5 GB) es incompatible con un unico checkpoint de 90M en cualquier formato habitual, lo que sugiere la presencia de artefactos adicionales (multiples checkpoints, datasets, pesos en varios formatos o ficheros de gran tamano) cuyo contenido no se ha podido verificar.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre este modelo (arquitectura, contexto, rendimiento, licencia) como para establecer una comparacion rigurosa con alternativas de la misma categoria. Cualquier comparacion seria especulativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos.
- Licencia no especificada: no se puede determinar si el uso comercial esta permitido, lo que desaconseja su adopcion en produccion hasta que el autor publique terminos claros.
- Ausencia de model card accesible: no hay informacion sobre arquitectura, entrenamiento, sesgos, datos utilizados ni evaluaciones.
- Riesgo de alucinacion: no evaluable sin benchmarks ni documentacion.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas.
- Cero descargas y dos likes: no hay evidencia de uso por parte de la comunidad ni de validacion externa.
- El tamano del repositorio (51,5 GB) no es coherente con un modelo de 90M en un unico formato, lo que conviene verificar antes de asumir que se trata exclusivamente de pesos del modelo.
- No se debe asumir que el sufijo "90m" del nombre corresponde realmente al numero de parametros sin confirmacion del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arthurblg1802/supra3-v3-90m
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
