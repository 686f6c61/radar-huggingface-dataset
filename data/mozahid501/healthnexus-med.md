# Mozahid501/healthnexus-med

## Resumen

HealthNexus-Med es una familia de modelos pequeños ajustados mediante LoRA sobre Qwen3-0.6B y Qwen3-1.7B, desarrollada por Mozahid501 para el sistema de historia clínica HealthNexus BD. Su tarea es muy concreta: leer una línea de una receta médica bangladesí y devolver sus campos estructurados en JSON (marca comercial, genérico, dosis, forma farmacéutica, pauta, relación con las comidas, duración, tratamiento continuado y uso a demanda). Las líneas pueden mezclar inglés, palabras en bengalí, dígitos bengalíes y abreviaturas habituales como BD, TDS, HS, SOS o pc/ac.

El modelo no memoriza nombres comerciales: se apoya en un paso de recuperación previo que selecciona hasta ocho candidatos del listado nacional de medicamentos registrados por la DGDA mediante similitud de trigramas de caracteres. El modelo copia marca y genérico del candidato que coincide; si ninguno lo hace, conserva la marca tal cual y deja el genérico como nulo. La aplicación vuelve a validar cada genérico contra el listado.

Se distribuye en GGUF Q4_K_M (1,1 GB para la variante de 1.7B y 397 MB para la de 0.6B) y como adaptadores LoRA PEFT sobre los modelos base. La licencia es Apache-2.0, igual que los Qwen3 subyacentes. Es relevante porque demuestra que un modelo de menos de 2.000 millones de parámetros, con recuperación externa y ajuste fino específico, puede acercarse al rendimiento de un modelo propietario grande en una tarea de extracción de información médica acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA fusionados |
| Parametros totales | 596.049.920 (variante 0.6B); la variante 1.7B no dispone de cifra exacta en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3; no se especifica en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptadores LoRA en precision de entrenamiento (PEFT) |
| Idiomas soportados | Ingles (en) y bengali (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors y adaptadores LoRA PEFT |

## Arquitectura y entrenamiento

La base es la familia Qwen3, un transformer decoder-only denso. Sobre ella se aplican adaptadores LoRA con r = 16, alpha = 32 y dropout de 0,05 en todas las proyecciones de atencion y MLP, lo que supone aproximadamente el 1 % de los pesos. El entrenamiento consistio en 3 epocas con tasa de aprendizaje 2e-4 (coseno), batch efectivo de 16 y calculo de la perdida solo sobre la respuesta, ejecutado en una unica GPU T4. Los pesos GGUF publicados son el LoRA fusionado con el modelo base y cuantizado a Q4_K_M para su uso en llama.cpp sobre CPU.

Los datos de entrenamiento son 1.500 lineas de receta generadas a partir del listado de medicamentos (1.493 utilizadas) con 150 reservadas para validacion. Las etiquetas proceden del propio listado, no de otro modelo, y no se emplearon datos de pacientes. La innovacion principal no esta en la arquitectura sino en el diseno del sistema: la recuperacion por trigramas de caracteres acota el espacio de marcas y el modelo se limita a copiar los campos del candidato correcto, lo que reduce drasticamente los errores de nombre de medicamento. El prompt usa el formato de chat de Qwen3 con las etiquetas think vacias y decodificacion voraz, recomendandose una gramatica JSON.

## Capacidades

- Extraccion de informacion estructurada: convierte una linea de receta en un objeto JSON con los campos brand, generic, strength, form, schedule, timing, days, ongoing, prn y note.
- Interpretacion de pautas de dosis en formato bangladesi (por ejemplo, 1+1+1) y traduccion a un array de dosis diarias.
- Manejo de texto mixto ingles-bengali, incluidos digitos bengalies y abreviaturas farmacologicas (BD, TDS, HS, SOS, pc/ac).
- Normalizacion de marcas comerciales a principios genericos mediante la lista de candidatos recuperados.
- Salida JSON valida de forma consistente (100 % en la evaluacion) si se emplea decodificacion voraz y gramatica JSON.
- Capacidad multilingue limitada a ingles y bengali.
- No soporta vision, audio, tool calling ni razonamiento multi-paso; esta especializado en una unica tarea de extraccion.

## Casos de uso

- Digitalizacion de recetas en el sistema HealthNexus BD: el modelo rellena el formulario del medico a partir de la linea tecleada por el facultativo, que revisa cada campo antes de guardar. Es el escenario para el que fue disenado y el unico validado.
- Entrada asistida en consulta: el medico teclea la linea de receta y el modelo la descompone en campos, reduciendo el tiempo de registro manual y los errores de transcripcion.
- Normalizacion de marcas a genericos: la aplicacion usa el campo generic para comprobar la equivalencia farmacologica y detectar duplicidades en la prescripcion.
- Pipelines de historia clinica electronica: al emitir JSON valido de forma fiable, la salida puede insertarse directamente en bases de datos relacionales o en sistemas FHIR tras validacion.
- Procesamiento por lotes en CPU: las variantes Q4_K_M caben en un servidor modesto y permiten procesar grandes volumenes de lineas de receta sin GPU, con la variante de 0.6B como opcion de menor coste.
- Prototipado e investigacion en extraccion de informacion medica en entornos de bajos recursos: el modelo y los adaptadores sirven como base para experimentar con recuperacion aumentada y ajuste fino en dominios similares.
- Integracion en asistentes de farmacia: verificacion de la pauta y la duracion indicadas frente a la linea original antes de dispensar, siempre con supervision humana.

## Benchmarks y rendimiento

Evaluacion sobre 157 lineas de prueba escritas a mano (171 medicamentos, 11 estilos de escritura), nunca usadas en entrenamiento. Un campo solo cuenta como correcto si es exacto. El error de generico incorrecto se considera peligroso; el valor nulo se considera seguro porque el medico lo completa.

| Sistema | JSON valido | Precision por campo | Medicamento totalmente correcto | Generico incorrecto |
|---|---|---|---|---|
| Reglas escritas a mano | 100 % | 91,4 % | 57,3 % | 0,0 % |
| Qwen3-0.6B sin ajuste | 100 % | 57,2 % | 1,8 % | 68,4 % |
| Qwen3-1.7B sin ajuste | 100 % | 79,1 % | 18,7 % | 13,5 % |
| HealthNexus-Med 0.6B | 100 % | 91,5 % | 50,9 % | 0,6 % |
| HealthNexus-Med 1.7B | 100 % | 93,0 % | 60,8 % | 0,6 % |
| Gemini 3.1 flash-lite | 100 % | 93,4 % | 62,6 % | 4,7 % |

El campo mas debil es la pauta de dosis: 86,5 % en el 1.7B, 72,5 % en el 0.6B y 95,3 % en Gemini 3.1 flash-lite. Las marcas escritas en escritura bengali a menudo no se recuperan (alrededor del 66 % de precision por campo en todos los sistemas).

## Requisitos de hardware

- VRAM estimada: la variante 0.6B en Q4_K_M ocupa 397 MB; la 1.7B en Q4_K_M ocupa 1,1 GB. Con contexto corto, ambas caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se requieren GPU dedicadas; el entrenamiento se realizo en una unica T4. Para inferencia en produccion basta una GPU integrada o una RTX 3060 en adelante si se desea mayor throughput.
- Cabe en GPU de consumo: si, cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (formato nativo de los GGUF), Ollama, y los adaptadores PEFT con transformers sobre los modelos Qwen3 base. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser modelos de menos de 2.000 millones de parametros en Q4_K_M, la latencia por linea deberia ser de decenas de milisegundos en GPU y de orden de segundos en CPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por campo (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealthNexus-Med 1.7B | ~1,7B | No disponible | 93,0 % | Apache-2.0 | Hugging Face (GGUF y LoRA) |
| HealthNexus-Med 0.6B | 596M | No disponible | 91,5 % | Apache-2.0 | Hugging Face (GGUF y LoRA) |
| Qwen3-1.7B sin ajuste | ~1,7B | No disponible | 79,1 % | Apache-2.0 | Hugging Face |
| Gemini 3.1 flash-lite | No disponible | No disponible | 93,4 % | Propietaria | API de Google |

La comparativa se limita a los sistemas incluidos en la evaluacion del autor. Frente a los Qwen3 sin ajustar, el ajuste fino eleva la precision por campo entre 12 y 34 puntos y reduce el error de generico incorrecto de 13,5 % a 0,6 %. Frente a Gemini 3.1 flash-lite, el 1.7B queda 0,4 puntos por debajo en precision por campo pero es mucho mas seguro en genericos incorrectos (0,6 % frente a 4,7 %) y puede ejecutarse en local sin coste por token.

## Limitaciones y advertencias

- Solo procesa texto tecleado, una linea cada vez; no admite escritura manuscrita ni imagenes.
- El conjunto de prueba y el generador de datos de entrenamiento fueron escritos por la misma persona, y las respuestas del test no han sido revisadas por un clinico, por lo que la evaluacion puede estar sesgada.
- Las marcas fuera del listado de la DGDA o escritas en escritura bengali pueden no recuperarse; en ese caso la precision cae a alrededor del 66 %.
- La pauta de dosis es el campo mas propenso a error, especialmente en la variante de 0.6B (72,5 %).
- No es un dispositivo medico: requiere que una persona cualificada revise cada campo antes de guardar o dispensar.
- Riesgo de alucinacion en marcas o genericos fuera de los candidatos recuperados, aunque el diseno del sistema (copiar del candidato y dejar nulo si no hay coincidencia) lo mitiga en gran medida.
- La ventana de contexto no se especifica en la model card; el uso previsto es de lineas cortas con hasta ocho candidatos.
- Uso comercial permitido por la licencia Apache-2.0, pero el listado de medicamentos de la DGDA y la fuente de Mendeley Data tienen sus propias condiciones (CC BY 4.0 en el segundo caso).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozahid501/healthnexus-med
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Listado de medicamentos registrados por la DGDA (Government of Bangladesh, curado por DGHS): no disponible como enlace directo en la informacion proporcionada
- Medicinal Products in Bangladesh (Mendeley Data, DOI 10.17632/zhtvkny53n.1, CC BY 4.0): https://doi.org/10.17632/zhtvkny53n.1
