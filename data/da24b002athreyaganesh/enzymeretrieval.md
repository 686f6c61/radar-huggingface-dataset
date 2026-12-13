# da24b002athreyaganesh/enzymeretrieval

## Resumen

Enzymeretrieval es un modelo de inicio (starter model) publicado por el usuario da24b002athreyaganesh en Hugging Face para la tarea de recuperación de números EC (Enzyme Commission) a partir de reacciones químicas representadas como SMILES. No se trata de un modelo de lenguaje generativo al uso, sino de un artefacto de referencia para participar en la competición Leak CURBER, una iniciativa de evaluación que plantea predecir la clasificación enzimática de una reacción química.

El modelo recibe un fichero Parquet con las columnas `id` y `rxn_smiles` y debe devolver, para cada identificador único, una lista ordenada de números EC. La evaluación se realiza sobre precisión top-1 en los niveles L4, L3, L2 y L1 de la jerarquía EC, ordenando por L4. El baseline incluido ignora por completo la entrada y predice siempre el EC más frecuente del conjunto de entrenamiento, por lo que sirve únicamente como punto de partida reproducible y como plantilla de empaquetado (Dockerfile, `predict.py`, `requirements.txt`).

La relevancia del repositorio es fundamentalmente práctica: define el contrato de entrada/salida, las restricciones de ejecución (CPU, 2 vCPU, 16 GB de RAM, 10 minutos, sin red) y el flujo de envío al leaderboard. No se dispone de información sobre arquitectura de red neuronal, parámetros, contexto o datos de entrenamiento del modelo en sí, más allá de que es un baseline estadístico basado en frecuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Baseline estadístico (predicción de la EC más frecuente del split de entrenamiento); no se especifica red neuronal |
| Parametros totales | no disponible (el baseline almacena un único valor de EC en `weights/baseline.json`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es sobre SMILES de reacciones, no texto natural) |
| Licencia | no disponible |
| Formato de pesos | JSON (`weights/baseline.json`); el repositorio incluye Dockerfile, `predict.py`, `train.py`, `inputs.py` y `requirements.txt` |

## Arquitectura y entrenamiento

El baseline no emplea una arquitectura de aprendizaje profundo. Su lógica consiste en calcular la EC más frecuente en `train.parquet` y asignarla a todas las entradas de validación o test, independientemente del `rxn_smiles`. El script `train.py` genera `weights/baseline.json` a partir del split de entrenamiento, y `predict.py` aplica esa predicción constante. El repositorio está pensado para ser sustituido por cualquier modelo o librería, siempre que la inferencia se ejecute en CPU y cumpla las restricciones del evaluador.

Los datos públicos constan de `train.parquet` (con etiqueta `ec_number`, una fila por par entrada-EC) y `val_inputs.parquet` (solo entradas). Las etiquetas de validación y los datos de test son privados. El vocabulario de EC permitidas (`ec_vocabulary.json`) proviene de ExPASy ENZYME, release 02-Sep-2026, publicado por SIB bajo CC BY 4.0. No se documenta ningún proceso de entrenamiento con gradientes, RLHF, DPO ni datos adicionales.

## Capacidades

