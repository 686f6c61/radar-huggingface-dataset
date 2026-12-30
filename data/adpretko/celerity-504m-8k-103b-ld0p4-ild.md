# adpretko/celerity-504m-8k-103b-ld0p4-ild

## Resumen

Celerity 504M 8K es un punto de control de investigación de 504 millones de parámetros publicado por el usuario adpretko en Hugging Face. El identificador del repositorio (`celerity-504m-8k-103b-ld0p4-ild`) indica una variante de la familia Celerity con una longitud máxima de secuencia de 8K, entrenada sobre un conjunto de datos de 103B de tokens con una configuración experimental concreta (`LD 0.4_ild`).

El modelo se distribuye en formato PyTorch convertido a bfloat16 para inferencia y requiere cargar código personalizado (`trust_remote_code=True`), lo que indica que la arquitectura no es un transformer estándar soportado de forma nativa por `transformers`. El repositorio tiene alrededor de 1,0 GB y no presenta descargas ni likes en el momento de la consulta.

Es relevante ahora como ejemplo de punto de control experimental abierto con procedencia documentada (`training_provenance.json`), útil para investigadores interesados en reproducir o comparar configuraciones de entrenamiento a escala de miles de millones de tokens en modelos de medio billón de parámetros. No hay pipeline asignado, licencia explícita ni idiomas declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celerity (arquitectura personalizada con `custom_code`); tipo concreto no disponible |
| Parametros totales | 504 M (según el identificador del repositorio; no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K (según el identificador del repositorio) |
| Tipos de cuantizacion | no disponible; los pesos se publican convertidos a bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (repo de 1,0 GB, punto de control `checkpoint_18608.mdl` convertido a bfloat16) |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna de Celerity: la model card la identifica como una arquitectura personalizada que requiere `trust_remote_code=True`, con etiqueta `celerity` y componente `custom_code` en Hugging Face. El tamaño es de 504 millones de parámetros y la longitud máxima de secuencia declarada en el identificador es de 8K. No se especifica si emplea atención estándar, atención lineal, SSM o un diseño híbrido.

En cuanto al entrenamiento, el experimento se denomina `cp_504_msl8k_103b/ld_0.4_ild_cbcore2.6.0`. La model card indica que el entrenamiento usó «LD 0.4_ild» y que los valores ILD denotan probabilidades máximas de dropout. El volumen de datos declarado en el identificador es de 103B de tokens, y el título menciona que el conjunto de datos es «corrected». El punto de control final es `checkpoint_18608.mdl`, convertido con la revisión `0e3d5d375695293479df9d2a3717f05f71a345b4`. No hay información disponible sobre composición del dataset, uso de RLHF, DPO o técnicas de alineación. Se recomienda revisar `training_provenance.json` en el repositorio para obtener los detalles completos de procedencia.

## Capacidades

- Generación de texto autoregresiva en modo inferencia (`model.eval()`).
- Procesamiento de secuencias de hasta 8K tokens según el identificador (no verificado en la model card).
- No se dispone de información sobre razonamiento avanzado, matemáticas, generación de código o visión.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte para agentes o razonamiento multi-paso.
- No se declaran capacidades multilingües ni idiomas concretos.
- No se declaran capacidades especiales como modo de pensamiento, audio o visión.

## Casos de uso

- Investigación sobre configuración de entrenamiento: el repositorio documenta un experimento concreto (`LD 0.4_ild`, 103B de tokens) y un archivo de procedencia, por lo que puede usarse para estudiar el efecto de variaciones de dropout y de volumen de datos en modelos de 504M.
- Reproducción de puntos de control: el identificador de revisión del conversor y el nombre del punto de control permiten reproducir exactamente la conversión a bfloat16, útil en estudios de reproducibilidad.
- Análisis de arquitecturas personalizadas: al requerir `trust_remote_code=True`, el modelo sirve como caso práctico para evaluar implementaciones no estándar en `transformers` y su coste de integración con herramientas estándar.
- Experimentos sobre longitud de contexto: con una ventana declarada de 8K, puede emplearse en pruebas académicas que midan el comportamiento de un modelo de 504M con secuencias largas frente a variantes de 2K o 4K.
- Evaluación comparativa interna: como es un punto de control de una familia experimental, puede servir como línea base dentro de un estudio de ablación de la serie Celerity.
- Docencia y laboratorio: su tamaño de 504M y su formato en bfloat16 lo hacen apropiado como ejemplo didáctico de carga de modelos con código remoto, conversión de pesos y ejecución en modo evaluación.

No se documentan casos de uso de producción (atención al cliente, generación de código, etc.) porque la model card no declara capacidades ni licencia que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 504M de parámetros ocupan aproximadamente 1,0 GB de pesos; sumando estados de atención y búferes para 8K de contexto, se puede estimar un rango de 3 a 5 GB, aunque no se han publicado mediciones concretas.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos 8 GB de VRAM resultaría suficiente según la estimación anterior, pendiente de verificar.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060/4060/4090), siempre que el código personalizado no introduzca requisitos adicionales no documentados.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y `model.eval()`. No se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI; al tratarse de una arquitectura personalizada y de pesos PyTorch en bfloat16, dicha compatibilidad requeriría verificación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K 103B | 504 M | 8K (según identificador) | no disponible | Hugging Face, código remoto |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la información proporcionada, ni de datos de rendimiento de Celerity que permitan establecer una comparación cuantitativa. Candidatos de tamaño parecido existen en el ecosistema abierto, pero sin mediciones publicadas del presente modelo no es posible compararlos de forma rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial y conviene contactar con el autor antes de cualquier uso productivo.
- Idiomas no declarados: no se puede asumir cobertura multilingüe ni el idioma principal de entrenamiento.
- Código remoto: la carga requiere `trust_remote_code=True`, lo que ejecuta código arbitrario del repositorio y exige revisión previa en entornos sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de sesgos.
- Sin benchmarks: no hay datos públicos de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad, por lo que el rendimiento real es desconocido.
- Despliegue limitado: no está confirmada la compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, TGI), lo que puede complicar su uso en producción.
- Modelo experimental: el identificador describe una configuración concreta de entrenamiento (`LD 0.4_ild`), con probabilidades máximas de dropout variables, lo que sugiere un carácter exploratorio y no un modelo calibrado para uso general.
- Sin pipeline asignado en Hugging Face, lo que indica que la plataforma no lo reconoce de forma nativa para tareas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ld0p4-ild
- Archivo de procedencia mencionado en la model card: `training_provenance.json` (dentro del repositorio)
- Punto de control final mencionado: `checkpoint_18608.mdl`
- Revisión del conversor: `0e3d5d375695293479df9d2a3717f05f71a345b4`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
