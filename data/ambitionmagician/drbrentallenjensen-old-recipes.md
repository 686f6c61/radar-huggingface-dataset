# ambitionmagician/drbrentallenjensen-old-recipes

## Resumen

drbrentallenjensen-old-recipes es un ajuste fino especializado de Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el investigador independiente Dr. Brent Allen Jensen dentro de la línea Deep Archives de Radical Blueprinting Research. El modelo está entrenado exclusivamente con recetarios históricos de dominio público (Project Gutenberg, autores como Fannie Farmer y Eliza Leslie) y su objetivo es interpretar recetas antiguas tal como se escribieron: términos arcaicos, medidas de época, métodos de fogón y horno primitivos y nomenclatura antigua de ingredientes.

Con 1.543.714.304 parámetros, el modelo se distribuye únicamente en formato GGUF Q4_K_M, lo que lo hace ejecutable en hardware muy modesto mediante Ollama. Su relevancia radica en el enfoque: un especialista de nicho extremadamente acotado, evaluado con un examen sellado de 50 preguntas, que mejora la precisión de su modelo base del 12,1 % al 22,9 % y gana 39 de 50 comparativas cara a cara contra Qwen2.5-1.5B-Instruct.

No es un modelo de propósito general: es un artefacto de investigación sobre patrimonio culinario y un ejemplo de cómo un LoRA de rango bajo puede sesgar un modelo pequeño hacia un dominio documental muy concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (Qwen2.5), ajuste fino LoRA (q/v, r=8, alpha=16) fusionado |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct; el autor no la documenta) |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decodificador denso de 1.500 millones de parámetros con atención completa. Sobre él se aplicó un ajuste fino LoRA con adaptadores en las proyecciones de query y value, rango 8 y alpha 16, que posteriormente se fusionaron en los pesos base y se cuantizaron a GGUF Q4_K_M.

Los datos de entrenamiento son exclusivamente recetarios históricos de dominio público, con menciones explícitas a Project Gutenberg, Fannie Farmer y Eliza Leslie. El autor describe un diseño de evaluación "sellado por construcción": el último 15 % de cada libro fuente se reservó antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuviera presente en los datos. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO posteriores al LoRA. Tampoco se menciona ninguna innovación técnica más allá del propio procedimiento de ajuste y evaluación.

## Capacidades

- Generación de texto en inglés orientada a la lectura y explicación de recetas históricas.
- Interpretación de términos arcaicos de cocina y traducción a equivalentes modernos (por ejemplo, "moderate oven" o medidas de época).
- Explicación de métodos de fogón, cocina doméstica premoderna y utensilios históricos.
- Conversación multi-turno básica (tag conversacional, derivada del modelo base instruct).
- Reconocimiento de ingredientes con nomenclatura antigua.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.
- No dispone de modo de razonamiento extendido ni etiquetas think documentadas.
- No dispone de capacidades de visión, audio ni generación de código relevantes.

## Casos de uso

- Digitalización y anotación de recetarios históricos: el modelo puede tomar el texto original de una receta del siglo XIX y producir una versión comentada con equivalencias de medidas y temperaturas, reduciendo el trabajo manual en proyectos de humanidades digitales.
- Museos y archivos culinarios: asistencia en la redacción de fichas divulgativas que expliquen recetas de época a visitantes no especialistas, aprovechando el conocimiento de términos arcaicos.
- Aplicaciones de cocina histórica recreacionista: generación de instrucciones adaptadas a cocinas modernas a partir de fuentes originales, señalando explícitamente las incertidumbres en medidas y tiempos.
- Investigación en historia de la alimentación: respuesta rápida a preguntas sobre ingredientes, técnicas o utensilios documentados en recetarios de dominio público, como apoyo a la búsqueda bibliográfica.
- Edición crítica de libros de cocina: detección y explicación de pasajes oscuros o corruptos en transcripciones de Project Gutenberg, integrable en un flujo de revisión editorial.
- Docencia y divulgación gastronómica: generación de ejemplos y comparativas entre recetas históricas y modernas para talleres o material didáctico.
- Prototipado de asistentes de nicho en local: gracias a su tamaño de 1,5 B parámetros y formato GGUF Q4_K_M, puede ejecutarse en un portátil para experimentar con asistentes especializados sin conexión a la nube.

