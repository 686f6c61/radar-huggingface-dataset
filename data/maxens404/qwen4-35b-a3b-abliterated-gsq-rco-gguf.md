# Maxens404/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantización GGUF publicada por el usuario Maxens404 a partir del modelo ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, que a su vez deriva de la familia Qwen4 de Alibaba (variante MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, segun la nomenclatura A3B). El repositorio aplica una modificación de tipo "abliterated", es decir, una intervención sobre las direcciones de rechazo del modelo para reducir las negativas a responder, junto con un formato de cuantización mixta GSQ-RCO y una técnica de trasplante de tensores ("tensor-transplant").

El modelo resuelve el problema de ejecutar un MoE grande en hardware con VRAM limitada mediante cuantizaciones agresivas (se mencionan IQ3_S, IQ3_XXS e IQ2_S) en formato GGUF compatible con llama.cpp. Es relevante ahora porque ofrece una alternativa sin censura de una arquitectura MoE reciente, con licencia Apache-2.0 y pesos ya empaquetados para inferencia local, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no incluye documentación técnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con MTP (multi-token prediction) segun tags; detalles no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (segun nombre del modelo, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones mixtas IQ3_S, IQ3_XXS e IQ2_S (GSQ-RCO, mixed-precision); otros niveles no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo transformer, con predicción multi-token (MTP) segun las etiquetas del repositorio. La variante "abliterated" indica que se ha aplicado una técnica de extracción de dirección de rechazo, un procedimiento de modificación de pesos que busca suprimir la tendencia del modelo a negarse a responder ciertas peticiones. Adicionalmente, se emplea una técnica denominada "tensor-transplant" y una cuantización mixta GSQ-RCO, aunque la model card no describe el procedimiento en detalle.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación concreta del formato GSQ-RCO más allá de su nombre y de la lista de cuantizaciones (IQ3_S, IQ3_XXS, IQ2_S).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y soporte de mezcla de expertos con activación selectiva (aprox. 3B parámetros activos por token).
- Predicción multi-token (MTP) como característica declarada en los tags.
- Modelo "uncensored": reduce el rechazo a peticiones sensibles mediante la técnica abliterated.
- Soporte de tool calling y function calling: no disponible (no se menciona en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos de consumo: al ser un MoE con ~3B parámetros activos y cuantizaciones de 2 a 3 bits, puede ejecutarse en GPU con VRAM moderada mediante llama.cpp, útil para prototipos sin conexión.
- Evaluación de seguridad y robustez de modelos: la variante abliterated permite estudiar cómo cambia el comportamiento ante peticiones sensibles, con fines de investigación.
- Generación de texto en inglés y chino: útil para aplicaciones bilingües que requieran un modelo ligero para tareas de redacción o resumen.
- Servicios de chat con restricciones mínimas de contenido, en contextos donde el operador asume la responsabilidad del filtrado externo.
- Experimentación con cuantización mixta GSQ-RCO: permite comparar calidad y rendimiento de distintas combinaciones de IQ2/IQ3 con llama.cpp.
- Prototipado de pipelines de generación con MTP si el backend lo soporta, buscando mejorar el throughput en decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,5 GB en total, lo que sugiere que incluye varios archivos de cuantización. Con IQ3_S de un MoE de 35B, el peso ronda los 15-18 GB; con IQ2_S, alrededor de 10-12 GB; la cifra exacta no está disponible.
- GPU recomendadas: no disponible en la información. Por tamaño, una GPU de 16-24 GB de VRAM (RTX 4090, A6000) sería suficiente para las cuantizaciones de 3 bits; GPU de datacenter (A100, H100) para mayor contexto y throughput.
- Cabida en GPU de consumo: probablemente sí con IQ2_S/IQ3_XXS en GPUs de 12-16 GB, aunque no hay datos confirmados.
- Opciones de despliegue: llama.cpp (compatible con GGUF y con las cuantizaciones IQ); vLLM, Ollama y TGI no se mencionan en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. Los modelos comparables de la misma familia (ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF, SC117/Qwen4-35B-A3B-abliterated-UD-GGUF) aparecen enlazados en la model card pero no se aportan datos comparativos de parámetros, contexto, rendimiento o disponibilidad más allá de la licencia Apache-2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: inherente a modelos de lenguaje; la cuantización agresiva a 2-3 bits puede degradar la calidad de forma notable.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; no hay datos de la ventana de contexto.
- Licencia Apache-2.0 permite uso comercial, pero la modificación abliterated puede eliminar salvaguardas de seguridad y trasladar toda la responsabilidad al operador.
- El modelo está "uncensored", por lo que puede producir contenido sensible sin rechazarlo: requiere filtrado externo en producción.
- El repositorio tiene 0 descargas y 0 likes, y carece de documentación técnica detallada, lo que reduce la fiabilidad de los datos.
- El tamaño del repo (46,5 GB) sugiere múltiples archivos; se debe verificar qué cuantización corresponde a cada archivo antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maxens404/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante abliterated de referencia (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
