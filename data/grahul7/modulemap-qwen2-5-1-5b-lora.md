# grahul7/modulemap-qwen2.5-1.5b-lora

## Resumen

ModuleMap es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario grahul7. Su funcion es clasificar preguntas de examenes de la Universidad Visvesvaraya (VTU) en India: dado el temario de cinco modulos de una asignatura y una pregunta de examen, devuelve un JSON con el modulo al que pertenece la pregunta, el tema mas cercano del temario y el nivel de la taxonomia de Bloom (L1 a L6).

El adaptador esta entrenado especificamente para el esquema 2022 de VTU, asignaturas del area CSE (Computer Science and Engineering), semestres 3 a 6. Resuelve un problema concreto de estudiantes y docentes: ordenar preguntas de examenes anteriores por modulo antes de estudiar. Con 1.529 preguntas de entrenamiento y un adaptador LoRA de rango 16 (aproximadamente el 1% de los pesos), logra una precision de modulo del 93,3% en el conjunto de test, frente al 55,8% del modelo base sin entrenar.

Es relevante como ejemplo de ajuste fino eficiente y de bajo coste (entrenado en una GPU T4 gratuita de Google Colab en unos 30 minutos) para una tarea de clasificacion estructurada con salida JSON, sobre un modelo de 1.500 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Qwen2.5-1.5B-Instruct: 1.500 millones; adaptador LoRA: ~1% de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only. El ajuste se realizo con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a todas las proyecciones de atencion y MLP, entrenando aproximadamente el 1% de los pesos. Se entrenaron 2 epocas con tasa de aprendizaje 2e-4, programacion coseno, tamano de lote efectivo 16 y precision fp16. La perdida se calculo unicamente sobre la respuesta JSON, no sobre el temario ni la pregunta. El 5% de las preguntas se reservo para validacion (perdida de 0,073 tras la primera epoca a 0,067 tras la segunda).

Los datos de entrenamiento consisten en 1.529 preguntas de examenes VTU del esquema 2022 (sesiones de diciembre de 2023 a junio-julio de 2025, incluyendo examenes de recuperacion y suplementarios) y modelos de examen, de 12 asignaturas troncales. Los examenes se procesaron con OCR consciente de tablas y verificacion automatica (las partes de cada pregunta principal deben sumar 20 marcas), con revision manual de las filas marcadas. Las etiquetas de modulo provienen de los encabezados "Module" de los examenes, el nivel de Bloom de la columna "L" impresa en el examen, y el tema se asigno automaticamente a la frase mas cercana del temario oficial. El temario proviene de los PDF oficiales del esquema 2022 de vtu.ac.in.

## Capacidades

- Generacion de texto con salida estructurada en JSON: devuelve modulo (1-5), tema y nivel de Bloom (L1-L6).
- Clasificacion de preguntas de examen segun el temario oficial de una asignatura.
- Asignacion de nivel en la taxonomia de Bloom (en la practica solo responde L2 o L3).
- Soporte de conversacion multi-turno y plantilla de chat (heredado del modelo base).
- Capacidad multilingue limitada: el adaptador esta entrenado solo en ingles.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Ordenacion de examenes anteriores para estudiantes: el modelo recibe el temario de cinco modulos y una pregunta, y devuelve el modulo correspondiente, permitiendo agrupar preguntas por modulo antes de estudiar.
- Generacion de bancos de preguntas etiquetados: docentes o creadores de contenido pueden clasificar automaticamente preguntas por modulo y nivel de Bloom para construir bancos de practica.
- Analisis de tendencias por modulo: universidades o departamentos pueden procesar examenes historicos para identificar que modulos concentran mas preguntas y a que nivel de Bloom.
- Herramientas de estudio personalizadas: integracion en aplicaciones web o moviles que recomienden modulos a repasar segun el historial de preguntas clasificadas.
- Evaluacion de calidad de examenes: comprobar si la distribucion de niveles de Bloom en un examen es equilibrada, usando las etiquetas generadas como aproximacion.
- Prototipado rapido de clasificadores de texto estructurado: sirve como ejemplo de adaptador LoRA de bajo coste para tareas de etiquetado JSON sobre un modelo pequeno desplegable en hardware modesto.

## Benchmarks y rendimiento

| Conjunto | Modelo | Modulo | Nivel Bloom | Tema (coincidencia exacta) |
|---|---|---|---|---|
| test (285 preguntas, 11 asignaturas vistas) | Base sin entrenar | 55,8% | 8,8% | 20,7% |
| test | ModuleMap | 93,3% | 75,4% | 69,8% |
| unseen_test (299 preguntas, 4 asignaturas no vistas) | Base sin entrenar | 52,8% | 5,4% | 23,1% |
| unseen_test | ModuleMap | 81,3% | 75,9% | 49,8% |

- En las 213 preguntas de test que no son repeticiones de preguntas de entrenamiento, la precision de modulo es del 92,0%.
- Una regla simple de coincidencia de palabras obtiene aproximadamente el 75% en modulo, por debajo del modelo ajustado.
- Todas las respuestas de ambos modelos fueron JSON valido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con el modelo base Qwen2.5-1.5B-Instruct en fp16 se estiman del orden de 3-4 GB, y menos con cuantizacion (estimacion no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una GPU T4 de Google Colab; para inferencia cabe en GPU de consumo como RTX 3060, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1.500 millones de parametros con adaptador LoRA.
- Opciones de despliegue: transformers con PEFT (documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModuleMap (Qwen2.5-1.5B-Instruct + LoRA) | 1.500 millones (base) + LoRA | No disponible | 93,3% modulo en test | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.500 millones | No disponible | 55,8% modulo en test | Apache 2.0 | Hugging Face |
| Regla de coincidencia de palabras | No aplica | No aplica | ~75% modulo | No aplica | No aplica |

No se dispone de comparativas con otros adaptadores de clasificacion de preguntas de examen en la informacion proporcionada.

## Limitaciones y advertencias

- Nivel de Bloom: el modelo solo responde L2 o L3; falla en los niveles L1 y L4 por su escasez en los datos de entrenamiento. Ademas, los niveles impresos en los examenes VTU no siempre son consistentes.
- Etiquetas de tema: se asignaron automaticamente por coincidencia con el temario, por lo que algunas son imperfectas y la metrica de coincidencia exacta es estricta.
- Alcance: solo esquema 2022 de VTU y asignaturas del area CSE; otras universidades o esquemas requeririan nuevos datos de entrenamiento.
- Asignaturas no vistas: la precision de modulo baja al 81,3% frente al 93,3%; los errores suelen ser modulos adyacentes.
- Idioma: entrenado solo en ingles.
- Licencia: Apache 2.0, permite uso comercial, pero el modelo base y los datos de examen pertenecen a sus respectivos titulares (las preguntas de entrenamiento no se incluyen en el repositorio).
- Proyecto de estudiante, no una herramienta oficial de VTU.
- Riesgo de alucinacion en el tema devuelto: al ser coincidencia aproximada con el temario, puede devolver frases cercanas pero no exactas.

## Enlaces

- Hugging Face: https://huggingface.co/grahul7/modulemap-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Temario oficial VTU: https://vtu.ac.in
