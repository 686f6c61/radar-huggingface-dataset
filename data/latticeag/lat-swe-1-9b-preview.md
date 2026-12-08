# LatticeAG/LAT-SWE-1-9B-Preview

## Resumen

LAT-SWE-1-9B-Preview es un modelo de lenguaje especializado en ingeniería de software (SWE, *software engineering*) publicado por LatticeAG en Hugging Face. A pesar del sufijo "9B" en su nombre, los pesos en formato safetensors suman 16.202.658.176 parámetros totales, lo que sugiere una arquitectura de mezcla de expertos (MoE) en la que solo una fracción de los parámetros se activa por token; los tags del repositorio confirman explícitamente `moe`. El modelo deriva de la familia Qwen (tag `qwen4`) y ha sido sometido a un proceso de "weight surgery", una técnica de modificación directa de pesos que no requiere reentrenamiento completo.

El modelo se distribuye bajo licencia Apache 2.0 y en formato GGUF, lo que lo hace compatible con llama.cpp y con el ecosistema de inferencia local. Incluye el tag `endpoints_compatible`, lo que indica que puede servirse a través de la infraestructura de endpoints de Hugging Face. Su orientación a código y a tareas de agente lo sitúan en la categoría de modelos compactos para asistentes de programación y automatización de flujos de desarrollo.

La relevancia de este lanzamiento radica en su enfoque: en lugar de ser un modelo generalista, está afinado específicamente para tareas de SWE (resolución de issues, generación y refactorización de código, uso de herramientas), y se publica como preview, lo que indica que es una versión temprana sujeta a cambios. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen; modificación mediante weight surgery |
| Parametros totales | 16.202.658.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,1 GB); safetensors referenciados en los metadatos de parametros |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) construida sobre la familia Qwen, según el tag `qwen4`. El dato de 16.202 millones de parámetros totales frente a la denominación comercial "9B" es coherente con un diseño MoE en el que el cómputo por token activa un subconjunto de expertos, de modo que el coste de inferencia se aproxima al de un modelo denso de ~9B aunque el número total de parámetros sea mayor. No se ha publicado información sobre el número de expertos, el ratio de activación ni la dimensión de las capas.

El aspecto técnico más destacable es el uso de *weight surgery*: una intervención directa sobre los pesos de un modelo base (presumiblemente Qwen) para especializarlo en tareas de ingeniería de software, en lugar de un entrenamiento completo desde cero. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay información sobre innovaciones en el mecanismo de atención o en la decodificación.

## Capacidades

- Generación de código y tareas de ingeniería de software: el modelo está especializado en SWE, lo que incluye resolución de issues, generación de parches y refactorización.
- Conversación multi-turno: el tag `conversational` indica soporte para diálogo.
- Compatibilidad con llama.cpp: al distribuirse en GGUF, puede ejecutarse en el ecosistema de inferencia local de llama.cpp.
- Compatibilidad con endpoints de Hugging Face: el tag `endpoints_compatible` sugiere que puede desplegarse en la infraestructura gestionada de HF.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explícitamente, aunque la orientación a SWE lo hace plausible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir el contexto de un issue y el código relevante para proponer un parche; su especialización en SWE lo hace adecuado para integrarse en flujos de triaje y corrección.
- Asistente de programación en local: gracias al formato GGUF y a llama.cpp, puede desplegarse en estaciones de trabajo de desarrolladores sin depender de la nube, lo que resulta útil en entornos con requisitos de privacidad.
- Refactorización y revisión de código: puede emplearse para sugerir mejoras estructurales o detectar patrones problemáticos en bases de código existentes.
- Generación de tests unitarios: dado su enfoque en ingeniería de software, es candidato para producir pruebas a partir de firmas de funciones y documentación.
- Automatización de pipelines de CI/CD: puede integrarse como paso de generación o corrección de código dentro de flujos automatizados, siempre que se valide su salida.
- Chat de soporte técnico para desarrolladores: su naturaleza conversacional permite construir asistentes que respondan dudas sobre APIs y fragmentos de código en diálogos multi-turno.
- Prototipado rápido de herramientas de desarrollo: al ser un modelo compacto (repo de 6,1 GB en GGUF), permite experimentar con asistentes de código en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que no se especifican las cuantizaciones GGUF incluidas. Como referencia, un repo GGUF de 6,1 GB sugiere que las variantes más comprimidas caben en GPUs con 8 GB de VRAM; las cuantizaciones de mayor precisión requerirían más memoria.
- GPU recomendadas: no disponible. Por el tamaño del repo, es plausible su ejecución en GPUs de consumo (RTX 3060/4060 en adelante) con cuantizaciones bajas, pero no hay confirmación oficial.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantizaciones Q4/Q5, pero no confirmado.
- Opciones de despliegue: llama.cpp (soportado por el formato GGUF) y endpoints de Hugging Face (tag `endpoints_compatible`). vLLM, TGI u Ollama no están confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, parámetros activos) que permitan una comparación rigurosa con alternativas. Se indica a continuación una comparación estructural mínima basada únicamente en información verificable.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LAT-SWE-1-9B-Preview | 16,2 B (MoE) | no disponible | Apache 2.0 | GGUF | Especializado en SWE, acceso gated |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos suficientes para comparar |

## Limitaciones y advertencias

- Es una versión preview: su comportamiento puede cambiar y no debe asumirse estabilidad para producción sin validación.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de despliegues.
- No se han publicado datos sobre sesgos, alucinación ni evaluación de seguridad.
- No se dispone de información sobre el contexto máximo soportado, lo que impide planificar su uso en tareas que requieran ventanas largas.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado de Qwen conviene verificar las obligaciones de atribución de la familia base.
- El uso de weight surgery sin documentación pública del proceso dificulta auditar qué comportamientos del modelo base se han conservado o alterado.
- No hay evidencia publicada de su rendimiento en benchmarks de código, por lo que las expectativas deben calibrarse con pruebas propias.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/LatticeAG/LAT-SWE-1-9B-Preview)
