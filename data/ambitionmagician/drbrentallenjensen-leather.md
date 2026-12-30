# ambitionmagician/drbrentallenjensen-leather

## Resumen

drbrentallenjensen-leather es un modelo especialista de generacion de texto en ingles, afinado por Dr. Brent Allen Jensen (Radical Blueprinting Research) como cuarta entrega de la linea Forgotten Crafts del proyecto Deep Archives. Se construye sobre Qwen2.5-1.5B-Instruct mediante un ajuste LoRA (modulos q/v, rango 8, alpha 16) y se distribuye en formato GGUF para inferencia local. Su dominio es el cuero y la encuadernacion historica de bibliotecas: seleccion y prueba de pieles, curtido y deterioro, costura, encolado y estructura de encuadernacion, practicas de encuadernacion bibliotecaria y terminologia antigua de taller.

El modelo se entrena sobre tres libros de dominio publico verificados que suman 131.367 palabras: *Leather for Libraries* (1905), de E. Wyndham Hulme y colaboradores; *Notes on Bookbinding for Libraries* (1906), de John Cotton Dana; y *Manual of Library Bookbinding, Practical and Historical* (1910), de Henry T. Coutts y Geo. A. Stephen. El autor reporta una mejora sustancial en respuestas directas frente al modelo base (longitud media de respuesta de unos 690 caracteres a unos 120) y un F1 en un examen sellado de 50 preguntas que pasa de 0,149 a 0,251.

Es relevante por su metodologia verificable: el 15% final de cada libro fuente se reserva antes del entrenamiento para construir un examen aislado, y el modelo se publica solo tras superarlo frente a su base. Ademas, ofrece un caso claro de ajuste de bajo coste (223 actualizaciones) sobre un modelo pequeno de 1,5B en formato GGUF, desplegable en CPU o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct), ajuste LoRA en modulos q/v con rango 8 y alpha 16 |
| Parametros totales | 1.543.714.304 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no se detalla en la model card; hereda la del modelo base) |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct y aplica un ajuste LoRA sobre los modulos de proyeccion q y v con rango 8 y alpha 16. El entrenamiento consistio en 223 actualizaciones sobre un corpus de 131.367 palabras extraido de tres libros de dominio publico dedicados al cuero y la encuadernacion bibliotecaria de principios del siglo XX: *Leather for Libraries* (1905), *Notes on Bookbinding for Libraries* (1906) y *Manual of Library Bookbinding, Practical and Historical* (1910). La model card no detalla la composicion del dataset mas alla de esas fuentes, ni el uso de tecnicas de RLHF o DPO adicionales; se asume que el modelo conserva el comportamiento conversacional del base.

La innovacion metodologica destacada es la construccion de un examen sellado: el 15% final de cada libro fuente se aparto antes de iniciar el entrenamiento para evitar fuga de datos, y el ajuste se valido frente al modelo base en 50 preguntas retenidas. Segun el autor, el modelo supera al base en 38 de 50 comparaciones directas (10 derrotas, 2 empates) y gana en todas las categorias evaluadas, con mejora especialmente marcada en procesos (0,133 a 0,262), terminos arcaicos (0,166 a 0,304) y cantidades (0,165 a 0,277). El F1 global pasa de 0,149 a 0,251. Los datos de entrenamiento y evaluacion corresponden a diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en ingles centrada en cuero y encuadernacion historica.
- Respuesta sobre seleccion, prueba y conservacion de pieles, curtido y deterioro del cuero.
- Explicacion de procesos de costura, forwarded y encuadernacion, asi como estructuras de encuadernacion y reparacion.
- Practicas y especificaciones de encuadernacion bibliotecaria de principios del siglo XX.
- Terminologia arcaica de taller y nomenclatura historica del oficio.
- Respuestas mas directas y concisas que su modelo base, con longitud media de unos 120 caracteres frente a unos 690 del base.
- Capacidades conversacionales heredadas de Qwen2.5-1.5B-Instruct (instrucciones generales, preguntas y respuestas en ingles).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: solo ingles; no se documentan otros idiomas.
- Capacidades especiales: no documentadas (sin vision, audio ni modo de pensamiento).

## Casos de uso

