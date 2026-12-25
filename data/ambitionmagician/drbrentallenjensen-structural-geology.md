# ambitionmagician/drbrentallenjensen-structural-geology

## Resumen

`ambitionmagician/drbrentallenjensen-structural-geology` es un modelo especializado en geología estructural publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un fine-tune de HuggingFaceTB/SmolLM3-3B, con un adaptador de especialización fusionado en los pesos base y cuantizado a GGUF Q4_K_M, lo que da un artefacto de unos 1,9 GB pensado para ejecutarse en hardware doméstico sin conexión a la nube.

El modelo resuelve un nicho concreto: responder preguntas en inglés sobre pliegues, fallas y roca deformada (lectura de mapas geológicos, reconstrucción de cinturones montañosos, revisión de cortes geológicos) con respuestas enfocadas y sin requerir cuenta ni servicios externos. El autor lo presenta explícitamente como una demo gratuita de un kit comercial mayor ("Pro") que combinaría un especialista más grande con una biblioteca de referencia consultable.

Su relevancia es limitada pero clara: ejemplifica el patrón de especialización por fine-tune de un modelo pequeño abierto (3B) y distribución en GGUF para uso offline. No hay innovaciones arquitectónicas propias: la arquitectura, el tamaño (3.075.098.624 parámetros) y el contexto son los del modelo base SmolLM3-3B, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B, no se detalla en la model card) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B y aplica un adaptador de especialización en geología estructural que, segun la model card, se ha fusionado (merged) en los pesos base antes de cuantizar a GGUF Q4_K_M. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o similar. Tampoco se detalla la arquitectura interna del base (atencion, posiciones, context window) mas alla de lo que publica HuggingFaceTB en su propia model card.

La unica innovacion declarada es el proceso de especializacion y la evidencia con la que el autor la respalda: una "sealed exam receipt" con una mejora de +0,6720 en F1 medio por conjuntos de tokens (mean token-set F1) sobre el modelo base en un examen de geologia estructural retenido. El propio autor advierte que se trata de ejercicios "templated in-distribution" y que la puntuacion en un drill no garantiza el comportamiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles, con foco en geologia estructural: pliegues, fallas, deformacion de rocas.
- Explicacion de conceptos geologicos a distintos niveles de detalle y comparacion entre opciones tecnicas.
- Resolucion guiada de ejemplos ("walk through a worked example").
- Generacion de preguntas de estudio y posibilidad de usarse como examinador ("quiz you before an exam").
- Redaccion de preguntas para consultar a un experto humano.
- Uso offline sin cuentas ni llamadas a API, integrable en runners compatibles con llama.cpp u Ollama.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Estudio universitario de geologia estructural: el modelo puede explicar definiciones y conceptos (tipos de pliegues, clasificaciones de fallas) y generar preguntas tipo examen para repasar, gracias a su especializacion en el dominio y su tamano reducido que permite ejecutarlo en portatil.
- Interpretacion preliminar de mapas geologicos: dado un texto descriptivo de un mapa, el modelo puede ayudar a razonar sobre estructuras probables y a formular hipotesis que luego se contrastan con fuentes primarias.
- Revision de cortes geologicos en borrador: util como "compañero de estudio" para detectar incoherencias logicas en la descripcion de un corte antes de enviarlo a un profesional.
- Trabajo de campo sin conectividad: por su formato GGUF y sus ~1,9 GB, puede ejecutarse en un portatil en zonas sin internet para resolver dudas conceptuales o preparar preguntas antes de consultar a un geologo.
- Apoyo a la docencia: un profesor puede usarlo para generar borradores de preguntas, resumenes explicativos o ejemplos de problemas de deformacion, siempre con revision posterior.
- Generacion de preguntas para especialistas: el modelo puede ayudar a un estudiante o tecnico a redactar consultas bien formuladas para un geologo profesional, ahorrando iteraciones.
- Prototipado de asistentes de nicho offline: sirve como ejemplo funcional de fine-tune de un 3B para distribucion como GGUF, replicable para otros dominios tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo facilitado por el autor es:

| Evaluacion | Base | Fine-tune | Delta |
|---|---|---|---|
| Examen interno de geologia estructural (F1 medio por token-set) | No disponible | No disponible | +0,6720 |

El autor aclara que se trata de ejercicios "templated in-distribution" y no de una verificacion en campo.

## Requisitos de hardware

- VRAM estimada: al estar en GGUF Q4_K_M (~1,9 GB de pesos), la inferencia cabe en torno a 2,5-3,5 GB de VRAM o RAM dependiendo de la longitud de contexto efectiva (no se detalla el contexto).
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM permite cargar el modelo; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores lo ejecutan con holgura. En GPUs de datacenter (A100, H100) funcionaria, pero el modelo esta sobredimensionado para su proposito.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 4 GB o mas, y tambien en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-structural-geology`), llama.cpp y cualquier runner compatible con GGUF. No se mencionan vLLM, TGI ni despliegues en formato safetensors (solo se ha publicado el GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-structural-geology | 3,075 B | No disponible | Geologia estructural | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3 B (aprox.) | No disponible en esta ficha | Generico multilingue | Apache-2.0 (base) | Pesos originales en HF |
| Otros especialistas 3B en GGUF | No disponible | No disponible | Variable | Variable | Variable |

La comparacion mas directa es con su propio base, SmolLM3-3B: el fine-tune gana +0,6720 de F1 medio por token-set en el examen interno del autor en geologia estructural, pero pierde generalidad fuera del dominio y esta limitado al ingles.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un modelo pequeno de demostracion que "puede ser fluido y equivocado": riesgo alto de alucinacion en contenido tecnico.
- Solo idioma ingles: no soporta castellano ni otros idiomas en la model card.
- La evaluacion se basa en drills internos "templated in-distribution"; no hay benchmarks publicos ni validacion independiente.
- No debe usarse como sustituto de juicio profesional habilitado, normativa vigente ni procedimientos de campo.
- No se documenta tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines complejos que requieran esas capacidades.
- La licencia Apache-2.0 permite uso comercial, pero al ser un fine-tune sobre SmolLM3-3B conviene revisar tambien las condiciones del modelo base.
- Tamano del contexto no publicado: dificil planificar aplicaciones que requieran ventanas largas.
- Un solo formato publicado (GGUF Q4_K_M); si se necesita una cuantizacion mayor o menor, hay que recompilarla a partir de los pesos del base o no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-structural-geology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-structural-geology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
