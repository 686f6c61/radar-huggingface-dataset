# andreaskrein/flux-2-klein-4B_T2I_512px

## Resumen

`andreaskrein/flux-2-klein-4B_T2I_512px` es una implementación experimental en formato Nuke (`.cat`) del modelo de generación de imágenes texto-a-imagen FLUX.2-klein-4B de Black Forest Labs. El autor, andreaskrein, publica este artefacto como un *trace* TorchScript pensado para su uso dentro del nodo de inferencia de Nuke, el software de composición digital de Foundry ampliamente utilizado en postproducción audiovisual. No se trata de un modelo entrenado desde cero, sino de un adaptador/export del modelo base que permite ejecutar FLUX.2-klein-4B dentro del ecosistema Nuke sin depender de Python externo.

El modelo base, FLUX.2-klein-4B, pertenece a la familia FLUX.2 de Black Forest Labs y, por el sufijo "klein" y el tamaño de 4B parámetros, corresponde a la variante compacta y destilada de la familia, orientada a inferencia rápida y a despliegue en hardware modesto. La exportación está fijada a una resolución de 512 px, lo que sugiere que el artefacto está calibrado para generar imágenes cuadradas de 512×512 píxeles.

La relevancia de esta ficha es acotada pero concreta: para estudios y artistas de VFX que trabajan en Nuke, este paquete ofrece una vía de integrar un modelo de difusión moderno en flujos de trabajo de composición sin salir de la aplicación. El repositorio ocupa 15,9 GB, coherente con pesos en precisión completa o alta de un modelo de 4B parámetros junto con los artefactos TorchScript asociados. Se publica bajo licencia Apache 2.0, aunque la propia model card advierte de que los pesos preentrenados subyacentes pueden estar sujetos a condiciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (familia FLUX.2, variante klein), exportado como trace TorchScript para Nuke |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto de texto en el sentido de LLM) |
| Tipos de cuantizacion | no disponible (el artefacto es un trace TorchScript; no se documentan variantes GGUF, FP8 ni INT8) |
| Idiomas soportados | no disponible (no se documentan; los prompts de texto dependen del codificador de texto del modelo base) |
| Licencia | Apache 2.0 (con advertencia sobre licencias de los pesos base) |
| Formato de pesos | TorchScript trace empaquetado como `.cat` para Nuke; el repo ocupa 15,9 GB |

## Arquitectura y entrenamiento

El artefacto no documenta arquitectura propia: es un *trace* TorchScript del modelo FLUX.2-klein-4B. FLUX.2 es la segunda generación de la familia FLUX de Black Forest Labs, que emplea un transformer de difusión (DiT) con atención conjunta texto-imagen, junto con un codificador de texto y un decodificador VAE. La variante "klein" es la versión destilada y de menor tamaño de la familia, diseñada para reducir pasos de muestreo y requisitos de cómputo. El trace fija el grafo de cómputo a una resolución de salida de 512 px, lo que implica que el modelo exportado no admite cambios dinámicos de resolución sin re-exportar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o preferencias, ya que la model card del adaptador no los detalla y remite al repositorio original de FLUX.2-klein-4B. Tampoco se documentan innovaciones técnicas específicas de esta exportación más allá del propio empaquetado TorchScript para Nuke. Cualquier dato sobre destilación, pasos de inferencia o scheduler debe consultarse en la model card del modelo base.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) a resolución fija de 512×512 píxeles.
- Integración nativa en Nuke mediante el nodo de inferencia basado en `.cat`, lo que permite usar el modelo dentro de un flujo de composición sin scripts externos.
- Ejecución como grafo TorchScript, lo que facilita el despliegue en entornos donde no se quiere gestionar dependencias de Python.
- No se documentan capacidades de edición de imagen, inpainting, control por imagen de referencia ni variantes image-to-image en este artefacto.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión).
- Capacidades multilingües: no documentadas; dependen del codificador de texto del modelo base.
- No se documenta modo "thinking", visión, audio ni otras capacidades especiales.

## Casos de uso

