# cnupo23/qwen3.8-27b-kiom-lora

## Resumen

Qwen3.8-27B Kiom LoRA es un adaptador LoRA (PEFT) que especializa el modelo base Qwen/Qwen3.8-27B en dominio de medicina tradicional coreana (한의학, hanui-hak). Lo desarrolla el usuario cnupo23 y se entrena sobre un corpus de 200.325 pares pregunta-respuesta construidos en el marco del proyecto «한의약 및 고문헌 종합 데이터» (datos integrales de medicina herbal y textos clásicos), cubriendo materias medicinales, fórmulas, componentes, dianas genéticas, enfermedades, textos clásicos y manuales.

El adaptador no redistribuye los pesos completos: solo publica los parámetros entrenables (217,6 M sobre un total de 26,3 B, un 0,83 %), por lo que requiere descargar el modelo base para su uso. Está pensado para asistentes conversacionales en coreano que respondan consultas sobre farmacopea tradicional, composición de fórmulas y referencias bibliográficas del Donguibogam, entre otras fuentes.

Su relevancia es acotada pero clara: demuestra un flujo de especialización vertical (dominio médico-herbolario) sobre un modelo grande con licencia Apache 2.0, entrenado con dos A100 de 40 GB en unas 30 horas y con un ajuste fino de hiperparámetros documentado. Es un artefacto de investigación y de dominio, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (modelo base Qwen/Qwen3.8-27B, con capas de atención lineal) |
| Parametros totales | 26,3 B en el modelo base; 217,6 M entrenables en el adaptador (0,83 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; la ventana del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y distribuye en bf16; la cuantizacion del base depende del runtime) |
| Idiomas soportados | Coreano (ko), con caracteres chinos (hanja) intercalados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer denso de 27 B de parámetros (26,3 B reportados) que incorpora capas de atención lineal además de atención estándar. El LoRA usa r=32, alpha=64 y dropout 0,05, y se inyecta en todas las capas: proyecciones q/k/v/o de atención, in_proj_qkv, in_proj_z y out_proj de la atención lineal, y gate/up/down del MLP. El entrenamiento se hizo en bf16, con learning rate 3e-4, scheduler cosine, warmup de 100 pasos, weight decay 0 y batches de aproximadamente 6.144 tokens (unas 53 muestras). Se ejecutaron 2 épocas (6.048 pasos) sobre 159.498 ejemplos de entrenamiento, con la pérdida calculada únicamente sobre los tokens de respuesta del asistente.

El dataset procede del proyecto «한의약 및 고문헌 종합 데이터» y se divide en 28 categorías: manuales (51.028), 74 textos clásicos (16.375), glosario de términos (16.301), componentes asociados a genes (12.555), guías de práctica clínica (6.228), QA8000 (6.053), entre otras, hasta categorías pequeñas como componentes indicadores de materia medicinal (290). La validación usó 20.216 ejemplos y el test 20.611, aunque la evaluación generativa sobre test no se ha realizado. La pérdida de validación descendió de 1,422 en el paso 0,17 a 1,182 en la época 2, sin signos de sobreajuste; la pérdida de entrenamiento media final fue 1,099. La selección de hiperparámetros se hizo con un barrido de 15 combinaciones (learning rate 5e-5 a 4e-4 × grad-accum 1/2/4) sobre una época.

Una decisión técnica destacable es el uso de la plantilla de chat con `enable_thinking=False` durante el entrenamiento y la inferencia: el adaptador no está entrenado para el modo de razonamiento extendido del base, por lo que activarlo desvía la distribución de entrenamiento.

## Capacidades

- Generación de texto conversacional en coreano sobre dominio de medicina tradicional coreana.
- Respuesta a preguntas sobre composición de fórmulas (por ejemplo, 삼요탕/三拗湯), indicaciones y eficacia declarada.
- Consulta de materias medicinales: nombres, nombres científicos, componentes activos, componentes indicadores y sinónimos.
- Relación componente-diana gen-diana-enfermedad, útil para exploración farmacológica básica.
- Recuperación y síntesis de referencias de textos clásicos, incluido el Donguibogam (동의보감) y sus secciones Su-se-bo-won.
- Manejo de terminología con caracteres chinos intercalados (hanja) junto al coreano.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agente multi-paso ni modo de razonamiento (el adaptador se entrena explícitamente en modo no-thinking).
- No se documenta capacidad de visión, audio ni multimodalidad, pese a que el ejemplo de código use `AutoModelForImageTextToText`.

## Casos de uso

