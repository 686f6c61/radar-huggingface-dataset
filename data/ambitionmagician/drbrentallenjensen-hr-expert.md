# ambitionmagician/drbrentallenjensen-hr-expert

## Resumen
El modelo ambitionmagician/drbrentallenjensen-hr-expert es un ajuste fino especializado de tipo instructivo derivado de HuggingFaceTB/SmolLM2-1.7B, publicado por ambitionmagician (atribuido en la model card a Dr. Brent Allen Jensen, Radical Blueprinting Research). Su dominio es la normativa laboral federal estadounidense: FLSA, FMLA, Title VII, ADA, ADEA, administración salarial federal y derechos de seguridad en el trabajo, a partir de fuentes públicas de OPM, DOL, EEOC y OSHA.

Se distribuye únicamente en formato GGUF (Q4_K_M, 1,1 GB del repositorio) y con 1.711.376.384 parámetros, lo que lo hace desplegable en hardware de consumo mediante Ollama. Con 218 descargas y 0 me gusta en el momento de la consulta, es un lanzamiento muy reciente (creado el 2026-12-09, actualizado el 2026-12-24) y de difusión reducida.

Su relevancia radica en el proceso de validación documentado: un examen sellado de 96 preguntas retenidas de RR. HH. federal con F1 por conjuntos de tokens, en el que el modelo mejora al base de 0,3222 a 0,4187 (+0,0964) frente a un umbral predefinido de +0,05. Esa evidencia cuantitativa es poco habitual en ajustes finos comunitarios de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (heredada de SmolLM2-1.7B; la model card no detalla capas ni dimensiones) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; corresponde al contexto nativo de SmolLM2-1.7B (2.048 tokens segun la documentacion del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante publicada en el repositorio) |
| Idiomas soportados | Ingles (en); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. El ajuste fino se realizó con LoRA de rango 8, posteriormente fusionado sobre los pesos base. El conjunto de entrenamiento consta de 384 filas de pares pregunta/respuesta extraídas de fuentes gubernamentales estadounidenses de dominio público (OPM, DOL, EEOC, OSHA), excluyendo por construcción los temas reservados para el examen de evaluación.

La build publicada es un único archivo GGUF Q4_K_M de 1,1 GB. El proceso de evaluación se documenta con un examen sellado de 96 preguntas retenidas de RR. HH. federal, medido con F1 de conjuntos de tokens en decodificación greedy: el modelo base obtiene 0,3222 y el checkpoint-125 del ajuste obtiene 0,4187, una ganancia de +0,0964 frente a un criterio de aprobación preestablecido de +0,05. No se documentan datos de RLHF, DPO ni un recuento de tokens de entrenamiento más allá de las 384 filas citadas.

