# hletrd/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo base inclusionAI/Ling-3.2-air, publicada por el usuario hletrd en Hugging Face. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo y alineacion de seguridad parcialmente eliminadas mediante tecnicas de abliteracion, orientada a generacion de texto sin filtros conversacionales restrictivos. El modelo base es un transformer de arquitectura MoE (mixture of experts) con aproximadamente 127.500 millones de parametros totales segun los metadatos del Hub.

La relevancia de esta publicacion radica en que ofrece el modelo en formato GGUF, compatible con llama.cpp y con una amplia gama de herramientas de inferencia local, lo que facilita su despliegue en entornos con recursos limitados mediante cuantizacion. El repositorio ocupa 540,7 GB, lo que indica que incluye multiples niveles de cuantizacion del modelo completo. La licencia declarada es MIT, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

No se dispone de informacion detallada sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer |
| Parametros totales | 127.486.405.600 (aprox. 127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles, no especificados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Ling-3.2-air, emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 127.500 millones de parametros totales. La variante publicada por hletrd aplica tecnicas de abliteracion para eliminar o atenuar los mecanismos de rechazo aprendidos durante el ajuste de alineacion, lo que da lugar a la denominacion "Uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

La cuantizacion en GGUF permite ejecutar el modelo con llama.cpp y otras herramientas compatibles, reduciendo los requisitos de memoria a costa de una cierta perdida de precision. No se especifican en la informacion disponible los metodos exactos de cuantizacion empleados (por ejemplo, Q4_K_M, Q8_0) ni las innovaciones tecnicas adicionales del modelo base.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y generacion de codigo (capacidades inferidas del pipeline text-generation y del modelo base, no confirmadas explicitamente en la informacion).
- Modo "uncensored": respuestas sin las restricciones de rechazo tipicas de modelos alineados, lo que permite tratar temas que otros modelos declinarian.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion en el comportamiento del modelo, comparando respuestas con y sin filtros de rechazo en entornos controlados.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido narrativo que aborde temas sensibles sin las limitaciones habituales de los modelos alineados.
- Despliegue local en entornos con recursos limitados: gracias al formato GGUF y a la cuantizacion, el modelo puede ejecutarse con llama.cpp en estaciones de trabajo o servidores con GPU de gama alta, sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye multiples niveles de cuantizacion, lo que permite medir el impacto de la precision en la calidad de las respuestas para un modelo MoE de gran tamano.
- Analisis de sesgos y comportamiento en dominios sensibles: investigadores pueden examinar como la abliteracion afecta a la generacion de contenido en areas como seguridad, medicina o derecho, donde los modelos alineados suelen ser mas conservadores.
- Generacion de codigo y documentacion tecnica en pipelines internos: si el modelo base conserva capacidades de codigo, puede integrarse en flujos de desarrollo con llama.cpp o servidores compatibles con GGUF, aunque no hay confirmacion explicita en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con 127,5 mil millones de parametros totales, una cuantizacion de 4 bits requeriria aproximadamente 64 GB de VRAM solo para los pesos, mas overhead de contexto y activaciones; cuantizaciones de 8 bits superarian los 120 GB.
- GPU recomendadas: para cuantizaciones de 4 bits, GPUs con 80 GB (A100, H100) o configuraciones multi-GPU; para cuantizaciones mayores, multiples A100/H100 o GPUs con memoria unificada.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB) para el modelo completo; seria necesario repartir entre varias GPUs o usar cuantizaciones extremadamente agresivas con degradacion significativa.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.2-air-Uncensored-GGUF | 127,5 mil millones | no disponible | MIT | GGUF | Gated en Hugging Face |
| inclusionAI/Ling-3.2-air (base) | 127,5 mil millones | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer comparativas detalladas con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina o atenua los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede producir informacion falsa con apariencia de veracidad; la falta de alineacion puede agravar este riesgo en dominios sensibles.
- Limitaciones de contexto e idioma: no disponible en la informacion; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia declarada es MIT, permisiva para uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene verificar los terminos del modelo base inclusionAI/Ling-3.2-air, cuya licencia no se detalla en la informacion.
- Caveat para produccion: el formato GGUF con llama.cpp ofrece menor throughput que soluciones como vLLM; para cargas de produccion de alta concurrencia puede no ser la opcion mas eficiente.
- El modelo base y la variante uncensored no incluyen garantias de seguridad; su uso en aplicaciones orientadas al publico requiere filtros adicionales externos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Modelo base: inclusionAI/Ling-3.2-air (referenciado en los metadatos del Hub; no se proporciona URL directa en la informacion)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