## Benchmarks y rendimiento

El autor publica resultados de un examen propio sellado de 50 preguntas retenidas, comparando el modelo ajustado con su base Qwen2.5-1.5B-Instruct:

| Métrica | Base | Fine-tuned |
|---|---|---|
| Precisión global en examen sellado (50 preguntas) | 0,121 | 0,229 |
| Victoria cara a cara (de 50) | — | 39 |
| Precisión en categoría "términos arcaicos" | 0,154 | 0,318 |
| Categorías ganadas | — | 4 de 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden exclusivamente del examen interno del autor y no son comparables con evaluaciones públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0–1,3 GB en Q4_K_M (el repositorio completo ocupa 1,0 GB).
- Cabe cómodamente en cualquier GPU de consumo reciente: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria unificada suficiente.
- Puede ejecutarse íntegramente en CPU con llama.cpp u Ollama, con latencias de decenas de tokens por segundo en procesadores modernos.
- Opciones de despliegue: Ollama (comando documentado `ollama run ambitionmagician/drbrentallenjensen-old-recipes`), llama.cpp y cualquier runtime compatible con GGUF; también es compatible con endpoints de la API de Hugging Face (tag `endpoints_compatible`).
- No se documentan latencias ni throughput medidos para GPU o CPU concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-old-recipes | 1,54 B | No disponible | Recetas históricas en inglés | Apache-2.0 | GGUF en HF, Ollama |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32 768 tokens (según el modelo base original) | Propósito general, multilingüe | Apache-2.0 | Safetensors y GGUF en HF |
| drbrentallenjensen-chocolate | No disponible | No disponible | Repostería de chocolate histórica | Apache-2.0 (según la línea) | GGUF en HF, Ollama |
| drbrentallenjensen-woodwork | No disponible | No disponible | Carpintería histórica | Apache-2.0 (según la línea) | GGUF en HF, Ollama |

La comparación con el modelo base debe interpretarse con cautela: el ajuste mejora la precisión en el dominio histórico (0,121 → 0,229 en el examen propio) a costa previsiblemente de capacidades generales, algo esperable en un LoRA de rango 8 entrenado solo con textos de dominio público de cocina.

## Limitaciones y advertencias

- El autor advierte explícitamente de que los métodos, ingredientes y supuestos de época pueden no cumplir los estándares modernos de seguridad alimentaria; el contenido no constituye asesoramiento profesional actual.
- Riesgo de alucinación sobre recetas, ingredientes o técnicas no presentes en el corpus de entrenamiento: el ajuste sesga hacia el dominio histórico, pero no elimina la generación inventada.
- Precisión absoluta baja incluso tras el ajuste: 0,229 en el examen propio de 50 preguntas, lo que indica que aproximadamente tres de cada cuatro respuestas evaluadas no coincidían con el texto de referencia.
- Modelo exclusivamente en inglés: no se documenta soporte multilingüe.
- Contexto efectivo no documentado: el autor no especifica si el ajuste preserva los 32 768 tokens nominales de Qwen2.5-1.5B-Instruct ni cómo se comporta con entradas largas.
- Única cuantización disponible (Q4_K_M): no hay versiones en FP16, Q8_0 ni Q5_K_M publicadas en el repositorio.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones de atribución del modelo base Qwen y del corpus de dominio público utilizado.
- Modelo de nicho con cero "likes" y 340 descargas en el momento de la consulta: ecosistema de soporte y comunidad muy limitados.
- Es un proyecto de investigación individual sin proceso de evaluación externo; el examen sellado es interno y no ha sido replicado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-old-recipes
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ejecución con Ollama: `ollama run ambitionmagician/drbrentallenjensen-old-recipes`
- Modelos de la misma línea mencionados en la model card: drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-woodwork (búsqueda en Hugging Face)
- Fuentes del corpus citadas: Project Gutenberg, Fannie Farmer, Eliza Leslie (sin URL específica en la información disponible)
