# Gaffeyzz/Align-Dont-Blend-VLM

## Resumen

Align-Dont-Blend-VLM es un adaptador LoRA sobre el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, publicado por el usuario Gaffeyzz en Hugging Face. Su propósito es la detección de imágenes generadas por IA (ai-generated-image-detection), una tarea de clasificación binaria o razonada que el modelo aborda mediante el pipeline image-text-to-text: recibe una imagen y devuelve texto justificando si es real o sintética. El adaptador se distribuye bajo licencia Apache 2.0 y ocupa solo 0,1 GB, ya que los pesos del modelo base se descargan por separado.

El proyecto se enmarca en el trabajo "Align, Don't Blend", cuyo repositorio de inferencia se aloja en GitHub. El adaptador no modifica la arquitectura del modelo base: se aplica mediante PEFT sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7 mil millones de parámetros con encoder visual y ventana de contexto de 128 000 tokens (según las especificaciones públicas del modelo base). La relevancia actual radica en la creciente necesidad de distinguir contenido visual auténtico de imágenes sintéticas en flujos de moderación, verificación periodística y forense digital.

La información disponible en la model card es muy escasa: no se detallan datos de entrenamiento, hiperparámetros del LoRA, composición del dataset ni resultados de evaluación. Esta ficha refleja únicamente lo que el autor publica, complementado con las especificaciones conocidas del modelo base Qwen2.5-VL-7B-Instruct, y marca explícitamente como "no disponible" todo aquello que no aparece en la documentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-7B-Instruct |
| Parámetros totales | 7B en el modelo base; el adaptador LoRA no declara su número de parámetros entrenables (no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5-VL) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero el adaptador no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye con PEFT (Parameter-Efficient Fine-Tuning) en su variante LoRA sobre Qwen2.5-VL-7B-Instruct. El modelo base es un transformer decoder-only con un encoder visual ViT que procesa imágenes y vídeo, y que emplea atención con ventana completa sobre 128 000 tokens de contexto. El LoRA inyecta matrices de bajo rango en las capas del transformer, de modo que el adaptador resultante es pequeño (0,1 GB en el repositorio) y se carga junto al modelo base sin modificar sus pesos originales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si se emplearon técnicas de RLHF o DPO. El nombre del proyecto ("Align, Don't Blend") sugiere un enfoque de alineación de representaciones para separar imágenes reales de generadas, pero la model card no detalla la metodología. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de un adaptador eficiente sobre un VLM ya entrenado.

## Capacidades

- Detección de imágenes generadas por IA: el adaptador está especializado en clasificar y razonar sobre si una imagen es sintética o auténtica, tarea declarada en los tags del repositorio.
- Entrada image-text-to-text: acepta una imagen junto con una instrucción textual y devuelve una respuesta en lenguaje natural.
- Razonamiento visual heredado del modelo base: al apoyarse en Qwen2.5-VL-7B-Instruct, conserva capacidades de descripción de imágenes, respuesta a preguntas visuales y comprensión de documentos.
- Soporte multilingüe: heredado del modelo base, aunque el adaptador no declara idiomas específicos.
- Tool calling y function calling: no disponible en la documentación del adaptador; el modelo base Qwen2.5-VL sí lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Modo thinking, visión o audio: no disponible; el adaptador no declara capacidades especiales más allá de la detección de imágenes IA.

## Casos de uso

