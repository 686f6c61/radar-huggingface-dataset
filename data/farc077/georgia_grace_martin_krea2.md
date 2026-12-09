# farc077/Georgia_Grace_Martin_KREA2

## Resumen

Georgia_Grace_Martin_KREA2 es un adaptador LoRA de tipo text-to-image publicado por el usuario farc077 en Hugging Face. Se trata de un LoRA de identidad (etiquetado como ONESHOTLORA) entrenado sobre el modelo base Krea-2-Raw, con el objetivo de reproducir el rostro y la apariencia de una persona concreta, identificada en la model card como Georgia Grace Martin. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

El modelo no introduce una arquitectura nueva: hereda íntegramente la del modelo base Krea-2-Raw y solo añade pesos de adaptación de bajo rango que se aplican durante la inferencia. Su función práctica es la de un "personaje" o "influencer" reutilizable: permite generar imágenes fotorrealistas de esa identidad en distintos escenarios (oficina, exterior, ropa variada) mediante prompts en lenguaje natural, usando la palabra de activación G30RG14GM.

La relevancia de esta ficha es limitada en términos de investigación: se trata de un artefacto comunitario con cero descargas y cero likes en el momento de la consulta, sin documentación técnica sobre el dataset de entrenamiento, sin benchmarks y con una licencia genérica "other" que no aclara los términos de uso comercial. Es útil, eso sí, como ejemplo del ecosistema de LoRAs de identidad generados con herramientas automáticas como OneShotLoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión Krea-2-Raw |
| Parámetros totales | no disponible (el repo pesa 0,2 GB; el modelo base no se incluye) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto textual declarada) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en el formato propio del repo; no se documentan variantes GGUF ni FP8) |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | other (términos no especificados en la model card) |
| Formato de pesos | no disponible (repo de 0,2 GB; presumiblemente safetensors de LoRA, no confirmado en la información) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Krea-2-Raw, un modelo de difusión texto-a-imagen del que esta ficha no dispone de detalles arquitectónicos (número de parámetros, tipo de backbone, tokenizador de texto). El LoRA añade matrices de bajo rango a determinadas capas del modelo base, de modo que la inferencia requiere cargar Krea-2-Raw y aplicar el adaptador encima; el repositorio de 0,2 GB contiene únicamente los pesos del adaptador.

Según la model card, el entrenamiento se realizó con la herramienta OneShotLoRA (oneshotlora.com), una plataforma que automatiza la creación de LoRAs de identidad a partir de un conjunto reducido de imágenes de referencia. No se documenta el número de imágenes de entrenamiento, el número de pasos, la tasa de aprendizaje, la resolución ni si hubo regularización o captioning automático. Tampoco se indica si se aplicaron técnicas como LoRA de rango variable, textual inversion o DreamBooth. La única información operativa es la palabra de activación G30RG14GM, que debe incluirse en el prompt para activar la identidad aprendida.

## Capacidades

- Generación de imágenes fotorrealistas de una identidad concreta (Georgia Grace Martin) a partir de prompts en lenguaje natural.
- Control de vestuario y entorno mediante descripción textual: los ejemplos de la model card cubren camisa formal con blazer en oficina, vestido rosa con cárdigan en un campo de hierba y camiseta blanca con vaqueros ante una pared.
- Control de pose y mirada: los prompts de ejemplo especifican "standing", "sitting" y "looking at the camera".
- Composición de escenas exteriores e interiores, con iluminación y fondo descritos en el prompt.
- Integración en flujos de trabajo de ComfyUI, como indican los nombres de los ficheros de salida de los ejemplos (ComfyUI_temp_zvyqz_*.png).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking: es un modelo puramente texto-a-imagen.
- Capacidad multilingüe: no disponible; los ejemplos están en inglés y no se declaran otros idiomas.

## Casos de uso

- Creación de un personaje virtual consistente para redes sociales: usar la palabra de activación G30RG14GM junto con descripciones de vestuario y escenario para generar un feed coherente de una misma identidad sin repetir sesiones de fotos.
- Pruebas de vestuario y estilismo: generar a la misma persona con distintas prendas (camisa formal, vestido, camiseta) para evaluar combinaciones antes de una producción real.
- Storyboards y previsualización audiovisual: producir viñetas fotorrealistas de un personaje en localizaciones distintas (oficina, campo, exterior urbano) para presentar una idea a un cliente.
- Mockups de marketing con persona: generar imágenes de una figura concreta para campañas internas o demos, siempre que la licencia y el consentimiento de la persona representada lo permitan.
- Ilustración de contenidos editoriales: acompañar artículos o posts con imágenes de un personaje recurrente, manteniendo la coherencia visual entre entregas.
- Experimentación con pipelines de difusión en ComfyUI: servir como caso de prueba para flujos que combinan modelo base, LoRA de identidad y nodos de postprocesado, dado que los ejemplos del autor se generaron en ese entorno.
- Investigación sobre LoRAs de identidad: analizar cómo un adaptador de 0,2 GB modifica el comportamiento de un modelo base y hasta qué punto generaliza a poses y fondos no vistos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, similitud facial, etc.) ni comparaciones con otros LoRAs de identidad.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador por separado; el consumo vendrá determinado por el modelo base Krea-2-Raw, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un LoRA sobre un modelo de difusión, se necesitará al menos la VRAM que exija Krea-2-Raw en la precisión elegida.
- ¿Cabe en GPU de consumo? No disponible; depende enteramente del modelo base.
- Opciones de despliegue: ComfyUI es el entorno empleado por el autor según los nombres de los ficheros de ejemplo. No se documentan otros entornos (Diffusers, Automatic1111, InvokeAI, vLLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Georgia_Grace_Martin_KREA2 | LoRA de identidad sobre Krea-2-Raw | no disponible (repo 0,2 GB) | no aplica | other | Hugging Face, 0 descargas |
| LoRAs de identidad en Civitai | LoRA sobre SDXL, SD 1.5, Flux, etc. | variable (típicamente 10-200 MB) | no aplica | variable según autor | Amplia comunidad, miles de adaptadores |
| DreamBooth sobre SDXL | Fine-tuning completo o parcial | ~2,6 mil millones (SDXL base) | no aplica | CreativeML OpenRAIL++-M | Diffusers, documentación oficial |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada; la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia "other" no especifica términos de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- El modelo reproduce la identidad de una persona real (Georgia Grace Martin). Su uso puede infringir derechos de imagen, privacidad o publicidad en función de la jurisdicción; la model card declara que el usuario es el único responsable del cumplimiento legal.
- Riesgo de deepfakes y de uso no consentido de la imagen de la persona representada; no se documenta ningún mecanismo de consentimiento verificable.
- No se documenta el dataset de entrenamiento, por lo que se desconocen sesgos de representación (edad, etnia, complexión) inducidos por las imágenes de referencia.
- Al ser un LoRA de identidad, la generalización fuera de las condiciones vistas en entrenamiento (ángulos extremos, iluminación muy dura, expresiones no cubiertas) puede degradarse; no hay métricas que lo cuantifiquen.
- El modelo no incluye filtros de seguridad propios más allá de los del modelo base; la moderación de contenido generado recae en el pipeline del usuario.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad, mantenimiento ni validación independiente.
- No se declaran idiomas soportados; los prompts de ejemplo están en inglés y no hay garantía de que funcione igual de bien en castellano.
- El repositorio no incluye el modelo base; hay que descargar Krea-2-Raw por separado y verificar su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farc077/Georgia_Grace_Martin_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Herramienta de entrenamiento citada: https://oneshotlora.com
