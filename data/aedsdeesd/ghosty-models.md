# aedsdeesd/ghosty-models

## Resumen

ghosty-models es un repositorio de modelos derivados de la familia Qwen3, publicados por el usuario aedsdeesd y atribuidos en la model card a Yehor Lisovets. Se trata de tres variantes afinadas a partir de Qwen3-1.7B, Qwen3-4B y Qwen3-8B (todas con licencia Apache 2.0), convertidas al formato Core ML para su ejecución en dispositivo (on-device) en la aplicación de iPhone «ghosty», dirigida a iOS 18 o superior. Las variantes se denominan ghosty81 (base Qwen3-1.7B), ghosty81pro (base Qwen3-4B) y ghosty81max (base Qwen3-8B), y el repositorio conserva además ficheros antiguos ghosty8 y ghosty8pro para compilaciones anteriores de la app.

El interés de esta publicación es de ingeniería de despliegue más que de investigación: demuestra un pipeline completo de ajuste fino y conversión a Core ML con pesos de 4 bits y caché KV con estado (stateful KV cache), lo que permite inferencia local en hardware Apple sin depender de la nube. El repositorio ocupa 11,1 GB, coherente con tres modelos cuantizados a 4 bits más los artefactos de conversión.

La información pública es muy escasa: no hay pipeline declarado, no se especifican idiomas, no hay resultados de benchmarks ni detalles sobre el dataset de ajuste fino. Cualquier evaluación de calidad debe hacerse por prueba directa sobre el dispositivo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3), convertida a Core ML con caché KV con estado |
| Parametros totales | Tres variantes: 1,7B (ghosty81), 4B (ghosty81pro) y 8B (ghosty81max) |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible (depende de la configuración de Qwen3 base y de la implementación Core ML) |
| Tipos de cuantizacion | Pesos de 4 bits (indicado en la model card); no se detallan otros formatos |
| Idiomas soportados | No disponible (los Qwen3 base son multilingües, pero el ajuste fino puede haber reducido la cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes .mlpackage/.mlmodelc); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

Los modelos base son Qwen3 en configuración densa (1,7B, 4B y 8B), una familia de transformers decoder-only con atención completa y modo de razonamiento opcional. Sobre esa base, el autor indica un ajuste fino propio y una conversión a Core ML con pesos de 4 bits y caché KV con estado, lo que evita recalcular el contexto en cada token generado y reduce el coste de memoria en dispositivo. La model card no detalla el número de tokens de ajuste, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO.

Tampoco se documentan innovaciones adicionales (decodificación especulativa, atención lineal, etc.) más allá del propio pipeline de cuantización y conversión. El repositorio mantiene artefactos de versiones anteriores (ghosty8, ghosty8pro) para compatibilidad con builds antiguos de la app, lo que sugiere iteraciones sucesivas del proceso de conversión.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen3.
- Razonamiento y matemáticas básicas, con posible modo de razonamiento (etiquetas think) según la configuración del modelo base.
- Generación de código, limitada por el tamaño de las variantes pequeñas (1,7B y 4B).
- Ejecución totalmente local en iPhone (iOS 18+), sin conexión a red.
- Inferencia con caché KV con estado, lo que mejora la latencia en generación token a token.
- Soporte de tool calling y agentes: no confirmado en la información disponible; depende de si el ajuste fino preservó estas capacidades de Qwen3.
- Capacidades multilingües: no confirmadas tras el ajuste fino.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional offline en iPhone: las tres variantes caben en memoria de dispositivo gracias a los pesos de 4 bits, y la caché KV con estado permite mantener conversaciones multi-turno sin recalcular el contexto completo.
- Autocompletado y redacción en apps de notas: ghosty81 (1,7B) ofrece la latencia más baja para sugerencias en tiempo real mientras el usuario escribe.
- Resumen de textos locales: ghosty81pro (4B) puede procesar correos o artículos dentro de la app sin enviar datos a servidores externos, lo que simplifica el cumplimiento de privacidad.
- Chat de soporte integrado en la app: ghosty81max (8B) es la variante con mayor capacidad de razonamiento para flujos de atención al cliente embebidos, a costa de mayor consumo de memoria y menor velocidad.
- Generación de código asistida en movilidad: las variantes 4B y 8B pueden sugerir fragmentos de código en un editor iOS, aunque con menor fiabilidad que modelos mayores.
- Prototipado de funciones de IA on-device: el repositorio sirve como referencia para equipos que quieran replicar el pipeline de ajuste fino y conversión a Core ML con cuantización a 4 bits.
- Privacidad por diseño en aplicaciones sensibles: al ejecutarse íntegramente en el dispositivo, es adecuado para casos donde no se permite el envío de datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma oficial; con pesos de 4 bits, las variantes de 1,7B, 4B y 8B requieren aproximadamente 1, 2,5 y 5 GB de memoria respectivamente, más el coste de la caché KV y del runtime Core ML.
- Hardware objetivo: iPhone con iOS 18 o superior; la viabilidad de cada variante depende de la RAM del dispositivo (las variantes 8B son exigentes para modelos de iPhone con 6-8 GB de RAM).
- GPU de escritorio: no aplicable; el formato Core ML está pensado para Apple Silicon y Neural Engine, no para A100/H100 ni RTX.
- Cabe en GPU de consumo: no en el sentido habitual; requiere hardware Apple.
- Opciones de despliegue: Core ML (Core ML Tools, Xcode), ejecución en app iOS; no se publican pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghosty81 / 81pro / 81max | 1,7B / 4B / 8B | No disponible | Core ML 4 bits | Apache 2.0 | Hugging Face (repo del autor) |
| Qwen3-1.7B / 4B / 8B (originales) | 1,7B / 4B / 8B | No disponible en esta ficha | safetensors, GGUF (comunidad) | Apache 2.0 | Hugging Face (Qwen) |
| Gemma 3 (1B/4B) | 1B / 4B | No disponible en esta ficha | safetensors, GGUF | Gemma Terms | Hugging Face (Google) |
| Llama 3.2 (1B/3B) | 1B / 3B | No disponible en esta ficha | safetensors, GGUF | Llama Community License | Hugging Face (Meta) |

La comparación relevante es contra los Qwen3 originales: ghosty añade el pipeline de conversión a Core ML y la cuantización a 4 bits, pero no documenta métricas de degradación por cuantización ni comparativas de calidad frente a la base.

## Limitaciones y advertencias

- Información muy escasa: sin dataset de ajuste fino, sin benchmarks y sin idiomas declarados, la calidad real solo puede evaluarse empíricamente.
- Riesgo de alucinación inherente a modelos de 1,7B-8B, especialmente en las variantes pequeñas.
- La cuantización a 4 bits puede degradar el razonamiento y la fidelidad en tareas complejas; no se documenta el impacto.
- El ajuste fino puede haber reducido capacidades del modelo base (multilingüismo, tool calling, modo de razonamiento).
- Restricción de plataforma: solo ejecutable vía Core ML en hardware Apple; no hay pesos portables a otros runtimes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la cadena de atribución (Qwen3 base y ajuste de Yehor Lisovets).
- Repositorio con pocas descargas (49) y sin likes: sin validación comunitaria ni mantenimiento garantizado.
- Los ficheros antiguos (ghosty8, ghosty8pro) se conservan solo por compatibilidad y no deberían usarse en nuevos desarrollos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aedsdeesd/ghosty-models
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Core ML Tools (Apple): https://github.com/apple/coremltools
