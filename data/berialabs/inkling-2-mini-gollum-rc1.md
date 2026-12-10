# BeriaLabs/Inkling-2-Mini-gollum-RC1

## Resumen

Inkling-2-Mini-gollum-RC1 es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por BeriaLabs bajo licencia Apache 2.0. El modelo está orientado a tareas de operaciones de seguridad (security-operations) y procesamiento de documentos, con soporte multimodal de entrada imagen-texto y generación de texto conversacional. Se distribuye en formato safetensors con pesos cuantizados a 8 bits mediante modelopt, y su arquitectura interna se identifica como `inkling2_loop`.

Con 26.388.646.440 parámetros totales (aproximadamente 26,4 mil millones), el modelo se sitúa en la franja de modelos de tamaño medio-grande, adecuado para despliegues en infraestructura con GPU de gama alta. El repositorio ocupa 19,6 GB, coherente con una cuantización de 8 bits sobre el total de parámetros. Soporta inglés y español de forma declarada, y está diseñado para integrarse en endpoints compatibles con la API de Hugging Face.

La relevancia actual del modelo radica en su especialización vertical: no es un modelo generalista, sino un ajuste orientado a dominios concretos (seguridad y documentos) sobre una base multimodal. La versión es una release candidate (RC1) y el acceso está restringido en Hugging Face, requiriendo aceptar condiciones antes de la descarga. El número de descargas (8) y likes (1) indica que es un modelo de nicho con adopción muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer, detalle interno no disponible) |
| Parametros totales | 26.388.646.440 (~26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); no se detallan otros formatos |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es `inkling2_loop`, un identificador propio del modelo base thinkingmachines/Inkling-2-Mini que no corresponde a una familia estándar documentada públicamente (no es un transformer clásico etiquetado como tal ni un MoE declarado). El modelo es multimodal de entrada imagen-texto y salida de texto, por lo que incorpora algún mecanismo de codificación visual, aunque los detalles concretos del encoder, el número de capas o el esquema de atención no están disponibles en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado en el fine-tune de BeriaLabs. El modelo base es thinkingmachines/Inkling-2-Mini, y este ajuste añade especialización en operaciones de seguridad y procesamiento de documentos. La cuantización a 8 bits se realizó con modelopt (NVIDIA), lo que sugiere un pipeline de optimización orientado a inferencia en GPU. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y español.
- Procesamiento de entrada multimodal imagen-texto: puede recibir imágenes junto con texto y generar respuestas textuales.
- Especialización en operaciones de seguridad (security-operations): análisis de incidentes, clasificación de alertas o resumen de eventos, según la orientación declarada del fine-tune.
- Procesamiento de documentos: extracción, resumen o interpretación de contenido documental, incluyendo documentos escaneados si se aportan como imagen.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües limitadas a inglés y español.
- No se declaran capacidades de audio ni modos especiales de razonamiento (thinking mode).

## Casos de uso

- Triaje de alertas de seguridad: el modelo puede recibir capturas de paneles SIEM o texto de logs y generar un resumen clasificado de incidentes, gracias a su especialización en security-operations y su entrada imagen-texto.
- Análisis de documentos escaneados en flujos de back office: al aceptar imágenes, puede procesar facturas, formularios o informes en PDF renderizado y extraer o resumir la información relevante en español o inglés.
- Asistente conversacional de soporte interno: con generación multi-turno, puede gestionar conversaciones de ayuda a analistas o empleados sobre procedimientos documentados.
- Enriquecimiento de informes de incidentes: puede tomar una imagen de una consola de monitorización y redactar un borrador de informe técnico, reduciendo el trabajo manual de documentación.
- Clasificación y resumen de documentación técnica: útil en pipelines donde se ingieren manuales o políticas y se necesita un resumen estructurado en el idioma del usuario (en/es).
- Prototipado de asistentes verticales en seguridad: al ser Apache 2.0 y compatible con endpoints, sirve para construir demos o pruebas de concepto de asistentes especializados sin coste de licencia.
- Procesamiento bilingüe de correspondencia: traducción y resumen de comunicaciones entre equipos en inglés y español en contextos operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 B de parámetros en 8 bits, se requieren aproximadamente 26-28 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, se necesitan al menos 32-40 GB de VRAM.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB para despliegue cómodo; L40S 48 GB también es viable.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en 8 bits sin offloading o cuantización adicional a 4 bits, que no está documentada para este modelo.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles con la API de Hugging Face; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, y llama.cpp requeriría formato GGUF no distribuido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-gollum-RC1 | ~26,4 B | no disponible | Apache 2.0 | si (imagen-texto) | gated en HF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | si (imagen-texto) | HF |
| Alternativas de ~25-30 B generalistas | ~24-34 B | variable | variable | variable | HF |

No se dispone de datos de rendimiento comparativo ni de especificaciones del modelo base más allá de su identificador, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo en fase release candidate (RC1): puede contener comportamientos inestables o no validados para producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas en CI/CD.
- Idiomas limitados a inglés y español; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación inherente a modelos generativos, especialmente en dominios de seguridad donde la precisión es crítica.
- No se documentan sesgos conocidos, pero al ser un fine-tune sobre una base no caracterizada, los sesgos del modelo base se heredan sin cuantificar.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificación empírica.
- La cuantización a 8 bits puede degradar ligeramente la calidad frente a los pesos originales en precisión completa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, que podrían imponer restricciones adicionales.
- Adopción muy baja (8 descargas): escasa validación comunitaria y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/BeriaLabs/Inkling-2-Mini-gollum-RC1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
