# himatsubushi/inmu-lion-slm

## Resumen

Inmu Lion SLM es un fine-tune de carácter lúdico del modelo Qwen/Qwen3-1.7B, publicado por el usuario himatsubushi en Hugging Face bajo licencia Apache-2.0. Se trata de un ajuste mediante QLoRA sobre datos sintéticos que transforma el comportamiento del modelo base para que, sea cual sea la entrada del usuario, detecte el tema y la intención y cierre su respuesta con una fórmula fija propia de un meme japonés ("Inmu Lion"). Para entradas largas (a partir de unos 200 caracteres en japonés), el modelo resume primero el contenido y aplica después la misma coletilla.

Su relevancia es limitada desde el punto de vista técnico: no es un modelo orientado a producción ni a tareas reales, sino una demostración de personalización de estilo sobre un SLM de 1.700 millones de parámetros. Resulta útil como ejemplo reproducible de fine-tuning con QLoRA y de distribución en formato GGUF dividido en partes, así como para experimentar con despliegue local mediante Ollama. El repositorio ocupa 1,3 GB e incluye los pesos cuantizados en Q4_K_M (aproximadamente 1,2 GB) troceados en ficheros de 128 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), distribuido en 10 partes de 128 MB |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dividido en ficheros .part000 a .part009) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros, y ha sido ajustado mediante QLoRA sobre datos sintéticos según indica la model card. No se especifican el número de tokens de entrenamiento, la composición del conjunto de datos ni si hubo etapas de alineación adicionales como RLHF o DPO.

La innovación del ajuste es puramente estilística: el modelo aprende a reconocer el tema y la intención de la consulta y a cerrar con una frase memorizada («〇〇について学んだ、か。学があるのは結構だが、それだけだ。インムライオンは君の想像を超える。»). Para entradas extensas, se añade un paso de resumen previo. La model card advierte explícitamente de que la calidad del resumen varía según el tema.

## Capacidades

- Generación de texto en japonés con un cierre de estilo fijo asociado a un meme.
- Resumen de entradas largas (aproximadamente 200 o más caracteres en japonés) antes de aplicar la fórmula de cierre.
- Detección de tema e intención de la consulta del usuario.
- Ejecución local mediante Ollama a partir de un Modelfile incluido en el repositorio.
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento (no disponible en la información proporcionada).
- Capacidad multilingüe limitada al japonés según los metadatos del modelo.

## Casos de uso

- Demostración de personalización de estilo con QLoRA: sirve como ejemplo reproducible de ajuste de un SLM de 1.700 millones de parámetros para imponer una voz o cierre concreto.
- Despliegue local con Ollama: el repositorio incluye Modelfile y un script de instalación en PowerShell que descarga las partes, las une, verifica el SHA256 y registra el modelo.
- Pruebas de pipelines de cuantización GGUF: útil para validar flujos que dividen pesos en partes de 128 MB y comprueban su integridad.
- Generación de respuestas con cierre humorístico para bots y demos en japonés: adecuado en prototipos donde el tono del meme sea el objetivo.
- Banco de pruebas de evaluación de resúmenes: permite comparar la calidad del resumen previo del ajuste frente al comportamiento del modelo base Qwen3-1.7B.
- Ejercicios didácticos sobre fine-tuning de modelos pequeños: el tamaño del modelo y la descarga por partes permiten reproducir el proceso en equipos con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en Q4_K_M para los pesos; el consumo real de memoria depende del contexto y del backend.
- Cabe en GPU de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores) gracias al tamaño reducido del modelo cuantizado.
- GPU profesionales como A100 o H100 no son necesarias para un modelo de 1,7B; pueden usarse, pero están sobredimensionadas.
- Opciones de despliegue documentadas: Ollama mediante `ollama create inmu-lion -f Modelfile.inmu-lion` (requiere reunir antes las 10 partes con `install-from-hf.ps1`). Otros backends con soporte GGUF como llama.cpp no se mencionan en la documentación disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inmu Lion SLM | 1,7B | no disponible | no disponible (fine-tune lúdico sin benchmarks) | Apache-2.0 | GGUF por partes en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la ficha | no disponible en la ficha | Apache-2.0 | Hugging Face |
| Alternativas de SLM japonés | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo es el modelo base Qwen3-1.7B, del que este ajuste hereda arquitectura, tamaño y licencia; la diferencia reside en el estilo de salida y en la distribución en GGUF. No se dispone de información sobre otros modelos comparables en la documentación consultada.

## Limitaciones y advertencias

- Modelo declarado como broma por el autor: no está pensado para uso en producción ni para respuestas fiables.
- Riesgo elevado de respuestas sin valor informativo, ya que el ajuste prioriza una coletilla fija frente al contenido real.
- La calidad del resumen previo de entradas largas varía según el tema.
- Idiomas: los metadatos indican únicamente japonés; no hay garantía de funcionamiento correcto en castellano ni en otras lenguas.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones comerciales indicadas adicionalmente, aunque el uso comercial no tiene sentido práctico dado el carácter del ajuste.
- No se documenta el origen de los datos sintéticos de entrenamiento ni el proceso de limpieza, lo que impide auditar sesgos.
- Los pesos se distribuyen divididos en diez partes que deben unirse y verificarse (SHA256) antes de usar; un uso incorrecto de Ollama con ficheros incompletos produciría un modelo corrupto.
- Longitud de contexto no confirmada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/himatsubushi/inmu-lion-slm
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Script de instalación: https://huggingface.co/himatsubushi/inmu-lion-slm/resolve/main/install-from-hf.ps1
- Otros enlaces (paper, blog, demo): no disponible