## Capacidades
- Generación de texto en inglés orientada a consultas y respuestas sobre normativa laboral federal estadounidense.
- Cobertura temática de FLSA (salarios y horas extra), FMLA (permisos), Title VII, ADA y ADEA (discriminación), administración salarial federal y seguridad laboral (OSHA).
- Formato de prompt específico basado en instrucción simple: `Instruction: <pregunta>` seguido de `Response:`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`) y ejecución local mediante Ollama.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio, modo de razonamiento con etiquetas think ni generación de código.

## Casos de uso
- Consultas internas de RR. HH. en organismos federales: un empleado pregunta por el cálculo de horas extra bajo FLSA y el modelo responde en formato directo instrucción/respuesta, adecuado para un bot offline de consulta puntual.
- Onboarding de personal de RR. HH.: como material de referencia rápida sobre plazos y derechos de FMLA o ADEA, siempre con verificación posterior en la guía vigente de la agencia.
- Elaboración de borradores de preguntas frecuentes internas: se generan respuestas preliminares a partir de fuentes públicas de OPM, DOL, EEOC y OSHA que luego un especialista revisa y legaliza.
- Pruebas de concepto de un asistente local sin conexión: el GGUF Q4_K_M de 1,1 GB se ejecuta con Ollama en equipos sin GPU dedicada, útil para entornos con restricciones de confidencialidad donde no se permite enviar consultas a la nube.
- Evaluación académica de ajuste fino con LoRA: el repositorio documenta el protocolo de examen sellado y el criterio de aprobación, por lo que puede servir como referencia metodológica reproducible en trabajos sobre evaluación de modelos de dominio.
- Base para un tutorial o curso de descentralización de modelos de RR. HH.: al estar en GGUF y bajo Apache-2.0, permite demostrar el ciclo completo de cuantización, fusión de LoRA y despliegue local.
- Comparación de rendimiento frente al modelo base SmolLM2-1.7B en tareas de dominio restringido, usando la métrica F1 de conjuntos de tokens en decodificación greedy descrita por el autor.

## Benchmarks y rendimiento
El único resultado publicado en la información proporcionada es el examen sellado de 96 preguntas retenidas de RR. HH. federal, con F1 de conjuntos de tokens en decodificación greedy:

| Modelo | F1 medio | Diferencia frente al base |
|---|---|---|
| Base (SmolLM2-1.7B) | 0,3222 | — |
| HR Expert (checkpoint-125) | 0,4187 | +0,0964 |

El autor declara un umbral preestablecido de aprobación de +0,05, superado en +0,0464. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,2-1,5 GB con la cuantización Q4_K_M publicada (tamaño de archivo 1,1 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM liberada es suficiente por tamaño; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores ejecutan el modelo con holgura. En entornos de datacenter se puede usar A100 o H100, aunque no aportan ventaja relevante dado el tamaño del modelo.
- Cabe en GPU de consumo, y también en CPU con cuantización Q4_K_M, al situarse por debajo de los 2 GB de pesos.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-hr-expert`), llama.cpp u otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en servicios de inferencia compatibles con la API estándar. No se documenta compatibilidad con vLLM o TGI, que requieren normalmente pesos safetensors.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HR Expert (este modelo) | 1,7 B | no disponible (base: 2.048) | F1 0,4187 en examen de RR. HH. federal retenido | Apache-2.0 | GGUF en Hugging Face |
| SmolLM2-1.7B (base) | 1,7 B | 2.048 tokens | F1 0,3222 en el mismo examen | Apache-2.0 | Safetensors y GGUF en Hugging Face |
| Modelos de dominio legal de 7 B o más | 7 B y superiores | variable | no disponible en esta ficha | variable | variable |

La comparativa directa más útil es frente al modelo base, que aporta la línea base cuantificada en la misma métrica. No hay información en la documentación proporcionada sobre otros ajustes finos de RR. HH. federal con los que comparar parámetros, contexto o licencia.

## Limitaciones y advertencias
- No es asesoramiento legal: el propio autor lo describe como herramienta de orientación y no como sustituto de la oficina de RR. HH. ni de un asesor legal.
- Cobertura limitada: las políticas específicas de cada agencia, la legislación estatal, los convenios colectivos y los cambios normativos posteriores quedan fuera del alcance del entrenamiento.
- Riesgo de alucinación: con solo 384 filas de entrenamiento y un modelo base de 1,7 B parámetros, es esperable que genere citas o plazos incorrectos; el autor indica verificar cualquier acción frente a la guía vigente de DOL, EEOC u OPM.
- Sesgo y dominio: entrenado exclusivamente con fuentes públicas federales estadounidenses en inglés, por lo que no cubre otros marcos jurídicos y el rendimiento en otros idiomas es no evaluado.
- Contexto: no se documenta la longitud de contexto configurada; si se mantiene el contexto nativo de SmolLM2-1.7B (2.048 tokens), quedan limitadas las conversaciones largas y los documentos extensos.
- Licencia: Apache-2.0 permite uso comercial y modificación, pero conviene revisar las condiciones del kit de pago en Gumroad si se quiere usar la biblioteca de fuentes, el ejecutor offline y el registro completo del examen, que se distribuyen por separado.
- Estado de adopción: 218 descargas y 0 me gusta; no hay evidencia de terceros sobre rendimiento en producción ni de reportes de fallos.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hr-expert
- Kit completo del autor (modelo, biblioteca de fuentes federales, ejecutor offline de preguntas y respuestas y registro del examen): https://drbrentallenjensen.gumroad.com/l/srksvu
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Repositorio de llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
