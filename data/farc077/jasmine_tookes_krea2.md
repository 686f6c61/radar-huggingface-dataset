# farc077/Jasmine_Tookes_KREA2

## Resumen

Jasmine_Tookes_KREA2 es un adaptador LoRA de generación de imágenes texto-a-imagen publicado por el usuario farc077, entrenado sobre el modelo base krea/Krea-2-Raw. El adaptador está orientado a la generación de retratos fotorrealistas con la identidad de la modelo Jasmine Tookes, según indica la propia model card. Se trata de un LoRA de tipo ONESHOTLORA, generado mediante la plataforma oneshotlora.com, lo que sugiere un entrenamiento rápido y de un solo paso sobre un conjunto reducido de imágenes de referencia.

El repositorio ocupa 0,2 GB, un tamaño coherente con un adaptador LoRA (pesos de bajo rango) y no con un modelo completo. La ficha se publica con la etiqueta de pipeline text-to-image y el trigger word J45M1N3T, que debe incluirse en el prompt para activar la identidad aprendida. No se documentan datos de arquitectura del adaptador (rango, alpha, capas objetivo) ni información sobre el proceso de entrenamiento.

La relevancia de este modelo es limitada y muy específica: sirve como ejemplo de personalización de un modelo de difusión para una identidad concreta, pero carece de documentación técnica, de benchmarks y de una licencia clara más allá de "other". Su uso en producción plantea dudas legales y éticas evidentes al tratarse de la imagen de una persona real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre krea/Krea-2-Raw; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (repositorio de 0,2 GB, compatible con un adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | other |
| Formato de pesos | No disponible (el repositorio contiene 0,2 GB; no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea/Krea-2-Raw para modificar su comportamiento sin reentrenar todos los pesos. La model card no especifica el rango, el alpha, las capas objetivo ni la tasa de aprendizaje empleados. Tampoco se detalla la arquitectura interna del modelo base, más allá de que es un modelo de difusión para texto-a-imagen.

El entrenamiento se realizó con la herramienta oneshotlora.com, etiquetada como ONESHOTLORA, lo que indica un flujo de ajuste rápido sobre un conjunto pequeño de imágenes de la persona representada. No se publican el número de imágenes de entrenamiento, el número de pasos, la resolución ni la composición del dataset. Tampoco hay información sobre regularización, técnicas de mitigación de sobreajuste ni evaluaciones cuantitativas del adaptador.

## Capacidades

- Generación de imágenes fotorrealistas de retratos con la identidad de Jasmine Tookes, activada mediante el trigger word J45M1N3T.
- Control de vestuario, pose, escenario e iluminación mediante prompts de texto en inglés, según los ejemplos de la model card (camisa formal con blazer en oficina, vestido rosa en un campo, camiseta blanca y vaqueros).
- Integración con flujos de ComfyUI, a juzgar por los nombres de fichero de las imágenes de ejemplo (ComfyUI_temp_...).
- No se documentan capacidades de edición de imagen, inpainting, control por pose o profundidad, ni soporte multilingüe de prompts.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de generación de imágenes).

## Casos de uso

- Generación de retratos de estudio para pruebas de concepto visual: el adaptador permite obtener imágenes consistentes de la identidad con prompts descriptivos de vestuario y escenario, útil para validar pipelines de personalización de modelos de difusión.
- Experimentación con LoRA de identidad en ComfyUI: los ejemplos de la model card muestran flujos de trabajo con nodos de ComfyUI, por lo que el adaptador sirve como caso de estudio de cómo se comporta un ONESHOTLORA sobre Krea-2-Raw.
- Evaluación comparativa de técnicas de personalización: investigadores pueden comparar la fidelidad de identidad y la flexibilidad de prompts de este LoRA frente a otros adaptadores entrenados con más datos o con regularización.
- Creación de material visual para proyectos de moda o publicidad en fase de prototipado, siempre que se cuente con autorización expresa de la persona representada y se cumplan las obligaciones legales de imagen.
- Pruebas de robustez de prompts: el adaptador permite estudiar cómo responde la identidad aprendida ante cambios de vestuario, iluminación y fondo, lo que resulta útil para analizar el grado de sobreajuste del LoRA.
- Docencia y demostraciones sobre difusión y LoRA: por su tamaño reducido (0,2 GB) y su trigger word explícito, es un ejemplo sencillo para explicar cómo funciona un adaptador de bajo rango en un modelo texto-a-imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica. Al ser un LoRA de 0,2 GB, la VRAM vendrá determinada casi por completo por el modelo base krea/Krea-2-Raw, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. Dependerá del modelo base; no se indica ninguna GPU concreta.
- Cabe en GPU de consumo: no disponible. No se confirma ni se descarta.
- Opciones de despliegue: ComfyUI (inferido de los nombres de fichero de las imágenes de ejemplo). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jasmine_Tookes_KREA2 | LoRA sobre Krea-2-Raw | No disponible (repo de 0,2 GB) | No aplica | No disponible | other | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA de identidad sobre modelos de difusión | LoRA | Variable | No aplica | No disponible | Variable | No disponible en la información proporcionada |
| Modelos texto-a-imagen base (p. ej. Krea-2-Raw) | Modelo de difusión completo | No disponible | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. La comparación cualitativa se limita a señalar que este adaptador es específico de una identidad y depende del modelo base krea/Krea-2-Raw, mientras que los modelos base generan imágenes genéricas sin identidad fija.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al tratarse de un LoRA entrenado sobre imágenes de una persona concreta, puede reproducir sesgos de género, etnia y estética presentes en el dataset de entrenamiento y en el modelo base.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de artefactos, deformaciones anatómicas y pérdida de fidelidad de identidad, especialmente con prompts alejados de los ejemplos de la model card.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés; no se documenta soporte para otros idiomas. No hay información sobre la longitud máxima de prompt.
- Restricciones de licencia: la licencia es "other" sin texto adjunto en la información disponible, por lo que no se conocen los términos exactos de uso comercial. La model card indica que los usuarios son responsables de cumplir las leyes aplicables y prohíbe usos ilícitos.
- Uso de la imagen de una persona real: el adaptador reproduce la identidad de Jasmine Tookes. Su uso para fines comerciales, publicidad, contenido engañoso o difamatorio puede vulnerar derechos de imagen y normativas de protección de datos; se requiere autorización expresa.
- Caveats para producción: ausencia de benchmarks, de documentación de entrenamiento y de especificación de hiperparámetros del LoRA; 0 descargas y 0 likes en Hugging Face; el adaptador depende por completo de la disponibilidad y licencia del modelo base krea/Krea-2-Raw.
- Riesgo de sobreajuste: al ser un ONESHOTLORA entrenado con un conjunto presumiblemente pequeño, puede mostrar poca flexibilidad ante poses, ángulos o expresiones no vistas durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/farc077/Jasmine_Tookes_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Plataforma de entrenamiento: https://oneshotlora.com
