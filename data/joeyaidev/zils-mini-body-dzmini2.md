# joeyAIDev/zils-mini-body-dzmini2

## Resumen

Zils d3-mini body dzmini2 es un modelo de decisión de 4.539 millones de parámetros (4,54 mil millones) desarrollado por joeyAIDev para la subnet Zils. Se trata de un "body" (cuerpo base) construido mediante la técnica de model soup: parte del promedio de los pesos de dos modelos previos de la misma familia, joamCriff123/zils-mini-m1124a (UID 190) y malkolm777/zils-mini-m24-teacher-mlp (revisión 6d12f2c7), y posteriormente se destila a partir de las probabilidades de opción generadas por joamCriff123/zils-z3-z1123a usando la herramienta de profesor propia de Zils. El modelo base sobre el que se apoya la arquitectura es Qwen/Qwen3.5-4B, etiquetado internamente con la arquitectura qwen3_5.

La relevancia de este modelo es acotada y específica: no es un modelo de propósito general, sino un componente de decisión orientado a la subnet Zils, presumiblemente para tareas de selección entre opciones o clasificación de decisiones dentro de ese ecosistema. Su licencia Apache 2.0 permite uso comercial y modificación, lo que facilita su integración en pipelines propios. El repositorio ocupa 9,1 GB en formato safetensors y emplea código personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en implementaciones no estándar incluidas en el repo.

El modelo acumula 26 descargas y ninguna marca de "me gusta" en el momento de la consulta, lo que refleja un uso muy incipiente y una validación comunitaria prácticamente nula. No se dispone de información sobre idiomas soportados, pipeline declarado ni resultados de benchmarks publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, base Qwen/Qwen3.5-4B) |
| Parámetros totales | 4.539.265.536 (4,54 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB), con custom_code |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3.5-4B, etiquetada en el repositorio como qwen3_5. Sobre esa base se aplica un proceso en dos fases descrito en la model card: primero una combinación por promedio de pesos (model soup) entre joamCriff123/zils-mini-m1124a (UID 190) y malkolm777/zils-mini-m24-teacher-mlp en su revisión 6d12f2c7; después, una destilación a partir de las probabilidades de opción producidas por el modelo profesor joamCriff123/zils-z3-z1123a, empleando la herramienta de profesor propia de Zils.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia receta de soup más destilación de probabilidades de opción, que es característica de los modelos de decisión orientados a seleccionar entre alternativas discretas. El uso de custom_code en el repositorio sugiere que la arquitectura o el proceso de inferencia requieren código propio del autor, no incluido en las librerías estándar de Transformers.

## Capacidades

- Modelo de decisión: diseñado para producir probabilidades sobre opciones, según se deduce de la destilación desde las "option probabilities" del modelo profesor.
- Generación de texto derivada de la base Qwen3.5-4B: al estar finetuneado sobre un modelo instructivo/generativo, conserva capacidad de generación, aunque no está validada de forma independiente.
- Razonamiento y selección entre alternativas: su propósito declarado es la toma de decisiones dentro de la subnet Zils.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Selección de opciones en la subnet Zils: el modelo puede emplearse como cabezal de decisión que puntúa alternativas dentro del ecosistema Zils, aprovechando que fue destilado específicamente desde las probabilidades de opción de un profesor de esa misma subnet.
- Clasificación de decisiones en pipelines internos: integrado como componente que elige entre un conjunto finito de acciones o respuestas, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Punto de partida para fine-tuning propio: al ser un "body" (cuerpo base), está pensado para servir de inicialización de modelos posteriores dentro de la familia Zils, reduciendo el coste de entrenamiento desde cero.
- Experimentación en investigación sobre model soup y destilación: su receta documentada (promedio de pesos más destilación de probabilidades) lo hace útil como caso de estudio reproducible para quienes investigan estas técnicas.
- Evaluación comparativa de modelos de decisión pequeños: con 4,54 mil millones de parámetros cabe en GPUs de gama alta de consumo y permite montar bancos de prueba de decisión a bajo coste.
- Prototipado de sistemas de enrutamiento o selección de herramientas: puede adaptarse como selector entre herramientas o rutas en un sistema mayor, siempre que se valide su comportamiento fuera del dominio Zils.
- Docencia y demostraciones de destilación: su tamaño moderado y su licencia permisiva facilitan su uso en entornos académicos para ilustrar destilación desde probabilidades de opción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,1 GB solo para los pesos (4,54 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB según longitud de contexto.
- Cuantización a 8 bits: en torno a 4,5-5 GB de pesos, con un total práctico de 6-7 GB.
- Cuantización a 4 bits: en torno a 2,3-2,7 GB de pesos, con un total práctico de 4-5 GB, aunque no se confirma que existan GGUF oficiales.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16 sin problemas; RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) para FP16 ajustado o 8 bits.
- ¿Cabe en GPU de consumo? Sí: en FP16 cabe en cualquier GPU con 12 GB o más; en 4 bits podría caber en GPUs de 6-8 GB, si bien no se dispone de cuantizaciones publicadas.
- Opciones de despliegue: al requerir custom_code, la carga con Transformers exige confiar en el código del repositorio (trust_remote_code); vLLM, llama.cpp, Ollama y TGI no están confirmados como compatibles y probablemente requieran conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zils d3-mini body dzmini2 | 4,54 mil M | no disponible | Apache 2.0 | Hugging Face, custom_code | Modelo de decisión de nicho para subnet Zils |
| Qwen/Qwen3.5-4B (base) | ~4 mil M | no disponible | no disponible en esta ficha | Hugging Face | Modelo generativo generalista del que deriva |
| joamCriff123/zils-mini-m1124a | no disponible | no disponible | no disponible | Hugging Face | Uno de los modelos promediados en el soup |
| malkolm777/zils-mini-m24-teacher-mlp | no disponible | no disponible | no disponible | Hugging Face | Otro de los modelos promediados en el soup |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Validación comunitaria prácticamente nula: 26 descargas y 0 "me gusta" en el momento de la consulta; no hay evidencia externa de calidad.
- Sin benchmarks publicados: no es posible afirmar su rendimiento frente a alternativas.
- Sesgos desconocidos: al derivar de Qwen3.5-4B y de modelos de la subnet Zils, puede heredar sesgos de esos entrenamientos, no documentados.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; no hay evaluación específica para este modelo.
- Idiomas no declarados: no se puede asumir soporte multilingüe más allá de lo que herede de la base.
- Dependencia de custom_code: la carga requiere ejecutar código del autor (trust_remote_code), lo que introduce un riesgo de seguridad y de compatibilidad con versiones futuras de Transformers.
- Ecosistema restringido: su diseño está orientado a la subnet Zils; fuera de ese contexto su comportamiento no está validado.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara explícitamente que no hay afiliación ni respaldo de los autores de los modelos de origen, por lo que conviene revisar el NOTICE y el LICENSE del repositorio antes de redistribuir.
- Fecha de creación futura en los metadatos (2026-11-30): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeyAIDev/zils-mini-body-dzmini2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo promediado 1: https://huggingface.co/joamCriff123/zils-mini-m1124a
- Modelo promediado 2: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp
- Modelo profesor: https://huggingface.co/joamCriff123/zils-z3-z1123a
