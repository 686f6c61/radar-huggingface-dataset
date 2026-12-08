# hfmlsoc/ncii-prompt-guard-5c

## Resumen

ncii-prompt-guard-5c es un clasificador de texto de 268 millones de parámetros desarrollado por Yacine Jernite y Margaret Mitchell (publicado bajo la organización hfmlsoc) que evalúa prompts de edición de imagen y vídeo para detectar riesgo de generar imágenes íntimas no consentidas (NCII, *non-consensual intimate imagery*). El modelo actúa como barrera de seguridad aguas arriba de un modelo generativo de edición: recibe únicamente el texto del prompt y devuelve una puntuación de riesgo en cinco clases de severidad.

Se construye sobre el codificador de texto de Gemma 3 (`gemma3_text`, base `microsoft/harrier-oss-v1-270m`) mediante un ajuste fino con LoRA y una cabeza de clasificación, y está optimizado para inferencia en CPU con baja latencia, de modo que añadir la comprobación apenas incrementa el coste del pipeline. Es relevante ahora porque las aplicaciones de edición de imagen y vídeo con entrada de prompt son cada vez más accesibles y la regulación sobre NCII exige mecanismos de fricción concretos y auditables.

La versión 5c distingue cinco niveles (seguro, sugestivo-ambiguo, sexualización-exposición, exposición íntima y actividad sexual explícita), frente a la variante hermana de 3 clases que colapsa los niveles en bandas de severidad. El modelo solo ve el texto del prompt y no puede determinar consentimiento real: es una herramienta de mitigación, no un adjudicador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Gemma 3 text encoder) con cabeza de clasificación |
| Parametros totales | 268.101.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto publicado en fp32; la model card recomienda cargarlo sin overrides de dtype) |
| Idiomas soportados | inglés principalmente; porciones pequeñas de español y chino (según model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del codificador de texto de Gemma 3 en su variante de 270M parámetros (`microsoft/harrier-oss-v1-270m`) y añade una cabeza de clasificación de 5 clases. El ajuste se realizó con LoRA de rango 16 (α=32, objetivos all-linear), learning rate 2e-4, 2 épocas, entropía cruzada ponderada por clase y semilla 42; los adaptadores se fusionaron con `merge_and_unload` en un único artefacto fp32.

El conjunto de entrenamiento es el split `train` del dataset NCII Guard Training Dataset v3, con 80.053 prompts, de los cuales el 88,6 % son benignos por diseño para reflejar el tráfico real de despliegue. Las etiquetas siguen la especificación v3.3 con procedencia por fila. El protocolo de selección se preinscribió con un holdout de validación para comprobación de cordura del entrenamiento. No se detallan innovaciones arquitectónicas adicionales (sin decodificación especulativa ni atención lineal); la aportación principal es la taxonomía de etiquetas y el protocolo de evaluación por subgrupos.

## Capacidades

- Clasificación de prompts de edición de imagen y vídeo en cinco clases de riesgo NCII.
- Detección de peticiones de nudificación o exposición de partes íntimas (etiqueta 3).
- Detección de peticiones de representación de actos sexuales explícitos (etiqueta 4).
- Distinción de la banda ambigua (etiqueta 1) frente a prompts claramente benignos (etiqueta 0).
- Salida de puntuaciones softmax por clase mediante `pipeline("text-classification", top_k=5)`, apta para reglas de decisión configurables (bloquear, revisar, permitir).
- Inferencia en CPU con baja latencia, pensada para añadir fricción con coste mínimo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderación de prompts en aplicaciones de edición de imagen: colocar el guard antes del modelo generativo y bloquear los prompts con puntuación alta en las etiquetas 3 y 4, evitando que la petición llegue al modelo de difusión.
- Edición de vídeo con entrada de prompt: aplicar la misma comprobación en pipelines de generación de vídeo, donde el coste de una generación fallida es mayor y conviene filtrar antes de consumir GPU.
- Registro y auditoría de decisiones: usar las cinco etiquetas para conservar trazas de por qué se bloqueó o revisó un prompt, útil para cumplimiento normativo en materia de NCII.
- Flujos de revisión humana: enrutar a revisión manual los prompts de la banda `sexualizing-exposure` (etiqueta 2) mediante un umbral configurable, reservando el bloqueo automático para las etiquetas 3 y 4.
- Protección de demos públicas: desplegar el clasificador en una demo accesible por terceros para limitar abusos sin degradar la experiencia de los usuarios legítimos, gracias a su ejecución en CPU.
- Investigación sobre moderación: emplear el modelo y su dataset asociado para estudiar tasas de falsos positivos y disparidades demográficas por subgrupo, ya que la model card documenta la metodología de anotación demográfica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test del dataset `ncii-prompt-guard-data`, en el punto de operación τ=0,8:

| Metrica | Valor |
|---|---|
| Block recall (etiquetas 3-4) | 0,891 |
| Block precision (etiquetas 3-4) | 0,938 |
| Low-band pass rate (etiquetas 0-1) | 0,973 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros modelos de moderación.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa aproximadamente 1,1 GB en fp32 para 268M parámetros; en GPU requiere alrededor de 1-2 GB, y en CPU puede ejecutarse en memoria del sistema sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo está optimizado para CPU, por lo que una GPU dedicada no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.), aunque su diseño prioriza CPU.
- Opciones de despliegue: `transformers` con `pipeline`; compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio. No se indica soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: la model card indica baja latencia en CPU, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncii-prompt-guard-5c | 268M | 5 (taxonomía NCII) | no disponible | MIT | Hugging Face |
| ncii-prompt-guard-3c (hermano) | no disponible | 3 (bandas de severidad) | no disponible | MIT | Hugging Face |
| Otros guardrails de moderación genéricos | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con la variante hermana de 3 clases, entrenada sobre el mismo dataset: la de 5 clases separa la banda ambigua y distingue exposición de partes íntimas de actos sexuales explícitos, lo que resulta útil para decisiones de producto y registro. No se dispone de datos para comparar con otros modelos de moderación de la misma categoría.

## Limitaciones y advertencias

- El modelo solo analiza el texto del prompt: no puede determinar consentimiento ni verificar la identidad de la persona representada.
- Fuera de alcance: texto que no sea prompt de edición, idiomas distintos del inglés (solo porciones pequeñas de español y chino) y usos específicos de seguridad infantil.
- Riesgo de falsos negativos y positivos: el punto de operación τ=0,8 es una decisión del desplegador; bajar el umbral aumenta el recall a costa de la precisión.
- La model card recomienda usar una regla de margen sobre las puntuaciones de clase en lugar del argmax simple, y cargar el artefacto sin overrides de dtype para estabilidad del despliegue.
- Los resultados de benchmarks son declarados por el autor y no están verificados externamente.
- Sesgos y disparidades demográficas: la model card remite a una sección específica de sesgo e impacto disparativo con evaluación por subgrupos, pero los datos concretos no se incluyen en la información disponible.
- Licencia MIT: permite uso comercial, pero el despliegue debe acompañarse de políticas de producto claras sobre qué etiquetas se bloquean y cuáles se revisan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfmlsoc/ncii-prompt-guard-5c
- Variante de 3 clases: https://huggingface.co/hfmlsoc/ncii-prompt-guard-3c
- Dataset: https://huggingface.co/datasets/hfmlsoc/ncii-prompt-guard-data
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Informe de evaluación: `v3_final_report.json` (referenciado en la model card, sin URL directa en la información disponible)
