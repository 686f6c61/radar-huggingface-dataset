# ambitionmagician/drbrentallenjensen-plumbing-technician

## Resumen

`drbrentallenjensen-plumbing-technician` es un modelo derivado de SmolLM3-3B publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el usuario `ambitionmagician`. Se trata de un ajuste especializado en fontanería (suministro de agua, drenaje, válvulas, calentadores, presión, caudal, ventilación y seguridad) distribuido como fichero GGUF cuantizado en Q4_K_M y pensado para ejecutarse en local sin conexión.

El modelo parte de HuggingFaceTB/SmolLM3-3B (3.075.098.624 parámetros) y le aplica un adaptador especializado que se fusiona y posteriormente se cuantiza. La model card declara un incremento de F1 (token-set medio) de 0,3363 a 0,9578 en un examen propio de 160 preguntas, aunque el propio autor advierte de que el conjunto presenta solapamiento con los datos de entrenamiento (56/160 prompts recurrentes literalmente), por lo que la mejora refleja aprendizaje de plantillas de ejercicios y no dominio real de la materia.

Su relevancia es limitada pero clara: es un ejemplo de ajuste ligero y empaquetado GGUF orientado a un nicho concreto, ejecutable en hardware de consumo, y con una documentación inusualmente honesta sobre sus limitaciones. No es un modelo de propósito general ni debe usarse como fuente autorizada en fontanería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles de atención y capas no disponibles en la información proporcionada) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada); otros niveles no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`; tamaño del repo 1,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste especializado del checkpoint SmolLM3-3B de Hugging Face, un transformer de 3B parámetros. Según la model card, el autor entrenó un adaptador de dominio fontanería, lo fusionó con el modelo base y después cuantizó el resultado a GGUF Q4_K_M. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la técnica de ajuste (LoRA, QLoRA u otra) ni si hubo etapas de RLHF o DPO.

El autor documenta que el entrenamiento se basa en "ejercicios sintéticos con plantillas" (templated synthetic drills) y reporta una mejora de F1 de 0,3363 a 0,9578 sobre un examen retenido de 160 preguntas. La propia model card matiza que 56 de las 160 preguntas del conjunto de evaluación aparecen literalmente en el entrenamiento y que las plantillas de respuesta se repiten, por lo que la mejora mide memorización de plantillas y no capacidad de razonamiento real en fontanería. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, modos de pensamiento propietarios, etc.).

## Capacidades

- Generación de texto conversacional en inglés sobre temas de fontanería: sistemas de suministro y drenaje, accesorios, válvulas, calentadores de agua, presión, caudal, ventilación, dimensionado y seguridad.
- Resolución guiada de problemas aritméticos sencillos de presión, caudal, porcentajes y tasas, presentados con formato de ejercicio tipo examen.
- Explicación de conceptos, comparación de opciones y elaboración de ejemplos paso a paso en el dominio de fontanería.
- Apoyo al estudio: generación de preguntas tipo test y simulacros de examen sobre la materia especializada.
- Redacción de preguntas orientadas a consultar a un fontanero con licencia.
- Ejecución totalmente offline en hardware de consumo mediante llama.cpp u Ollama.
- No se documentan capacidades de visión, audio, tool calling, function calling, uso de agentes ni razonamiento multi-paso fiable.

## Casos de uso

- Estudio y preparación de exámenes de fontanería: el modelo puede generar y corregir preguntas tipo test sobre válvulas, ventilación o dimensionado, usando plantillas consistentes que el autor verificó en su examen interno de 160 preguntas.
- Explicación de conceptos para aficionados: permite pedir definiciones sencillas de, por ejemplo, qué es un sifón y por qué gorgotea, en un entorno sin conexión.
- Simulación de tutoría en campo: al ejecutarse localmente en un portátil con 4-6 GB de VRAM o en CPU, sirve para consultar terminología mientras se trabaja en una instalación sin cobertura.
- Generación de borradores de preguntas para un profesional: el modelo produce listas de preguntas estructuradas que el usuario puede llevar a un fontanero con licencia para ahorrar tiempo en la consulta.
- Ejercicios de aritmética técnica elemental: práctica de cálculos de caudal, presión y porcentajes con formato de problema resuelto paso a paso, útil para formación básica.
- Elaboración de material didáctico introductorio: generación de fichas y resúmenes de repaso sobre sistemas de suministro y drenaje para cursos no reglados.
- Prueba de concepto de ajuste fino en nicho: sirve como referencia metodológica para quien quiera replicar el pipeline de adaptador + fusión + GGUF Q4_K_M sobre un modelo de 3B.

## Benchmarks y rendimiento

El único dato publicado en la información disponible es el examen interno del autor:

| Evaluacion | Base (SmolLM3-3B) | Modelo ajustado | Delta |
|---|---|---|---|
| F1 medio (token-set) en examen de fontanería de 160 preguntas | 0,3363 | 0,9578 | +0,6215 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que el examen propio presenta solapamiento con el conjunto de entrenamiento (56/160 prompts recurrentes literalmente), por lo que la cifra no debe interpretarse como generalización.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q4_K_M ocupa aproximadamente 1,9 GB; en inferencia suele requerir entre 2,5 y 4 GB de memoria en función del tamaño de contexto elegido.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB o superiores para un contexto amplio; GPUs de 4-6 GB (GTX 1650, RTX 3050) son suficientes con contexto reducido.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 6 GB o más; también es viable en CPU con llama.cpp (rendimiento dependiente del número de núcleos y del ancho de banda de memoria).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-plumbing-technician`), llama.cpp y cualquier runner compatible con GGUF; los endpoints compatibles con la API de Hugging Face están indicados en las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; con 1,9 GB de pesos en Q4_K_M se espera un rendimiento típico de decenas de tokens por segundo en GPU de consumo, sin cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-plumbing-technician` | 3,075 B | No disponible | Fontanería (inglés) | Apache-2.0 | HF + Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3,075 B | No disponible en la información | Propósito general multilingüe | Apache-2.0 | HF |
| Modelos GGUF de nicho comparables | No disponible | No disponible | Varios | Variable | Variable |

No se ha identificado en la información disponible otro modelo especializado en fontanería comparable; el único punto de referencia claro es el propio modelo base SmolLM3-3B, del que este hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Riesgo de alucinación alto: es un modelo de 3B con ajuste sintético; el autor lo describe explícitamente como "fluent and wrong" y recomienda verificar contra fuentes primarias.
- El benchmark interno sobreestima la calidad real: 56 de los 160 prompts del examen aparecen en el entrenamiento y las plantillas de respuesta se repiten; la F1 de 0,9578 no garantiza dominio real de fontanería.
- Solo inglés: no hay soporte documentado para castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que limita la planificación de cargas multi-turno largas.
- No es instrucción de fontanería con licencia: la model card indica que es una ayuda de estudio y que deben seguirse los códigos locales, las instrucciones del fabricante y las normas de seguridad.
- Sin capacidades de tool calling, agentes ni razonamiento multi-paso documentadas, lo que impide su uso en pipelines automatizados que requieran ejecución de herramientas.
- La licencia Apache-2.0 permite uso comercial, pero el contenido técnico generado no debe usarse como sustituto de un profesional habilitado.
- El repositorio pertenece a un autor independiente con pocos indicadores de adopción (373 descargas, 0 likes a fecha de actualización), lo que reduce la garantía de mantenimiento.
- La model card incluye direcciones de criptomonedas para donaciones; no afecta a la licencia, pero conviene tratarlas como contenido informativo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-plumbing-technician
- Página en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-plumbing-technician
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Perfil comercial de kits Pro del autor: https://drbrentallenjensen.gumroad.com
