# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-046

## Resumen

Checkpoint experimental de Qwen3-4B-Instruct-2507 afinado mediante aprendizaje por refuerzo (formato veRL) dentro de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, en el paso 46. Lo publica el usuario de Hugging Face `hyu-nlp-eva5` el 28 de diciembre de 2026 y procede de una línea de investigación sobre generación de rúbricas en línea aplicada al dominio médico ("RaR-Medicine OnlineRubrics").

El modelo es denso (no MoE) y parte de la familia Qwen3-4B-Instruct-2507, por lo que hereda su arquitectura Transformer decoder-only, su ventana de contexto y su tokenizador. Los ficheros de pesos en BF16 suman 4.022.468.096 parámetros y el repositorio ocupa 25,7 GB porque incluye tanto el modelo convertido para inferencia en la raíz como el checkpoint original de veRL en `original_checkpoint/`.

Su relevancia es acotada: es un artefacto de investigación reproducible (semilla 11, paso 46) más que un modelo listo para producción. No tiene descargas ni valoraciones, la model card declara explícitamente "Research use only" y no aporta resultados de evaluación, por lo que debe tratarse como material de estudio de metodologías de RL para tareas médicas con rúbricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3, base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible; el repositorio contiene pesos en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 (la model card añade la nota "Research use only") |
| Formato de pesos | safetensors (BF16 en la raíz) y checkpoint original de veRL en `original_checkpoint/` |
| Tamaño del repositorio | 25,7 GB |
| Librería / pipeline | transformers / text-generation |
| Etiquetas | conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3-4B-Instruct-2507: un Transformer decoder-only denso con 4.022 millones de parámetros y pesos en BF16. El ajuste se realizó con veRL (framework de aprendizaje por refuerzo para modelos de lenguaje), a partir de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, que sugiere un entrenamiento de fase 1 con generación dinámica de rúbricas ("online rubrics") sobre datos del dominio médico y semilla 11.

El repositorio expone el punto de control del paso 46. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el algoritmo de RL concreto ni si hubo fases adicionales de DPO/SFT; tampoco se documentan innovaciones técnicas específicas más allá del propio esquema RaR (rubric-augmented reward) implícito en el nombre. El checkpoint original de veRL se conserva para reproducibilidad.

## Capacidades

- Generación de texto conversacional en inglés (según los tags del Hub, `conversational` y `text-generation`).
- Razonamiento y seguimiento de instrucciones heredados de Qwen3-4B-Instruct-2507, que incluye modo de razonamiento mediante etiquetas think.
- Aplicación orientada a tareas médicas y a generación/evaluación mediante rúbricas, por el propósito declarado de la ejecución.
- Compatible con text-generation-inference y con infraestructura `endpoints_compatible` (formato de pesos estándar de transformers).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas de forma específica para este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigación en RL para dominios médicos: reproducir el experimento con la semilla 11 y el checkpoint del paso 46 para estudiar cómo evoluciona la calidad de las respuestas al entrenar con rúbricas en línea.
- Evaluación de metodologías de rúbricas (RaR): usar este checkpoint como referencia intermedia en un barrido de pasos de entrenamiento y comparar frente al modelo base.
- Generación de borradores de respuesta médica para anotación humana: el modelo, entrenado con datos del ámbito de la medicina, sirve como generador en un flujo de etiquetado asistido donde revisores humanos corrigen y puntúan.
- Construcción de conjuntos de datos de evaluación clínica: aprovechar su ajuste para producir respuestas candidatas que luego se filtran con rúbricas automáticas, reduciendo el coste de crear evaluaciones manuales.
- Estudio de deriva de formato e idioma tras RL: al ser un checkpoint de paso intermedio, permite analizar cómo cambia el perfil de respuestas (longitud, estructura, cobertura) respecto a Qwen3-4B-Instruct-2507.
- Banco de pruebas de infraestructura de inferencia: por su tamaño de 4B en BF16 cabe en una GPU de consumo (p. ej. A100 40 GB, L40S, RTX 4090 con cuantización), lo que permite validar pipelines de transformers/TGI con un modelo pequeño de dominio especializado.
- Baseline en comparaciones de métodos de RL: usar el paso 46 como punto de control intermedio frente a checkpoints finales de la misma ejecución y frente a variantes dense/MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4,02B parámetros × 2 bytes), más caché KV y activaciones; con cuantización de 8 bits bajaría a unos 4-5 GB y con 4 bits a unos 3 GB, estimaciones orientativas no verificadas en este modelo.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S o A6000 para BF16 sin cuantizar; cualquier GPU con ≥16 GB de VRAM para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) incluso en BF16; en RTX 3090/4080 (16 GB) es viable con contexto reducido o cuantización; en tarjetas de 8 GB solo vía cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y, por la etiqueta `endpoints_compatible`, la infraestructura de Inference Endpoints de Hugging Face. Otros runners (vLLM, llama.cpp, Ollama) no están documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-046 (este modelo) | 4,02B densos | No disponible | No disponible | apache-2.0, con nota "Research use only" | Checkpoint de investigación con 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4,02B densos | No disponible en la información proporcionada | No disponible | Apache 2.0 (según el modelo base) | Ampliamente disponible en Hugging Face |
| Otros checkpoints de la misma ejecución (pasos distintos) | 4,02B densos | No disponible | No disponible | apache-2.0 | No verificada |

No se conocen alternativas directamente comparables en el mismo nicho (RL para rúbricas en medicina sobre Qwen3-4B); compara con el modelo base si buscas un punto de partida estable.

## Limitaciones y advertencias

- Ámbito de uso: la model card declara "Research use only"; aun estando bajo Apache 2.0, no incluye evaluación ni garantías de calidad clínica.
- Riesgo de alucinación: un ajuste de RL sobre un modelo de 4B no elimina el riesgo de respuestas médicas incorrectas; no debe usarse para decisiones clínicas sin supervisión humana experta.
- Sesgos: no hay documentación sobre sesgos demográficos, culturales o lingüísticos en los datos de entrenamiento del checkpoint.
- Idiomas: los idiomas soportados no están declarados; no se garantiza un buen comportamiento multilingüe pese a las capacidades heredadas del Qwen3 base.
- Datos de evaluación ausentes: no hay benchmarks públicos, curvas de entrenamiento ni comparaciones con el modelo base, por lo que el impacto del ajuste es desconocido.
- Tamaño del repositorio: 25,7 GB por contener pesos BF16 y el checkpoint veRL original; puede complicar el despliegue en entornos de almacenamiento limitado.
- Fecha y trazabilidad: el ID (20260919) y la fecha de subida (2026-12-28) indican un experimento reciente; el checkpoint del paso 46 es un punto intermedio, no necesariamente la mejor versión.
- Precisión heredada: no se han documentado límites de contexto heredados del modelo base ni problemas específicos de tokenización de terminología médica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-046
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- Checkpoint original de veRL: carpeta `original_checkpoint/` dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
