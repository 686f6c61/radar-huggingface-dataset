# DevParker/Forth-in-Weights-Qwen3.5-4B-Join

## Resumen

Forth-in-Weights-Qwen3.5-4B-Join es un adaptador de investigación publicado por DevParker que implementa un esquema neurosimbólico sobre el modelo base Qwen/Qwen3.5-4B. La idea central es que el modelo de lenguaje selecciona dos operandos y una operación a partir de sus estados ocultos intermedios, mientras un procesador Forth construido con capas de Qwen3.5 calcula el resultado de forma determinista. Una proyección aprendida escribe el valor de vuelta tras la capa 16, de modo que el modelo puede reportarlo o responder preguntas sobre él.

El repositorio contiene los diccionarios de estado nativos de PyTorch del proyecto, no pesos completos del modelo: la cabeza de enrutamiento entrenada, la proyección de resultados y correcciones de bajo rango. Se distribuyen dos variantes: un join de ocho operaciones (tres semillas y la variante de apuntamiento con semilla tres) y una calculadora de segunda ronda con trece operaciones (una semilla). El tamaño del repo es de 0,2 GB, coherente con un adaptador y no con un modelo de 4B completo.

El interés de esta ficha es acotado: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y cuyo uso requiere clonar el repositorio del autor, exportar variables de entorno específicas y ejecutar scripts propios. No es un modelo listo para producción ni para integración estándar en pipelines de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador neurosimbólico sobre transformer Qwen3.5-4B; procesador Forth implementado con capas del modelo base y proyección de escritura tras la capa 16 |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base Qwen3.5-4B no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen state dictionaries de PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | State dictionaries de PyTorch (.pt): cabeza de enrutamiento, proyección de resultado y correcciones de bajo rango |
| Modelo base | Qwen/Qwen3.5-4B |
| Variantes incluidas | Join de 8 operaciones (3 semillas + variante seed-three pointing) y calculadora de 13 operaciones (1 semilla) |
| Memoria GPU indicada | Aproximadamente 20 GB libres |

## Arquitectura y entrenamiento

La arquitectura es un híbrido neurosimbólico. El modelo de lenguaje, Qwen3.5-4B, actúa como enrutador: a partir de sus estados ocultos intermedios elige dos operandos y una operación. Un procesador Forth, construido a partir de capas del propio Qwen3.5, ejecuta el cálculo en un "procesador" separado. Una proyección aprendida inyecta el resultado de vuelta en el flujo de activaciones después de la capa 16, y el modelo continúa la generación para reportar el valor o responder una pregunta sobre él. El adaptador entrenado comprende la cabeza de enrutamiento, la proyección de resultado y correcciones de bajo rango.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La máquina de ocho operaciones envuelve sus valores a 16 bits, mientras que la calculadora más amplia usa palabras Forth para productos de ancho completo y otras operaciones. La compilación de la palabra de despacho Forth se realiza en el primer uso mediante los lanzadores de chat del proyecto.

## Capacidades

- Aritmética neurosimbólica acotada: resolución de operaciones sobre dos operandos seleccionados por el modelo, con cálculo determinista en el procesador Forth.
- Join de ocho operaciones con envoltura a 16 bits, más una calculadora de trece operaciones con productos de ancho completo.
- Reporte del resultado calculado y respuesta a preguntas sobre dicho resultado (por ejemplo, paridad).
- Enrutamiento aprendido desde estados ocultos intermedios hacia operandos y operación.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en neurosimbología: permite estudiar cómo un LLM puede delegar cómputo aritmético a un procesador determinista y reincorporar el resultado a su representación interna, usando el join de ocho operaciones como banco de pruebas controlado.
- Experimentos de interpretabilidad: la cabeza de enrutamiento y la proyección tras la capa 16 ofrecen puntos de inspección concretos para analizar cómo se seleccionan operandos y operaciones desde los estados ocultos.
- Reproducción de resultados académicos: los scripts y documentos del repositorio del autor permiten replicar las mediciones del join de ocho operaciones y de la calculadora de trece operaciones.
- Docencia sobre arquitecturas híbridas: sirve para ilustrar el acoplamiento entre un transformer y un intérprete Forth embebido en sus propias capas, con requisitos de hardware acotados (unos 20 GB de GPU).
- Evaluación de límites de enrutamiento: el propio autor señala que los problemas verbales humanos y algunas divisiones pequeñas cotidianas exponen limitaciones sustanciales de enrutamiento, lo que convierte al adaptador en un caso de estudio sobre fallos en sistemas neurosimbólicos.
- Demostración interactiva: el Space asociado permite explorar el comportamiento del sistema en el navegador antes de invertir en la configuración local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza documentos de mediciones del join de ocho operaciones y de la calculadora más amplia en su repositorio, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB de GPU libres, según indica la model card.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de memoria, encajan GPU de 24 GB o más (por ejemplo, RTX 4090, A100, H100).
- GPU de consumo: viable en tarjetas con al menos 24 GB de VRAM; no cabe en GPUs de 8-16 GB.
- Despliegue: no se soportan las vías habituales (vLLM, llama.cpp, Ollama, TGI); requiere el repositorio del proyecto, el cargador propio, las variables de entorno HEXAFORTH y QWENFX exportadas y los scripts join.sh o calc.sh.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forth-in-Weights-Qwen3.5-4B-Join | Adaptador de 0,2 GB sobre Qwen3.5-4B | No disponible | Neurosimbólico (Forth embebido) | No disponible | Hugging Face, requiere repo del autor |
| Qwen/Qwen3.5-4B | 4B | No disponible en esta ficha | Transformer estándar | Según el modelo base | Hugging Face |
| Alternativas neurosimbólicas de propósito general | No disponible | No disponible | Híbridos LLM + intérprete | No disponible | No disponible |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor reconoce límites sustanciales de enrutamiento en problemas verbales humanos y en algunas divisiones pequeñas cotidianas.
- La máquina de ocho operaciones envuelve valores a 16 bits, lo que restringe el rango de resultados.
- La puerta de enrutamiento se probó solo con preguntas de una única operación y acotadas.
- No hay licencia declarada: el uso comercial queda sin marco legal claro y debe consultarse con el autor.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni ecosistema de herramientas.
- No es un modelo autónomo: requiere el modelo base Qwen3.5-4B y el repositorio del proyecto con su cargador específico.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación en la fase de reporte del resultado, aunque el cálculo lo realice el procesador Forth.
- No se especifican sesgos conocidos; al ser un adaptador de investigación con alcance aritmético, su superficie de sesgo es limitada pero no evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-Qwen3.5-4B-Join
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Implementación del join: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/fiw/join.py
- Mediciones del join de ocho operaciones: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/results-join.md
- Calculadora ampliada: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/results-calc.md
- Instrucciones de reproducción: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/REPRODUCE.md
- Demostración en navegador: https://huggingface.co/spaces/DevParker/forth-in-weights
