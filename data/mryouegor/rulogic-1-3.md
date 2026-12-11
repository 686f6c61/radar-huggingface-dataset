# mryouegor/RuLogic-1.3

## Resumen

RuLogic 1.3 es un modelo de lenguaje compacto de 36,58 millones de parámetros (30,29M según la model card) desarrollado por el usuario mryouegor, entrenado desde cero específicamente para razonamiento matemático y lógico en ruso. Se presenta como la tercera iteración de la familia RuLogic y su rasgo diferencial es la incorporación de un modo de razonamiento explícito obligatorio ("Always-Think") mediante etiquetas think en todos los tipos de consulta, no solo en problemas matemáticos.

El modelo está orientado a tareas de aritmética por dígitos, resolución de ecuaciones lineales y lógica elemental, con un ajuste fino mediante DPO sobre aproximadamente 20.000 pares de preferencia y 24.000 problemas de tipo Orca-Math en ruso. Incluye además un tratamiento explícito de erratas y variantes coloquiales del ruso, lo que resulta poco habitual en modelos de este tamaño.

Por su volumen (57,8 MB en BF16, unos 30 MB en INT8) es un modelo pensado para despliegue en CPU, dispositivos de borde o entornos con recursos muy limitados, no para competición en benchmarks generalistas. Su licencia MIT facilita la integración comercial, aunque su alcance funcional es deliberadamente estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only entrenado desde cero (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 36.583.808 (safetensors); 30,29M según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (57,8 MB) e INT8 Q8 (~30 MB) mencionados en la model card; no se detallan otros formatos |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un transformer decoder-only entrenado desde cero, sin destilación de modelos mayores ni inicialización desde pesos preexistentes ("from-scratch", "0% code"). No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto soportada. Tampoco se detalla el volumen total de tokens de preentrenamiento ni la composición del corpus, más allá de indicar que es un corpus en ruso.

El ajuste posterior combina dos fases diferenciadas: por un lado, un entrenamiento con DPO (Direct Preference Optimization) sobre aproximadamente 20.000 pares de respuestas buenas y malas, con métricas declaradas de precisión de preferencia en validación del 100% y margen de +17,98; por otro, un ajuste supervisado sobre 24.000 tareas del conjunto Orca-Math traducidas al ruso, junto con ejercicios de aritmética por dígitos (por ejemplo, 482 + 739 = 1221) y resolución de ecuaciones lineales (7x - 19 = 3x + 17 → x = 9). La innovación técnica declarada es el modo "Always-Think", que fuerza la generación de una cadena de razonamiento entre etiquetas think antes de la respuesta final en todo tipo de consultas, así como un tratamiento de erratas ortográficas y fonéticas integrado en los pesos.

## Capacidades

- Generación de texto en ruso con razonamiento explícito previo mediante etiquetas think en todas las consultas.
- Aritmética por dígitos y operaciones con números de varias cifras.
- Resolución de ecuaciones lineales sencillas.
- Razonamiento lógico elemental.
- Comprensión de erratas y escritura fonética del ruso ("кто ти", "пачиму небо галубое", "скока будит 2 плбс 2").
- Respuestas a preguntas factuales y conversación general básica.
- Identidad de asistente consistente, con limpieza declarada de referencias a otros asistentes.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del ruso.

## Casos de uso

- Tutor de aritmética para estudiantes rusohablantes: el modelo resuelve operaciones paso a paso mostrando el razonamiento entre etiquetas think, lo que permite al alumno seguir el procedimiento y no solo el resultado.
- Corrección de ejercicios de ecuaciones lineales en plataformas educativas: dado su ajuste específico sobre este tipo de problemas, puede validar respuestas y explicar el despeje de la incógnita.
- Preprocesamiento de consultas con errores ortográficos: su tolerancia nativa a erratas permite normalizar o interpretar entradas de usuarios en ruso coloquial antes de pasarlas a un sistema mayor.
- Asistente conversacional ligero en dispositivos de borde: con ~30 MB en INT8 cabe en microcontroladores de gama alta, routers o Raspberry Pi, ofreciendo respuestas básicas en ruso sin conexión.
- Filtro o clasificador de consultas matemáticas: puede etiquetar y resolver operaciones simples dentro de un pipeline mayor, actuando como primer nivel antes de invocar un modelo de mayor tamaño.
- Demostración educativa de entrenamiento desde cero: su naturaleza from-scratch y su reducido tamaño lo hacen útil como caso de estudio reproducible de preentrenamiento, SFT y DPO en un idioma de bajos recursos.
- Generación de explicaciones didácticas breves: para preguntas factuales sencillas en ruso, el modo Always-Think produce una justificación previa que puede mostrarse al usuario como refuerzo pedagógico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de validación del ajuste DPO (precisión de preferencia del 100% y margen de +17,98), que no son comparables con evaluaciones estándar como MMLU, GSM8K o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (57,8 MB de pesos más caché de activaciones y contexto) y en torno a 30 MB en INT8.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Funciona en GTX 1650, RTX 3050 o superiores, y también en CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en placas integradas y dispositivos de borde.
- Opciones de despliegue: llama.cpp, Ollama y transformers con safetensors son las vías naturales; vLLM y TGI son compatibles en teoría pero sobredimensionados para este tamaño.
- Latencia y throughput estimados: no disponibles. Por el volumen de parámetros, la inferencia en CPU debería ser interactiva, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| RuLogic 1.3 | 36,58M | no disponible | Ruso | MIT | Razonamiento matemático y lógico en ruso, from-scratch |
| Qwen2.5-0.5B | 494M | 32K | Multilingüe | Apache 2.0 | Modelo generalista pequeño |
| SmolLM2-135M | 135M | 8K | Inglés principalmente | Apache 2.0 | Modelo generalista pequeño |
| TinyLlama-1.1B | 1,1B | 2K | Inglés principalmente | Apache 2.0 | Modelo generalista pequeño |

La comparación es asimétrica por diseño: RuLogic 1.3 es entre uno y dos órdenes de magnitud menor que los modelos generalistas pequeños habituales y no está pensado para competir en tareas generales, sino en un nicho muy concreto (aritmética y lógica en ruso). No se dispone de datos de rendimiento comparables que permitan establecer una jerarquía objetiva.

## Limitaciones y advertencias

- Ámbito funcional muy restringido: no es un modelo generalista y fallará en tareas de conocimiento amplio, código o conversación compleja.
- Monolingüe en ruso: no se declara soporte de otros idiomas, por lo que su uso en castellano u otras lenguas no es fiable.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Riesgo de alucinación en preguntas factuales: el ajuste anti-alucinación declarado no equivale a una garantía; conviene verificar cualquier dato fuera del dominio matemático.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un corpus en ruso no especificado, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Métricas de la model card no verificables de forma independiente: el 100% de precisión de preferencia en validación DPO procede del propio autor y no de una evaluación externa.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero no exime de responsabilidad sobre las salidas del modelo.
- El modo Always-Think incrementa los tokens generados por consulta, lo que puede penalizar la latencia en despliegues de muy baja potencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mryouegor/RuLogic-1.3
- Repositorio GitHub: https://github.com/JaverHEyGG/RuLogic-30M
- Demo web: https://92-5-76-71.sslip.io
