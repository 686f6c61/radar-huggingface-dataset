# MichelNivard/RichPLM-Pilot-5M-v8

## Resumen

RichPLM-Pilot-5M-v8 es un checkpoint de investigación de un modelo de lenguaje de proteínas (protein language model, PLM) desarrollado por Michel Nivard. Se trata de un encoder tipo transformer con 16 capas, 12 cabezas de atención y anchura oculta de 768, entrenado con enmascaramiento de residuos (masked language modeling, MLM) sobre cinco millones de representantes de UniRef30. La particularidad del proyecto es que compara dos variantes entrenadas sobre los mismos datos: una línea base MLM clásica que predice aminoácidos enmascarados, y un modelo conjunto ("joint") que añade objetivos auxiliares de estructura y evolución (3Di, CS219, dos perfiles evolutivos y tres términos de distancia).

El modelo resuelve la tarea de modelado de secuencias proteicas y representación de residuos, y resulta relevante porque explora si la supervisión multiobjetivo con señales estructurales y evolutivas mejora las representaciones aprendidas respecto a un MLM puro, manteniendo un encoder de aminoácidos únicamente en inferencia. El repositorio ocupa 36,8 GB e incluye los pesos finales de ambas variantes (`runs/mlm/final.pt` y `runs/joint/final.pt`), código de carga en PyTorch (`model.py`) y el código fuente del entrenamiento archivado en `source/`.

Es un artefacto de investigación con validación limitada: un único seed (seed 7), evaluación sobre 36.136 sitios enmascarados fijos en 1.302 proteínas, y sin validación clínica. No es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (16 capas, 12 cabezas de atención, anchura oculta 768), solo aminoácidos en inferencia |
| Parametros totales | no disponible (el nombre del checkpoint indica "5M", sin desglose confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no aplica (secuencias de aminoácidos, no lenguaje natural) |
| Licencia | no disponible para los pesos; los datos preparados en `prepared/` se redistribuyen bajo CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 16 capas con 12 cabezas de atención y dimensión oculta 768. En inferencia solo se alimentan aminoácidos; todos los objetivos auxiliares (3Di, CS219, dos perfiles evolutivos y tres términos de distancia) se usan exclusivamente durante el entrenamiento. La variante "joint" añade esos objetivos al MLM con igual peso para cada pérdida activa, mientras que la línea base "mlm" solo predice aminoácidos enmascarados.

El entrenamiento usó el seed 7 y se dividió en dos fases: un millón de representantes iniciales y una continuación sobre cuatro millones adicionales, sin cribado adicional de similitud de secuencia en la extensión. La validación cubre 36.136 sitios enmascarados fijos en 1.302 proteínas. Los datos provienen de los datasets de UniRef30 con aminoácidos, 3Di, CS219, coordenadas Cα y perfiles evolutivos publicados por el mismo autor; el pipeline de preparación muestreó y recortó proteínas, tokenizó residuos y alineó las etiquetas disponibles con las filas seleccionadas.

## Capacidades

- Predicción de aminoácidos enmascarados (MLM) sobre secuencias proteicas.
- Generación de representaciones de residuos y de secuencia mediante el encoder.
- Aprendizaje conjunto de señales estructurales (3Di, distancias) y evolutivas (CS219, perfiles) en la variante joint, aunque estas señales no se exponen como salida en inferencia.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües de lenguaje natural; opera sobre el alfabeto de aminoácidos.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Anotación funcional de proteínas: usar las representaciones del encoder como features para clasificadores downstream (familia, localización, función), aprovechando que el modelo se entrenó sobre cinco millones de representantes de UniRef30.
- Predicción de efectos de variantes: enmascarar una posición y comparar la probabilidad del residuo original frente al mutante para priorizar variantes candidatas en estudios genómicos.
- Búsqueda y agrupamiento de secuencias: extraer embeddings por residuo o por proteína para clustering, detección de homología remota o recuperación semántica en bases de datos proteicas.
- Inicialización de modelos downstream: cargar los pesos del encoder como punto de partida para fine-tuning en tareas supervisadas con pocos datos (estructura secundaria, sitios de unión, solubilidad).
- Investigación metodológica en PLMs: comparar la línea base MLM frente a la variante joint para medir el efecto de objetivos auxiliares estructurales y evolutivos sobre las representaciones.
- Reproducción de experimentos: el código fuente archivado en `source/` y los datasets referenciados permiten reproducir el pipeline de preparación y entrenamiento en entornos de investigación.
- Evaluación de diseño de proteínas: usar las puntuaciones del MLM como filtro de plausibilidad de secuencias generadas por otros métodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la validación cubre 36.136 sitios enmascarados fijos en 1.302 proteínas y que las comparaciones deben interpretarse como resultados de un único seed sobre ese panel, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 36,8 GB e incluye dos checkpoints, código y datos preparados, por lo que el peso de un checkpoint individual es menor que el total del repo.
- GPU recomendadas: no disponible. Por el tamaño de encoder (16 capas, anchura 768), es plausible que quepa en GPUs consumer, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante el loader de PyTorch en `model.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos en la información disponible. Como referencia de categoría, los PLMs de encoder tipo BERT con anchura 768 y 16 capas son comparables en escala a modelos como ESM-2 de tamaño medio, pero no hay cifras en la información proporcionada para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RichPLM-Pilot-5M-v8 | no disponible | no disponible | no disponible (datos bajo CC BY-SA 4.0) | Hugging Face (repo de 36,8 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados de un único seed (seed 7) sobre un panel fijo de validación; no hay intervalos de confianza ni réplicas.
- La extensión de entrenamiento sobre cuatro millones adicionales no aplicó cribado adicional de similitud de secuencia, lo que puede introducir solapamiento con conjuntos de evaluación externos.
- Los checkpoints no han sido validados para uso clínico; no deben emplearse en decisiones médicas o diagnósticas.
- La licencia de los pesos no está especificada; solo los archivos de datos en `prepared/` se redistribuyen bajo CC BY-SA 4.0, con obligaciones de atribución y compartir igual.
- No hay información sobre sesgos, tasas de alucinación (en el sentido de predicciones poco fiables) ni comportamiento fuera de la distribución de UniRef30.
- Es un artefacto de investigación sin pipeline de despliegue, cuantizaciones ni soporte de servidores de inferencia estándar.
- El nombre del checkpoint sugiere "5M" parámetros, pero no hay desglose confirmado; el tamaño real debe verificarse antes de planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichelNivard/RichPLM-Pilot-5M-v8
- Código del modelo: https://github.com/MichelNivard/RichPLM-HF
- Dataset UniRef30 aminoácidos, 3Di, CS219 y Cα: https://huggingface.co/datasets/MichelNivard/uniref30-afdb-3di-cs219-ca
- Dataset de perfiles evolutivos: https://huggingface.co/datasets/MichelNivard/uniref30-evolutionary-profiles
- Licencia CC BY-SA 4.0 (datos preparados): https://creativecommons.org/licenses/by-sa/4.0/
