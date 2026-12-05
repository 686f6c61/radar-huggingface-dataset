# Lucas822/reax-g2-w3kw8

## Resumen

Reax G2 W3KW8 es un modelo de lenguaje publicado en Hugging Face por el usuario Lucas822 bajo licencia Apache 2.0. El repositorio contiene pesos en formato safetensors con un total de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio-grande, comparable en orden de magnitud a familias como Gemma 2 27B o Qwen2.5 32B. La etiqueta `gemma4` sugiere que el modelo deriva de la arquitectura Gemma, aunque no se dispone de documentación oficial que lo confirme.

El modelo se distribuye con acceso restringido (gated), lo que obliga a aceptar condiciones adicionales en Hugging Face antes de poder descargar los pesos. El repositorio ocupa 62,6 GB, coherente con pesos en precisión bf16/fp16 para ~31B parámetros. En el momento de la consulta el modelo acumula 2 descargas y 0 likes, lo que indica que se trata de una publicación muy reciente y sin validación comunitaria significativa.

La información pública disponible es muy limitada: no hay model card descriptiva, pipeline declarado, idiomas soportados ni resultados de benchmarks. Cualquier evaluación de sus capacidades debe tratarse como preliminar hasta que exista documentación o validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `gemma4` sugiere base Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se confirman pesos safetensors; no hay GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna más allá de la etiqueta `gemma4` incluida en el repositorio, que apunta a una posible derivación o inspiración en la familia Gemma de Google. El recuento real de parámetros (31,27 B) no coincide exactamente con ningún tamaño canónico conocido de Gemma, por lo que podría tratarse de un fine-tuning, una mezcla de expertos densificada, un modelo destilado o una arquitectura propia del autor. No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, ni innovaciones técnicas (atención lineal, decodificación especulativa, etc.).

Tampoco se documenta si el modelo ha sido sometido a ajuste por instrucciones, alineamiento o entrenamiento multimodal. La ausencia de model card impide verificar la procedencia de los pesos base y las condiciones reales de entrenamiento.

## Capacidades

- Generación de texto: capacidad esperable por el tamaño (31 B) y el formato de pesos, pero no verificada documentalmente.
- Razonamiento y matemáticas: no disponible; sin benchmarks publicados.
- Generación de código: no disponible; sin evidencia de entrenamiento específico.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Instrucción por chat: no disponible; no se declara plantilla de chat ni pipeline `text-generation`.

## Casos de uso

Dada la ausencia de documentación, los casos de uso son hipotéticos y deben validarse empíricamente antes de llevarlos a producción:

- Experimentación e investigación: servir como base para fine-tuning o evaluación comparativa frente a modelos de ~30 B, aprovechando la licencia Apache 2.0 y el formato safetensors estándar.
- Generación de texto largo en dominio general: si el modelo conserva la ventana de contexto de su base Gemma, podría emplearse en resumen de documentos y redacción asistida, previa verificación de la longitud de contexto real.
- Prototipado de asistentes conversacionales: desplegable con vLLM o TGI si se confirma compatibilidad de arquitectura; requiere probar primero la plantilla de chat.
- Destilación o generación de datos sintéticos: un modelo de 31 B puede actuar como generador de datos para entrenar modelos más pequeños, siempre que la calidad de salida se valide.
- Fine-tuning vertical: ajuste supervisado sobre dominios concretos (legal, sanitario, técnico) partiendo de los pesos publicados.
- Evaluación de seguridad y sesgos: al ser un modelo sin alineamiento documentado, resulta útil como caso de estudio en auditorías de sesgo y alucinación.

En ningún caso se recomienda su uso en producción crítica sin una evaluación previa propia, dada la falta de benchmarks y de model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~62,6 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se necesitan 2×A100 80 GB, 2×H100 80 GB o una H200 141 GB para ejecución cómoda con contexto largo.
- Cuantización a 8 bits (int8/FP8): ~31-33 GB de pesos; viable en una A100 40 GB o L40S 48 GB con margen limitado.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): ~16-18 GB; cabe en una RTX 4090 24 GB o RTX 5090, siempre que se generen las cuantizaciones (no publicadas en el repo).
- Consumer GPU: no cabe en bf16 en ninguna GPU de consumo actual; en 4 bits podría ejecutarse en 24 GB con llama.cpp o vLLM, pero requiere conversión propia.
- Opciones de despliegue: vLLM, TGI, SGLang o llama.cpp (este último solo tras convertir a GGUF). No hay cuantizaciones oficiales ni Ollama publicado.
- Latencia y throughput: no disponibles; dependen de la arquitectura real y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Reax G2 W3KW8 | ~31,3 B | No disponible | Apache 2.0 | Gated, 2 descargas | Sin model card ni benchmarks |
| Gemma 2 27B (Google) | 27 B | 8K | Gemma license | Abierto, ampliamente validado | Benchmarks públicos, ecosistema maduro |
| Qwen2.5 32B (Alibaba) | 32,5 B | 128K | Apache 2.0 | Abierto | Multilingüe, tool calling, benchmarks públicos |
| Mistral Small 24B | 24 B | 128K | Apache 2.0 | Abierto | Buen equilibrio tamaño/rendimiento |

La comparación es estructural: el modelo de Lucas822 carece de la documentación y validación comunitaria de las alternativas citadas, por lo que la elección entre ellos dependerá de la verificación empírica que haga el usuario.

## Limitaciones y advertencias

- Ausencia total de model card: no se declaran datos de entrenamiento, idiomas, contexto ni alineamiento; el comportamiento real es desconocido.
- Riesgo elevado de alucinación no caracterizado: sin benchmarks ni evaluaciones de verdad, no puede estimarse su fiabilidad factual.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible anticipar sesgos de género, etnia, idioma o dominio.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; conviene revisar si esas condiciones añaden restricciones más allá de la licencia Apache 2.0.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la procedencia de los pesos base; si deriva de Gemma, podrían existir obligaciones adicionales de la licencia original de Google no reflejadas en el repo.
- Sin cuantizaciones oficiales ni integración en frameworks populares: el usuario debe generar sus propios GGUF/GPTQ y validar compatibilidad con vLLM/TGI.
- Publicación muy reciente (diciembre de 2026) y sin validación comunitaria (0 likes, 2 descargas): tratar cualquier uso como experimental.
- No se declara pipeline `text-generation`: podría no ser un modelo de chat listo para usar y requerir ajuste previo.

## Enlaces

- Hugging Face: https://huggingface.co/Lucas822/reax-g2-w3kw8
- Perfil del autor: https://huggingface.co/Lucas822
- No se han encontrado papers, blogs, repos ni demos adicionales en la información disponible.
