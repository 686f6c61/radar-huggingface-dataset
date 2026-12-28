# alder-ai/Gemma-4-26B-A4B-Alder-GGUF

## Resumen
El repositorio `alder-ai/Gemma-4-26B-A4B-Alder-GGUF` contiene una cuantización en formato GGUF publicada por el usuario alder-ai el 26 de diciembre de 2026, presumiblemente derivada de un modelo Gemma 4 de arquitectura MoE con 26B de parámetros totales y 4B activos según su propio nombre. Se trata, por tanto, de un artefacto de distribución (pesos cuantizados), no de una ficha técnica original del modelo base: la model card no proporciona datos sobre arquitectura, entrenamiento, licencia ni idiomas. El repositorio ocupa 29,2 GB y los metadatos del Hub indican un total de parámetros de pesos completos de 9.402.790.174, cifra que no coincide con los 26B sugeridos por el nombre, por lo que el tamaño real debe verificarse antes de usarlo. Su relevancia es limitada dada la escasez de información pública, el bajo número de descargas (67) y la ausencia de documentación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere Gemma 4 MoE; no confirmado) |
| Parametros totales | no disponible (el nombre indica 26B; metadatos del Hub: 9.402.790.174 en pesos completos) |
| Parametros activos | no disponible (el nombre indica 4B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; tags incluyen `imatrix`, lo que sugiere cuantización con matriz de importancia) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento
No hay información en el repositorio sobre la arquitectura del modelo base, el dataset de entrenamiento, el número de tokens utilizados ni sobre posibles etapas de RLHF, DPO u otros ajustes. El nombre del repositorio sugiere una arquitectura de mezcla de expertos (MoE) con 26B de parámetros totales y 4B activos, coherente con la nomenclatura habitual de la familia Gemma, pero no existe confirmación oficial en la información disponible. El tag `imatrix` apunta a una cuantización basada en matriz de importancia, técnica común para preservar calidad al comprimir pesos en GGUF.

No se puede verificar ningún detalle adicional de entrenamiento o innovación técnica (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de texto conversacional (tag `conversational`).
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`), lo que permitiría servirlo a través de APIs compatibles.
- No hay evidencia publicada sobre tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No hay evidencia publicada sobre capacidades multilingües, visión, audio ni matemáticas avanzadas.
- Cualquier otra capacidad debe considerarse no disponible.

## Casos de uso
- Evaluación experimental de cuantizaciones GGUF: el repositorio puede usarse para medir pérdida de calidad frente al modelo base, aunque requiere comparar con la versión original, no incluida aquí.
- Despliegue en entornos con llama.cpp o Ollama: el formato GGUF permite carga local, si bien la exhaustiva verificación de pesos está pendiente.
- Servicio local de chat conversacional: el tag `conversational` sugiere su uso como asistente de texto, siempre tras validar idioma y licencia.
- Integración en endpoints compatibles: el tag `endpoints_compatible` facilita servir el modelo mediante APIs estilo OpenAI, previa comprobación de estabilidad.
- Prototipado interno de pipelines de texto: uso acotado a entornos cerrados dada la falta de documentación de licencia.
- Reproducción de experimentos de cuantización comunitaria: útil para investigar efectos de `imatrix` sobre modelos MoE, sin garantías de réplica.
- No es recomendable su uso en producción sin validación previa de licencia, idiomas y calidad frente al modelo original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamaño del repositorio: 29,2 GB, por lo que la descarga completa requiere ese espacio en disco.
- VRAM estimada: no disponible con exactitud; un GGUF de ~29 GB sugiere necesidad de al menos 32 GB de VRAM o memoria unificada para carga completa, y menos si se descarga parcialmente a RAM.
- GPU recomendadas: no disponibles por falta de datos de rendimiento; para cargar completa serían necesarias unidades con 32 GB o más (A100 40/80 GB, H100, RTX 5090 si existe en el momento de uso), o configuraciones multi-GPU.
- GPU de consumo: con 24 GB (RTX 4090) no cabría completa según el tamaño del repo; sería necesario descargar capas a RAM o usar cuantizaciones menores, no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si se sube el GGUF), servidores compatibles con tegs `endpoints_compatible`; vLLM y TGI no soportan GGUF directamente salvo conversiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alder-ai/Gemma-4-26B-A4B-Alder-GGUF | no disponible (nombre: 26B/4B MoE; metadatos: 9,4B en pesos) | no disponible | no disponible | Hugging Face, 67 descargas | Cuantización comunitaria sin documentación |
| Gemma (familia oficial de Google) | Variable según versión | Variable | Términos de Google | Hugging Face oficial | No se dispone de datos específicos de Gemma 4 en esta ficha |
| Otros modelos MoE similares | No disponible | No disponible | No disponible | No disponible | Sin datos verificables en la búsqueda |

No se dispone de comparativas verificables con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- Ausencia total de model card: no hay especificación de arquitectura, licencia, idiomas, contexto ni entrenamiento.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial.
- La discrepancia entre el nombre (26B/4B) y los parámetros de pesos completos reportados (9,4B) exige verificación previa.
- No hay benchmarks ni validaciones de calidad publicadas; el riesgo de alucinaciones y errores no puede cuantificarse.
- Al ser una cuantización comunitaria GGUF, puede haber pérdida de calidad frente al modelo base original.
- El número de descargas (67) y la falta de likes limitan la evidencia de uso real.
- El tag `imatrix` sugiere una cuantización avanzada, pero no hay confirmación de método ni comparativas de calibración.
- No se debe asumir soporte multilingüe ni de herramientas sin pruebas propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/alder-ai/Gemma-4-26B-A4B-Alder-GGUF
- Los resultados de búsqueda web solo devolvieron páginas sobre la empresa Alder (recambios de camión, societe.com, Wikipedia, Luminaire Alder), no relacionadas con el modelo. No se dispone de otros enlaces técnicos relevantes.
