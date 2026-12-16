# farc077/Mikala_Hazelwood_KREA2

## Resumen

Mikala_Hazelwood_KREA2 es un adaptador LoRA de generación de texto a imagen publicado por el usuario farc077 sobre el modelo base krea/Krea-2-Raw. Su propósito es reproducir la apariencia de la persona representada en el conjunto de datos de entrenamiento (Mikala Hazelwood) mediante una única palabra de activación ("M1K4L4HW"), técnica conocida como one-shot LoRA. El adaptador se entrenó con la plataforma oneshotlora.com y se distribuye en un repositorio de 0,2 GB.

El modelo resuelve un caso de uso muy concreto: la generación de imágenes fotorrealistas consistentes de un sujeto concreto bajo distintas indicaciones textuales (ropa, entorno, pose, iluminación). Los ejemplos de la model card muestran prompts descriptivos en inglés que combinan indumentaria y escenario, lo que indica que el LoRA se activa con el token mencionado y responde a descripciones de escena.

Por su naturaleza, no es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que debe cargarse junto con el modelo base Krea-2-Raw en un pipeline de difusión. No hay información pública sobre arquitectura interna del adaptador, número de parámetros ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto a imagen; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (tamaño del repositorio: 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | other |
| Formato de pesos | no disponible (repositorio de 0,2 GB; previsiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA destinado a un modelo de difusión texto a imagen identificado como krea/Krea-2-Raw. La técnica one-shot LoRA, según la referencia a oneshotlora.com que aparece en la model card, consiste en entrenar el adaptador con un conjunto muy reducido de imágenes del sujeto objetivo, de modo que el modelo base aprenda a asociar un token de activación concreto con la identidad visual de esa persona.

No se dispone de información sobre el número de imágenes de entrenamiento, el número de pasos, la tasa de aprendizaje, el rango del adaptador, la composición del dataset ni si se aplicaron técnicas de regularización o aumento de datos. Tampoco hay datos sobre el proceso de entrenamiento del modelo base Krea-2-Raw en la información proporcionada.

## Capacidades

- Generación de imágenes fotorrealistas de un sujeto concreto condicionada por texto en inglés.
- Activación mediante la palabra clave "M1K4L4HW", que debe incluirse en el prompt para invocar la identidad aprendida.
- Control de indumentaria, entorno, pose y encuadre mediante descripciones textuales (los ejemplos incluyen camisa formal con blazer en oficina, vestido pastel en un campo de hierba y camiseta con vaqueros ante una pared).
- Integración en pipelines de difusión estándar compatibles con el modelo base Krea-2-Raw.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de retratos de identidad consistente para proyectos creativos: el LoRA permite producir variaciones del mismo sujeto en distintos escenarios manteniendo rasgos faciales, útil para storyboards, cómics o material de marca personal.
- Pruebas de vestuario y estilismo virtual: los prompts de ejemplo muestran combinaciones de ropa y contexto, de modo que el adaptador sirve para previsualizar conjuntos sobre un sujeto fijo antes de una sesión fotográfica real.
- Creación de avatares y material promocional: al fijar la identidad con el token "M1K4L4HW", se pueden generar imágenes coherentes para perfiles, banners o publicaciones sin repetir sesiones de fotos.
- Prototipado rápido en flujos ComfyUI: los nombres de fichero de los ejemplos (ComfyUI_temp_...) indican que el adaptador se probó en ComfyUI, por lo que encaja en flujos de trabajo nodales con el modelo base Krea-2-Raw.
- Ilustración de escenas narrativas: combinando el token de activación con descripciones de entorno (campo de hierba, oficina, exterior) se pueden ilustrar secuencias con un personaje reconocible.
- Experimentación académica con one-shot LoRA: el artefacto sirve como caso de estudio de adaptadores de bajo rango entrenados con muy pocas imágenes y de su comportamiento ante prompts descriptivos.
- Generación de material para moodboards: útil para explorar paletas, localizaciones y estilos sobre una identidad concreta antes de producir imágenes finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Krea-2-Raw, no del adaptador (0,2 GB adicionales sobre el modelo base).
- GPU recomendadas: no disponible; al tratarse de un LoRA sobre un modelo de difusión, se requiere la VRAM necesaria para el modelo base completo.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en sí ocupa poco, pero la viabilidad depende del modelo base.
- Opciones de despliegue: ComfyUI (evidenciado por los nombres de fichero de los ejemplos); otros entornos compatibles con LoRA sobre el modelo base no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| farc077/Mikala_Hazelwood_KREA2 | LoRA texto a imagen sobre Krea-2-Raw | no disponible (repo de 0,2 GB) | no aplica | other | Hugging Face, 0 descargas, 0 likes |
| krea/Krea-2-Raw | Modelo base de difusión texto a imagen | no disponible | no aplica | no disponible | Hugging Face (referenciado como base_model) |
| Otros LoRA one-shot de oneshotlora.com | LoRA texto a imagen | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- El modelo reproduce la apariencia de una persona real identificada por nombre (Mikala Hazelwood); su uso puede afectar a derechos de imagen y a normativa de protección de datos, y el propio autor advierte de que el usuario es responsable de cumplir la legislación aplicable.
- Riesgo de uso indebido: los LoRA de identidad pueden emplearse para suplantación o generación de contenido no consentido; no se documentan salvaguardas técnicas.
- No hay información sobre sesgos, calidad de generación, fidelidad de identidad ni tasa de alucinación visual.
- El adaptador requiere el modelo base krea/Krea-2-Raw; no es autónomo y no funcionará con otras arquitecturas de difusión.
- Los prompts de ejemplo están en inglés y no se documenta el comportamiento con otros idiomas.
- Repositorio sin descargas ni likes y creado en 2026-12-15: no hay evidencia pública de validación por la comunidad.
- No se especifica el formato de pesos ni el rango del adaptador, lo que dificulta reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/farc077/Mikala_Hazelwood_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Plataforma de entrenamiento citada: https://oneshotlora.com
