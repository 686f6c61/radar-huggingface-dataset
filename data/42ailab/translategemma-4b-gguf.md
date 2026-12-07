# 42ailab/TranslateGemma-4B-GGUF

## Resumen

TranslateGemma-4B-GGUF es una cuantización en formato GGUF del modelo TranslateGemma-4B-IT desarrollado por el equipo de Google Translate. El modelo original se construyó mediante ajuste fino de Gemma 3, orientado específicamente a traducción automática multilingüe entre 55 idiomas. Este repositorio, mantenido por 42ailab, no entrena ni cuantiza de nuevo: replica byte a byte la cuantización comunitaria publicada por bullerwins y la integra en el motor de inferencia 42model para poder usarla desde una interfaz de chat convencional.

El modelo resuelve el problema de la traducción con privacidad: permite traducir texto sin enviarlo a servicios en la nube, en local, de forma gratuita y sin conexión. Está pensado como el nivel de entrada ligero de la familia TranslateGemma, con un tamaño que cabe en máquinas de 8 GB de RAM y descargas por debajo de 2,5 GB en su variante más pequeña.

Con 3.880.263.168 parámetros totales (aproximadamente 3,9 mil millones) y una ventana de contexto de unos 2K tokens por llamada, está orientado a traducción de frases y párrafos, no a documentos largos. La licencia es Gemma Terms of Use, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Gemma 3 (fine-tune para traduccion) |
| Parametros totales | 3.880.263.168 (aprox. 3,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aprox. 2K tokens por llamada (segun la model card) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | 55 idiomas en el modelo original; el repo declara zh, en, ja, ko, fr, de, es, ru y expone 34 direcciones de traduccion en la app de escritorio |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base TranslateGemma-4B-IT es un ajuste fino de Gemma 3, una arquitectura transformer decoder-only, entrenado específicamente para traducción sobre grandes volúmenes de datos paralelos, incluyendo traducciones de alta calidad generadas por Gemini y documentos paralelos públicos. Cubre 55 idiomas en el modelo original, entre ellos el chino.

La cuantización GGUF de este repositorio no introduce cambios en los pesos del modelo: según la model card, los ficheros son idénticos byte a byte a la fuente comunitaria (mismo sha256 y tamaño, sin recompresión). El trabajo de 42ailab se limita a la integración en su motor de inferencia, sustituyendo la plantilla estructurada oficial (que requiere códigos de idioma origen/destino en un formato que los clientes de chat estándar no pueden producir) por una forma conversacional de Gemma 3 guiada por una instrucción en lenguaje natural, y a fijar valores por defecto de muestreo orientados a reproducibilidad: temperatura 0,3, top-p 0,95 y top-k 64. No se documentan detalles sobre RLHF, DPO ni número de tokens de entrenamiento en la información disponible.

## Capacidades

- Traducción multilingüe de texto entre 55 idiomas en el modelo original, con 34 direcciones expuestas directamente en la aplicación de escritorio del motor 42model.
- Traducción de frases y párrafos completos, adecuada para correspondencia, documentación y lectura de material en otros idiomas.
- Ejecución 100 % local y offline, sin envío de datos a servidores externos.
- Funcionamiento mediante instrucciones en lenguaje natural del tipo "Translate the following text into English" gracias a la adaptación del prompt por parte del motor.
- Compatibilidad con llama.cpp y con el formato GGUF, lo que permite su uso en múltiples runners.
- Soporte de conversación multi-turno a través de la interfaz de chat (etiquetas conversacionales de Gemma 3).
- No incluye componente de visión: la variante cuantizada es solo texto, aunque el modelo original soporta traducción de texto en imágenes.

## Casos de uso

- Traducción de documentos confidenciales: contratos, informes médicos o comunicaciones internas que no deben salir de la red corporativa. Al ejecutarse en local con llama.cpp, el texto nunca abandona el dispositivo.
- Atención al cliente en varios idiomas: traducción de mensajes entrantes en chino, japonés, coreano, francés, alemán, español o ruso hacia el idioma del operador, con latencia baja gracias al tamaño de 4B y a la cuantización Q4_K_M.
- Traducción de correo electrónico profesional: redacción de mensajes en otro idioma a partir de un borrador en el idioma nativo, con temperatura baja (0,3) para mantener consistencia entre envíos.
- Uso en entornos sin conectividad: viajes, vuelos, redes aisladas (air-gapped) o zonas con conexión deficiente, donde los servicios en la nube no están disponibles.
- Lectura de documentación técnica y artículos en idiomas extranjeros: traducción por párrafos con división previa del texto, dado el contexto de aproximadamente 2K tokens.
- Integración en herramientas de escritorio y pipelines locales: al ser GGUF compatible con llama.cpp, puede embeberse en aplicaciones de escritorio, scripts de procesamiento por lotes o flujos de trabajo de CI que requieran traducción sin dependencias externas.
- Prototipado y evaluación de sistemas de traducción: útil para comparar la calidad de un modelo local de 4B frente a APIs comerciales antes de comprometerse con un proveedor.

## Benchmarks y rendimiento

Resultados del informe técnico oficial de Google (arXiv:2601.09012), citados en la model card para el nivel de 4B. No han sido reejecutados por el autor del repositorio.

| Benchmark | Resultado 4B | Metrica |
|---|---|---|
| WMT24++ (55 idiomas) | 5,32 | MetricX (menor es mejor) |
| WMT24++ (55 idiomas) | 81,6 | Comet (mayor es mejor) |
| WMT25 (10 idiomas) | no reportado para el nivel 4B | MQM |

No se dispone de mediciones propias de latencia o throughput en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: la variante Q4_K_M ocupa menos de 2,5 GB, por lo que cabe en GPUs con 4 GB o más de VRAM; la variante Q8_0 requiere aproximadamente el doble, en torno a 4-5 GB.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090, así como en equipos con 8 GB de RAM mediante ejecución en CPU.
- GPUs de datacenter (A100, H100) no son necesarias para este tamaño; el modelo está pensado para portátiles y equipos de escritorio.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), y el motor propietario 42model en macOS, Windows y Linux. Compatible con endpoints según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma-4B-GGUF (este) | 3,9 B | aprox. 2K | Traduccion especializada, 55 idiomas | Gemma Terms of Use | GGUF en HF y ModelScope |
| TranslateGemma-4B-IT (original) | 3,9 B | aprox. 2K | Traduccion especializada, incluye vision | Gemma Terms of Use | Safetensors en HF (Google) |
| Gemma 3 4B | 4 B aprox. | no disponible en esta ficha | Modelo generalista | Gemma Terms of Use | Multiples formatos |
| Modelos de traduccion genericos de 7B-8B | 7-8 B | variable | Traduccion generalista | variable | variable |

