# BurnyCoder/collider-ml-validation-controls

## Resumen

'collider-ml-validation-controls' es un repositorio de Hugging Face publicado por BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) que contiene estados de pesos de un clasificador L-GATr-slim acoplado, entrenado sobre jets simulados de quarks top (Top jets) procedentes del conjunto de datos de Zenodo. No es un modelo de lenguaje: es un artefacto experimental de metodología de evaluación en física de colisionadores. El repositorio agrupa 9 celdas de validación con asignaciones de etiquetas deliberadamente permutadas (controles negativos) y estados congelados en los pasos 0, 1000 y 2000.

El propósito declarado es estudiar cómo se comporta la selección de modelos y la evaluación cuando las etiquetas de entrenamiento están corruptas. Los resultados documentados muestran que, con semilla de entrenamiento 42, 5 de 5 AUC finales en el panel B quedaron fuera del intervalo [0,49, 0,51], con un rango de 0,4212 a 0,6489; con semilla de permutación 1337, el rango fue de 0,3166 a 0,5810. En 6 de 9 ajustes, la selección eligió un estado anterior, y en esos casos la AUC en B subió en 6, bajó en 0 y no cambió en 0.

Su relevancia es metodológica, no aplicada: el propio autor advierte que estos modelos son inadecuados para etiquetado científico o despliegue. El repositorio ocupa 0,2 GB e incluye configuración, registros de medición, predicciones de ejemplo y estados de solo tensores por celda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim acoplado (clasificador sobre jets; sin identificadores extra de partículas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: jets de colisionador, no texto) |
| Tipos de cuantizacion | no disponible (estados de solo tensores en PyTorch, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (ficheros .pt de solo tensores: step-0.pt, step-1000.pt, step-2000.pt) |

## Arquitectura y entrenamiento

El modelo base es un clasificador L-GATr-slim acoplado, una arquitectura de red neuronal equivariante de Lorentz con atención de grafos sobre constituyentes de jets, aplicada a Top jets simulados. No se emplean identificadores adicionales de partículas. Cada subdirectorio del repositorio contiene configuración, registro completo de mediciones, predicciones de ejemplo y estados de tensores para los pasos 0, 1000 y 2000. El repositorio agrupa 9 ajustes etiquetados como 'validation_c1a_s{semilla}_p{permutación}', con semillas de entrenamiento 0, 1, 2, 3 y 42, y semillas de permutación 1337 a 1341.

El entrenamiento utiliza asignaciones de etiquetas permutadas deliberadamente como control negativo. Los paneles de evaluación son: panel A, con los primeros 32.000 jets de validación originales (la sensibilidad filtrada conserva 31.615); y panel B, con los siguientes 32.000 jets elegibles hasta el índice original 64.418, excluyendo jets que coincidan en cuatro momentos redondeados con filas de entrenamiento o de validación previa. En el primer lote del optimizador, solo las etiquetas permutadas coincidieron con la pérdida y la norma de gradiente registradas dentro de tolerancia en 9 de 9 ajustes. La reproducción de los estados publicados sobre A y B reprodujo ambos logits exactamente en 1.728.000 de 1.728.000 predicciones, con 0 cambios de clase.

## Capacidades

- Clasificación binaria de jets de colisionador (top frente a no top) en los paneles A y B.
- Generación de probabilidades de clase y logits por jet para auditoría metodológica.
- Carga y reproducción determinista de estados de pesos por paso (0, 1000, 2000) con verificación de digest SHA-256.
- Trazabilidad experimental: cada celda incluye configuración, registro de mediciones y predicciones de ejemplo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Auditoría de selección de modelos: comparar las AUC del panel B entre los pasos 0, 1000 y 2000 para comprobar si la selección por validación elige estados superiores al azar cuando las etiquetas están permutadas.
- Análisis de controles negativos en pipelines de física de partículas: usar las 9 celdas para verificar que el código de evaluación detecta AUC fuera del intervalo [0,49, 0,51] esperado bajo etiquetas aleatorias.
- Verificación de reproducibilidad numérica: cargar los estados de solo tensores en el entorno bloqueado y reproducir exactamente los logits publicados (1.728.000 de 1.728.000 predicciones) como prueba de regresión.
- Estudio de sensibilidad al orden de inicialización e entrada: la recurrencia del rango fuera de banda con otra asignación de etiquetas permutadas, la misma inicialización y el mismo orden de entrada permite aislar efectos del orden de datos.
- Docencia y formación en metodología de evaluación de machine learning: ilustrar cómo la selección guiada por validación puede inflar métricas incluso con objetivos corruptos.
- Diseño de protocolos de validación en ciencias experimentales: reutilizar el protocolo, los intervalos de resultados y la guía de datos como plantilla para controles negativos en nuevos estudios.

## Benchmarks y rendimiento

| Celda | Semilla entrenamiento | Semilla permutación | AUC B (paso final) | P(top) paso 0 | P(top) paso 1000 | P(top) paso 2000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| s42_p1337 | 42 | 1337 | 0,432102 | 0,31981 | 0,51132 | 0,50152 |
| s42_p1338 | 42 | 1338 | 0,648589 | 0,31981 | 0,49574 | 0,49990 |
| s42_p1339 | 42 | 1339 | 0,648858 | 0,31981 | 0,49048 | 0,50205 |
| s42_p1340 | 42 | 1340 | 0,612589 | 0,31981 | 0,50095 | 0,50514 |
| s42_p1341 | 42 | 1341 | 0,421187 | 0,31981 | 0,49104 | 0,50175 |
| s0_p1337 | 0 | 1337 | 0,353346 | 0,52184 | 0,49148 | 0,50013 |
| s1_p1337 | 1 | 1337 | 0,581017 | 0,57113 | 0,50473 | 0,49997 |
| s2_p1337 | 2 | 1337 | 0,316607 | 0,47616 | 0,50477 | 0,49542 |
| s3_p1337 | 3 | 1337 | 0,407009 | 0,42113 | 0,49313 | 0,50054 |

Resumen agregado documentado: 9 de 9 ajustes congelados y 9 evaluaciones completas; con semilla 42, 5 de 5 AUC finales en B fuera de [0,49, 0,51] (rango 0,4212 a 0,6489); con semilla de permutación 1337, 5 de 5 fuera de [0,49, 0,51] (rango 0,3166 a 0,5810); A seleccionó el estado anterior en 6 de 9 ajustes. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,2 GB, lo que sugiere estados pequeños, pero el número de parámetros no está documentado.
- GPU recomendadas: no disponible; el ejemplo de carga documentado se ejecuta en CPU.
- Cabe en GPU de consumo: no disponible con datos concretos; el ejemplo de carga en CPU indica que la inferencia del estado no requiere GPU dedicada.
- Opciones de despliegue: PyTorch dentro del entorno bloqueado documentado, con carga vía `huggingface_hub` y verificación de digest SHA-256 de los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| collider-ml-validation-controls | Clasificador L-GATr-slim de jets (control negativo) | no disponible | no aplica | no disponible | Hugging Face, 0 descargas |
| Original study (colección BurnyCoder collider-physics-ml-hillclimbing) | Estudio de referencia en física de colisionadores | no disponible | no aplica | no disponible | Hugging Face |
| Modelos de jet tagging de producción (p. ej. ParticleNet, ParT) | Redes de grafos/transformer para etiquetado de jets | no disponible | no aplica | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias

- El propio autor declara que estos modelos son inadecuados para etiquetado científico o despliegue; las etiquetas de entrenamiento están corruptas por diseño.
- Riesgo de lectura errónea: las AUC fuera de banda (hasta 0,648858) podrían interpretarse como rendimiento real, cuando son artefactos de la selección sobre etiquetas permutadas.
- Sesgo de selección: A seleccionó un estado anterior en 6 de 9 ajustes y, en esos casos, la AUC en B subió en 6; usar los estados finales sin esta consideración tergiversa la evaluación.
- Los jets pueden repetirse entre estados y los eventos subyacentes pueden compartirse; el filtrado de coincidencias de cuatro momentos redondeados no garantiza independencia total entre paneles.
- La comprobación de reproducción solo valida logits sobre A y B; no certifica los objetivos de cada actualización ni el ajuste histórico completo.
- No hay licencia declarada en la información disponible: el uso comercial queda sin autorización explícita.
- La carga de los estados exige el entorno bloqueado y los ficheros fuente descritos en la guía enlazada; fuera de ese entorno, la reproducción de los entrenamientos no está garantizada.
- No es apto para tareas de texto, visión, audio, diálogo, agentes ni cualquier aplicación de propósito general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-validation-controls
- Colección del estudio original: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Protocolo de control: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/validation-control-protocol.md
- Resultados e intervalos: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/validation-controls.md
- Guía de datos y evidencia: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/controls/README.md
- Código de entrenamiento del control: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/src/collider_ml/training/control_fit.py
- Avisos de arquitectura y precisión: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Documentación de reproducibilidad: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/reproducibility.md
- Conjunto de datos Top jets: https://zenodo.org/records/2603256
