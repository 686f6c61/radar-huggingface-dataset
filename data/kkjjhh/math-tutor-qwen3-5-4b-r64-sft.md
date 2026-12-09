# KKJJHH/math-tutor-qwen3.5-4b-r64-sft

## Resumen

math-tutor-qwen3.5-4b-r64-sft es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario KKJJHH. Su proposito es actuar como tutor de matematicas de educacion primaria en coreano: cuando un alumno comete un error conceptual, el modelo no da la respuesta correcta de inmediato, sino que formula preguntas de diagnostico de una en una para que el estudiante corrija el concepto por si mismo. El adaptador se publica como repositorio PEFT con pesos safetensors y un unico idioma declarado, el coreano.

El problema que aborda es concreto: segun la model card, el Qwen3.5-4B original, con el mismo prompt de sistema, no plantea preguntas de diagnostico en 346 de 378 sesiones de evaluacion y tiende a dar la respuesta y una explicacion larga antes de que el alumno intente resolver. El ajuste busca convertir ese comportamiento en una conducta de ensenanza socratica con turnos cortos y una sola pregunta por intervencion.

El modelo tiene relevancia como ejemplo de especializacion de un SLM pequeno (4B) mediante LoRA con datos sinteticos y evaluacion por simulacion de aula. El adaptador ocupa unos 520 MB segun la model card (el repositorio completo pesa 1,5 GB) y el entrenamiento se realizo en una sola GPU. La model card reporta una tasa de correccion del 74,1% frente al 3,2% del modelo base, con una mezcla de idiomas residual de 1 sesion sobre 378.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer hibrido de Qwen3.5-4B (capas de atencion estandar y de atencion lineal) |
| Parametros totales | 4,21B en el modelo base (incluye embeddings); adaptador LoRA de 129.859.584 parametros entrenables (2,995% del total) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16 sin cuantizacion; el adaptador se publica en safetensors) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo con capas de atencion estandar combinadas con capas de atencion lineal. El ajuste es un LoRA en bf16 sin cuantizacion, con rango 64, alpha 128 y dropout 0,05, aplicado a las proyecciones q/k/v/o_proj, gate/up/down_proj, in_proj_qkv/z/a/b y out_proj. El entrenamiento usa 2 epocas, learning rate 2e-4 con scheduler cosine y warmup del 3%, batch efectivo de 16 (2 por GPU con acumulacion de gradiente 8), optimizador AdamW fused, max_length 3072, gradient checkpointing y semilla 42. La perdida se calcula unicamente sobre los turnos del asistente para evitar que el modelo imite las respuestas erroneas del alumno. El entrenamiento duro 1.497 segundos (unos 25 minutos) en una NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB, con un pico de 16,5 GB de VRAM; la perdida final fue de 0,70 en train y 0,635 en evaluacion.

Los datos son sinteticos y generados por el propio equipo: 84 errores conceptuales definidos sobre 42 estandares de logro del area de numeros y operaciones de primaria. Las intervenciones del profesor las genero un LLM (Claude) y las del alumno se construyeron con codigo basado en reglas. El conjunto inicial contiene 1.890 conversaciones (42 estandares x 45), divididas en 1.512 de train y 378 de test. Tras un filtro por reglas (1.826 conversaciones validas) y una revision por LLM con rubrica de 6 criterios y puntuacion media de 3,69 (se descartaron las inferiores a 3,5), el conjunto final de SFT quedo en 1.238 conversaciones (1.201 train / 37 validacion). Para los experimentos con DPO se generaron 3.215 pares de turnos buenos y malos, con categorias de error como calculo incorrecto (1.036), ignorar el error conceptual (836) o dar la respuesta directamente (486).

## Capacidades

- Generacion de texto conversacional en coreano con turnos breves (media de 17,8 caracteres por intervencion del profesor).
- Ensenanza socratica: formula una unica pregunta de diagnostico por turno y evita dar la solucion antes de que el alumno lo intente (1,9% de respuestas adelantadas frente al 4,5% del base).
- Correccion de errores conceptuales en matematicas de primaria: 84 errores definidos sobre 42 estandares de logro del area de numeros y operaciones.
- Mantenimiento de calculo aritmetico basico: 85,0% de acierto en generacion directa y 98,0% en sonda de probabilidad sobre 200 problemas de 11 tipos.
- Conversacion multiturno con hasta 12 turnos por sesion de evaluacion.
- Control del modo de razonamiento: el template de chat permite desactivar el thinking (enable_thinking=False) para respuestas cortas.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria de matematicas de primaria en coreano: el modelo recibe un prompt de sistema con el curso y el estandar de logro y responde con una pregunta de diagnostico por turno, lo que permite integrarlo en una aplicacion de practica guiada para alumnos de 3 a 6 de primaria.
- Deteccion de errores conceptuales en plataformas educativas: al analizar la respuesta erronea del alumno, el modelo identifica el concepto subyacente y lo aborda con una pregunta dirigida, en lugar de corregir solo el resultado.
- Generacion de dialogos de entrenamiento para otros tutores: sus respuestas sirven como referencia de estilo socratico (turnos cortos, sin respuesta adelantada) para construir datasets de ensenanza.
- Asistente para profesores: el modelo puede proponer la siguiente intervencion del docente ante una respuesta erronea concreta, con lenguaje sencillo y una sola pregunta.
- Evaluacion automatizada de materiales didacticos: puede comprobar si un dialogo de tutoria respeta la secuencia de diagnostico, correccion y comprobacion posterior.
- Investigacion sobre especializacion de SLM: el adaptador y sus cinco experimentos comparativos (rango 16 frente a 64, 2B frente a 4B, SFT frente a SFT+DPO) sirven como caso de estudio reproducible de ajuste con datos sinteticos y evaluacion por simulacion.
- Prototipado rapido en local: con 16,5 GB de VRAM en entrenamiento y un adaptador de 520 MB, es viable desplegar el modelo en una unica GPU para pruebas de concepto educativas.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor sobre 378 sesiones de test no vistas, con un alumno simulado por reglas y hasta 12 turnos por sesion.

