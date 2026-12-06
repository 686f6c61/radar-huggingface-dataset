# MOHDMUBASHIR/ULTRON-27B-S

## Resumen

ULTRON-27B-S es un conjunto de adaptadores LoRA publicados por Mohammed Mubashir Uddin Faraz (equipo ULTRON, curso WPI CS541, otoño 2026) sobre el modelo base Qwen/Qwen3.8-27B. Se trata del brazo "S" de un estudio registrado de autoentrenamiento verificado: el adaptador se entrena únicamente con entropía cruzada sobre soluciones del propio estudiante que han sido validadas como correctas, sin término de destilación procedente de un profesor. El repositorio contiene tres adaptadores finales (pares de semilla 0, 1 y 2) en el paso 295, cada uno en su subcarpeta correspondiente.

El modelo no es un modelo completo, sino un artefacto de investigación: adaptadores LoRA de rango 16 y alpha 32 aplicados sobre todas las capas lineales del base, entrenados con 4-bit NF4 con doble cuantización y cómputo en BF16. El tamaño del repositorio es de 1,4 GB, lo que refleja únicamente los pesos de los adaptadores, no el modelo base, que debe descargarse por separado en la revisión exacta indicada por el autor.

Su relevancia es metodológica más que de producto: documenta un protocolo de autoentrenamiento verificado con integridad criptográfica (MANIFEST.tsv con sha256 de cada fichero) y con un análisis confirmatorio que, según el propio autor, no llegó a completarse. No debe evaluarse como un modelo listo para producción, sino como un artefacto reproducible de un estudio académico sobre destilación y autoentrenamiento en modelos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; r=16, alpha=32, dropout=0, todas las capas lineales |
| Parametros totales | No disponible (el repositorio solo contiene adaptadores; el base es de 27B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen/Qwen3.8-27B, no declarada en la model card) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantización y cómputo BF16; los adaptadores se distribuyen en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 con aviso de la licencia comunitaria Qwen 1.0 (apache-2.0-with-qwen-community-1.0-notice); partes derivadas del estudiante bajo Apache-2.0, condiciones del profesor aplicables a adaptadores derivados |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json + KD_IDENTITY.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=16, alpha=32, dropout=0) insertado en todas las capas lineales del transformer Qwen/Qwen3.8-27B. El base se carga en 4-bit NF4 con doble cuantización y cómputo en BF16, con modo determinista. El entrenamiento se realizó con entropía cruzada exclusivamente (el brazo S no tiene término de profesor), learning rate pico de 1e-5 con decaimiento coseno a lo largo de 295 actualizaciones, sin warm-up, optimizador AdamW, una época, micro-lote de 1 y recorte de gradiente de 1.0.

Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos; según el autor, ningún ítem del conjunto de test reservado se utilizó para entrenamiento. El estudio registrado emplea pares de semilla 0 y 1 para el análisis confirmatorio; el par 2 se publica como artefacto entrenado pero queda fuera de dicho análisis. La innovación metodológica principal es el protocolo de autoentrenamiento verificado con trazabilidad criptográfica: cada fichero del repositorio aparece en MANIFEST.tsv con su sha256 y tamaño, y se comprobó la integridad de cada adaptador antes y después de la subida.

## Capacidades

- Generación de texto y razonamiento: heredadas del base Qwen/Qwen3.8-27B, orientadas a tareas de razonamiento y resolución de problemas.
- Generación de código: el entrenamiento se realizó sobre soluciones verificadas a problemas de programación, por lo que el adaptador está especializado en ese dominio.
- Razonamiento multi-paso: el base y el ajuste están orientados a cadenas de razonamiento; la model card no detalla el uso de etiquetas think.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el código de carga usa AutoModelForImageTextToText, lo que sugiere que el base es multimodal, pero la model card no lo confirma.

## Casos de uso