La comparación con alternativas de la misma categoría (modelos de traducción dedicados de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: esta cuantización no incluye el componente de visión del modelo original, por lo que no puede traducir texto contenido en imágenes.
- Contexto limitado a aproximadamente 2K tokens por llamada: los documentos largos deben dividirse en fragmentos, lo que puede romper la coherencia entre secciones.
- El prompt utilizado no es la plantilla oficial estructurada del modelo original; Google solo garantiza resultados con su plantilla oficial, por lo que el rendimiento con el prompt conversacional debe evaluarse por el usuario.
- Riesgo de imprecisión en jerga, juegos de palabras, ironía y matices culturales; se recomienda revisión humana en contenido crítico.
- Posibles sesgos heredados de los datos de entrenamiento del modelo base y de las traducciones generadas por Gemini utilizadas en el ajuste fino.
- Riesgo de alucinación: el modelo puede generar traducciones plausibles pero incorrectas, especialmente en frases ambiguas o idiomas poco representados.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de desplegar en producción.
- El repositorio es un espejo de una cuantización comunitaria, no una cuantización propia del autor; la responsabilidad sobre la fidelidad de los pesos recae en el origen (bullerwins).
- No se han publicado mediciones propias de calidad tras la cuantización, por lo que no se puede afirmar la pérdida exacta de puntos frente al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/TranslateGemma-4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/translategemma-4b-it
- Cuantización comunitaria de origen: https://huggingface.co/bullerwins/translategemma-4b-it-GGUF
- Informe técnico (arXiv): https://arxiv.org/pdf/2601.09012
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- ModelScope: https://modelscope.cn/models/42ailab/TranslateGemma-4B-GGUF
- Sitio del motor 42model: https://42model.com
- Sitio del autor: https://42ailab.com
