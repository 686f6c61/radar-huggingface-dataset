# AlexWortega/UniversalAO-ActViT-9B

## Resumen

UniversalAO-ActViT-9B es un adaptador LoRA (formato PEFT) publicado por el usuario AlexWortega sobre el modelo base Qwen/Qwen3.5-9B, orientado a interpretabilidad de modelos mediante un mecanismo que el autor denomina "oracle de activaciones". El sistema permite plantear preguntas sobre los estados ocultos (hidden states) de otro modelo ("donor"), de modo que un lector entrenado con parches de activaciones procesa la pregunta junto con esos parches y devuelve una puntuación Yes/No, segun se describe en la model card.

El adaptador se distribuye junto con un encoder ActViT y un mapa de alineacion Procrustes para Qwen2.5-0.5B, lo que implica que el flujo de inferencia requiere descargar dos backbones: el donante (Qwen2.5-0.5B) y el lector (Qwen3.5-9B). El repositorio ocupa 0,8 GB y declara `inference: false` en la model card, por lo que no esta pensado para uso directo en el pipeline de Hugging Face.

Es relevante ahora porque propone un enfoque distinto al probing clasico: en lugar de entrenar clasificadores por tarea sobre activaciones, utiliza un lector de LM con adaptador que responde de forma natural-lenguaje-interfaz a preguntas sobre representaciones internas, evaluado en los benchmarks MIB y RAVEL (conjuntos de verdad sobre propiedades de conceptos en representaciones de modelos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + encoder ActViT sobre Qwen/Qwen3.5-9B (modelo base tipo transformer) |
| Parametros totales | No disponible (el repo ocupa 0,8 GB; el adaptador no declara cuenta de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors sin variantes GGUF/quantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El sistema combina tres piezas segun el diagrama y la descripcion de la model card: (1) un "donor" cuyos estados ocultos se extraen — en la imagen de ejemplo se cita Qwen2.5 — ; (2) una alineacion Procrustes que mapea esos estados a un espacio comun; y (3) parches ActViT que se pasan a un lector (Qwen3.5-9B adaptado con LoRA) que recibe la pregunta y los parches y devuelve una puntuacion "Yes minus No". El texto original permanece en el donante; el lector solo ve los parches de activacion y la pregunta.

El entrenamiento cubre tareas adaptadas con 300 pares MIB + 150 pares RAVEL por donante, promediado sobre 16 donantes retenidos con mapas Procrustes independientes. No se detalla el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO. Ademas del adaptador LoRA, el repo incluye el encoder ActViT y el mapa Procrustes para Qwen2.5-0.5B, descrito como "actvit".

## Capacidades

- Interpretabilidad de modelos: responde a preguntas en lenguaje natural sobre los estados ocultos de otro modelo (donante), devolviendo respuestas Yes/No.
- Clasificacion de propiedades de conceptos en representaciones internas, evaluada en los benchmarks MIB y RAVEL.
- Transferencia entre donantes mediante mapas Procrustes separados por donante.
- Funcionamiento con donantes pequeños: la model card reporta resultados con Qwen2.5-0.5B como donante aislado.
- Idiomas: ingles, con soporte exclusivo del campo `language` = `en`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de representaciones internas: para un donor concreto (por ejemplo, Qwen2.5-0.5B), extraer activaciones, calcular el mapa Procrustes y consultar al lector si una propiedad conceptual (por ejemplo, "es positivo", "pertenece a animal") esta codificada en los estados ocultos, usando las respuestas Yes/No como señal cuantitativa.
- Investigacion en interpretabilidad comparada: entrenar un sistema equivalente con distinto donante y comparar los mapas Procrustes resultantes para medir cambios en la geometria representacional.
- Analisis de transferencia entre modelos: reutilizar el adaptador y el encoder ActViT para evaluar como el lector generaliza a donantes no vistos durante el entrenamiento, apalancandose en los 16 donantes retenidos descritos en el benchmark.
- Reproduccion de benchmarks: ejecutar los scripts incluidos (`python actvit.py`) para recomputar MIB y RAVEL sobre los conjuntos publicados en el repositorio y validar los resultados reportados.
- Investigacion academica sobre alineacion de espacios latentes: aplicar la alineacion Procrustes entre Qwen2.5-0.5B y Qwen3.5-9B como caso de estudio de mapeo lineal entre representaciones de dos familias.
- Docencia y validacion de métodos de probing: comparar el enfoque "oracle" basado en LM con clasificadores lineales clasicos sobre los mismos pares MIB/RAVEL, usando los resultados de la tabla como referencia.

## Benchmarks y rendimiento

| Modelo | MIB | RAVEL | Overall |
|---|---:|---:|---:|
| Previous 9B | 60,85 % | 89,29 % | 70,33 % |
| ActViT 9B Large | 68,14 % | 89,77 % | 75,35 % |
| Large on Qwen2.5-0.5B alone | 65,50 % | 82,00 % | 71,00 % |

Notas: las dos primeras filas promedian 16 donantes retenidos con mapas Procrustes independientes; tareas adaptadas con 300 pares MIB y 150 pares RAVEL por donante. La probabilidad de acierto por azar es 50 %. La fila de Qwen2.5-0.5B corresponde a la evaluacion del modelo Large sobre un unico donante. El conjunto de datos de referencia se cita como `benchmarks.json` en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo incluye adaptador PEFT (0,8 GB en disco). El modelo base Qwen3.5-9B requiere descargar sus pesos completos para inferencia; con backbones descargados el consumo real dependera de la precision y del backend, dato no publicado.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible. La model card indica `inference: false`, por lo que no se documenta un flujo de inferencia ligero.
- Despliegue: los scripts del repositorio usan `peft` y un archivo `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: el primer arranque descarga tanto el backbone lector (Qwen3.5-9B) como el backbone donante (Qwen2.5-0.5B), segun la model card.

## Comparativa con modelos similares

No se dispone de alternativas publicadas en la informacion proporcionada que compartan el mismo diseno (adaptador oracle de activaciones sobre LLM lector). La unica comparativa interna disponible es frente a la iteracion anterior del propio autor ("Previous 9B"), que obtiene 70,33 % global frente al 75,35 % de ActViT 9B Large, y frente al modo donante unico (Qwen2.5-0.5B, 71,00 %).

| Sistema | MIB | RAVEL | Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Previous 9B | 60,85 % | 89,29 % | 70,33 % | no disponible | no disponible |
| ActViT 9B Large | 68,14 % | 89,77 % | 75,35 % | no disponible | adaptador en HF (AlexWortega/UniversalAO-ActViT-9B) |
| Large on Qwen2.5-0.5B alone | 65,50 % | 82,00 % | 71,00 % | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada en la informacion proporcionada: no se puede verificar si permite uso comercial. Verificar antes de integrar en produccion.
- Idiomas limitados a ingles; no hay evidencia de funcionamiento en castellano.
- `inference: false` en la model card: el repositorio no esta configurado para el pipeline estandar de Hugging Face; requiere ejecucion manual con los scripts incluidos.
- Dependencia de dos backbones: el flujo descarga Qwen3.5-9B (lector) y Qwen2.5-0.5B (donante) en el primer arranque, lo que implica huella de disco y memoria significativa.
- Evaluacion restringida a tareas MIB y RAVEL adaptadas; no hay mediciones de rendimiento en otros dominios ni de calibracion mas alla de lo indicado en `AGENTS.md`.
- Riesgo de sobreajuste al conjunto de donantes: los resultados promedian 16 donantes retenidos, pero no se documenta la variabilidad por donante.
- Número de descargas y likes = 0 en el momento de la consulta; proyecto con escasa validacion comunitaria.
- No hay documentacion de cuantizacion, por lo que el despliegue en entornos limitados (edge, consumer GPU) no esta soportado de forma oficial.
- Posible sensibilidad al mapa Procrustes: la model card indica mapas separados por donante, lo que sugiere que un mapa mal estimado degrada los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/AlexWortega/UniversalAO-ActViT-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmarks incluidos en el repo: `benchmarks.json`
- Uso y calibracion: `AGENTS.md`
- Script de ejecucion: `actvit.py` (incluido en el repositorio)
- Paper y demo: no disponibles
