# AI45Research/Qwen3.5-35B-A3B-Intern50B-NemotronSFT30B

## Resumen

Qwen3.5-35B-A3B-Intern50B-NemotronSFT30B es un checkpoint de ajuste supervisado (SFT) publicado por AI45Research como baseline emparejado dentro de la colección Safin-1. Parte del modelo base Qwen/Qwen3.5-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.107.181.936 parámetros totales, y conserva la arquitectura nativa Qwen3.5 (tipo `qwen3_5_moe`) sin las modificaciones de memoria recurrente que caracterizan a los modelos MARCH del mismo proyecto. Es, por tanto, una referencia de comparación: mismo recetario de datos y mismos hiperparámetros que la receta MARCH, pero sin las innovaciones arquitectónicas de esta.

El modelo se distribuye como pesos de inferencia en 16 shards safetensors con 1.026 claves de tensor, en bfloat16, y se carga con `AutoModelForImageTextToText` de Transformers, lo que confirma su naturaleza multimodal (pipeline image-text-to-text). El entrenamiento SFT se realizó sobre el dataset público nvidia/Nemotron-Cascade-2-SFT-Data, con 7.200 pasos, batch global de 128 y longitud de secuencia/empaquetado de 32.768 tokens.

Su relevancia es metodológica más que de producto: sirve para aislar el efecto de las modificaciones MARCH y de la evolución de estado nativa en memoria frente a un SFT convencional sobre la misma base y los mismos datos. El autor advierte explícitamente de que no se publica tabla de benchmarks de la release actual y de que la procedencia del corpus CPT previo (paso 5961, derivado de Intern-S2) no está documentada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`), multimodal image-text-to-text |
| Parámetros totales | 35.107.181.936 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (longitud de empaquetado en entrenamiento: 32.768 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16 shards, 1.026 claves de tensor) |

## Arquitectura y entrenamiento

La arquitectura es la nativa de Qwen3.5 en su variante MoE de 35B totales con activación dispersa (el sufijo A3B sugiere del orden de 3.000 millones de parámetros activos por token, aunque el dato exacto no se detalla en la información disponible). El modelo es multimodal: acepta entradas de imagen y texto y se carga mediante la clase `AutoModelForImageTextToText`. No incorpora los mecanismos MARCH (anclas de estado enrutadas por contenido) ni la evolución de estado nativa en memoria de los modelos Safin-1; es deliberadamente el baseline sin esas modificaciones.

El entrenamiento consta de una cadena de tres etapas: el modelo base Qwen/Qwen3.5-35B-A3B, un checkpoint de preentrenamiento continuado (CPT) derivado de Intern-S2 hasta el paso 5961, y un SFT final hasta el paso 7200. La receta SFT usa las diez entradas del dataset nvidia/Nemotron-Cascade-2-SFT-Data, semilla 42, learning rate 1e-5 con mínimo 1e-6, schedule coseno y warmup de 0,05, idénticos a la receta MARCH correspondiente. El cómputo equivale a 921.600 muestras empaquetadas (pasos × batch global); el autor cifra en 30.198.988.800 tokens la cota superior a empaquetado completo, no un conteo medido. La procedencia del corpus CPT no está documentada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia y soporte de modo thinking desactivable mediante `enable_thinking=False`.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con tokenizer multimodal.
- Razonamiento y respuesta a instrucciones adquiridos vía SFT sobre datos de tipo cascada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible; el autor no declara lista de idiomas.
- Capacidades especiales (audio, visión extendida, decodificación especulativa): no disponible.

## Casos de uso

- Baseline de ablación en investigación: reproducir la receta SFT sobre Qwen3.5-35B-A3B para medir la contribución aislada de las modificaciones MARCH y de la evolución de estado en memoria en los modelos Safin-1, manteniendo constantes datos, semilla e hiperparámetros.
- Evaluación de pipelines multimodales: al cargarse con `AutoModelForImageTextToText`, sirve para validar cadenas de preprocesado imagen-texto y plantillas de chat antes de migrar a checkpoints modificados.
- Verificación de recetas de entrenamiento: los 7.200 pasos, batch 128 y longitud 32.768 permiten comprobar la equivalencia numérica de recetas de SFT y detectar derivas en el empaquetado de secuencias.
- Referencia de control en estudios de seguridad: los papers Safin-1 abordan la seguridad "desde dentro" mediante evolución de estado; este checkpoint permite comparar tasas de rechazo y comportamientos frente al modelo con memoria nativa.
- Pruebas de integración con Transformers 5.5.4 y PyTorch 2.11: el modelo exige un entorno fijado (Python 3.11), por lo que es útil como caso de prueba de compatibilidad de versiones en infraestructura de investigación.
- Generación de texto asistida en entornos controlados: con licencia Apache-2.0 y pesos abiertos, puede desplegarse en clústeres internos para tareas de resumen o explicación técnica, siempre con revisión humana dada la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se suministra tabla de puntuaciones de calidad para esta release y que los registros históricos recogidos en EVALUATION.md no constituyen una tabla verificada para estos pesos. Tampoco se ofrecen datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 70 GB solo para pesos (35,1B parámetros × 2 bytes), más overhead de activaciones y caché KV; el repositorio ocupa 70,2 GB.
- GPU recomendadas para bfloat16 sin cuantizar: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriría cuantización agresiva (no documentada por el autor) o reparto entre varias GPU.
- Opciones de despliegue: Transformers 5.5.4 con PyTorch 2.11 y Python 3.11 (receta oficial). La inferencia acelerada con vLLM requiere el fork y los lanzadores del repositorio AI45Lab/Safin-1; el alojamiento en HF Hub no habilita por sí mismo el backend MARCH de vLLM. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-35B-A3B-Intern50B-NemotronSFT30B | 35,1B totales (MoE) | no disponible | Apache-2.0 | Baseline SFT con CPT intermedio de Intern-S2 |
| Qwen/Qwen3.5-35B-A3B | no disponible en la información | no disponible | no disponible en la información | Modelo base upstream, sin SFT de esta receta |
| Modelos Safin-1 (MARCH) de 35B-A3B | misma base | no disponible | no disponible en la información | Incorporan memoria recurrente con anclas de estado; comparación directa del efecto MARCH |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia verificada de calidad de generación para estos pesos; la inspección de configuración e índices no equivale a validación de corrección en GPU.
- Procedencia del CPT no documentada: el checkpoint intermedio del paso 5961 deriva de Intern-S2 y su corpus y permisos no están registrados, lo que impide auditar la cadena completa de datos.
- Los metadatos del dataset solo cubren la fuente SFT identificable, no el corpus completo de entrenamiento.
- El conteo de 30.198.988.800 tokens es una cota superior teórica a empaquetado completo, no una cifra medida.
- Licencia Apache-2.0 aplicada a los pesos por decisión del mantenedor; los datos de entrenamiento conservan sus propios términos y la licencia del repositorio de código no otorga derechos sobre pesos ni datasets.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- Idiomas soportados no declarados: el rendimiento fuera del inglés (y del chino, habitual en la familia Qwen) es incierto.
- Entorno frágil: requiere versiones fijadas (Python 3.11, PyTorch 2.11, Transformers 5.5.4) y revisión de commit fija para reproducibilidad; no debe mezclarse con código remoto histórico de Safin-1.
- No es un modelo MARCH: no debe esperarse el comportamiento de memoria nativa de los Safin-1, y sus resultados de validación deben mantenerse separados de los informes de entrenamiento de aquellos.
- Volumen de descargas muy bajo (28) y sin likes: ecosistema de validación prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/Qwen3.5-35B-A3B-Intern50B-NemotronSFT30B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Colección Safin-1: https://huggingface.co/collections/AI45Research/safin-1-6a90457bfa414a1453744596
- Repositorio de código: https://github.com/AI45Lab/Safin-1
- Matriz de validación: https://github.com/AI45Lab/Safin-1/blob/main/docs/march/validation.md
- Paper MARCH: https://arxiv.org/abs/2608.12435
- Paper Safin-1: https://arxiv.org/abs/2609.00092
- Dataset SFT: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