- Previsualización rápida en composición: un artista puede generar imágenes de referencia a 512 px directamente en Nuke para evaluar encuadres, iluminación o paletas antes de pasar a render final. La resolución fija y el tamaño compacto del modelo lo hacen adecuado para iteración rápida.
- Creación de *matte paintings* y fondos: el modelo puede producir fondos conceptuales que luego se integran en capas de composición, aprovechando que el resultado se genera dentro del mismo proyecto de Nuke.
- Storyboarding y previsualización de secuencias: para equipos de dirección que necesitan visualizar planos de forma ágil, el nodo permite generar variaciones de una escena a partir de descripciones textuales sin salir del pipeline.
- Generación de texturas y elementos de set: a 512 px, las salidas pueden servir como texturas de baja resolución o como base para *upscaling* posterior en el flujo de trabajo.
- Pruebas de concepto de integración IA en VFX: estudios que evalúan incorporar difusión en su pipeline pueden usar este artefacto como banco de pruebas controlado, con la ventaja de que el grafo está fijado y es reproducible.
- Docencia y formación en composición: al estar empaquetado como `.cat`, permite demostrar generación por IA en Nuke sin configurar entornos de Python, lo que simplifica talleres y cursos.
- Automatización de variantes de diseño: en publicidad o motion graphics, se pueden generar múltiples propuestas visuales a partir de un mismo prompt para revisión del cliente, siempre que la resolución de 512 px sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 15,9 GB, lo que sugiere pesos en FP16/BF16 o similar; en ese caso, la inferencia requeriría del orden de 10-16 GB de VRAM, pero es una estimación, no un dato documentado.
- GPU recomendadas: no documentadas. Por el tamaño de 4B parámetros y el formato TorchScript, se puede esperar que funcione en GPUs de gama alta para estaciones de trabajo (RTX 4090, RTX A6000, A100) y probablemente en GPUs consumer con 16 GB o más, aunque no hay confirmación del autor.
- ¿Cabe en GPU consumer? Probablemente sí en tarjetas con 16 GB o más de VRAM, pero no está confirmado en la información disponible.
- Opciones de despliegue: el artefacto está diseñado específicamente para Nuke Inference mediante el nodo `.cat`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs, no a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andreaskrein/flux-2-klein-4B_T2I_512px | 4B (base) | 512×512 fija | TorchScript `.cat` (Nuke) | Apache 2.0 (con caveats) | Hugging Face, 20 descargas |
| black-forest-labs/FLUX.2-klein-4B (base) | 4B | no disponible en esta ficha | safetensors (presumible) | según repo original | Hugging Face |
| Otras variantes FLUX.2 de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (modelos de difusión texto-a-imagen de ~4B parámetros) no está disponible en la información proporcionada. La diferencia clave de este artefacto frente al modelo base es el empaquetado para Nuke y la resolución fija, no el rendimiento del modelo en sí.

## Limitaciones y advertencias

- Resolución fija de 512×512: el trace está calibrado para esa resolución; no se documenta soporte para otras resoluciones o relaciones de aspecto.
- Carácter experimental: la model card lo describe explícitamente como "experimental", lo que desaconseja su uso en producción sin validación previa.
- Licencia: aunque el código del `.cat` es Apache 2.0, los pesos preentrenados, los datos de entrenamiento y las dependencias pueden tener restricciones adicionales, incluidas no comerciales. El usuario es responsable de verificar la licencia del modelo base FLUX.2-klein-4B antes de un uso comercial.
- Sin garantías legales: el autor declina responsabilidad legal sobre los resultados generados.
- Sesgos y alucinaciones: no documentados en esta ficha; los modelos de difusión pueden reproducir sesgos de sus datos de entrenamiento y generar contenido inexacto o no solicitado.
- Idiomas: no se documenta qué idiomas acepta el codificador de texto; la calidad con prompts en castellano no está verificada.
- Ecosistema cerrado: el artefacto está pensado para Nuke; fuera de ese entorno su utilidad es limitada y requeriría conversión.
- Madurez: 20 descargas y 0 likes indican un artefacto muy poco validado por la comunidad; no hay evidencia de robustez en distintos casos de uso.
- Sin benchmarks: no hay métricas publicadas que permitan comparar su calidad frente al modelo base u otras alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andreaskrein/flux-2-klein-4B_T2I_512px
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio del proyecto para Nuke: https://github.com/andreaskrein/flux-2-klein-4B-for-Nuke
- Referencia de creación de catfiles de Foundry (Nuke): https://learn.foundry.com/nuke/developers/14.0/catfilecreationreferenceguide/introduction.html
