# ajensenwaud/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw

## Resumen

Muse Glimmer 1.5 30B DFlash-2 drafter (EXL3 4.0 bpw) es un modelo auxiliar de decodificación especulativa publicado por el usuario ajensenwaud en Hugging Face, derivado del drafter DFlash-2 de Meta para Muse Glimmer 1.5 30B. No es un modelo generativo completo: es un "drafter" pequeño que propone 16 tokens de golpe para que el modelo principal (Muse Glimmer 1.5 30B) los verifique, acelerando la decodificación sin alterar la salida.

Esta versión concreta está cuantizada a EXL3 con 4.0 bits por peso mediante exllamav3 v1.7.4, reduciendo el tamaño del repositorio a 1.55 GB frente a los 5.54 GB del drafter en BF16. La arquitectura base pertenece a la familia Qwen3 (según los tags del Hub) y el modelo se distribuye bajo licencia Apache 2.0, la misma que el modelo fuente.

Su relevancia radica en que permite acelerar la inferencia de Muse Glimmer 1.5 30B en hardware modesto: según la model card, el tiempo de borrador de 16 tokens baja de 27.2 ms (BF16) a 11.3 ms (EXL3 4.0 bpw), alcanzando una mediana de 34.9 tokens por segundo en un DGX Spark con ventana de contexto de 1M y decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del Hub); drafter de decodificación especulativa DFlash-2 |
| Parametros totales | 772.871.680 (metadatos del Hub para los pesos del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el drafter opera dentro de la ventana del modelo principal, probado con 1M) |
| Tipos de cuantizacion | EXL3 4.0 bits por peso (codebook `mul1`); proyecciones de atención, MLP y convolución en EXL3, resto en 16 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (sujeta a la política de uso de Meta) |
| Formato de pesos | safetensors (EXL3, requiere exllamav3) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en la técnica DFlash-2 de Meta. Su función es proponer bloques de 16 tokens candidatos que el modelo principal Muse Glimmer 1.5 30B verifica en paralelo, de modo que la salida final es idéntica token a token a la decodificación sin drafter, pero con menor latencia por token generado. La arquitectura subyacente corresponde a la familia Qwen3 según los metadatos del Hub, aunque la model card no detalla capas, dimensiones ni configuración interna.

La única modificación respecto al drafter original es la cuantización: se aplicó exllamav3 v1.7.4 (commit `01194eba`) a 4.0 bits por peso con codebook `mul1`, manteniendo en 16 bits todo lo que no son proyecciones de atención, MLP y convolución. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), ya que el repositorio es una cuantización del modelo fuente `meta-models/Muse-Glimmer-1.5-30B-assistant` en la revisión `f8417c127ef82fd30337acd210ea2a89c9f9f65c`.

## Capacidades

- Decodificación especulativa: propone 16 tokens por paso para verificación por el modelo principal Muse Glimmer 1.5 30B.
- Aceleración de inferencia sin pérdida de calidad: las respuestas generadas son idénticas token a token a las obtenidas sin drafter.
- Compatibilidad con exllamav3 para despliegue cuantizado en EXL3.
- No es un modelo autónomo: no genera respuestas por sí mismo, no soporta tool calling, agentes, visión, audio ni capacidades multilingües propias; todas esas capacidades residen en el modelo principal.
- No se documenta modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Aceleración de servidores de inferencia con Muse Glimmer 1.5 30B: integrar este drafter en el pipeline de exllamav3 para reducir la latencia por token en producción, aprovechando que la salida no cambia respecto a la decodificación estándar.
- Despliegue en hardware de gama workstation (por ejemplo, DGX Spark): con 1.55 GB de pesos, el drafter cabe junto al modelo principal cuantizado a 3.0 bpw y permite alcanzar una mediana de 34.9 tokens por segundo en prompts de chat, código y agentes.
- Aplicaciones de chat interactivo con contexto largo: al operar con ventana de 1M tokens en las pruebas del autor, el drafter mantiene la velocidad de decodificación en conversaciones extensas donde la latencia es crítica.
- Generación de código asistida en IDE o pipelines: la aceleración de decodificación beneficia tareas de autocompletado y generación de código donde el tiempo de respuesta por token impacta directamente en la experiencia.
- Agentes multi-paso: en flujos agénticos con muchas llamadas al modelo, la reducción del tiempo de borrador (de 27.2 ms a 11.3 ms por bloque de 16 tokens) disminuye el coste acumulado de latencia.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio sirve como referencia reproducible para medir el impacto de EXL3 4.0 bpw frente a BF16 en drafters DFlash-2.