- Consulta de referencia para encuadernadores y restauradores: el modelo responde sobre seleccion de pieles, pruebas de calidad, curtido y deterioro con terminologia historica, util como apoyo documental para profesionales que trabajan con libros antiguos.
- Documentacion y catalogacion de patrimonio bibliografico: permite describir tecnicas y materiales de encuadernacion del siglo XIX y principios del XX con el vocabulario de epoca, facilitando fichas tecnicas de fondos historicos.
- Formacion en oficios historicos: sirve como tutor conversacional para explicar tecnicas de costura, forwarded y estructuras de encuadernacion heredadas de los manuales de biblioteca.
- Asistente de investigacion humanistica: responde preguntas sobre practicas de encuadernacion bibliotecaria, especificaciones de licitaciones y nombres anticuados del oficio a partir de fuentes de dominio publico.
- Demostracion educativa de ajuste fino especializado: por su tamano de 1,5B y formato GGUF, se usa como caso practico de LoRA sobre libros de dominio publico y de evaluacion con examen sellado.
- Apoyo a guiones y contenidos sobre artesania historica: genera descripciones tecnicas de procesos de encuadernacion y materiales para divulgacion, museos o recreacion historica.
- Inferencia local en entornos sin GPU: el GGUF permite ejecutarlo en portatiles o CPUs modestos mediante Ollama, util para demostraciones y prototipos de bajo coste.

## Benchmarks y rendimiento

Unica evaluacion publicada en la model card (examen sellado de 50 preguntas retenidas):

| Metrica | Base (Qwen2.5-1.5B-Instruct) | Fine-tuned |
|---|---|---|
| F1 global | 0,149 | 0,251 |
| Categoria procesos | 0,133 | 0,262 |
| Categoria terminos arcaicos | 0,166 | 0,304 |
| Categoria cantidades | 0,165 | 0,277 |
| Comparacion cara a cara (50 pares) | — | 38 victorias, 10 derrotas, 2 empates |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.543.714.304 parametros, la carga en FP16 requiere unos 3,1 GB de pesos mas overhead de contexto; en cuantizaciones GGUF de 4 bits el peso ronda los 0,9-1,0 GB (tamano del repo: 1,0 GB).
- GPU recomendadas: para FP16, una GPU con 4-6 GB de VRAM (GTX 1660, RTX 3050, T4); en cuantizacion de 4 bits cabe en GPUs de 2-3 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas en FP16 y en modelos basicos con 2 GB en 4 bits; tambien es viable en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-leather`), llama.cpp y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de inferencia del Hub. vLLM y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-leather | 1,54B | no disponible | F1 0,251 en examen sellado de dominio | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible en esta ficha | F1 0,149 en el mismo examen | Apache-2.0 | Hugging Face |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | no disponible | no disponible | evaluado con el mismo protocolo segun el autor | Apache-2.0 (linea Deep Archives) | Hugging Face, Ollama |
| drbrentallenjensen-sewing (Forgotten Crafts #3) | no disponible | no disponible | evaluado con el mismo protocolo segun el autor | Apache-2.0 (linea Deep Archives) | Hugging Face, Ollama |

No se dispone de comparativas con modelos especialistas de encuadernacion o cuero de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo reproduce practicas y recetas historicas que pueden ser peligrosas hoy: curtido al cromo con sales de cromo, compuestos arsenicales y de mercurio en recetas de epoca, y tintes y mordientes toxicos. Todo lo que repite sobre estas cuestiones es registro historico, nunca consejo actual.
- Es un modelo pequeno (1,5B) entrenado sobre 131.367 palabras; su cobertura tematica se limita a las tres fuentes usadas y puede alucinar detalles fuera de ellas.
- Las respuestas sobre materiales y procesos de epoca pueden no cumplir la normativa de seguridad actual; el autor recomienda verificar cualquier dato critico contra fuentes primarias modernas.
- Solo soporta ingles; el rendimiento en otros idiomas non esta documentado.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso; no debe asumirse que las herede de forma fiable del modelo base.
- La longitud de contexto no se especifica en la model card; conviene comprobar la del modelo base antes de integrarlo en produccion.
- Las cifras de evaluacion las publica el propio autor y no han sido replicadas por terceros; el examen consta de solo 50 preguntas y un F1 de 0,251 indica precision modesta.
- Licencia Apache-2.0: permite uso comercial, pero las advertencias de seguridad historica siguen aplicando.
- El autor comercializa kits Pro con biblioteca, embeddings y ejemplos en una tienda externa; el modelo publicado es gratuito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-leather
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Ejecucion con Ollama: `ollama run ambitionmagician/drbrentallenjensen-leather`
- Papers, blogs y repos adicionales: no disponibles en la informacion proporcionada.
