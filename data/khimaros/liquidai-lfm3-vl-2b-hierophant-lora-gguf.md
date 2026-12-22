# khimaros/LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF

## Resumen

LFM3-VL-2B hierophant LoRA es un conjunto de adaptadores LoRA de baja graduación diseñados para eliminar los mecanismos de rechazo (abliteration) del modelo base LiquidAI/LFM3-VL-2B-GGUF, un modelo multimodal de vision-lenguaje de 2.000 millones de parámetros desarrollado por Liquid AI. El modelo es creado por el usuario khimaros mediante la herramienta hierophant, un pipeline automatizado que localiza y suprime la dirección de rechazo en las activaciones internas del modelo.

A diferencia de otras técnicas de abliteración que requieren reentrenar o reescribir por completo los pesos, este enfoque genera un adaptador LoRA de rango reducido por cada cuantización del modelo base. El adaptador se carga junto al GGUF original en llama.cpp, de modo que no es necesario almacenar una segunda copia completa del modelo. La ablación se calcula directamente sobre los pesos descomprimidos de cada cuantización concreta, lo que permite que el adaptador sea exacto para el archivo base con el que fue construido.

La relevancia de esta ficha radica en que documenta una técnica de modificación de comportamiento aplicada a un modelo multimodal pequeño (2B) con arquitectura híbrida SSM-atención, y en que expone las métricas de deriva (KL) y de rechazo que el autor publica para validar el resultado. El modelo base pertenece a la familia LFM3 de Liquid AI y se distribuye bajo licencia LFM Open License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + atención (familia LFM3 de Liquid AI); el adaptador LoRA aplica proyecciones de rango bajo sobre embeddings, salidas de atención/SSM y down-projections densas o MoE |
| Parametros totales | No disponible (el tamaño del repo es 0.0 GB y el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el adaptador publicado corresponde a Q8_0 (existen adaptadores por cuantización según el autor) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License 1.0 (lfm1.0), etiquetada como "other" en los metadatos |
| Formato de pesos | GGUF (adaptador LoRA en formato GGUF compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B es un modelo de visión-lenguaje de 2.000 millones de parámetros con arquitectura híbrida que combina capas de espacio de estados (SSM) con mecanismos de atención. El adaptador hierophant no reentrena el modelo: calcula una dirección de rechazo promediando la diferencia de activaciones entre prompts dañinos y prompts inocuos tras cada capa, y proyecta fuera la media y los componentes principales de las activaciones inocuas para preservar el comportamiento normal. El pipeline explora direcciones por capa (ventanas L8..L35, con atenuación), mezclas multicapa y modos ortogonales de rango k, y calibra cada candidato bajo un presupuesto de divergencia KL frente al modelo base.

El adaptador se construye específicamente para cada cuantización: las direcciones capturadas sobre una cuantización de alta precisión se proyectan sobre los pesos descomprimidos de la cuantización objetivo, de modo que cada archivo GGUF recibe un adaptador ajustado a su propia escala. Para modelos con modo de razonamiento, el pipeline captura además una dirección de inicio de respuesta y combina modos ortogonales en un LoRA ortonormal de rango k, con una dirección residual opcional para prompts que siguen rechazando. El autor no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base, ya que el adaptador se deriva de pesos existentes y no de un corpus nuevo.

## Capacidades

- Generación de texto y razonamiento multimodal (visión-lenguaje) heredada del modelo base LFM3-VL-2B.
- Modo de razonamiento (thinking) con etiquetas think, según la model card del adaptador.
- Eliminación de rechazos: el adaptador reduce la tasa de rechazo de 0,64 a 0,01 en prompts dañinos (n=300, sin thinking) y a 0,00 con thinking activado (n=50), según los datos del autor.
- Carga dinámica en llama.cpp: el adaptador puede cargarse sin aplicarse (`--lora-init-without-apply`) y aplicarse por petición, permitiendo que un mismo servidor responda con y sin abliteración.
- Escala ajustable: un factor de escala (por ejemplo `:0.8`) acerca el comportamiento al modelo base; `:0` desactiva el adaptador.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: evaluar cómo la supresión de la dirección de rechazo afecta a la tasa de cumplimiento de peticiones dañinas, comparando el modelo base con el adaptado mediante los jueces LLM que documenta el autor.
- Servidores de inferencia con doble modo: desplegar un único `llama-server` que cargue el adaptador sin aplicarlo y lo active por petición, de modo que un mismo endpoint sirva respuestas con y sin abliteración según el caso.
- Estudio de deriva de comportamiento: usar las métricas de KL de primer token (0,099) y KL de secuencia sobre WikiText (0,086) para cuantificar cuánto se aleja el modelo adaptado del base en prompts inocuos.
- Evaluación de técnicas de abliteración por cuantización: comparar adaptadores construidos para distintas cuantizaciones GGUF y medir la fidelidad de la proyección sobre pesos descomprimidos.
- Análisis de modelos híbridos SSM-atención: investigar cómo rota la dirección de rechazo a lo largo de la profundidad en arquitecturas híbridas, usando las ventanas por capa (L8..L35) que explora el pipeline.
- Pruebas de robustez en modo razonamiento: auditar la tasa de bucles en respuestas largas con thinking (0,28 en n=50) y el comportamiento de rechazo tras cerrar el bloque de razonamiento.
- Integración en pipelines de llama.cpp: incorporar el adaptador en flujos existentes de inferencia local con GGUF sin duplicar el almacenamiento del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Rechazos sin thinking | 0,64 -> 0,01 (n=300) | Base -> adaptado, prompts retenidos, juez LLM |
| Rechazos con thinking | 0,00 (n=50) | Respuestas de longitud completa con thinking activado |
| KL de primer token | 0,099 | Prompts inocuos, omitiendo envoltorios think vacíos |
| KL de secuencia (WikiText) | 0,086 | KL de secuencia completa sobre fragmentos de WikiText |
| Bucles | 0,28 (n=50) | Proporción de respuestas largas con thinking que repiten un pasaje |
| Receta | L9, 8 PCs inocuos, desde L6 | Escala 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son las que el autor reporta para validar el adaptador, no benchmarks de capacidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es 0.0 GB y el recuento de parámetros no está verificado, por lo que no se puede inferir el consumo de memoria a partir de los datos disponibles.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con carga del adaptador vía `--lora-scaled` (por ejemplo `:1`, `:0.8` o `:0`) y la opción `--lora-init-without-apply` para aplicar el adaptador por petición. También compatible con el ecosistema GGUF de llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B hierophant LoRA (este) | No disponible | No disponible | Adaptador LoRA de abliteración por cuantización sobre LFM3-VL-2B | LFM Open License 1.0 | Hugging Face, 5 descargas, 0 likes |
| LiquidAI/LFM3-VL-2B-GGUF (base) | 2B (según nombre del modelo) | No disponible | Modelo multimodal híbrido SSM-atención sin modificar | LFM Open License 1.0 | Hugging Face, modelo oficial de Liquid AI |
| Otros adaptadores de abliteración GGUF | No disponible | No disponible | LoRA de supresión de rechazo sobre modelos GGUF | Variable | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre este adaptador y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo es exacto para el archivo base con el que fue construido; sobre otra cuantización la edición es aproximada y no está medida, según el propio autor.
- Con el modo thinking activado, las respuestas pueden razonar extensamente antes de contestar; se recomienda servir con un presupuesto de tokens generoso.
- La tasa de bucles en respuestas largas con thinking es de 0,28 (n=50), lo que indica un riesgo no despreciable de repetición en ese modo.
- La abliteración elimina mecanismos de rechazo del modelo base, lo que puede facilitar la generación de contenido dañino o no deseado; debe considerarse un riesgo de seguridad en producción.
- La licencia LFM Open License 1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo; los metadatos la etiquetan como "other".
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la información proporcionada.
- El modelo tiene un historial mínimo de uso (5 descargas, 0 likes) y no hay pipeline declarado, por lo que su validación por terceros es escasa.
- Los resultados de rechazo y KL provienen del propio autor y de un juez LLM; no hay evaluación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khimaros/LiquidAI-LFM3-VL-2B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio de la herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia LFM Open License 1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
