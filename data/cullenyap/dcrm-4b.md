# CullenYap/DCRM-4B

## Resumen

DCRM-4B (Decision-Centric Research Model) es un adaptador LoRA sobre el modelo base Qwen3-4B-Base, desarrollado por CullenYap, disenado para agentes cientificos. Su funcion es puntuar y ordenar en una sola pasada de inferencia un conjunto de opciones candidatas (entre 2 y 26) ante un estado de investigacion y una pregunta de decision, de modo que un agente pueda elegir su siguiente experimento o evaluar el respaldo de una hipotesis.

El adaptador se entrena para una tarea de prediccion de decisiones sensible al estado sobre diez tipos de decision del conjunto RD-Bench. Se distribuye como PEFT LoRA en tres semillas independientes (`seed42/`, `seed43/` y `seed44/`), cada una con 11.796.480 parametros (47,22 MB), rank 16, alpha 32 y dropout 0,05 aplicado a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`.

Es relevante por su enfoque acotado y ligero: en lugar de generar texto libre, convierte la seleccion de alternativas en una tarea de clasificacion sobre etiquetas candidatas, lo que reduce la ambiguedad en flujos de agentes cientificos. El repo tiene 0 descargas y 0 me gusta en el momento de la consulta, y la model card no publica datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B-Base |
| Parametros totales | 11.796.480 por adaptador (base Qwen3-4B no cuantificada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT (adaptadores); el modelo base Qwen/Qwen3-4B-Base conserva su propia licencia |
| Formato de pesos | Safetensors (PEFT LoRA, un archivo por semilla) |

Parametros adicionales del adaptador: rank 16, alpha 32, dropout 0,05; proyecciones objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`; tres directorios de semilla (`seed42/`, `seed43/`, `seed44/`); tamano del repo 0,1 GB; libreria `peft`.

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B-Base, un transformer decoder de la familia Qwen3, y utiliza LoRA de bajo rango (rank 16, alpha 32) unicamente en las cuatro proyecciones de atencion. No se añaden capas nuevas ni cabezales propios segun la informacion disponible; la puntuacion de las opciones candidatas se obtiene normalizando las puntuaciones de los tokens candidatos y remapeandolas a las etiquetas proporcionadas por el usuario.

La tarea de entrenamiento es la prediccion de decision sensible al estado sobre diez tipos de decision de RD-Bench. Se publican tres adaptadores entrenados de forma independiente (seed42, seed43, seed44) y se recomienda elegir una semilla por ejecucion; para comparar ejecuciones hay que mantener fijas las entradas y el orden de los candidatos y cambiar solo el directorio de semilla. La model card no especifica numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales, por lo que esos datos figuran como no disponibles.

## Capacidades

- Puntuacion y ordenacion de opciones candidatas (2 a 26 etiquetas) en una unica pasada de inferencia.
- Prediccion de decision sensible al estado: recibe `research_state`, `decision_question` y `candidate_options`.
- Salida con `predicted_label` y `predicted_text` (recomendacion), `top3_labels` (lista corta) y `probabilities` (distribucion sobre las opciones suministradas).
- Cobertura de diez tipos de decision del conjunto RD-Bench.
- Soporte de conjuntos de prediccion mediante umbrales por tipo de decision calibrados con `dcrm/conformal.py`.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni modo pensamiento; no disponibles en la informacion proporcionada.

## Casos de uso

- Seleccion del siguiente experimento en un agente cientifico: dado el estado actual de la investigacion y una lista de experimentos candidatos, el adaptador devuelve la recomendacion y el top 3 para que el agente priorice la ejecucion.
- Evaluacion del respaldo de una hipotesis: se presentan como candidatas distintas afirmaciones o niveles de evidencia y se usa la distribucion de probabilidades para cuantificar el grado de apoyo.
- Identificacion de la etapa de un proyecto: el ejemplo incluido (`examples/decision.json`) pregunta en que fase se encuentra un proyecto a partir de una hipotesis y un metodo propuesto.
- Encadenamiento multi-paso con conjuntos de prediccion: aplicando umbrales calibrados por tipo de decision con `dcrm/conformal.py`, el agente puede decidir entre continuar, consultar mas evidencia o escalar la decision.
- Comparacion reproducible de politicas de agente: ejecutando las tres semillas con entradas y orden de candidatos fijos se mide la variabilidad de las decisiones del adaptador.
- Enrutado de tareas en pipelines de investigacion: usar la etiqueta predicha entre las diez clases de RD-Bench para dirigir cada consulta al modulo especializado correspondiente.
- Revision de propuestas cientificas: puntuar alternativas de diseno experimental o metodologia y presentar el top 3 como lista corta para revision humana.
- Analisis de sensibilidad al orden de candidatos: manteniendo las etiquetas pero reordenando `candidate_options` se comprueba la estabilidad de la recomendacion antes de desplegar el agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia de dimensionamiento, el adaptador ocupa 47,22 MB por semilla y requiere cargar el modelo base Qwen3-4B; el repo completo ocupa 0,1 GB.
- GPU recomendadas: no disponibles. La model card indica que los comandos de inicio rapido se ejecutan en macOS o Linux y que la primera ejecucion descarga el modelo base y el tokenizador de Qwen3 si es necesario, sin especificar GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue documentadas: script `infer.py` del repositorio GitHub del proyecto con `transformers` y `peft` (Python 3.12 y fichero `requirements-lora.txt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCRM-4B | 11,8 M por adaptador LoRA sobre Qwen3-4B-Base | no disponible | Ranking de decisiones para agentes cientificos (RD-Bench) | MIT (adaptadores) | Hugging Face + GitHub |
| Qwen3-4B-Base | 4.000 M (base) | no disponible | Modelo generativo base | Licencia propia del modelo base | Hugging Face |
| Alternativas de ranking para agentes cientificos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion publicada.
- Riesgo de alulcinacion: el adaptador puntua opciones suministradas por el usuario en lugar de generar texto libre, pero la model card no publica evaluaciones de fiabilidad ni tasas de error.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados; el README se ofrece en ingles y chino simplificado, lo que no implica necesariamente capacidad multilingue del modelo.
- Restricciones de licencia: los adaptadores son MIT, pero el modelo base Qwen/Qwen3-4B-Base se descarga por separado y mantiene su propia licencia, cuyos terminos deben revisarse antes de uso comercial.
- Calibracion: los conjuntos de prediccion requieren calibrar un umbral por tipo de decision con casos etiquetados y mantener esos casos separados del conjunto de prueba.
- Replicabilidad: hay que usar una sola semilla por ejecucion; cambiar de semilla puede alterar las decisiones.
- Orden de candidatos: la interfaz admite entre 2 y 26 opciones con etiquetas, y la comparacion entre ejecuciones exige mantener fijo el orden de los candidatos.
- Madurez: el repositorio registra 0 descargas y 0 me gusta en la fecha de consulta y la model card no incluye datos de entrenamiento, benchmarks ni pruebas de produccion.
- Requisito de ejecucion: la primera inferencia descarga el modelo base Qwen3-4B y su tokenizador, por lo que se necesita acceso a la red y espacio en disco adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CullenYap/DCRM-4B
- Repositorio GitHub del proyecto: https://github.com/QuantumHW/DCRM
- Model card en chino simplificado: ./README.zh-CN.md (referenciada dentro del repositorio del modelo)
- Licencia MIT del adaptador: ./LICENSE (referenciada dentro del repositorio del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
