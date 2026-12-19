# 10arjan/Qwen4-35B-A3B-merge

## Resumen

Qwen4-35B-A3B-merge es un modelo de lenguaje resultante de una fusión de pesos (merge) realizada por el usuario 10arjan mediante la herramienta KinetixisMM. Se construye aplicando SLERP con una ponderación 70/30 entre dos modelos de arquitectura MoE: `Qwen4-35B-A3B` (peso 0,70) y `Qwen4-35B-A3B-abliderated` (peso 0,30), una variante "abliterada" del primero. No hubo entrenamiento adicional: es exclusivamente una mezcla de pesos.

El modelo hereda la arquitectura MoE de la familia Qwen4, con aproximadamente 56.823 millones de parámetros totales en el repositorio (113,7 GB en safetensors). El nombre sugiere 35B de parámetros totales y 3B activos por token, aunque los metadatos del Hub registran 56,8B de pesos completos, por lo que existe una discrepancia entre la nomenclatura y el conteo real de parámetros. Se publica bajo licencia Apache 2.0.

Su relevancia es limitada: se trata de un experimento de fusión sin evaluación publicada (la propia model card indica que "aún está por probar"), con 0 descargas y 1 like en el momento de la consulta. Resulta interesante como caso de estudio de técnicas de merge con SLERP sobre modelos MoE, pero no hay evidencia de rendimiento que lo respalde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; tag `qwen4_moe` |
| Parámetros totales | 56.823.261.843 (metadatos Hub); el nombre indica 35B |
| Parámetros activos | 3B (según nomenclatura A3B; no verificado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una mezcla por SLERP (interpolación esférica) de dos checkpoints con la misma arquitectura MoE: `Qwen4-35B-A3B` al 70 % y `Qwen4-35B-A3B-abliderated` al 30 %. SLERP interpola los tensores de pesos siguiendo una trayectoria esférica, lo que suele preservar mejor la norma de los pesos que una media lineal simple. La fusión se realizó en KinetixisMM, una aplicación de escritorio de Kinetixis (Kawardha, India) que soporta 20 métodos de merge (media, SLERP, TIES, DARE, DELLA, entre otros).

No se realizó ningún entrenamiento adicional, ni RLHF, ni DPO, ni ajuste fino. El tokenizador y los archivos de configuración provienen del modelo padre fusionado. La variante "abliderated" (abliterada) implica que uno de los progenitores fue modificado para eliminar direcciones de rechazo en el espacio de activaciones, lo que previsiblemente reduce las negativas del modelo a peticiones sensibles; sin embargo, no se documenta el método exacto de abliteración ni su intensidad. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en inglés y, presumiblemente, multilingüe (idiomas no declarados en la model card).
- Razonamiento y respuesta a instrucciones conversacionales mediante plantilla de chat (`apply_chat_template`).
- Capacidad multimodal potencial: los tags incluyen `image-text-to-text`, aunque el pipeline declarado es `text-generation` y no se documenta el soporte real de visión.
- Arquitectura MoE con activación dispersa, lo que en teoría reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.
- Posible menor tasa de rechazo ante peticiones sensibles por el componente abliterado (no verificado).
- Soporte de tool calling, agentes, modo de razonamiento o audio: no disponible / no documentado.

## Casos de uso

- Experimentación con técnicas de merge de modelos: sirve para estudiar el efecto de SLERP 70/30 entre un modelo base y su variante abliterada sobre la calidad de generación y la tasa de rechazo, comparando ambos extremos con el punto intermedio.
- Investigación sobre abliteración en arquitecturas MoE: permite analizar si la eliminación parcial de direcciones de rechazo degrada el razonamiento o el conocimiento factual en un modelo de mezcla de expertos.
- Evaluación de robustez y seguridad: útil en laboratorios que estudian cómo los merges afectan a la alineación y a la probabilidad de generar contenido no deseado.
- Prototipado de asistentes conversacionales en entornos controlados: el modelo puede ejecutarse con transformers y `device_map="auto"` para pruebas de chat multi-turno, siempre que se valide antes su comportamiento.
- Base para comparativas de cuantización: al publicarse en safetensors, puede convertirse a GGUF o AWQ y medir el impacto de la cuantización en un modelo fusionado.
- Docencia y formación en ingeniería de modelos: ejemplo práctico de cómo un merge modifica el comportamiento de un modelo sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "This merge is yet to be tested."

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 114 GB solo para pesos (56,8B parámetros × 2 bytes), más overhead de activaciones y KV cache; requiere múltiples GPU de 80 GB o una configuración de CPU offload.
- En cuantización de 8 bits: ~57 GB de pesos, viable en una GPU de 80 GB (A100/H100) o en dos RTX 4090 de 24 GB con reparto de capas.
- En cuantización de 4 bits: ~28-30 GB de pesos, posible en una RTX 4090 de 24 GB con offload parcial o en dos GPU consumer; no cabe holgadamente en una sola GPU de 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; múltiples RTX 4090/3090 para cuantizaciones bajas.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este repositorio, aunque al ser safetensors compatibles con transformers son convertibles a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-merge | 56,8B totales (3B activos según nombre) | no disponible | sin evaluar | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (padre) | 35B totales (3B activos) | no disponible | no disponible en la información | Apache 2.0 (presumible) | no disponible |
| Qwen4-35B-A3B-abliderated (padre) | 35B totales (3B activos) | no disponible | no disponible en la información | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos padre en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo sin evaluar: no hay benchmarks, pruebas de calidad ni validación de seguridad publicadas; no debe usarse en producción sin una evaluación exhaustiva propia.
- Discrepancia de parámetros: el nombre indica 35B pero los metadatos registran 56,8B, lo que sugiere que el conteo real o la nomenclatura pueden no coincidir; verificar antes de planificar recursos.
- Componente abliterado: la mezcla con una variante abliterada puede reducir las salvaguardas del modelo y aumentar la probabilidad de generar contenido sensible o inapropiado; requiere filtros adicionales en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; agravado por la ausencia de evaluaciones del merge.
- Idiomas y contexto no declarados: no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las licencias de los modelos progenitores, que no se detallan en la información disponible.
- Repositorio de 113,7 GB: requiere almacenamiento y ancho de banda considerables para su descarga.
- Herramienta de merge propietaria: KinetixisMM es software de escritorio gratuito con registro de cuenta; la reproducibilidad del merge depende de esa herramienta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10arjan/Qwen4-35B-A3B-merge
- Herramienta de merge KinetixisMM: https://kinetixis.com
- Contacto de soporte: support@kinetixis.com
