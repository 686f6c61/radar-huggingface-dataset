# DangDanDan/qwen3vl-2b-htkt-ocr-lora-sp1

## Resumen

DangDanDan/qwen3vl-2b-htkt-ocr-lora-sp1 es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario DangDanDan, entrenado mediante supervisión fina (SFT) sobre el modelo base unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit. Se trata, por tanto, de un ajuste fino ligero sobre una variante cuantizada a 4 bits del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba Qwen, orientado según el nombre del repositorio a tareas de OCR (reconocimiento óptico de caracteres), probablemente en el contexto del conjunto de datos o dominio "htkt" y de una primera iteración de entrenamiento ("sp1").

El modelo no publica una model card sustantiva: la práctica totalidad de las secciones del README son plantillas sin rellenar ("More Information Needed"), por lo que no hay información oficial sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia. El repositorio ocupa 0,2 GB, coherente con un adaptador LoRA de pequeño tamaño sobre un modelo de 2 mil millones de parámetros.

Su relevancia es acotada pero concreta: demuestra el flujo habitual de especialización de un VLM pequeño mediante LoRA y cuantización 4 bits (Unsloth) para tareas de extracción de texto en imágenes, un caso de uso frecuente en digitalización documental. Al ser un adaptador y no un modelo completo, requiere cargar el modelo base para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL (modelo base: Qwen3-VL-2B-Instruct) |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA no declara rango ni número de parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | Modelo base en bnb-4bit (bitsandbytes 4 bits); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT (versión 0.21.2 declarada) y TRL, sobre el checkpoint unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit. Esto implica que el modelo base es un transformer multimodal de la familia Qwen3-VL con aproximadamente 2 mil millones de parámetros, cuantizado a 4 bits mediante bitsandbytes y optimizado para entrenamiento con Unsloth. El adaptador modifica únicamente un subconjunto de pesos de las capas lineales, manteniendo congelado el resto del modelo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, la resolución de imágenes utilizada, el número de pasos, la tasa de aprendizaje ni si se aplicaron técnicas de alineación adicionales (RLHF/DPO). El nombre del repositorio sugiere un ajuste orientado a OCR y una primera fase ("sp1"), pero no hay documentación que lo confirme. No se declaran innovaciones técnicas propias más allá del uso de LoRA sobre cuantización 4 bits.

## Capacidades

- Generación de texto y conversación multiturno, heredadas del modelo base Qwen3-VL-2B-Instruct.
- Procesamiento de imágenes (visión) por tratarse de un adaptador sobre un VLM; se espera capacidad de lectura de texto en imágenes por el nombre del repositorio, aunque no está documentada.
- Extracción de texto (OCR) potencialmente especializada, según la denominación del modelo; sin evaluación publicada que lo respalde.
- Soporte de tool calling y function calling: no disponible en la información proporcionada; depende del modelo base.
- Razonamiento multi-paso y uso como agente: no disponible; no documentado para este adaptador.
- Capacidades multilingües: no disponibles; no declaradas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalización de documentos escaneados: el adaptador podría emplearse para extraer texto de facturas, formularios o albaranes en un pipeline de OCR, cargando el modelo base Qwen3-VL-2B-Instruct en 4 bits y aplicando el LoRA; su tamaño reducido permite ejecución en hardware modesto.
- Procesamiento por lotes de imágenes en local: al requerir solo el modelo base de 2B en 4 bits más el adaptador, encaja en flujos de extracción masiva de texto sin depender de API externas.
- Prototipado rápido de soluciones OCR especializadas: sirve como punto de partida para evaluar si un VLM pequeño ajustado con LoRA cubre las necesidades de un dominio concreto antes de invertir en modelos mayores.
- Extracción de campos estructurados de imágenes: en combinación con prompts y post-procesado, podría usarse para obtener pares clave-valor de documentos, aunque sin garantías documentadas de precisión.
- Investigación sobre ajuste fino eficiente: útil como ejemplo reproducible de entrenamiento LoRA con Unsloth y TRL sobre un VLM cuantizado a 4 bits.
- Integración en aplicaciones de accesibilidad: lectura de texto en imágenes para asistencia a personas con discapacidad visual, siempre que se valide la calidad del adaptador en el dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en 4 bits ocupa del orden de 1,5-2,5 GB de pesos, más el adaptador LoRA (0,2 GB en disco) y el overhead de activaciones y del procesador de visión; en la práctica, se estima un consumo de 4-8 GB de VRAM, aunque no hay mediciones publicadas.
- GPU recomendadas: tarjetas consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) deberían ser suficientes; en entornos profesionales, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más, dado el tamaño de 2B en 4 bits.
- Opciones de despliegue: transformers con PEFT y bitsandbytes (flujo nativo del adaptador); vLLM y TGI requerirían fusionar el adaptador con el modelo base; llama.cpp/Ollama solo si se convierte a GGUF tras la fusión, lo que no está documentado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DangDanDan/qwen3vl-2b-htkt-ocr-lora-sp1 | Adaptador sobre base 2B | No disponible | OCR especializado vía LoRA | No disponible | Hugging Face (0 descargas) |
| unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit | 2B | Heredado de Qwen3-VL-2B-Instruct | VLM generalista cuantizado | No disponible en la informacion proporcionada | Hugging Face |
| Qwen3-VL-2B-Instruct (original) | 2B | Heredado de la familia Qwen3-VL | VLM generalista instruct | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada; la comparación se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay información sobre datos, hiperparámetros, evaluación ni limitaciones declaradas por el autor.
- Licencia no especificada: no se puede confirmar el uso comercial; además, los términos del adaptador pueden estar sujetos a la licencia del modelo base Qwen3-VL, que debe verificarse por separado.
- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar el modelo base unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit, con sus propias dependencias (PEFT 0.21.2, bitsandbytes, transformers).
- Sin evidencia de calidad OCR: no hay métricas publicadas que respalden su precisión en reconocimiento de texto; el nombre del repositorio no constituye una garantía.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto ausente en la imagen, especialmente con documentos de baja calidad o dominios no vistos.
- Idiomas no declarados: se desconoce si el ajuste se realizó sobre texto en un idioma concreto; el rendimiento multilingüe es incierto.
- Cero descargas y cero likes: modelo sin validación por parte de la comunidad, lo que desaconseja su uso en producción sin una evaluación propia exhaustiva.
- Sesgos: no documentados; hereda los del modelo base, que tampoco se detallan aquí.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DangDanDan/qwen3vl-2b-htkt-ocr-lora-sp1
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
