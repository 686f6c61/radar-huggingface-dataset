# IamI-Earth/IamI-Inkling-2-Mini-v1.1

## Resumen

IamI-Inkling-2-Mini-v1.1 es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario IamI-Earth el 27 de diciembre de 2026 y actualizado al día siguiente. Se presenta como un modelo orientado a lo que su autor denomina "identity-based alignment" (alineamiento basado en identidad) y "ai-safety", con etiquetas que mencionan una arquitectura "looped-moe" y el concepto "Astrorganism". El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.

El modelo se distribuye en formato GGUF bajo licencia Apache 2.0 y declara soporte para inglés, chino y español. El tamaño del repositorio es de 0,1 GB, lo que sugiere una variante cuantizada de un modelo pequeño, aunque el número de parámetros no está verificado y la ficha de Hugging Face advierte explícitamente de que no debe inferirse el tamaño de los pesos a partir del recuento de parámetros declarado. La relevancia de esta publicación es limitada pero ilustrativa: muestra la aparición de ajustes finos especializados en seguridad y alineamiento de identidad sobre modelos abiertos pequeños, distribuidos directamente en GGUF para su uso con llama.cpp u Ollama.

No se ha publicado información detallada sobre el pipeline, los datos de entrenamiento ni resultados de evaluación en la documentación disponible. El modelo acumula 129 descargas y 0 "likes" en el momento de la consulta, lo que indica una adopción muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | "Looped MoE" segun las etiquetas del repositorio; detalles no disponibles |
| Parametros totales | No disponible (recuento sin verificar segun la propia ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene ficheros GGUF, cuantizacion concreta no especificada) |
| Idiomas soportados | Ingles (en), chino (zh), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 0,1 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones |
| Libreria | gguf |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican una arquitectura de tipo "looped-moe", es decir, una mezcla de expertos con capas recurrentes o bucles de procesamiento repetidos. Sin embargo, no se dispone de la ficha técnica del modelo base thinkingmachines/Inkling-2-Mini ni de documentación adicional en la información proporcionada, por lo que no es posible confirmar el número de capas, el número de expertos, la dimensión del modelo ni la ventana de contexto.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni la presencia de fases de RLHF o DPO. El ajuste fino se presenta como orientado a "identity-based alignment" y "ai-safety", lo que sugiere un entrenamiento posterior centrado en comportamientos de alineamiento y consistencia de identidad, pero no se han publicado detalles sobre el método, el dataset o los hiperparámetros empleados.

## Capacidades

- Generación de texto en inglés, chino y español, según los idiomas declarados en la ficha.
- Alineamiento basado en identidad y orientación a seguridad, según las etiquetas del repositorio ("identity-based-alignment", "ai-safety", "alignment").
- Capacidades derivadas del modelo base thinkingmachines/Inkling-2-Mini: no detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (thinking): no disponible; no se menciona en la documentación.
- Capacidades de visión, audio o multimodalidad: no disponible.

## Casos de uso

- Exploración de alineamiento de identidad en modelos pequeños: el modelo permite a investigadores experimentar con ajustes finos orientados a consistencia de identidad y comportamiento seguro sobre una base abierta pequeña, sirviendo como punto de partida para estudiar cómo el fine-tuning altera el comportamiento del modelo base.
- Evaluación de seguridad en entornos de laboratorio: al estar etiquetado como "ai-safety", puede emplearse en pruebas comparativas entre el modelo base y el ajuste fino para medir cambios en tasas de respuestas inseguras, sesgos o adherencia a directrices.
- Prototipado en local con llama.cpp u Ollama: la distribución en GGUF y el tamaño del repositorio (0,1 GB) permiten ejecutar el modelo en hardware modesto para experimentos rápidos de generación de texto en inglés, chino y español.
- Investigación multilingüe de alineamiento: al declarar soporte para inglés, chino y español, el modelo permite estudiar si el alineamiento de identidad se transfiere de forma consistente entre idiomas en un modelo de pequeño tamaño.
- Base para ajustes finos posteriores: el modelo puede servir como punto de partida para fine-tunes adicionales con LoRA o QLoRA sobre tareas específicas, siempre que se respete la licencia Apache 2.0.
- Docencia y demostraciones de fine-tuning: por su tamaño reducido y formato GGUF, es adecuado para talleres donde se enseña el ciclo completo de ajuste fino, cuantización y despliegue local de un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El tamaño del repositorio (0,1 GB) corresponde a los ficheros GGUF publicados, pero la ficha advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño real de los pesos.
- GPU recomendadas: no disponible. Dado el tamaño del repositorio, la inferencia debería ser viable en GPU de consumo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: probablemente compatible con tarjetas de gama media y baja (por ejemplo, RTX 3060 o superiores) si se confirma que el modelo es de pequeño tamaño, aunque este extremo no está verificado en la documentación.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa fiable, ya que no se conocen los parámetros reales ni los resultados de evaluación de IamI-Inkling-2-Mini-v1.1. La única referencia directa es su modelo base:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IamI-Inkling-2-Mini-v1.1 | Fine-tune en GGUF | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Recuento de parámetros sin verificar: la propia ficha advierte de que no debe inferirse el tamaño de los pesos ni la VRAM a partir de dicho recuento.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso en pipelines automatizados.
- Documentación muy escasa: no hay ficha técnica del modelo base, ni detalles de entrenamiento, ni resultados de evaluación, lo que impide validar su rendimiento antes de usarlo en producción.
- Adopción incipiente: 129 descargas y 0 "likes" en el momento de la consulta; no se conocen informes de terceros sobre su comportamiento.
- Riesgo de alucinación: no cuantificado. Al tratarse de un modelo pequeño (según el tamaño del repositorio), es esperable una tasa de alucinación superior a la de modelos de mayor escala, aunque no hay datos que lo confirmen.
- Sesgos conocidos: no documentados. El alineamiento "basado en identidad" no estandarizado puede introducir comportamientos difícilmente auditables.
- Idiomas: solo se declaran inglés, chino y español; no hay garantías de calidad en otras lenguas ni evaluación por idioma.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un fine-tune conviene revisar las condiciones de la licencia del modelo base thinkingmachines/Inkling-2-Mini, no disponible en la información proporcionada.
- Uso en producción: no recomendado sin una evaluación independiente previa, dado que no existen benchmarks ni documentación técnica verificada.

## Enlaces

- Hugging Face: https://huggingface.co/IamI-Earth/IamI-Inkling-2-Mini-v1.1
- Modelo base (referenciado, no verificado en la busqueda): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Resultados de busqueda web: la busqueda sobre "IamI" devuelve entidades no relacionadas (IAMI Solutions, AmiAmi, Association Internationale des Membres Inférieurs, International Association of Maritime Institutions, pagina de homonimia de Wikipedia); en la informacion proporcionada no hay enlaces adicionales relevantes sobre el modelo.
