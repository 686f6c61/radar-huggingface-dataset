# Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF

## Resumen

AETHOS Cerberus-4B Oracle v3.3 es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2B) distribuido en formato GGUF cuantizado a Q8_0 por Luminia Privacy Labs, un laboratorio centrado en privacidad y ciberseguridad. El modelo está diseñado como un componente auxiliar ("sidecar") de la arquitectura propietaria AETHOS Bicameral Brain-Mimicry, donde actúa como un "órgano neuroendocrino y de curiosidad epistémica" que monitoriza trazas de herramientas de un modelo principal y emite señales compactas para detectar lagunas de conocimiento, romper bucles de razonamiento repetitivos y guiar hacia un análisis de causa raíz más profundo.

El modelo se presenta como un componente de baja latencia pensado para ejecutarse localmente junto a modelos estrategas de mayor tamaño (como Shogun-20B-Apex o Cerberus-35B), con un enfoque declarado en ciberseguridad, triaje JSON estricto y enrutamiento rápido. Su relevancia actual radica en la propuesta de separar el razonamiento estratégico de la monitorización epistémica en arquitecturas multiagente, aunque la información pública disponible sobre el modelo es muy limitada y no se han publicado resultados de benchmarks independientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante concreta); pesos con "Null-Space Orthogonal Cortex-Oracle" según el autor |
| Parámetros totales | 4.205.751.296 (≈4,2B) |
| Parámetros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `-c 16384` |
| Tipos de cuantización | Q8_0 (distribución principal); no se indica disponibilidad de otras cuantizaciones |
| Idiomas soportados | Inglés (en), neerlandés (nl), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La model card describe un entrenamiento en precisión 16-bit BF16 con pesos denominados "Null-Space Orthogonal Cortex-Oracle", con métricas declaradas de `erank/r = 0.78` y `orth_leak < 5e-8`, junto con una calibración estricta de triaje JSON y enrutamiento rápido sub-segundo. No se especifica la arquitectura base del transformer (número de capas, dimensiones de atención, tipo de atención) ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacada por el autor es su papel dentro de la pila AETHOS: el modelo emite señales estructuradas como `[PALAMEDES_CURIOSITY_IMPULSE]`, `[EPISTEMIC-GAP]` y señales de homeostasis, diseñadas para operar como pulsos compactos que no inflan el contexto del modelo principal. No hay documentación pública sobre la metodología de evaluación ni sobre cómo se calibraron estas señales.

## Capacidades

- Generación de texto conversacional en inglés, neerlandés y francés.
- Monitorización de trazas multi-paso de herramientas y emisión de señales de curiosidad epistémica y lagunas de conocimiento.
- Detección de casos límite no explorados (archivos, endpoints) en flujos de análisis.
- Ruptura de bucles de razonamiento repetitivos mediante señales de homeostasis.
- Triaje JSON estricto y enrutamiento rápido (sub-segundo según el autor).
- Integración como componente auxiliar de modelos estrategas de mayor tamaño en arquitecturas multiagente.
- Enfoque declarado en ciberseguridad.
- Soporte de tool calling: no se detalla explícitamente en la información disponible.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Triaje de alertas de seguridad: el modelo puede recibir trazas de herramientas de análisis y emitir señales JSON compactas que prioricen endpoints o archivos sospechosos, aprovechando su calibración declarada en triaje JSON estricto.
- Monitor auxiliar en pipelines de agentes: ejecutándose en paralelo a un modelo estratega (por ejemplo, Shogun-20B-Apex), detecta lagunas epistémicas y sugiere rutas de investigación adicionales sin consumir contexto del modelo principal.
- Detección de bucles en razonamiento multi-paso: sus señales de homeostasis permiten interrumpir ciclos repetitivos en agentes que analizan logs o código, un problema común en tareas de depuración largas.
- Asistente local de privacidad en equipos de borde: con 4,48 GB en Q8_0 y ejecución en GPU de 6 GB (RTX 3060 Laptop según el autor), es adecuado para entornos donde los datos no pueden salir del dispositivo.
- Enrutamiento rápido de consultas: su latencia sub-segundo declarada lo hace apto para clasificar o dirigir peticiones hacia modelos mayores en una arquitectura bicameral.
- Análisis de causa raíz asistido: combinado con un modelo estratega, puede señalar hipótesis no consideradas durante investigaciones de incidentes, actuando como una segunda opinión estructurada.
- Soporte multilingüe en entornos europeos: cubre inglés, neerlandés y francés, útil para equipos de seguridad en Bélgica, Países Bajos o Francia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,48 GB para la cuantización Q8_0 distribuida.
- GPU recomendadas: el autor indica que cabe en cualquier GPU de 6 GB, con un ejemplo de más de 100 tok/s en una RTX 3060 Laptop GPU.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 6 GB o superiores (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: `llama-server` (llama.cpp) con los parámetros `-ngl 99 -c 16384 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`; también es compatible con endpoints según los tags del Hub. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: más de 100 tok/s declarados en RTX 3060 Laptop GPU con Q8_0; latencia de enrutamiento sub-segundo según el autor. No hay mediciones independientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~4B en GGUF:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AETHOS Cerberus-4B Oracle v3.3 | ≈4,2B | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de ~4B (p. ej., familias Qwen, Llama, Phi) | ≈3-4B | No disponible en esta ficha | Variable | GGUF en Hugging Face |

La comparativa de rendimiento no está disponible porque el modelo no publica resultados de benchmarks.

## Limitaciones y advertencias

- No se han publicado benchmarks independientes; las afirmaciones de rendimiento (más de 100 tok/s, enrutamiento sub-segundo) provienen únicamente del autor.
- El modelo está diseñado como componente auxiliar de una arquitectura propietaria (AETHOS); su uso aislado como modelo de propósito general no está documentado.
- Cobertura lingüística limitada a inglés, neerlandés y francés; no hay soporte declarado de español.
- No se especifica la longitud de contexto máxima real; el ejemplo de configuración usa 16.384 tokens, pero no se confirma como límite oficial.
- Riesgo de alucinación no evaluado públicamente; las señales estructuradas que emite podrían ser incorrectas sin validación externa.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la arquitectura y las señales propietarias asociadas pueden tener restricciones adicionales no documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- La fecha de creación (2026-12-19) y la escasa documentación sugieren un modelo reciente y poco probado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- Modelo insignia relacionado: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo relacionado: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF
- SDK de Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Arnés de evaluación: https://github.com/luminiaproductions-ai/aethos-eval-harness
- Sitio del autor: https://luminiaproductions.com
