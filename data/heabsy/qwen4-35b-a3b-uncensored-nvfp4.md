# heabsy/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) del modelo heabsy/Qwen4-35B-A3B-Uncensored, un derivado afinado sin censura de la familia Qwen4 en su variante MoE de 35B de parámetros totales y 3B activos. Lo publica el usuario heabsy en Hugging Face bajo una licencia propia denominada heabsy-model-license, y el acceso está restringido: es necesario aceptar condiciones en la plataforma antes de descargarlo. La relevancia de esta ficha radica en que combina tres tendencias simultáneas del ecosistema open source: arquitecturas MoE eficientes, formatos de cuantización de muy baja precisión pensados para Blackwell y modelos multimodales con razonamiento y tool calling.

El pipeline declarado es image-text-to-text, lo que indica capacidades de visión además de generación de texto. Los tags incluyen reasoning, tool-calling, long-context y moe, además de en y multilingual como idiomas. El repositorio ocupa 46,9 GB y el recuento real de parámetros en safetensors es de 56.823.261.843, un dato que no coincide con la nomenclatura comercial "35B-A3B" del nombre: conviene tratar esa cifra como la referencia empírica del checkpoint publicado.

La información disponible es escasa y proviene casi exclusivamente de los metadatos de Hugging Face. No se han publicado resultados de benchmarks, detalles del dataset de entrenamiento ni documentación técnica adicional en la información proporcionada, por lo que muchas filas de especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tag qwen4_moe; transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del nombre; no verificado en la informacion) |
| Longitud de contexto | no disponible (tag long-context, sin cifra concreta) |
| Tipos de cuantizacion | NVFP4 (4 bits, modelopt); tag 8-bit en metadatos |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (license:other); acceso restringido (gated) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 46,9 GB |
| Modelo base | heabsy/Qwen4-35B-A3B-Uncensored |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), etiquetado como qwen4_moe, derivado de la familia Qwen4. El checkpoint es multimodal: el pipeline image-text-to-text implica un codificador visual acoplado al decodificador de lenguaje, aunque no se detalla en la información disponible ni el tipo de codificador ni cómo se fusionan las modalidades. El nombre indica 35B de parámetros totales con 3B activos por token, patrón típico de MoE con enrutamiento disperso, pero el recuento real de safetensors (56,8B) sugiere que el checkpoint incluye componentes adicionales o que la nomenclatura no refleja el total exacto.

El modelo es una cuantización NVFP4 del checkpoint heabsy/Qwen4-35B-A3B-Uncensored, que a su vez es un afinado "uncensored" del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o cualquier otra etapa de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El tag modelopt indica que la cuantización se realizó con las herramientas de optimización de NVIDIA, y el tag 8-bit en los metadatos entra en conflicto con la designación NVFP4 del nombre, un punto que conviene verificar antes de desplegar.

## Capacidades

- Generación de texto y razonamiento: el tag reasoning sugiere soporte de modo de razonamiento explícito, aunque no se detalla el mecanismo ni si emplea etiquetas think.
- Comprensión de imágenes: pipeline image-text-to-text, con capacidad de responder preguntas sobre imágenes y combinar visión y lenguaje.
- Tool calling / function calling: declarado en los tags del repositorio.
- Razonamiento multi-paso y uso como agente: el tag long-context y la orientación a tool calling lo hacen apto para flujos agénticos, sin cifras concretas de ventana.
- Multilingüe: idiomas en y multilingual declarados, sin listado exhaustivo de lenguas.
- Variante sin censura: el sufijo Uncensored indica un afinado que reduce los rechazos del modelo base, con las implicaciones éticas y legales que ello conlleva.
- Cuantización de 4 bits: pensada para reducir huella de memoria y acelerar inferencia en hardware compatible con NVFP4.

## Casos de uso

- Asistente multimodal de documentación técnica: el modelo puede recibir capturas de pantalla o diagramas junto con preguntas de texto y responder combinando ambas modalidades, gracias a su pipeline image-text-to-text.
- Automatización de soporte con imágenes: atención al cliente que recibe fotos de productos o errores y necesita diagnóstico guiado, aprovechando la entrada visual y el contexto largo declarado.
- Pipelines agénticos con herramientas: integración en orquestadores que requieren function calling para consultar APIs, bases de datos o sistemas internos, encadenando varios pasos de razonamiento.
- Análisis de documentos extensos: el tag long-context permite procesar contratos, informes o expedientes largos en una sola ventana, aunque la longitud exacta debe verificarse en la model card completa.
- Generación y revisión de código en entornos con restricciones de contenido: al ser un afinado sin censura, resulta útil en dominios donde los rechazos del modelo base interrumpen tareas legítimas, como seguridad ofensiva autorizada o análisis de malware.
- Investigación sobre alineación y censura: comparar el comportamiento del modelo base frente a esta variante uncensored permite estudiar cómo el afinado altera las tasas de rechazo y los sesgos residuales.
- Despliegue en hardware Blackwell: la cuantización NVFP4 está orientada a GPUs NVIDIA de última generación, lo que permite servir el modelo con menor VRAM que la versión en BF16 en entornos de inferencia de alta densidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos NVFP4 de 4 bits y un repositorio de 46,9 GB, la inferencia requiere del orden de 47 GB solo para pesos, más overhead de activaciones y caché KV; el total práctico supera los 50 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 50) por soporte nativo de NVFP4; en generaciones anteriores la cuantización puede no aprovecharse y degradar el rendimiento.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 32 GB; requiere al menos una GPU profesional de 48-80 GB o configuraciones multi-GPU.
- Opciones de despliegue: transformers con modelopt para NVFP4; vLLM y TensorRT-LLM si incorporan soporte para este formato; llama.cpp y Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored-NVFP4 | 56,8B (safetensors) | no disponible | heabsy-model-license | Restringido | Cuantizado NVFP4, multimodal |
| heabsy/Qwen4-35B-A3B-Uncensored | 35B-A3B (nominal) | no disponible | heabsy-model-license | no disponible | Modelo base sin cuantizar |
| Familia Qwen4 original | no disponible | no disponible | no disponible | no disponible | Referencia upstream |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está gated y exige aceptar condiciones en Hugging Face; no es descargable de forma anónima ni redistribuible sin cumplir la licencia heabsy-model-license.
- Licencia no estándar: heabsy-model-license no es OSI ni Creative Commons; antes de uso comercial hay que revisar el texto completo, que no está en la información disponible.
- Variante sin censura: reduce los rechazos del modelo base, lo que aumenta el riesgo de generar contenido dañino, ilegal o inexacto; requiere filtros y moderación propios en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para este checkpoint.
- Inconsistencia de metadatos: el tag 8-bit contradice la designación NVFP4 y el recuento de parámetros (56,8B) no coincide con el nombre (35B-A3B); verificar la model card completa antes de desplegar.
- Compatibilidad de hardware limitada: NVFP4 solo se aprovecha en GPUs Blackwell; en otras arquitecturas el rendimiento puede ser inferior al de una cuantización estándar de 4 bits.
- Idiomas: solo en y multilingual declarados, sin listado de lenguas ni evaluación por idioma; el rendimiento en castellano no está verificado.
- Contexto: el tag long-context no especifica la longitud real de ventana, dato crítico para planificar memoria y prompts.
- Sin benchmarks ni documentación de entrenamiento: la evaluación objetiva del modelo queda pendiente de pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