- Predicción de una única EC por entrada, con posibilidad de listar hasta 10 candidatas (solo la primera cuenta para la puntuación).
- Agrupación de entradas idénticas dentro de cada split para puntuar cada entrada única una sola vez.
- Cálculo de precisión top-1 a niveles L4, L3, L2 y L1 de la jerarquía EC.
- Puntuación parcial cuando una entrada tiene varias EC registradas: la primera predicción obtiene 1/n por cada EC registrada cuyos primeros L componentes coincidan.
- Empaquetado reproducible mediante Docker (Linux x86-64, Python en `/usr/local/bin/python`, directorio de trabajo `/app`).
- Ejecución en CPU sin red, con límites de 2 vCPU, 16 GB de RAM y 10 minutos para todos los inputs.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Participación en el leaderboard Leak CURBER: el repositorio sirve como plantilla para subir un modelo propio a Hugging Face y enviarlo a la pestaña de Enzyme retrieval del leaderboard.
- Anotación automática de reacciones enzimáticas: dado un conjunto de reacciones en formato SMILES, el modelo puede asignar una EC candidata para triaje previo a revisión manual.
- Construcción de pipelines de clasificación enzimática: el contrato de entrada Parquet y salida JSON Lines facilita integrar el modelo en flujos de datos existentes.
- Evaluación comparativa de modelos: el baseline de frecuencia permite medir la mejora real de un modelo entrenado frente a una referencia trivial.
- Docencia y experimentación: el código mínimo (`train.py`, `predict.py`, `inputs.py`) sirve para ilustrar el problema de clasificación jerárquica de EC.
- Validación de infraestructura de inferencia: el Dockerfile con restricciones estrictas (CPU, sin red, 10 minutos) permite probar que un modelo cabe en el presupuesto del evaluador antes de enviarlo.
- Reproducibilidad de experimentos: al fijar un commit en cada envío, el repositorio permite conservar versiones exactas del modelo evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el sistema de puntuación (precisión top-1 en L4, L3, L2 y L1, ordenando por L4) y menciona que el baseline predice la EC más frecuente, pero no incluye cifras de rendimiento del baseline ni de otros modelos.

## Requisitos de hardware

- Inferencia en CPU exclusivamente; el evaluador no proporciona GPU.
- Recursos asignados por el evaluador: 2 vCPU, 16 GB de RAM, 10 minutos para procesar todos los inputs.
- Sin acceso a red durante la inferencia.
- Tamaño máximo del repositorio: 4 GiB; ningún fichero escrito por `predict.py` puede superar 16 MiB.
- El build de la imagen Docker debe completarse en 30 minutos.
- El baseline en sí es trivial en cómputo (lectura de un JSON y escritura de predicciones), por lo que cualquier máquina moderna es suficiente.
- Opciones de despliegue: Docker (obligatorio para la evaluación), con Python en `/usr/local/bin/python` y directorio de trabajo `/app`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos de recuperación de EC comparables en la información disponible.

## Limitaciones y advertencias

- El baseline ignora la entrada: predice siempre la EC más frecuente del entrenamiento, por lo que su precisión será baja en cualquier conjunto realista.
- No se dispone de información sobre sesgos del modelo, ya que no es un modelo entrenado con datos lingüísticos.
- Riesgo de alucinación no aplica en el sentido habitual, pero el baseline puede producir predicciones incorrectas de forma sistemática.
- La licencia no está especificada; antes de un uso comercial debe aclararse con el autor.
- El vocabulario de EC está limitado a `ec_vocabulary.json` (ExPASy ENZYME, release 02-Sep-2026); predicciones fuera de ese vocabulario invalidan el envío.
- Las predicciones deben contener cada ID único exactamente una vez; IDs duplicados, ausentes o añadidos invalidan la evaluación.
- No se permite duplicar EC en una predicción ni incluir más de 10 EC.
- No se debe canonicalizar las reacciones.
- La inferencia debe ejecutarse sin red y en menos de 10 minutos; los fallos cuentan contra el límite de envíos (2 por día, 20 en total por tarea).
- Solo se protegen la mejor submission y la nominada; el resto de archivos exitosos caducan a los 7 días.
- Fecha límite de envío y nominación: 7 de noviembre de 2026.

## Enlaces

- Repositorio del modelo: https://huggingface.co/da24b002athreyaganesh/enzymeretrieval
- Repositorio starter del baseline: https://huggingface.co/starkAhmed43/leak-curber-enzyme-retrieval-starter
- Dataset de la competición: https://huggingface.co/datasets/starkAhmed43/leak-curber-enzyme-retrieval
- Leaderboard: https://huggingface.co/spaces/starkAhmed43/leak-curber-leaderboard
- Hoja de asignación de tareas: https://docs.google.com/spreadsheets/d/12c2PaYcNDpa6bA0JPmKi6tHsdV-EdFe2IYQ70RqpGRI/edit?usp=sharing
- ExPASy ENZYME: https://enzyme.expasy.org/