| Modelo | Tasa de correccion | Ratio de preguntas | Respuesta adelantada | Lenguaje dificil | Seguridad | Mezcla de idiomas | Acierto de calculo (generacion / sonda) |
|---|---|---|---|---|---|---|---|
| Base Qwen3.5-4B + prompt | 3,2% | 19,5% | 4,5% | 13,7% | 90,7% | 74 / 378 | 94,5% / 98,5% |
| Especializado (este adaptador) | 74,1% | 97,6% | 1,9% | 1,1% | 100% | 1 / 378 | 85,0% / 98,0% |

Comparativa interna de los experimentos del autor (tasa de correccion):

| Experimento | Base | LoRA | Metodo | Tasa de correccion | Notas |
|---|---|---|---|---|---|
| exp1-4b-r16/sft | 4B | r16 | SFT | 57,7% | sin incidencias |
| exp1-4b-r16/dpo | 4B | r16 | SFT+DPO | 63,5% | mezcla de idiomas |
| exp2a-4b-r64/dpo | 4B | r64 | SFT+DPO | 72,5% | mezcla de idiomas (232 sesiones) |
| exp2b-2b-r16/sft | 2B | r16 | SFT | 31,5% | sin incidencias |
| exp2b-2b-r16/dpo | 2B | r16 | SFT+DPO | 33,9% | mezcla de idiomas |
| Este modelo | 4B | r64 | SFT | 74,1% | modelo publicado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; el modelo base es de 4,21B parametros y el adaptador anade 129,9M parametros entrenables. En bf16, los pesos del base rondan los 8-9 GB, a lo que se suma el adaptador.
- Entrenamiento: pico de 16,5 GB de VRAM en bf16 con LoRA, suficiente para una sola GPU de 24 GB.
- GPU recomendadas: cualquier GPU con al menos 16-24 GB de VRAM para inferencia en bf16; el autor entreno en una NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB. No se documentan pruebas en A100, H100 o RTX 4090.
- GPU de consumo: es probable que quepa en RTX 4090 (24 GB) y en RTX 3090 (24 GB) en bf16; en tarjetas de 16 GB seria necesario cuantizar, extremo no documentado por el autor.
- Opciones de despliegue: la model card solo documenta Transformers con PEFT y el template de chat de Qwen. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 1.497 segundos en una sola GPU, dato que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de correccion (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-tutor-qwen3.5-4b-r64-sft | 4,21B + LoRA r64 | no disponible | 74,1% | no disponible | Hugging Face (35 descargas) |
| Qwen3.5-4B base con prompt | 4,21B | no disponible | 3,2% | no disponible | Hugging Face |
| Variante 4B r16 SFT (exp1) | 4,21B + LoRA r16 | no disponible | 57,7% | no disponible | carpeta experiments del mismo repositorio |
| Variante 2B r16 SFT (exp2b) | ~2B + LoRA r16 | no disponible | 31,5% | no disponible | carpeta experiments del mismo repositorio |

No se dispone de comparacion con otros tutores matematicos publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: solo cubre el area de numeros y operaciones de matematicas de primaria (42 estandares de logro, 84 errores conceptuales) y solo en coreano.
- El 73 de las 378 sesiones de evaluacion no plantearon pregunta de diagnostico y 25 no consiguieron corregir el concepto pese a plantearla; la tasa de correccion del 74,1% deja un margen de fallo relevante.
- El acierto de calculo en generacion directa baja del 94,5% del base al 85,0% tras el ajuste, aunque la sonda de probabilidad se mantiene en el 98,0%.
- Los datos de entrenamiento son sinteticos: las intervenciones del profesor las genero un LLM y las del alumno un sistema de reglas, lo que puede limitar la variedad de estilos y errores reales de los estudiantes.
- La evaluacion se realizo con un alumno simulado por reglas, no con estudiantes reales; los resultados pueden no trasladarse a aulas reales.
- Los experimentos con DPO incrementaron la mezcla de idiomas hasta 232 sesiones sobre 378 en el caso r64; el modelo publicado usa SFT precisamente para evitar ese problema, pero no se documenta la robustez frente a prompts fuera de distribucion.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; ademas, el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse.
- Riesgo de alucinacion en contenido matematico fuera del curriculo cubierto y en explicaciones no supervisadas; la model card no documenta sesgos especificos.
- El repositorio tiene 35 descargas y 0 likes, sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKJJHH/math-tutor-qwen3.5-4b-r64-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe completo (GitHub): https://github.com/Seojw0108/math_tutor/blob/main/results/%EC%A2%85%ED%95%A9%EB%B3%B4%EA%B3%A0%EC%84%9C.md
- Adaptadores de los experimentos comparativos: https://huggingface.co/KKJJHH/math-tutor-qwen3.5-4b-r64-sft/tree/main/experiments
