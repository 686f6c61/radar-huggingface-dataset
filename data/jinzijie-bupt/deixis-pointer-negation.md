# jinzijie-bupt/deixis-pointer-negation

## Resumen

Deixis Pointer Negation es un ajuste fino completo del modelo Qwen3-VL-4B-Instruct desarrollado por jinzijie-bupt, orientado a la interpretación de instrucciones robóticas con negaciones y la localización visual de objetos mediante puntos de imagen. El modelo recibe una instrucción en lenguaje natural y una imagen RGB frontal, y devuelve un par de coordenadas normalizadas (x, y) en una rejilla de 0 a 1000 que indica el punto de agarre o de colocación. Su tarea concreta es resolver la ambigüedad en escenas con varios objetos cuando una instrucción excluye explícitamente uno de ellos (por ejemplo, "coger el cuenco que no es el negro").

Aunque tiene 4.437.815.808 parámetros y una ventana de contexto no especificada en la información disponible, su relevancia radica en que es un "pointer" de coordenadas que se desacopla de la política robótica: un modelo separado (LIBERO) traduce esos puntos en acciones de robot. En la tercera prueba de negación de LIBERO, el puntero acertó el primer punto en el 100,0% de 324 episodios con la semilla 0 de la política X-VLA, frente a un promedio del 92,6% entre tres semillas del puntero.

La ficha documenta los datos reales de la model card, incluyendo los límites declarados por el autor: con tres cuencos puede quedar ambigüedad, el rendimiento varía con la formulación y los experimentos se realizaron en escenas simuladas de pick-and-place.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, ajuste fino completo) |
| Parámetros totales | 4.437.815.808 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal de 4,4 mil millones de parámetros que procesa imagen y texto en una misma secuencia. El ajuste es completo: todos los parámetros se actualizan durante 3.000 pasos con AdamW (β = 0,9 y β = 0,95), batch size 32, computación en bf16 y pesos maestros en fp32. La tasa de aprendizaje usa calentamiento de 100 pasos hasta 1e-5 y decaimiento coseno hasta cero; el codificador visual emplea 0,2 veces esa tasa.

El conjunto de entrenamiento suma 100.081 consultas etiquetadas con pesos de muestreo del 82% de datos base, 12% de picks negados, 4% de contrastes positivos sobre las mismas imágenes y 2% de consultas de colocación. El entrenador reformula ejemplos de los grupos añadidos con probabilidad 0,7. Las etiquetas de LIBERO usan centroides de máscaras del simulador, desplazados a la máscara si fuese necesario. La inferencia usa decodificación greedy con un límite de 24 tokens nuevos por rol.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes.
- Localización visual de puntos: devuelve un par entero (x, y) en coordenadas normalizadas 0–1000.
- Interpretación de instrucciones con negación: selecciona entre objetos cuando una instrucción excluye uno de ellos.
- Distinción entre tareas de pick (punto de agarre) y place (punto de colocación).
- Interfaz conversacional mediante mensajes de tipo usuario con imagen (512 × 512) y texto.
- Capacidad multilingüe limitada al inglés según los metadatos.
- Sin soporte documentado de tool calling, agentes, audio ni visión de vídeo.

## Casos de uso

- Selección de objetos en escenas con ambigüedad: ante la instrucción "coger el cuenco que no es el negro", el modelo devuelve el punto del objeto correcto, utilizando la negación para desempatar entre dos objetos.
- Integración con políticas robóticas existentes: el puntero produce el punto de agarre o colocación que una política LIBERO (X-VLA o π0.5) convierte en acciones de actuación, manteniendo desacopladas la percepción y el control.
- Evaluación de robustez a negaciones: el modelo sirve como banco de pruebas para medir cómo varía la precisión de un puntero según la formulación de instrucciones excluyentes.
- Generación de etiquetas de puntos en datos de demostración: dado un frame frontal y una instrucción, se obtienen coordenadas de pick/place para supervisar o auditar datasets de robótica.
- Interpretación de instrucciones con contraste positivo: al entrenarse con un 4% de contrastes positivos en las mismas imágenes, puede distinguir entre "coger el cuenco negro" y "coger el cuenco que no es negro".
- Detección temprana de fallos mediante overlay: el script `scripts/point.py` genera una imagen con los puntos superpuestos, permitiendo inspección humana antes de enviar coordenadas a la política.
- Investigación en grounding visual con negación: el modelo y su dataset Deixis sirven como referencia para estudiar cómo los modelos de visión-lenguaje resuelven exclusiones lingüísticas.

## Benchmarks y rendimiento

| Prueba | Ambos seeds 0 | Pooled |
|---|---:|---:|
| X-VLA | 102/108 (94,4%) | 808/972 (83,1%) |
| π0.5 | 92/108 (85,2%) | 780/972 (80,2%) |

- En la tercera prueba de negación de LIBERO, con la semilla 0 del puntero y la semilla 0 de la política X-VLA, el primer pick acertó en el 100,0% de 324 episodios.
- El promedio sobre tres semillas del puntero fue del 92,6%.
- Con la semilla 0 del puntero y agrupando las tres semillas de política: 91,7% para X-VLA y 86,1% para π0.5 (324 episodios cada una).
- Cada fracción cuenta episodios con éxito, salvo cuando la fila especifica un acierto de punto.

No se han publicado otros resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,9 GB de pesos más overhead del procesador y activaciones; no se dispone de cifra oficial.
- GPU recomendadas: no disponible; por tamaño conviene una GPU con al menos 16 GB de VRAM.
- ¿Cabe en consumer GPU? Sí en tarjetas de 16 GB o más (por ejemplo, RTX 4080/4090 en bf16); no confirmado por el autor.
- Opciones de despliegue: inferencia mediante Transformers y CUDA según el repositorio oficial de Deixis; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El procesador recibe una imagen de 512 × 512, lo que reduce el coste del codificador visual frente a resoluciones mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis Pointer Negation (este) | 4,44 B | No disponible | 100,0% semilla 0 / 92,6% media (negación LIBERO) | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4 B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de grounding robótico comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos directamente comparables en la información proporcionada; el único punto de comparación documentado es el modelo base, del que se parte mediante ajuste fino completo.

## Limitaciones y advertencias

- Excluir un objeto permite identificar el otro cuando hay dos; con tres cuencos la instrucción puede dejar el objeto pretendido ambiguo.
- El rendimiento varía con la formulación exacta de la instrucción.
- Los experimentos se realizaron en escenas simuladas de pick-and-place; no hay validación documentada en entornos reales.
- El par de puntos no describe un ángulo de agarre ni una secuencia de movimiento.
- El idioma de entrenamiento declarado es únicamente inglés.
- Los metadatos no especifican longitud de contexto ni esquemas de cuantización.
- Riesgo de alucinación de coordenadas fuera de rango o sobre objetos no presentes: no se documenta una evaluación de este extremo.
- Antes de usar los puntos en una política conviene inspeccionar el overlay generado por el script, según el propio autor.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-negation
- Repositorio de código Deixis: https://github.com/jinzijie-bupt/Deixis
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Cita (arXiv preprint): Jin et al., "Deixis: Following Counterfactual Robot Instructions through Two Points", 2026 (sin enlace en la información disponible)
