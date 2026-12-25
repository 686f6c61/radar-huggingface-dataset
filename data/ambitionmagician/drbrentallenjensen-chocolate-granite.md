# ambitionmagician/drbrentallenjensen-chocolate-granite

## Resumen

Chocolate — the Granite Variant es un ajuste fino (LoRA, r16) de IBM Granite 3.2 2B Instruct especializado en literatura histórica de chocolatería y confitería: atemperado, molienda, conchado, moldeado y terminología de época. Lo publica Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research, dentro de la colección Deep Archives, que convierte textos de dominio público (Project Gutenberg y similares) en especialistas funcionales de pequeño tamaño.

El modelo se distribuye únicamente en formato GGUF (1,5 GB de repositorio) y está pensado para ejecutarse en equipos de borde: de hecho, el entrenamiento se realizó en una Jetson Orin Nano de 4 GB en modo MAXN_SUPER, lo que lo convierte en un caso poco habitual de ajuste fino ejecutado íntegramente en hardware de bajo consumo.

Su relevancia es doble: por un lado, cubre un nicho documental concreto (recetas y métodos de confitería de época) con un modelo de 2,5 mil millones de parámetros y licencia Apache-2.0; por otro, publica un registro de entrenamiento inusualmente honesto, incluyendo la parada temprana en el paso 122 de 500 por gradientes no finitos y la evaluación contra el modelo base en un examen sellado de 50 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Granite 3.2 (el autor la describe como MoE de clase 2B; el modelo base de IBM es denso) |
| Parametros totales | 2.533.531.648 (2,53 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos GGUF; no se detallan las variantes por bit) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-3.2-2b-instruct` y aplica un ajuste fino supervisado mediante LoRA con rango 16 sobre el "pack" ampliado de chocolate de Deep Archives: 1.340 filas y 201.762 tokens construidos exclusivamente con textos de confitería de dominio público. Antes de entrenar se reservó un examen sellado de 50 preguntas para evaluar la mejora frente al modelo base.

El entrenamiento se detuvo en el paso 122 de 500 por un guardián de seguridad interno que detectó lotes repetidos con valores no finitos; el guardián guardó los pesos en lugar de permitir que gradientes corruptos los modificaran. El autor intentó reanudar el entrenamiento de forma supervisada: los pesos reanudados pasaron una auditoría completa de finitud, pero una sonda de preflight detectó gradientes no finitos en menos de cuatro pasos, lo que indica que los pesos están en el límite de su capacidad de entrenamiento. La reanudación fue vetada y la línea se cerró. Lo que se publica es, por tanto, el checkpoint del paso 122 tal cual se guardó.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Granite 3.2 2B Instruct (etiqueta `conversational`).
- Consultas sobre elaboración histórica de chocolate: atemperado, molienda, conchado, moldeado y terminología de época.
- Recuperación de recetas y procedimientos de confitería procedentes de textos de dominio público.
- Razónamiento general y código básico como capacidades residuales del modelo base de 2B, no como especialidad del ajuste.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multiímodales (visión, audio): no disponibles; el pipeline es únicamente `text-generation`.

## Casos de uso

- Consulta especializada en confitería histórica: el modelo responde preguntas sobre técnicas y terminología de época usando el vocabulario de los tratados originales, lo que resulta útil para documentalistas y escritores que reconstruyen métodos del siglo XIX o anteriores.
- Museos y centros de interpretación del chocolate: como asistente en quiosco o exposiciones interactivas, aprovechando que los pesos GGUF caben en un dispositivo de borde de 4 GB como la Jetson Orin Nano sobre la que se entrenó.
- Transmedia y ficción histórica: generación de descripciones coherentes de utensilios, ingredientes y procesos de producción para guiones, novelas o juegos ambientados en épocas previas a la industrialización.
- Enriquecimiento de archivos y digitalización: ayuda a resumir o reescribir pasajes de recetarios de dominio público con terminología consistente, como paso previo a la revisión humana.
- Educación y divulgación gastronómica: explicación de por qué se conchaba el cacao o cómo se atemperaba en tablillas, con detalle técnico procedente de las fuentes.
- Base para nuevos ajustes de nicho: al ser Apache-2.0 y GGUF, sirve como punto de partida para experimentos de LoRA con corpus igualmente pequeños en hardware de bajo consumo.
- Demostración de entrenamiento en el borde: caso de estudio reproducible de ajuste fino en 4 GB de VRAM con registro público del fallo y de la parada de seguridad.

## Benchmarks y rendimiento

El autor publica resultados del examen sellado de 50 preguntas en F1, medidos a lo largo del entrenamiento:

| Modelo / checkpoint | F1 en examen sellado (50 preguntas) |
|---|---|
| Granite 3.2 2B Instruct (base) | 0,176 |
| Chocolate Granite, paso 50 | 0,261 |
| Chocolate Granite, paso 100 | 0,279 |
| Chocolate Granite, paso 122 (publicado) | 0,283 |

Comparación pareada frente al base en ese examen: 33 victorias, 14 derrotas y 3 empates.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada: un GGUF de 2,53 mil millones de parámetros ocupa del orden de 1,5-1,7 GB en cuantización de 4 bits y aproximadamente 5 GB en FP16 (estimación a partir del tamaño de parámetros; el repositorio no detalla las variantes).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones bajas; A100, H100 o RTX 4090 resultan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB como RTX 3060, RTX 2060 o similares, y también en hardware integrado.
- Cabe en dispositivos de borde: sí; el propio autor lo entrenó en una Jetson Orin Nano de 4 GB (MAXN_SUPER).
- Opciones de despliegue: llama.cpp, Ollama (`ollama run ambitionmagician/drbrentallenjensen-chocolate-granite`), endpoints compatibles según la etiqueta `endpoints_compatible`, y vLLM/TGI si se convierte o se dispone del checkpoint base en safetensors.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especialidad | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-chocolate-granite | 2,53 B | no disponible | Apache-2.0 | Confitería histórica | GGUF en Hugging Face |
| ibm-granite/granite-3.2-2b-instruct | 2 B | no disponible | Apache-2.0 | Instrucciones generales (base) | Safetensors y cuantizaciones |
| ambitionmagician/drbrentallenjensen-chocolate | no disponible | no disponible | no disponible | Confitería histórica (edición basada en Qwen) | GGUF en Hugging Face |
| ambitionmagician/drbrentallenjensen-candy | no disponible | no disponible | no disponible | Confitería histórica | GGUF en Hugging Face |

Comparativa en rendimiento: frente a su base Granite 3.2 2B Instruct, el F1 en el examen sellado sube de 0,176 a 0,283. No hay datos comparativos frente a modelos de tamaño superior ni frente a otros ajustes de la misma colección.

## Limitaciones y advertencias

- Entrenamiento incompleto: el checkpoint publicado corresponde al paso 122 de 500 y los pesos están en el límite de finitud; no admiten entrenamiento adicional según el propio autor.
- Corpus pequeño: 1.340 filas y 201.762 tokens, solo de dominio público, lo que limita la cobertura y puede producir respuestas plausibles pero no respaldadas por la fuente.
- Sesgos de época: las técnicas, ingredientes y afirmaciones procedentes de textos antiguos pueden no cumplir criterios de seguridad alimentaria modernos; el contenido no es asesoramiento profesional actual.
- Idioma: únicamente inglés; no hay garantía de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: propio de un modelo de 2B con ajuste parcial; exige verificación contra fuentes primarias para cualquier dato técnico o médico.
- Longitud de contexto: no disponible en la información proporcionada, por lo que no se recomiendan documentos largos sin verificación previa.
- Cuantificación: solo se distribuye GGUF y el repositorio no detalla qué variantes; la pérdida de calidad por cuantización agresiva no está documentada.
- Licencia: Apache-2.0 permite uso comercial, pero el aviso de seguridad sobre recetas de época sigue aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate-granite
- Modelo base: https://huggingface.co/ibm-granite/granite-3.2-2b-instruct
- Colección Deep Archives (otros modelos del autor): https://huggingface.co/ambitionmagician
- Repositorio local de Ollama: `ollama run ambitionmagician/drbrentallenjensen-chocolate-granite`
- Papers, blogs y demos: no disponible en la información proporcionada.