- Investigación en autoentrenamiento verificado: reproducir el protocolo del brazo S (entropía cruzada sobre soluciones propias validadas) para estudiar si el autoentrenamiento sin profesor mejora el razonamiento en código. El repositorio incluye MANIFEST.tsv y KD_IDENTITY.json para verificar la reproducibilidad.
- Estudio de destilación sin profesor: comparar el brazo S con el brazo D2 del mismo proyecto (ULTRON-27B-D2) para aislar el efecto del término de destilación en el rendimiento final.
- Generación de código asistida en dominios de programación competitiva: el adaptador se entrenó con soluciones verificadas a problemas públicos, por lo que es adecuado para experimentar con generación de soluciones en ese dominio, siempre con validación posterior.
- Reproducción académica de experimentos LoRA: el repositorio documenta hiperparámetros exactos (r, alpha, lr, pasos, semillas) y permite replicar el entrenamiento con PEFT y bitsandbytes.
- Auditoría de integridad de artefactos: el uso de MANIFEST.tsv con sha256 sirve como ejemplo práctico de publicación verificable de adaptadores en Hugging Face.
- Análisis de sensibilidad a semillas: los tres pares de semilla publicados permiten estudiar la varianza del entrenamiento LoRA en un mismo protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el análisis confirmatorio del estudio (K = 2) no se completó y que no existe ninguna cifra K = 2; por tanto, no se reporta ningún resultado de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del base Qwen/Qwen3.8-27B y del esquema de cuantización empleado.
- GPU recomendadas: no disponibles; el código de carga usa device_map="auto" con cuantización 4-bit, lo que permite repartir el modelo entre varias GPU.
- Cabe en GPU de consumo: no confirmado; un base de 27B en 4-bit NF4 requiere aproximadamente 14-16 GB solo para pesos, más overhead de activaciones y caché KV, por lo que podría caber en GPUs de 24 GB con cuantización agresiva, pero no hay datos oficiales.
- Opciones de despliegue: PEFT + transformers + bitsandbytes (según el código de la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-27B-S | Adaptador LoRA sobre base de 27B | No disponible | Sin benchmarks publicados | Apache-2.0 + aviso Qwen 1.0 | Hugging Face (0 descargas) |
| ULTRON-27B-D2 | Adaptador LoRA sobre base de 27B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (release relacionada) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación sin ajuste de seguridad: no debe desplegarse en producción sin evaluación y alineación adicionales.
- El análisis confirmatorio del estudio (K = 2) no se completó; no existe ninguna cifra de resultado y la model card no reporta ningún resultado de comparación.
- El adaptador del par 2 queda fuera del análisis registrado y se publica solo como artefacto entrenado.
- Riesgo de alucinación: no evaluado en la información disponible; es esperable en un modelo de razonamiento sin ajuste específico.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: los idiomas soportados no están declarados; el entrenamiento se realizó sobre problemas de programación, presumiblemente en inglés.
- Restricciones de licencia: aunque las partes derivadas del estudiante son Apache-2.0, el repositorio incorpora el aviso de la licencia comunitaria Qwen 1.0 del profesor. Uso comercial a gran escala (más de 100 millones de usuarios activos mensuales o más de 20 millones de USD de ingresos mensuales) obliga a mostrar el nombre del modelo de forma destacada; el negocio de Model-as-a-Service o AI Work Assistant requiere licencia separada de Qwen.
- Los adaptadores no incluyen el modelo base; es obligatorio descargarlo en la revisión exacta 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0, ya que cada adapter_config.json apunta a una ruta de clúster interna.
- No se incluyen checkpoints de optimizador, adaptadores intermedios ni registros de entrenamiento, lo que limita la reproducibilidad completa del proceso.

## Enlaces

- Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-S
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor (referencia): https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Repositorio de código: https://github.com/machackgo/ULTRON-VERLX
- Release relacionada D2-pilot: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Pilotos: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
- Adaptadores intermedios: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
