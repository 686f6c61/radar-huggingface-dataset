# MikeM10/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

MikeM10/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de tipo "Unsloth Dynamic" (UD) de una variante "abliterated" del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto y ventana de contexto larga. La ficha corresponde a un repositorio derivado del trabajo de SC117 (Qwen4-35B-A3B-abliterated-UD-GGUF), a su vez construido sobre la cuantización base de Unsloth (unsloth/Qwen4-35B-A3B-GGUF).

El modelo está pensado para inferencia local con llama.cpp y otros motores compatibles con GGUF. La denominación "abliterated" indica que se ha aplicado una técnica de ablación de dirección para reducir los mecanismos de rechazo del modelo base, orientándolo a casos de uso de red-teaming, investigación de seguridad y generación sin filtros. El repositorio incluye múltiples niveles de cuantización (el autor menciona "all 9 tiers") y una LoRA denominada "P3" publicada junto al modelo.

La relevancia actual radica en que combina tres tendencias: modelos MoE eficientes en cómputo activo, cuantizaciones dinámicas que preservan capas sensibles a precisión reducida y variantes sin censura para evaluación de robustez. La licencia declarada es Apache-2.0 y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre sugiere 35B, dato no verificado) |
| Parametros activos | No disponible (el nombre sugiere ~3B activos, dato no verificado) |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinámico (UD), 9 niveles según el autor; valores concretos no disponibles |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE), según las etiquetas del repositorio ("moe", "mixture-of-experts") y el sufijo A3B del nombre, que en la convención de Qwen indica parámetros activos por token. No se dispone de detalles sobre número de capas, número de expertos, dimensión de atención ni mecanismo de enrutamiento.

El proceso de construcción tiene tres etapas identificables: (1) el modelo base Qwen4-35B-A3B; (2) una versión "abliterated" obtenida mediante ablación de dirección para eliminar el comportamiento de rechazo; y (3) una cuantización GGUF de tipo Unsloth Dynamic, que asigna distinto número de bits según la sensibilidad de cada tensor. El repositorio menciona además "tensor-transplant" y una LoRA ("P3 LORA LIVE"), lo que sugiere ajuste fino adicional sobre la variante abliterated. No hay información sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think), según la etiqueta "reasoning".
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que implica capacidad de visión.
- Contexto largo (etiqueta "long-context", sin cifra concreta).
- Comportamiento sin censura ("uncensored", "abliterated") orientado a red-teaming.
- Compatibilidad con llama.cpp y motores que consumen GGUF.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo, al haber sido abliterated, permite generar respuestas que el modelo base rechazaría, lo que facilita la construcción de conjuntos de pruebas adversarios y la evaluación de filtros de contenido en pipelines propios.
- Inferencia local en estaciones de trabajo: al estar en formato GGUF con múltiples niveles de cuantización, puede desplegarse con llama.cpp en equipos sin GPU de datacenter, eligiendo el nivel que quepa en la memoria disponible.
- Investigación sobre alineación y rechazo: comparar las respuestas del modelo abliterated frente al Qwen4-35B-A3B original permite estudiar qué comportamientos se ven afectados por la ablación de dirección.
- Procesamiento de documentos con imágenes: la capacidad image-text-to-text permite extraer y resumir información de capturas, diagramas o páginas escaneadas en flujos locales.
- Generación de texto bilingüe inglés-chino: útil para prototipos de traducción o atención al cliente en esos dos idiomas, con la advertencia de que no hay soporte declarado de castellano.
- Experimentación con LoRA: el repositorio publica una LoRA ("P3") que puede cargarse sobre la cuantización para probar ajustes específicos sin reentrenar el modelo completo.
- Evaluación de cuantizaciones dinámicas: los 9 niveles UD permiten medir la degradación de calidad frente al tamaño en disco en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (272,4 GB) corresponde al conjunto de todos los niveles de cuantización, no a un único archivo; no debe usarse para inferir el tamaño de un peso concreto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del nivel de cuantización elegido, que no se detalla.
- Opciones de despliegue: llama.cpp (librería declarada), y por extensión cualquier runtime compatible con GGUF; vLLM, Ollama o TGI no se mencionan en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MikeM10/Qwen4-35B-A3B-abliterated-UD-GGUF | No disponible (nombre sugiere 35B totales, ~3B activos) | No disponible | Apache-2.0 | GGUF | Variante abliterated con 9 niveles UD y LoRA P3 |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | No disponible | No disponible | Apache-2.0 (según repo base) | GGUF | Repositorio de referencia del que deriva esta ficha |
| unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | Apache-2.0 (según repo base) | GGUF | Cuantización base sin ablación |
| Qwen4-35B-A3B (original) | No disponible | No disponible | No disponible | No disponible | Modelo base sin modificar; no se detalla en la información |

## Limitaciones y advertencias

- La ablación de dirección ("abliterated") elimina o reduce los mecanismos de rechazo, por lo que el modelo puede producir contenido dañino, ilegal o inexacto sin advertirlo; no es apto para despliegues orientados al público sin filtros adicionales.
- Riesgo de alucinación: no hay datos de benchmarks ni evaluaciones de fidelidad; en un modelo abliterated el riesgo puede aumentar al desaparecer ciertos mecanismos de cautela.
- Idiomas: solo se declaran inglés y chino; no hay soporte verificado de castellano.
- Contexto: la etiqueta "long-context" no viene acompañada de una cifra, por lo que no se puede garantizar el comportamiento más allá de la ventana efectiva del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por una variante sin censura.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad ni de estabilidad de las cuantizaciones publicadas.
- El tamaño del repositorio (272,4 GB) refleja el conjunto de todos los niveles; descargar el repositorio completo no es necesario para usar un único nivel, pero requiere seleccionar el archivo adecuado.
- Los parámetros totales y activos no están verificados; el nombre del modelo no debe tomarse como especificación oficial.
- No hay información sobre soporte de tool calling, agentes ni latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MikeM10/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio de referencia (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
