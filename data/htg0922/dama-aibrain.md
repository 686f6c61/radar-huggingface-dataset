# htg0922/dama-aibrain

## Resumen

dama-aibrain es un ajuste fino (fine-tuning) del modelo multimodal Gemma 4 E2B IT, publicado por el desarrollador independiente Hong Tae-gi (@htg0922) bajo licencia Apache 2.0. El modelo parte de la versión ya cuantizada a 4 bits de Unsloth (`unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`) y se ha entrenado con la librería Unsloth y TRL de Hugging Face, lo que según el autor permite un entrenamiento aproximadamente dos veces más rápido que con el flujo estándar.

Se trata de un modelo de tipo image-text-to-text, es decir, acepta entradas conjuntas de imagen y texto y genera texto, lo que lo sitúa en la categoría de modelos vision-language (VLM) de pequeno tamano. Con 5.123.178.051 parámetros totales según los pesos en safetensors y un repositorio de 10,3 GB, es un modelo manejable en hardware de consumo, aunque el hecho de partir de una base cuantizada a 4 bits condiciona tanto el formato de pesos como la fidelidad respecto al Gemma 4 original.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo con muy poca tracción (19 descargas, 0 likes en el momento de la consulta), sin benchmarks publicados ni documentación técnica detallada más allá de la model card. Resulta útil como ejemplo de fine-tuning ligero sobre Gemma 4 con Unsloth, pero no como candidato para producción sin una evaluación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 E2B; detalles internos no disponibles |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base entrenada en 4 bits (bnb-4bit); pesos publicados en safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`, que a su vez es una versión de Gemma 4 E2B IT cuantizada a 4 bits mediante bitsandbytes y adaptada por Unsloth. La arquitectura subyacente corresponde a la familia Gemma 4 en su variante E2B (la nomenclatura "E" en Gemma suele asociar estos modelos a un diseno eficiente con mezcla de expertos y parámetros efectivos reducidos, aunque la model card no aporta detalles y no se confirma en la información disponible). El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica el autor, con una mejora de velocidad de aproximadamente 2x respecto al flujo estándar. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la existencia de etapas de RLHF o DPO, ni hiperparámetros como tasa de aprendizaje, rango de LoRA o número de épocas. Tampoco se documenta si el ajuste fue completo o mediante adaptadores fusionados en los pesos finales.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 E2B IT.
- Procesamiento de entradas imagen-texto: el pipeline image-text-to-text permite describir imágenes, responder preguntas sobre su contenido y combinar contexto visual con instrucciones textuales.
- Razonamiento y respuesta a instrucciones propias de un modelo "IT" (instruction-tuned).
- Compatibilidad con text-generation-inference y con la etiqueta endpoints_compatible, lo que facilita su despliegue en infraestructura de inferencia estándar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado de asistentes visuales: el modelo puede recibir una imagen junto con una pregunta en inglés y devolver una descripción o respuesta, lo que sirve para validar pipelines de VLM antes de invertir en modelos mayores.
- Experimentación académica con fine-tuning eficiente: al estar construido con Unsloth y TRL sobre una base de 4 bits, es un punto de partida útil para estudiar técnicas de ajuste con recursos limitados y comparar con el Gemma 4 original.
- Pruebas de integración con text-generation-inference: la etiqueta endpoints_compatible permite desplegarlo en un endpoint compatible y verificar latencias y comportamiento en entornos de inferencia gestionados.
- Generación de descripciones de imágenes en catálogos pequeños: para conjuntos de imágenes acotados y en inglés, puede automatizar el etiquetado o la generación de alt-text con revisión humana posterior.
- Base para demos de investigación en robótica o agentes: dado el perfil del autor (interesado en RL profundo y control continuo), el modelo puede emplearse como componente de percepción en prototipos de agentes que necesiten interpretar observaciones visuales.
- Evaluación comparativa de ajustes comunitarios: sirve como caso de estudio de cómo un fine-tuning sobre una base cuantizada afecta a la calidad frente al modelo original, útil para quienes valoran publicar o consumir modelos de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,3 GB en safetensors, por lo que se necesita al menos ese espacio en memoria (o en disco con offloading) para cargar los pesos completos; con cuantizaciones adicionales a 8 o 4 bits podría reducirse, aunque no se distribuyen versiones GGUF ni cuantizadas en el repositorio.
- GPU recomendadas: una GPU con 16 GB o más de VRAM (RTX 4080, RTX 4090, A100 40 GB, H100) permite cargar el modelo con margen para el codificador visual y el contexto; en GPUs de 12 GB podría requerir offloading parcial.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 16 GB con cuantización adicional; en 8-12 GB requiere técnicas de offloading o cuantización no documentadas por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta tgi), y por compatibilidad con safetensors, potencialmente vLLM; llama.cpp y Ollama requerirían convertir los pesos a GGUF, conversión no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dama-aibrain | 5.123 M | no disponible | apache-2.0 | Hugging Face (19 descargas) | Fine-tuning comunitario de Gemma 4 E2B IT en 4 bits |
| Gemma 4 E2B IT (base) | no disponible en la información | no disponible | licencia Gemma (no confirmada aquí) | Hugging Face / Google | Modelo original instruction-tuned, sin ajuste comunitario |
| Alternativas VLM pequenas (p. ej. Qwen2-VL-2B, PaliGemma) | del orden de 2.000-3.000 M | variable | licencias diversas | Hugging Face | Candidatos habituales para tareas image-text-to-text en hardware de consumo |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: no hay benchmarks publicados para dama-aibrain y la información sobre el modelo base es incompleta en la documentación proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el fine-tuning mejore al modelo base; podría degradarlo.
- Base cuantizada a 4 bits: partir de un checkpoint bnb-4bit puede introducir pérdida de calidad acumulada y complica la comparación con el Gemma 4 original en precisión completa.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Sesgos: no documentados por el autor; al heredar de Gemma 4, arrastra los sesgos del modelo base y de los datos de ajuste, que no se describen.
- Riesgo de alucinación: no cuantificado; en modelos pequeños de visión-lenguaje es habitual en descripciones de imágenes y en preguntas abiertas.
- Documentación mínima: no se especifican dataset, hiperparámetros, contexto máximo ni limitaciones conocidas, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar la compatibilidad con la licencia del modelo base Gemma, que puede imponer condiciones adicionales de uso comercial y de atribución.
- Tracción muy baja (19 descargas, 0 likes): sin validación por parte de la comunidad, no recomendable para producción sin evaluación propia.
- Contexto y soporte multimodal no verificados: el pipeline image-text-to-text está declarado, pero no hay ejemplos de uso ni demos que lo confirmen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/htg0922/dama-aibrain
- Modelo base: https://huggingface.co/unsloth/gemma-4-e2b-it-unsloth-bnb-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/htg0922
- GitHub del autor: https://github.com/taegi-hong
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Contacto del autor: htg0922@gmail.com