- Asistente de consulta para profesionales de medicina tradicional coreana: responde preguntas sobre composición, indicaciones y eficacia de fórmulas a partir de las categorías de 처방구성, 처방주치 y 처방효능, con contexto suficiente para conversaciones de varios turnos dentro de los 2.048 tokens.
- Diccionario terminológico interactivo: dado un término en coreano o hanja, devuelve definición, sinónimos y materias relacionadas, apoyándose en las 16.301 entradas de glosario y las 4.402 de sinónimos de componentes.
- Exploración de relaciones componente-diana-enfermedad: para un componente o gen de interés, el modelo puede enumerar dianas y enfermedades asociadas, útil como punto de partida en investigación preclínica (siempre con verificación posterior).
- Soporte documental sobre textos clásicos: resolución de consultas sobre pasajes del Donguibogam y de los 74 textos clásicos del corpus, con la ventaja de que el adaptador ha visto 16.375 ejemplos de esa categoría.
- Formación y docencia: generación de preguntas y respuestas de repaso sobre farmacopea, patología y fórmulas para estudiantes de medicina tradicional coreana, con la salvedad de que las respuestas deben revisarse.
- Integración en un pipeline RAG: el adaptador aporta el estilo y el vocabulario del dominio, mientras un recuperador externo suministra los documentos; el modelo sintetiza la respuesta en coreano con terminología correcta.
- Normalización de datos de farmacopea: conversión de fichas heterogéneas de materias medicinales a un formato de QA estructurado, aprovechando las categorías de 약재DB y 약재지표성분.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de pérdida:

| Metrica | Valor |
|---|---|
| eval_loss (época 0,17) | 1,422 |
| eval_loss (época 0,50) | 1,325 |
| eval_loss (época 1,00) | 1,228 |
| eval_loss (época 1,49) | 1,200 |
| eval_loss (época 1,82) | 1,184 |
| eval_loss (época 2,00, checkpoint publicado) | 1,182 |
| train_loss medio final | 1,099 |

La evaluación generativa sobre el conjunto de test (20.611 ejemplos, 28 categorías) está pendiente según el autor.

## Requisitos de hardware

- El adaptador solo pesa unos 0,9 GB, pero requiere cargar el modelo base de 26,3 B en bf16, lo que supone aproximadamente 53 GB de VRAM solo para pesos.
- GPU recomendadas para bf16 completo: 2× A100 40 GB, 2× L40S 48 GB, 1× H100 80 GB o 1× A100 80 GB. El propio autor entrenó con 2× A100 40 GB con división por capas.
- En consumer GPU no cabe en bf16. Con cuantización de 4 bits (por ejemplo, bitsandbytes NF4 o GGUF Q4_K_M) el base queda en torno a 14-16 GB, lo que permite ejecutarlo en una RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen limitado para contexto largo.
- Opciones de despliegue: transformers + peft (ruta documentada por el autor), vLLM con `--enable-lora` cargando el adaptador sobre el base, o fusión del adaptador en el base y posterior conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles. Como referencia cualitativa, un modelo denso de 27 B en bf16 sobre una H100 ofrece decodificación interactiva, pero no hay cifras publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnupo23/qwen3.8-27b-kiom-lora | 26,3 B base + 217,6 M adaptador | 2.048 tokens de entrenamiento | Medicina tradicional coreana | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.8-27B (base) | 26,3 B | No disponible en la informacion proporcionada | Generalista, multilingüe | Apache 2.0 | Hugging Face |
| Alternativas de dominio médico coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores LoRA de medicina tradicional coreana con los que comparar directamente. Frente al base, la diferencia es de especialización: el adaptador mejora la terminología y el formato de respuesta del dominio a costa de perder generalidad y de quedar restringido al modo no-thinking.

## Limitaciones y advertencias

- Fuera del ámbito del corpus (materias, fórmulas, componentes, dianas, enfermedades, clásicos y manuales), el modelo recurre al comportamiento del base o genera contenido factualmente incorrecto.
- Entrenado exclusivamente con `enable_thinking=False`: invocarlo con `enable_thinking=True` produce respuestas fuera de distribución.
- La evaluación generativa sobre test no se ha realizado, por lo que no hay evidencia cuantitativa de calidad por categoría; la pérdida de validación no garantiza corrección factual.
- Riesgo de alucinación relevante en un dominio médico: nombres de fórmulas, dosis o relaciones componente-enfermedad pueden ser inventados o mezclados.
- Uso clínico prohibido: el propio autor indica que no debe emplearse para prácticas médicas ni para decisiones de medicación.
- Sesgo de fuente: el corpus procede de un proyecto institucional coreano concreto, con la distribución y las convenciones de ese proyecto; categorías como manuales (51.028 de 159.498 ejemplos) dominan el entrenamiento y pueden sesgar el estilo de respuesta.
- Cobertura lingüística limitada al coreano con hanja; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia y las condiciones de uso del modelo base Qwen/Qwen3.8-27B.
- El ejemplo de código usa `AutoModelForImageTextToText`, lo que sugiere que el base puede tener arquitectura multimodal; el adaptador, en cambio, solo se ha entrenado con texto, así que las capacidades de visión del base no están garantizadas tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cnupo23/qwen3.8-27b-kiom-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio vLLM (serving con LoRA): https://github.com/vllm-project/vllm
- No se han encontrado en la informacion disponible enlaces a papers, blogs ni demos adicionales.