- Moderación de contenido en plataformas: el adaptador puede integrarse en un pipeline que reciba imágenes subidas por usuarios y devuelva una etiqueta textual indicando si son sintéticas, apoyándose en el contexto de 128 000 tokens del modelo base para procesar lotes o imágenes de alta resolución.
- Verificación periodística: un redactor puede enviar una imagen sospechosa junto con una pregunta y obtener una respuesta razonada sobre su posible origen generativo, útil como primera criba antes de la verificación humana.
- Forense digital y peritaje: el adaptador sirve como herramienta auxiliar para clasificar evidencias visuales en investigaciones, siempre acompañado de análisis técnicos de metadatos y artefactos.
- Detección en marketplaces y anuncios: filtrado automático de imágenes de producto generadas por IA que podrían infringir políticas de la plataforma o inducir a error a compradores.
- Investigación académica sobre detección de deepfakes: el adaptador puede emplearse como baseline o componente en estudios comparativos de detectores de imágenes sintéticas, dado su bajo coste de despliegue (0,1 GB adicionales sobre el base).
- Protección de derechos de autor y marcas: revisión de imágenes en repositorios o catálogos para identificar contenido generado artificialmente antes de su publicación.
- Educación y concienciación: demostraciones interactivas que expliquen al público por qué una imagen parece generada por IA, aprovechando la salida en lenguaje natural del VLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste mínimo (0,1 GB en disco), pero requiere cargar el modelo base Qwen2.5-VL-7B-Instruct. En precisión BF16, el base necesita aproximadamente 16-18 GB de VRAM; en cuantización de 8 bits, alrededor de 8-10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S o RTX A6000 para inferencia en BF16 sin cuantizar. Para cuantización 4/8 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090, RTX 3090 o RTX 4080 (16 GB) si se aplica cuantización de 4 u 8 bits al modelo base. En BF16 no cabe en GPUs de 16 GB.
- Opciones de despliegue: vLLM (soporta Qwen2.5-VL y adaptadores LoRA), TGI, llama.cpp (para versiones GGUF del base, aunque la integración del adaptador LoRA requiere conversión), y transformers con PEFT para prototipado.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización. Como referencia, un VLM de 7B en BF16 sobre A100 suele procesar del orden de decenas de imágenes por segundo en modo batch, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Align-Dont-Blend-VLM (este) | 7B (base) + LoRA | 128 000 tokens | Detección de imágenes IA | Apache 2.0 | Hugging Face, ModelScope |
| Qwen2.5-VL-7B-Instruct (base) | 7B | 128 000 tokens | VLM generalista | Apache 2.0 | Hugging Face, ModelScope |
| Detectores especializados de imágenes IA (p. ej. clasificadores CNN/ViT) | Variable (a menudo <1B) | No aplica (clasificación) | Detección binaria | Variable | Repositorios académicos |
| Otros adaptadores LoRA sobre VLMs para detección | 7B (base) + LoRA | 128 000 tokens | Detección de imágenes IA | Variable | Hugging Face |

La comparación directa con detectores especializados no está disponible en la documentación del autor. El adaptador se diferencia de un clasificador puro en que ofrece salida textual razonada, lo que facilita la interpretabilidad, a costa de un mayor coste computacional al cargar el VLM completo.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan datos de entrenamiento, hiperparámetros ni evaluación, lo que impide valorar su robustez frente a generadores concretos (Stable Diffusion, Midjourney, DALL·E, etc.).
- Riesgo de alucinación: al ser un VLM generativo, puede producir justificaciones plausibles pero incorrectas sobre el origen de una imagen; no debe usarse como única fuente de decisión.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos por dominio, estilo, género o procedencia de las imágenes.
- Idiomas: el adaptador no declara idiomas soportados; la calidad de las respuestas en castellano depende del modelo base y no está verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen2.5-VL-7B-Instruct (Apache 2.0) y las condiciones de los datasets de entrenamiento no documentados.
- Uso en producción: sin benchmarks publicados ni validación independiente, no se recomienda desplegarlo en entornos críticos sin una evaluación previa sobre el dominio objetivo.
- Fecha de creación futura (2026-11-09): el repositorio muestra fechas que pueden indicar un artefacto de publicación; verificar la integridad de los archivos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Gaffeyzz/Align-Dont-Blend-VLM
- ModelScope: https://modelscope.cn/models/GaffeyGao/Align-Dont-Blend-VLM
- Repositorio GitHub del proyecto (instrucciones de inferencia): https://github.com/GzZning/Align-Dont-Blend#inference
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
