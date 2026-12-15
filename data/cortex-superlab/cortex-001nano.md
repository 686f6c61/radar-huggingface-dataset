# Cortex-SuperLab/Cortex-001nano

## Resumen

Cortex-001nano es el primer checkpoint base del programa A À Z, desarrollado por Frankenstein-Labs (Cortex-SuperLab), una iniciativa independiente de investigación en IA originaria de Guinea. Se trata de un modelo de lenguaje denso de tipo causal, con arquitectura basada en una versión modificada de Llama-3.2, diseñado con una orientación explícita hacia la eficiencia computacional y la ejecución en dispositivos locales (móviles, ordenadores personales y entornos con recursos limitados).

El modelo cuenta con 437.760.960 parámetros medidos (~437,8 M), una longitud de contexto de 4096 tokens y un tokenizador Llama-3.2 con vocabulario de 128.256 entradas. Es un modelo bilingüe francés-inglés, distribuido en formato safetensors y BF16 (tamaño del repositorio: 0,9 GB). Se publica como modelo base preentrenado, sin ajuste por instrucciones ni comportamiento conversacional.

Su relevancia radica en su propuesta de "small language model" para edge AI: un modelo compacto, con embeddings atados (tied embeddings) y una relación KV de 15 cabezas de atención con 5 de clave-valor, pensado para inferencia offline y reducción de dependencia de infraestructura cloud. No obstante, al tratarse de un checkpoint inicial (v0.1) sin post-entrenamiento, su utilidad práctica en producción es limitada sin trabajo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-3.2 modificada (dense, transformer causal) |
| Parametros totales | 437.760.960 (~437,8 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Francés, inglés |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16) |

Datos adicionales de arquitectura: hidden size 960, intermediate size 2560, 32 capas, 15 cabezas de atención (5 KV), tokenizador Llama-3.2 (vocab 128.256), embeddings atados, precisión BF16, tamaño de pesos ~875 MB.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal densa derivada de Llama-3.2, con 32 capas, dimensión oculta de 960 y dimensión intermedia de 2560. Destaca el uso de embeddings atados (tied embeddings), que reduce el número de parámetros al compartir la matriz de entrada y la de proyección de salida, y una configuración de atención con 15 cabezas de consulta y 5 de clave-valor (atención grouped-query), lo que disminuye el coste de memoria de la caché KV durante la inferencia. El tokenizador es el de Llama-3.2, con un vocabulario de 128.256 tokens.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF, DPO u otro post-entrenamiento. La model card menciona de forma genérica que el conocimiento y los sesgos provienen de datos de entrenamiento originales (web, PDF, código), pero no aporta cifras ni proporciones. El modelo se publica explícitamente como checkpoint base preentrenado, sin ajuste por instrucciones.

## Capacidades

- Generación de texto mediante modelado de lenguaje causal (completado de texto), no como asistente conversacional.
- Comprensión y generación en francés e inglés (modelo bilingüe).
- Capacidad potencial de razonamiento, código y matemáticas heredada del preentrenamiento, aunque no se documentan evaluaciones específicas.
- No soporta tool calling ni function calling de forma nativa (es un modelo base sin post-entrenamiento).
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No se documentan capacidades de visión, audio ni modalidades adicionales.
- No incluye salvaguardas conversacionales ni comportamiento de chat.

## Casos de uso

- Investigación y experimentación en modelos compactos: el checkpoint sirve como punto de partida para estudiar arquitecturas pequeñas de tipo Llama y para reproducir experimentos de eficiencia en edge AI, dado su tamaño reducido y su licencia y configuración documentadas en la model card.
- Fine-tuning para tareas específicas de dominio: al ser un modelo base bilingüe francés-inglés de ~438 M de parámetros, es adecuado para ajuste supervisado en tareas acotadas (clasificación, extracción, generación de texto especializado) con presupuestos de cómputo modestos.
- Prototipado en dispositivos móviles y entornos offline: su tamaño (~875 MB en BF16, reducible con cuantización) y su contexto de 4096 tokens permiten ejecutar inferencia local en smartphones y ordenadores personales, alineado con el objetivo "mobile-first" del proyecto.
- Completado de texto en aplicaciones de escritura asistida: puede emplearse para autocompletar frases o párrafos en francés o inglés en herramientas de edición, siempre que se acepte la ausencia de seguimiento de instrucciones.
- Generación de datos sintéticos para entrenamiento: un modelo base puede utilizarse para producir corpus de texto que alimenten pipelines de entrenamiento o aumento de datos en francés e inglés.
- Evaluación comparativa de arquitecturas: investigadores pueden medir el impacto de configuraciones como embeddings atados o atención grouped-query frente a otros modelos de tamaño similar.
- Docencia y formación: por su tamaño manejable y su documentación técnica, resulta útil como ejemplo didáctico de arquitectura transformer y de despliegue con la librería transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,9 GB en BF16 (pesos de ~875 MB más caché KV y overhead). Con cuantización a 8 bits o 4 bits podría reducirse por debajo de 0,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon (M1/M2/M3) y en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en dispositivos móviles compatibles.
- Opciones de despliegue: transformers (documentado en la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` presente en el repositorio), endpoints compatibles. No se documenta soporte explícito para llama.cpp, Ollama o vLLM, aunque la arquitectura tipo Llama podría permitir conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cortex-001nano | ~437,8 M | 4096 | fr, en | No disponible | Base, sin instruction tuning |
| Llama-3.2-1B | ~1,24 B | 128.000 | multilingüe | Llama 3.2 Community License | Base e instruct; ampliamente evaluado |
| Qwen2.5-0.5B | ~494 M | 32.768 | multilingüe | Apache 2.0 (variantes) | Base e instruct; benchmarks publicados |
| SmolLM2-360M | ~362 M | 8192 | inglés principalmente | Apache 2.0 | Base e instruct; orientado a edge |

La comparativa se basa en datos públicos de los modelos alternativos; para Cortex-001nano no hay benchmarks publicados que permitan comparar rendimiento de forma rigurosa. En términos de tamaño, Cortex-001nano se sitúa entre SmolLM2-360M y Qwen2.5-0.5B, pero con un contexto notablemente menor (4096 frente a 8192-32768) y sin versión instruct disponible.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones, no tiene comportamiento de chat ni salvaguardas conversacionales; no debe usarse directamente como asistente.
- Conocimiento limitado y sesgos heredados de los datos de entrenamiento originales (web, PDF, código), sin documentación de composición ni mitigaciones.
- Riesgo de alucinación: puede generar información inexacta o fabricada, especialmente al no estar alineado.
- Cobertura lingüística restringida a francés e inglés; no se garantiza rendimiento en otros idiomas.
- Contexto limitado a 4096 tokens, inferior al de modelos comparables recientes.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; es un caveat crítico antes de cualquier despliegue en producción.
- No está listo para producción sin evaluación adicional y post-entrenamiento, según indica la propia model card.
- No se documentan cuantizaciones oficiales ni soporte verificado en motores de inferencia distintos de transformers/TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Cortex-SuperLab/Cortex-001nano
- No se han encontrado en la búsqueda web enlaces adicionales relevantes al modelo (los resultados obtenidos corresponden a entidades no relacionadas: Wikipedia sobre el córtex cerebral, Razer Cortex, Cortex.io, Cortex SA).
