# cleyesode/NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt es un modelo multimodal de tipo imagen-texto-a-texto publicado por el usuario cleyesode en Hugging Face, derivado mediante ajuste fino del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token, orientado a tareas de razonamiento y con soporte multilingüe en diez idiomas.

El modelo se distribuye en un formato propietario denominado Basalt, con pesos "baked" (pre-cuantizados en el propio artefacto) en precisión MXFP4 y MXFP8, y se sirve mediante el runtime Basalt, un servidor de inferencia escrito en C++ disponible en GitHub. La configuración de ejemplo del autor muestra soporte para contextos de hasta 1.048.576 tokens con caché KV en int8 y despliegue multi-GPU en modo peer.

Su relevancia radica en combinar un tamaño MoE grande con activación reducida (A7B), cuantización de bajo bit en el formato de pesos y una licencia de ecosistema abierta (mistral-5-ecosystem-open-weight-license), lo que lo sitúa en la categoría de modelos de razonamiento de gran escala desplegables en infraestructura local o privada. El repositorio ocupa 59,2 GB, coherente con pesos cuantizados de un modelo de 95B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Mistral/NemoChonk |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones, segun nomenclatura A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo del runtime Basalt) |
| Tipos de cuantizacion | MXFP4, MXFP8 (pesos "baked"); cache KV en int8 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Basalt (formato propietario del runtime Basalt, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) de la familia Mistral, con 95B parámetros totales y aproximadamente 7B activos por token. La nomenclatura "Nano-95B-A7B" indica el tamaño total y los parámetros activos. El pipeline declarado es image-text-to-text, lo que confirma capacidad multimodal de entrada (imagen y texto) con salida de texto. Los tags incluyen "reasoning", "dwm" (probablemente deep weight merging o similar) y "baked-weights", lo que sugiere que los pesos han sido pre-cuantizados y fusionados en el artefacto final.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base (Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked) lleva el sufijo "Derisked", lo que indica un proceso de mitigación de riesgos (posiblemente alineamiento de seguridad o filtrado de capacidades peligrosas) antes del ajuste fino que da lugar a esta variante. El tag "cybersecurity" sugiere que el modelo puede estar orientado o evaluado en tareas de seguridad informática. No se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas textuales.
- Razonamiento: el tag "reasoning" indica capacidad de razonamiento explícito; la model card no detalla si emplea etiquetas think.
- Capacidades multilingües: soporte declarado para diez idiomas (inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino).
- Contexto largo: la configuración de ejemplo del runtime Basalt admite hasta 1.048.576 tokens, lo que habilita tareas de contexto extenso.
- Cuantización de bajo bit: pesos en MXFP4/MXFP8 para reducir huella de memoria.
- Dominio de ciberseguridad: tag "cybersecurity" sugiere capacidades o evaluación en tareas de seguridad.
- No se documenta explícitamente soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a la ventana de contexto de hasta 1.048.576 tokens y la capacidad image-text-to-text, el modelo puede procesar informes largos con figuras, tablas o capturas integradas en una sola pasada, útil para auditoría documental.
- Asistencia en ciberseguridad: el tag "cybersecurity" y el entrenamiento "derisked" lo hacen adecuado para triaje de alertas, análisis de informes de vulnerabilidades y resumen de logs, siempre con supervisión humana.
- Razonamiento multilingüe en atención al cliente: con diez idiomas soportados, puede gestionar conversaciones multi-turno en español, francés, alemán, japonés, etc., manteniendo coherencia entre idiomas.
- Despliegue local en infraestructura privada: al distribuirse en formato Basalt con pesos cuantizados MXFP4/MXFP8 y runtime C++ propio, permite inferencia en clústeres multi-GPU sin depender de servicios en la nube, relevante para entornos con requisitos de soberanía de datos.
- Generación de código y análisis técnico: modelos MoE de razonamiento de esta familia suelen rendir bien en tareas de programación; el contexto largo permite analizar repositorios completos o archivos de configuración extensos.
- Procesamiento de imágenes técnicas: el pipeline image-text-to-text permite extraer información de diagramas, esquemas de red o capturas de pantalla para documentación técnica y soporte.
- Investigación en eficiencia de inferencia: el formato Basalt con pesos "baked" y caché KV int8 sirve como banco de pruebas para estudiar cuantización MXFP4/MXFP8 en modelos MoE de 95B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 59,2 GB, lo que sugiere que los pesos cuantizados (MXFP4/MXFP8) requieren del orden de 60 GB de VRAM para cargar el modelo completo, más la caché KV (configurada en int8 en el ejemplo). Con contexto de 1.048.576 tokens, la caché KV puede añadir decenas de GB adicionales según el batch.
- GPU recomendadas: la configuración de ejemplo del autor reparte el modelo en seis GPU ("gpu": "0,1,2,3,4,5", gpu-share "1,1,1,1,1,1", modo peer), lo que apunta a un nodo con 6 GPU de alta capacidad (por ejemplo, A100 80GB, H100 80GB o similares) para soportar el contexto máximo.
- GPU de consumo: no cabe en una GPU de consumo individual (RTX 4090 con 24 GB) por el tamaño de 59,2 GB; requeriría al menos 3 GPU de 24 GB en modo peer o una GPU profesional de 80 GB para contextos reducidos.
- Opciones de despliegue: el runtime Basalt (servidor C++ con binario `basalt serve`), con soporte de visión dinámica (`--vision dynamic`) o modo solo texto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt | 95B totales / 7B activos (MoE) | Hasta 1.048.576 tokens (config. Basalt) | mistral-5-ecosystem-open-weight-license | Basalt (MXFP4/MXFP8) | Multimodal image-text-to-text, 10 idiomas |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / 7B activos (MoE) | No disponible | No disponible | No disponible | Modelo base del que deriva este ajuste |
| Modelos MoE de la familia Mistral (referencia) | Variable | Variable | Licencia Mistral | safetensors/GGUF | No se dispone de datos comparativos concretos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas concretas en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un ajuste fino de un modelo "derisked", se desconoce el alcance real de la mitigación aplicada.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación; en tareas de ciberseguridad o análisis técnico conviene verificación humana.
- Limitaciones de contexto e idioma: aunque se declaran diez idiomas, no se especifica el rendimiento relativo por idioma; el contexto máximo de 1.048.576 tokens depende de la configuración del runtime y del hardware disponible.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license (license: other) impone condiciones que deben revisarse antes de uso comercial; no se detallan los términos en la información disponible.
- Formato propietario: los pesos en formato Basalt solo son consumibles por el runtime Basalt, lo que limita la portabilidad frente a safetensors o GGUF y dificulta el uso con herramientas estándar (vLLM, llama.cpp, etc.).
- Runtime experimental: el servidor Basalt es un proyecto C++ con compilación manual (CMake) y la configuración de ejemplo habilita CORS y hosts abiertos, lo que el propio autor advierte como riesgo de seguridad en redes no aisladas.
- Modelo en estado "Preview": la nomenclatura indica una versión preliminar, con posible inestabilidad o cambios futuros.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones de rendimiento que permitan validar capacidades declaradas como razonamiento o ciberseguridad.

## Enlaces

- Hugging Face: https://huggingface.co/cleyesode/NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Runtime Basalt (GitHub): https://github.com/jesdga95/basalt
- Licencia: LICENSE.md en el repositorio de Hugging Face
