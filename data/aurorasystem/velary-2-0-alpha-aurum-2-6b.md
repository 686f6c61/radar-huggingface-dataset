# AuroraSystem/Velary-2.0-alpha-Aurum-2.6B

## Resumen

Velary 2.0 Alpha Aurum 2.6B es un modelo de lenguaje compacto de tipo dense desarrollado por Aurora System, un proyecto que publica variantes experimentales bajo la familia Velary 2.0. Esta rama concreta, denominada Aurum (Au), se construye sobre el modelo base LiquidAI/LFM2.5-2.6B y emplea la arquitectura LFM2 en lugar de la LFM3 que utiliza la línea principal de Velary 2.0. Comparte con esa línea principal el corpus de entrenamiento Ai25 Aurora.

El modelo tiene 2.697.198.592 parámetros (aproximadamente 2,72 mil millones), 30 capas ocultas y un vocabulario de 128.000 tokens. Su orientación es el inferencia local eficiente en recursos, con foco en tareas técnicas, razonamiento analítico y cobertura bilingüe inglés-ruso. Se distribuye en precisión BF16 y formato Safetensors, con un tamaño de repositorio de 5,4 GB.

Es relevante ahora porque representa una propuesta de modelo pequeño y denso, sin enrutamiento disperso de expertos, pensado para desplegarse en hardware de consumo y entornos con cómputo limitado. No obstante, se trata de un lanzamiento en estado Alpha, con 390 descargas y sin likes en el momento de la consulta, lo que aconseja tratarlo como material experimental y no como base de producción sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 Dense (híbrida de capas convolucionales y de atención) |
| Parametros totales | 2.697.198.592 (≈2,72B) |
| Parametros activos | 2,72B (modelo dense, sin MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona soporte de cuantización de pesos sin detallar tipos) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | LFM 1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | Safetensors (BF16) |
| Capas ocultas | 30 |
| Tamano de vocabulario | 128.000 |
| Modalidad | Texto |
| Estado de release | Alpha |
| Tipo de modelo (transformers) | lfm2 |
| Tamano del repositorio | 5,4 GB |

## Arquitectura y entrenamiento

Aurum emplea una arquitectura LFM2 de tipo dense que combina capas convolucionales con capas de atención, un diseño híbrido característico de la familia LFM2 de LiquidAI. A diferencia de los modelos Mixture-of-Experts, no utiliza enrutamiento disperso de expertos: todos los parámetros (2,72B) están activos en cada paso de inferencia, lo que simplifica el despliegue y reduce la complejidad de gestión en entornos con recursos limitados. El modelo cuenta con 30 capas ocultas y un vocabulario de 128.000 tokens.

En cuanto a los datos de entrenamiento, la model card indica que esta rama comparte el corpus Ai25 Aurora con la serie principal Velary 2.0, pero no especifica el número de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal más allá de la descripción híbrida convolucional-atención. El modelo incorpora cuatro niveles configurables de esfuerzo de razonamiento (none, low, medium, high) que se controlan mediante el system prompt.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento analítico y tareas técnicas, según la orientación declarada por el autor.
- Cuatro niveles de esfuerzo de razonamiento (none, low, medium, high) configurables mediante el system prompt.
- Modo de razonamiento extendido para tareas complejas (nivel high).
- Capacidades bilingües limitadas a inglés y ruso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modalidad exclusivamente texto).
- Capacidad especial: etiquetas think asociadas a los niveles de razonamiento, según la model card.

## Casos de uso

- Asistencia técnica local en inglés y ruso: el modelo puede desplegarse en estaciones de trabajo sin GPU de datacenter para responder consultas técnicas, aprovechando su tamaño de 2,72B y su enfoque en tareas analíticas.
- Prototipado de razonamiento con niveles configurables: los cuatro niveles de esfuerzo permiten ajustar el coste computacional por consulta, usando none o low para respuestas directas y high para problemas que requieren cadenas de razonamiento más largas.
- Procesamiento de documentación bilingüe: útil para equipos que trabajan con material en inglés y ruso y necesitan resúmenes o extracción de información sin depender de servicios en la nube.
- Evaluación e investigación de arquitecturas híbridas: sirve como banco de pruebas para estudiar el comportamiento de la arquitectura LFM2 dense frente a variantes MoE en tareas de razonamiento.
- Generación de código y asistencia a desarrolladores en entornos con recursos limitados: adecuado para autocompletado o explicación de fragmentos en un IDE local, aunque requiere validación por su estado Alpha.
- Educación y experimentación: permite a estudiantes e investigadores ejecutar un modelo de 2,72B en hardware de consumo para experimentar con prompts de razonamiento y comparar niveles de esfuerzo.
- Clasificación y análisis de texto técnico: su vocabulario de 128.000 tokens y su orientación analítica lo hacen utilizable para tareas de etiquetado o análisis de contenido en inglés y ruso.

## Benchmarks y rendimiento

La model card reporta resultados en ABench75, un conjunto de 375 tareas con verificación automática de respuestas:

| Split | Tareas | Precisión |
|---|---:|---:|
| Public | 300 | 91,7% |
| Private | 75 | 86,7% |
| Combined | 375 | 90,7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 5,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 8 GB de VRAM para contexto corto.
- En cuantización de 8 bits: alrededor de 2,7-3 GB de pesos, viable en GPU de consumo con 6-8 GB.
- En cuantización de 4 bits: alrededor de 1,4-1,7 GB de pesos, apto para GPU de consumo de gama media y para CPU con suficiente RAM.
- GPU recomendadas: RTX 3060/4060 (12/8 GB), RTX 4070/4080, RTX 4090; en datacenter, A100 o H100 para mayor throughput, aunque el modelo es pequeño para aprovecharlas plenamente.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, llama.cpp, Ollama y TGI son opciones plausibles, aunque la model card solo confirma transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Velary 2.0 Alpha Aurum 2.6B | 2,72B (dense) | no disponible | LFM 1.0 | Hugging Face (390 descargas) | Alpha, bilingüe en/ru, ABench75 90,7% |
| LiquidAI/LFM2.5-2.6B (base) | ~2,6B | no disponible | LFM 1.0 | Hugging Face | Modelo base del que deriva Aurum |
| Alternativas de ~2-3B dense | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; los datos de benchmark del modelo se limitan a ABench75, un conjunto propio sin resultados publicados para los modelos comparables.

## Limitaciones y advertencias

- Estado Alpha: el autor advierte que las salidas pueden contener inexactitudes factuales o lógicas; se recomienda verificación independiente en aplicaciones críticas.
- Riesgo de alucinación: inherente a modelos de este tamaño y confirmado implícitamente por el aviso de la model card.
- Cobertura lingüística limitada: solo inglés y ruso; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no especificada: no es posible planificar despliegues con ventanas largas sin datos del autor.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia LFM 1.0: es una licencia "other" con nombre específico; deben revisarse las condiciones de uso comercial en el enlace oficial antes de cualquier despliegue productivo.
- Madurez y adopción: 390 descargas y 0 likes en el momento de la consulta; comunidad reducida y ausencia de validación externa.
- Sin benchmarks estándar: los resultados reportados corresponden a un conjunto propio (ABench75) sin comparación pública con MMLU, HumanEval u otros.
- Soporte de tool calling y agentes no confirmado: no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/AuroraSystem/Velary-2.0-alpha-Aurum-2.6B
- Perfil del autor en Hugging Face: https://huggingface.co/AuroraSystem
- Modelo base LiquidAI/LFM2.5-2.6B: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
