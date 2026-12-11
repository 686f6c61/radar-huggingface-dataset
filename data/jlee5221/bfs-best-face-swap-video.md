# jlee5221/BFS-Best-Face-Swap-Video

## Resumen

BFS-Best-Face-Swap-Video es un adaptador LoRA de tipo IC-LoRA (in-context LoRA) publicado por el usuario jlee5221 sobre los modelos de generación de vídeo Lightricks LTX-2.3 y LTX-2.5. Su función es realizar intercambio de identidad facial (face swap) y de cabeza (head swap) en vídeo, tomando la identidad de un primer fotograma de referencia y aplicándola a lo largo de una secuencia de vídeo guiada. Se distribuye a través de la librería diffusers y se etiqueta con el pipeline image-to-video.

El modelo resuelve un problema concreto de posproducción y efectos visuales: transferir una identidad facial consistente entre fotogramas manteniendo el movimiento del vídeo guía, mediante una técnica que el autor denomina "Frame 0 Anchoring" y, en su versión V3, un flujo de trabajo con plantilla persistente. El repositorio ocupa 13,4 GB, lo que refleja que incluye los pesos del adaptador junto con material de ejemplo en vídeo.

Es relevante por su enfoque práctico orientado a flujos de VFX y prototipado cinematográfico, aunque su adopción es todavía muy limitada (0 descargas y 0 likes en el momento de la consulta) y su licencia, la LTX-2 Community License Agreement, impone restricciones de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (IC-LoRA) sobre modelos de difusión de vídeo LTX-2.3 y LTX-2.5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | ltx-2-community-license-agreement (etiquetada como "other") |
| Formato de pesos | no disponible (repo de 13,4 GB, compatible con diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA concebido para inyectarse en los modelos base de difusión de vídeo de Lightricks (LTX-2.3 y LTX-2.5). La etiqueta ic-lora indica que se trata de un LoRA de contexto (in-context), diseñado para condicionar la generación a partir de una referencia visual, en este caso la identidad facial del primer fotograma. La técnica de "Frame 0 Anchoring" descrita por el autor sugiere que el adaptador ancla la identidad a partir del fotograma inicial y la propaga siguiendo el movimiento del vídeo guía.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones de decodificación o atención específicas más allá del propio mecanismo de anclaje al primer fotograma y del flujo de plantilla persistente introducido en la versión V3. Toda esta información debe considerarse no disponible.

## Capacidades

- Intercambio de identidad facial en vídeo: transfiere el rostro de un fotograma de referencia a lo largo de una secuencia.
- Intercambio de cabeza (head swap): sustituye la cabeza completa, no solo el rostro.
- Vídeo a vídeo (video-to-video): sigue el movimiento de un vídeo guía preservando la identidad proporcionada.
- Imagen a vídeo (image-to-video): genera vídeo condicionado por una imagen de referencia.
- Anclaje al primer fotograma (Frame 0 Anchoring): mantiene la coherencia de identidad a partir del fotograma inicial.
- Flujo de plantilla persistente (V3): permite reutilizar una plantilla de identidad en múltiples generaciones.
- Compatibilidad con dos modelos base: LTX-2.3 y LTX-2.5.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni procesamiento de audio o texto generativo, al tratarse de un modelo de generación de vídeo.

## Casos de uso

- Posproducción de VFX: sustituir la identidad de un actor por la de un doble en secuencias de acción, manteniendo el movimiento original del vídeo guía gracias al anclaje al primer fotograma.
- Prototipado cinematográfico: generar versiones preliminares de escenas con una identidad concreta antes del rodaje, para validar casting o continuidad visual.
- Investigación sobre identidad digital: estudiar la consistencia de la transferencia de rostro entre fotogramas en entornos controlados y con consentimiento explícito.
- Previsualización de dobles de riesgo: aplicar la identidad del actor principal sobre el metraje de un especialista para evaluar la integración en escena.
- Creación de contenido con plantilla persistente: reutilizar una identidad fija en varias tomas mediante el flujo V3, útil para series de clips con el mismo personaje.
- Pruebas de coherencia temporal: evaluar cómo se comporta el adaptador en secuencias largas y con movimiento complejo, comparando LTX-2.3 frente a LTX-2.5.
- Demostraciones técnicas y divulgación: reproducir los ejemplos publicados por el autor para ilustrar técnicas de anclaje de identidad en vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al apoyarse en los modelos base LTX-2.3 y LTX-2.5, los requisitos vendrán determinados por estos, no por el adaptador LoRA en sí.
- GPU recomendadas: no disponible; para modelos de difusión de vídeo de esta categoría suelen requerirse GPU de gama alta (A100, H100 o RTX 4090), pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente aquí).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un adaptador LoRA específico para LTX-2.3 y LTX-2.5, por lo que su comparación natural serían otros LoRA de face swap o head swap sobre los mismos modelos base, para los cuales no hay datos disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BFS-Best-Face-Swap-Video | no disponible | no disponible | no disponible | ltx-2-community-license-agreement | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso ético y consentimiento: el autor exige consentimiento legal explícito y derechos sobre la imagen de cualquier persona procesada; el uso indebido de identidades ajenas puede tener consecuencias legales.
- Riesgo de suplantación: la tecnología de face swap y head swap es susceptible de uso malintencionado (deepfakes); el autor declara no asumir responsabilidad por el mal uso.
- Licencia restrictiva: la LTX-2 Community License Agreement puede limitar el uso comercial; es necesario revisar sus términos antes de cualquier despliegue en producción.
- Sesgos: no se documentan, pero al depender de los modelos base LTX-2.3 y LTX-2.5, heredará los sesgos de estos en cuanto a representación de rostros, etnias, edades y géneros.
- Alucinación visual: en generación de vídeo pueden aparecer artefactos, inconsistencias de identidad entre fotogramas o deformaciones, especialmente en movimientos rápidos o ángulos extremos.
- Madurez: el repositorio registra 0 descargas y 0 likes, sin validación independiente de la comunidad; la información técnica publicada es escasa.
- Idiomas y contexto: no se dispone de datos sobre soporte multilingüe ni sobre longitud de contexto, al no ser un modelo de lenguaje.
- Autoría confusa: la model card menciona a "Alissonerdx" como creador, mientras que el repositorio figura bajo el usuario jlee5221; conviene verificar la procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/jlee5221/BFS-Best-Face-Swap-Video
- Modelo base LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Vídeo de ejemplo del flujo V3: https://www.youtube.com/watch?v=HBp03iu7wLA
- Ejemplos de vídeo V1: https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap-Video/resolve/main/examples/1.mp4 (y sucesivos 2.mp4 a 8.mp4)
- Ejemplos LTX-2.5: https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap-Video/resolve/main/examples/ltx-25-1.mp4 (y ltx-25-2.mp4)
