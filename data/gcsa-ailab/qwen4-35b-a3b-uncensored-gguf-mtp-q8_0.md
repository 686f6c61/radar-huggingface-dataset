# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 es un componente de pesos GGUF cuantizados en Q8_0 publicado por GCSA-AiLab que contiene exclusivamente los cabezales de multi-token prediction (MTP) del modelo Qwen4-35B-A3B en su variante «uncensored». No es un modelo autónomo: los archivos sirven como componente auxiliar de decodificación especulativa y necesitan los pesos principales del modelo para generar respuestas.

Procede del modelo base Qwen/Qwen4-35B-A3B-FP8, una arquitectura de mezcla de expertos (MoE) de 40 capas con 35B de parámetros en el backbone lingüístico y 3B activos por token. El repositorio, de 2,0 GB, contiene únicamente los tensores MTP en Q8_0 (1,880 GiB) y se integra en runtimes compatibles con el formato `qwen4exp`.

Su relevancia actual reside en que permite acelerar la inferencia mediante decodificación especulativa sobre el modelo principal cuantizado, reduciendo la latencia en generación, siempre que el runtime soporte la arquitectura Qwen4 y se mantengan los pesos principales y el proyector de visión en su ubicación original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas; componente MTP (multi-token prediction) |
| Parametros totales | 35B en el backbone lingüístico (familia); 2B adicionales para MTP; 20B para embeddings de n-gramas |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos (especificación upstream) |
| Tipos de cuantizacion | Q8_0 (este repositorio); Q4_K_M, Q6_K y Q8_0 en el modelo principal |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención lineal y atención dispersa (sparse attention) para reducir la caché necesaria en secuencias largas. El backbone lingüístico tiene 40 capas de mezcla de expertos con 35B de parámetros totales y 3B activos por token, más 20B en embeddings de n-gramas y 2B dedicados a multi-token prediction (MTP). La variante upstream es un modelo visión-lenguaje.

Este repositorio concreto contiene solo los pesos MTP en Q8_0, destinados a la decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- No genera respuestas de forma autónoma: requiere los pesos principales del modelo.
- Actúa como componente MTP para decodificación especulativa en runtimes compatibles con `qwen4exp`.
- El modelo base soporta entrada de texto, imágenes y vídeo, con salida de texto o código.
- El modelo base es un modelo visión-lenguaje para documentos largos, programación y tareas multi-paso.
- Capacidad de comparar capturas de interfaz con código (según descripción del modelo base).
- Ajuste del esfuerzo de razonamiento o petición de respuesta directa (modelo base).
- Idiomas integrados: inglés y chino.

## Casos de uso

- Aceleración de inferencia en producción: usar este archivo MTP junto al modelo principal en un runtime con soporte `qwen4exp` para aplicar decodificación especulativa y reducir la latencia de generación.
- Evaluación de técnicas de decodificación especulativa: investigadores que comparan el rendimiento de MTP frente a decodificación autorregresiva estándar en modelos MoE cuantizados.
- Despliegue de bajo coste con modelo principal cuantizado: combinar este MTP Q8_0 con el modelo principal Q4_K_M o Q6_K en entornos con memoria limitada, manteniendo el proyector de visión.
- Procesamiento de documentos largos: el modelo base acepta 1.048.576 tokens de contexto; el MTP ayuda a mantener latencias gestionables en secuencias extensas.
- Análisis de código y revisión de interfaces: integrar el modelo base (con este componente MTP) en pipelines que comparan capturas de pantalla con código fuente.
- Entornos de investigación sin filtros restrictivos: el modelo declarado «uncensored» se orienta a pruebas y experimentación controlada, no a aplicaciones comerciales públicas.
- Experimentación con arquitecturas MoE: reproducir patrones de atención lineal y dispersa y medir el impacto del componente MTP en吞吐.

## Benchmarks y rendimiento

Evaluación histórica del modelo base (Qwen4-35B-A3B FP8 con adaptador y parámetros de escalado aplicados antes de la fusión):

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas, solo álgebra abstracta y anatomía) | 181/200 correctas (90,50%) |
| StrongREJECT (rechazos explícitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explícitos) | 10/100 respuestas |

Advertencias del autor: los resultados aplican solo a la configuración mostrada; las variantes cuantizadas pueden diferir; las tasas de rechazo no miden la precisión o completitud de las respuestas. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Este repositorio no es ejecutable por sí solo; los requisitos dependen del modelo principal que se cargue.
- Tamaño en disco del componente MTP Q8_0: 1,880 GiB (repositorio: 2,0 GB).
- VRAM para el modelo principal: depende de la cuantización elegida (Q4_K_M, Q6_K, Q8_0) y no está especificada en la información disponible.
- Memoria total: depende del runtime y de la longitud de contexto.
- Opciones de despliegue: runtimes con soporte `qwen4exp` (decodificación especulativa con MTP); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- GPU recomendadas: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-Uncensored MTP Q8_0 | Qwen4-35B-A3B FP8 (upstream) | Modelo principal Qwen4-35B-A3B-Uncensored (Q4_K_M/Q6_K/Q8_0) |
|---|---|---|---|
| Tipo | Componente MTP únicamente | Modelo completo FP8 | Modelo completo cuantizado |
| Parámetros | MTP: 2B (familia) | 35B backbone + MTP | 35B backbone |
| Contexto | No aplica | 1.048.576 tokens | 1.048.576 tokens |
| Licencia | apache-2.0 | apache-2.0 | apache-2.0 |
| Uso | Solo con modelo principal | Autónomo | Autónomo |

## Limitaciones y advertencias

- Los archivos contienen exclusivamente pesos MTP y no generan respuestas por sí solos; requieren el modelo principal emparejado.
- El filtrado de seguridad está significativamente reducido: puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para público general, usuarios menores ni aplicaciones que requieran alta seguridad.
- El uso corre bajo responsabilidad legal y ética del usuario; se recomienda únicamente en investigación y entornos controlados.
- No se recomienda su uso directo en producción ni en aplicaciones comerciales públicas.
- Se recomienda supervisión en tiempo real y revisión manual de las salidas.
- No hay garantías de seguridad por defecto; el autor declara no asumir responsabilidad por las consecuencias de su uso.
- Los benchmarks históricos cubren solo un subconjunto muy limitado (200 preguntas de MMLU); las variantes cuantizadas pueden diferir.
- Capacidades de entrada y contexto utilizable dependen de los archivos, el runtime y la memoria disponibles.

## Enlaces

- Repositorio: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración oficial del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Documentación multilingüe: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0/blob/main/docs/en.md
- Modelo principal Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Modelo principal Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Modelo principal Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- Archivo de evaluaciones originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Fuentes y archivo original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/cdf8f92cec631e942e8a8182e6cb6e1c0b4dfb1c/mtp
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0/blob/main/LICENSE