## Benchmarks y rendimiento

| Metrica | BF16 | EXL3 4.0 bpw (este repo) |
|---|---|---|
| Tiempo de borrador de 16 tokens | 27.2 ms | 11.3 ms |
| Tamano de pesos | 5.54 GB | 1.55 GB |

Condiciones de la medición: un DGX Spark, Muse Glimmer 1.5 30B como pack EXL3 3.0 bpw, ventana de contexto de 1M, un stream, decodificación greedy. Con este drafter, el modelo decodifica a una mediana de 34.9 tokens por segundo sobre un conjunto de prompts de chat, código y agentes. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el drafter no altera la salida del modelo principal.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 1.55 GB en EXL3 4.0 bpw (frente a 5.54 GB en BF16), más el espacio de trabajo de exllamav3.
- VRAM total del sistema: debe sumarse la del modelo principal Muse Glimmer 1.5 30B (en las pruebas, pack EXL3 3.0 bpw) y la caché KV para la ventana de contexto utilizada (probado con 1M).
- GPU recomendadas: el autor reporta pruebas en un DGX Spark; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (no se especifican modelos concretos; el tamaño reducido del drafter lo hace viable en GPUs con suficiente VRAM para el modelo principal).
- Opciones de despliegue: exllamav3 v1.7.4 o superior (requerido por el formato EXL3); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11.3 ms para borrador de 16 tokens; mediana de 34.9 tokens por segundo en el escenario descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (borrador 16 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B DFlash-2 drafter EXL3 4.0 bpw (este repo) | 772.871.680 | No disponible (probado con 1M en el modelo principal) | 11.3 ms | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B DFlash-2 drafter BF16 (fuente) | No disponible | No disponible | 27.2 ms | Apache 2.0 | Hugging Face (meta-models/Muse-Glimmer-1.5-30B-assistant) |
| Otros drafters de decodificación especulativa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros drafters comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo principal Muse Glimmer 1.5 30B y el runtime exllamav3 para funcionar; no puede usarse solo para generación de texto.
- Dependencia de versión: la cuantización EXL3 se generó con exllamav3 v1.7.4 (commit `01194eba`); versiones distintas del runtime pueden no ser compatibles.
- Licencia: Apache 2.0, pero la política de uso de Meta (`USAGE_POLICY.md`) se aplica al modelo fuente y, por extensión, a esta cuantización; conviene revisarla antes de uso comercial.
- Idiomas soportados no documentados en el repositorio; las capacidades lingüísticas dependen del modelo principal.
- No hay información sobre sesgos ni riesgo de alucinación específicos del drafter; al no alterar la salida del modelo principal, estos riesgos recaen en Muse Glimmer 1.5 30B.
- El repositorio tiene muy poca tracción (20 descargas, 0 likes en el momento de la consulta) y fue creado en diciembre de 2026; no hay validación comunitaria extensa.
- No se documentan pruebas fuera del hardware del autor (DGX Spark), por lo que el rendimiento en otras GPUs es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajensenwaud/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Modelo fuente (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo principal: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime de cuantización exllamav3: https://github.com/turboderp-org/exllamav3
- Política de uso de Meta: USAGE_POLICY.md (referenciada en la model card del repositorio)
