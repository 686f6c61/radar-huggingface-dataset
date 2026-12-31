# beatapi/wan2.2-i2v-14b-orbit-shot-lora

## Resumen

`beatapi/wan2.2-i2v-14b-orbit-shot-lora` es un paquete de adaptadores LoRA (dos archivos de rango 16) para el modelo de difusion de vídeo `Wan-AI/Wan2.2-I2V-A14B`, orientados a control de cámara: generan rotaciones orbitales suaves de 180° y 360° alrededor de un objeto o personaje a partir de una imagen de entrada. Lo publica el usuario `beatapi`, que lo distribuye junto a un flujo de trabajo de ComfyUI preconfigurado y con verificación SHA-256 de los pesos.

El paquete sigue la arquitectura Mixture-of-Experts de Wan 2.2: incluye un LoRA para el experto de "alto ruido" y otro para el de "bajo ruido", aplicados en dos etapas de muestreo (10 pasos High + 10 pasos Low con `uni_pc` y CFG 3.5). Cada archivo tiene 800 tensores en BF16 y rango 16, con 146,34 MB por archivo (unos 0,3 GB en total para el repositorio).

Su relevancia práctica es que el control de trayectoria de cámara en vídeo generativo es difícil de conseguir solo con prompts; un LoRA especializado con la frase gatillo `orbit 360` / `orbit 180` aporta consistencia de movimiento sin reentrenar el modelo base. Es de uso directo sobre el modelo base de 14B (no es un modelo autónomo: requiere Wan-AI/Wan2.2-I2V-A14B para inferir).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base Wan-AI/Wan2.2-I2V-A14B, que emplea una arquitectura Mixture-of-Experts con expertos de alto y bajo ruido |
| Parámetros totales | No disponible como modelo completo (adaptador LoRA: rango 16, 800 tensores por archivo; 1,6 millones de parámetros aproximados por archivo, no confirmado en la información disponible) |
| Parámetros activos | No disponible (el adaptador no declara routing; el base es MoE según el nombre `A14B`) |
| Longitud de contexto | No disponible (es un modelo de difusión de vídeo, no un modelo de lenguaje; la longitud efectiva la marca el número de fotogramas, recomendado 81) |
| Tipos de cuantización | No disponible (los pesos publicados están en BF16; el modelo base puede cuantizarse con herramientas externas, no documentado aquí) |
| Idiomas soportados | No disponibles (entradas multi-modales de texto/imagen; el prompt se escribe en inglés en los ejemplos recomendados) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), más `workflow_comfyui.json` para ComfyUI |

## Arquitectura y entrenamiento

El repositorio contiene dos adaptadores LoRA de rango 16 entrenados sobre los dos expertos MoE del modelo base `Wan-AI/Wan2.2-I2V-A14B`: `wan22_14b_i2v_orbit_high_noise.safetensors` (experto de alto ruido) y `wan22_14b_i2v_orbit_low_noise.safetensors` (experto de bajo ruido). Cada uno tiene 800 tensores en BF16 y 146,34 MB, con 0,3 GB de peso total y prefijos SHA-256 publicados en la model card. Los adaptadores se ejecutan en una etapa doble de muestreo (`uni_pc`, 10 pasos de alto ruido + 10 de bajo ruido, con el punto de intercambio en el paso 10).

Según la model card, los pesos originales fueron entrenados con AI Toolkit (`ostris/wan22_i2v_14b_orbit_shot_lora`) y posteriormente reempaquetados por BeatAPI con verificación SHA-256 y el flujo de ComfyUI. Los parámetros de inferencia recomendados son fuerza LoRA 0,8-1,0 en ambos expertos, CFG 3,5 (rango 3,0-4,0 para evitar "orbit drift"), resolución 832×480 o 1280×720 y 81 fotogramas a 16 fps (unos 5 segundos de barrido completo). La frase gatillo es `orbit 360` u `orbit 180`, colocada al principio del prompt de movimiento. No consta el número de pasos de entrenamiento, los datos ni si hubo técnicas de alineación como RLHF o DPO (no aplicables típicamente a difusión).

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con el modelo base Wan 2.2 I2V 14B.
- Control de trayectoria de cámara orbital: 180° y 360° alrededor de productos, personajes o esculturas.
- Consistencia de distancia de cámara y de encuadre mediante la frase gatillo `orbit 360` / `orbit 180`.
- Prompts de movimiento en inglés (ejemplos de producto, personaje y turntable 3D).
- Muestreo en dos etapas con los expertos High-Noise y Low-Noise del modelo base.
- Integración con ComfyUI mediante `workflow_comfyui.json`, con los dos LoRA precableados en `KSamplerAdvanced`.
- Integración con la librería `diffusers` (etiqueta `library_name: diffusers`).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidad multilingüe documentada: es un adaptador de generación de vídeo, no un modelo de lenguaje.

## Casos de uso

- **Turntables de producto en e-commerce**: se parte de una foto del producto (por ejemplo, una cafetera de aluminio cepillado) y con `orbit 360` se genera una rotación de 5 segundos a 16 fps y 832×480 o 1280×720. El LoRA impone una trayectoria constante, lo que reduce el número de tomas necesarias frente a un prompt sin LoRA.
- **Fichas de producto para catálogos y publicidad**: los adaptadores permiten generar el mismo barrido orbital para distintos productos con el mismo FG y fuerza LoRA (0,8-1,0), lo que facilita la consistencia visual entre piezas de una campaña.
- **Turnaround de personajes para previsualización**: con `orbit 180` sobre una imagen de un personaje (por ejemplo, un excursionista con chaqueta técnica amarilla) se obtiene un giro suave que sirve para revisar diseño de vestuario, silueta y coherencia de texturas antes de un render final.
- **Esculturas y assets 3D**: turntables de objetos tipo escultura 3D (por ejemplo, un casco futurista en titanio) con iluminación de borde, útil para previsualizaciones rápidas de assets antes de modelado real.
- **Prototipado en ComfyUI sin código**: el workflow precableado permite cargar la imagen y el prompt con la frase gatillo y ejecutar la cadena de dos expertos (10 pasos + 10 pasos) para iterar rápido en un entorno visual.
- **Pipelines de vídeo automatizadas vía API**: la model card documenta un ejemplo de la API de BeatAPI (`/v1/videos/tasks`) para generar los vídeos en la nube cuando no se dispone de VRAM local para un modelo de 14B.
- **Generación de variantes de cámara sobre el mismo sujeto**: combinando `orbit 180` y `orbit 360` con el mismo encuadre de partida se obtienen dos clips complementarios (medio giro y giro completo) para montaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia con solo LoRA)**: el adaptador suma unos 0,3 GB en BF16. El modelo base `Wan2.2-I2V-A14B` requiere VRAM muy superior (no se ha publicado una cifra de VRAM en el repositorio); el tamaño del base no está documentado en la información disponible.
- **GPU recomendadas**: no documentadas por el autor. Por el tamaño del base (14B, dos expertos MoE) cabe esperar GPUs de centro de datos tipo A100/H100 o GPUs de consumo de gama alta con cuantización del base, pero esto no está confirmado en el repositorio.
- **Cabe en GPU de consumo**: no confirmado en la información disponible; el adaptador por sí solo no es el cuello de botella, sino el modelo base de 14B.
- **Opciones de despliegue**: ComfyUI (flujo incluido `workflow_comfyui.json`), librería `diffusers` (compatible por etiqueta) y API REST de terceros documentada en la model card (BeatAPI).
- **Latencia y throughput**: no disponibles. Los ajustes recomendados (20 pasos totales en dos etapas, 81 fotogramas a 16 fps) implican clips de unos 5 segundos, pero no se indica tiempo de generación por clip ni GPU de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beatapi/wan2.2-i2v-14b-orbit-shot-lora` | LoRA para I2V con control de cámara orbital | Rango 16 (0,3 GB total) sobre base 14B MoE | 81 fotogramas a 16 fps (~5 s), resolución 832×480 o 1280×720 | Apache-2.0 | Hugging Face + ComfyUI |
| `Wan-AI/Wan2.2-I2V-A14B` (base) | Modelo I2V completo | 14B MoE (dos expertos) | Siguiendo los ajustes recomendados del LoRA, 81 fotogramas | No disponible en esta ficha | Hugging Face |
| `ostris/wan22_i2v_14b_orbit_shot_lora` | LoRA origen del mismo entrenamiento | Formato de alto rango en AI Toolkit (no disponible) | No disponible | No disponible | Hugging Face |
| `HappyWan API` / `BeatAPI Wan 3.0 API` | Servicios gestionados (no peso abierto) | No disponible | Duración de 5 s documentada en el ejemplo | No disponible | API REST |

Comparativa con alternativas de otros ecosistemas (por ejemplo, LoRAs de control de cámara para otros modelos de vídeo abierto): **no disponible** en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y ejecutar `Wan-AI/Wan2.2-I2V-A14B` y aplicar los dos archivos en sus expertos correspondientes. Usarlo solo con uno de los dos expertos o con el mapeo equivocado degrada el movimiento.
- El control de cámara depende de la frase gatillo (`orbit 360` / `orbit 180`) al inicio del prompt de movimiento; los prompts en otros idiomas o sin la frase gatillo no tienen garantía de comportamiento documentada.
- Se advierte de "orbit drift" (deriva de la trayectoria) si el CFG sale del rango 3,0-4,0 o si la fuerza LoRA no está entre 0,8 y 1,0; el rango recomendado no es universal y requerirá ajuste por escena.
- El punto de intercambio entre expertos (paso 10 con 20 pasos totales) es parte de la receta: cambiar el número de pasos sin recalcular el handoff puede alterar el resultado.
- Al ser un modelo de difusión de vídeo, el riesgo de artefactos (parpadeo, deformaciones de geometría en giros completos de 360°, cambios de identidad en personajes) es intrínseco y no se documenta ninguna métrica de fidelidad en el repositorio.
- No hay idiomas declarados; los ejemplos utilizan inglés. Los resultados con prompts en español no están documentados.
- No se han publicado benchmarks ni comparativas de calidad frente a generación sin LoRA.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la licencia y los términos del modelo base `Wan-AI/Wan2.2-I2V-A14B` y de los pesos originales de `ostris/wan22_i2v_14b_orbit_shot_lora`, que no están documentados en este repositorio.
- El ejemplo de la API de terceros (BeatAPI) implica enviar prompts e imágenes a un servicio externo; no forma parte del paquete de pesos y tiene sus propios términos y costes.
- El repositorio tiene 0 descargas y 0 likes en la información disponible, y se creó el 2026-12-31: es un artefacto reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beatapi/wan2.2-i2v-14b-orbit-shot-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- LoRA original entrenada con AI Toolkit: `ostris/wan22_i2v_14b_orbit_shot_lora` (referenciada en la model card; no se proporciona URL completa)
- API Wan 3.0 documentada en la model card: https://beatapi.io/wan-3-0-api
- API HappyWan documentada en la model card: https://beatapi.io/happywan-api
- Panel de claves de API: https://beatapi.io/dashboard/apikeys
- Archivos citados: `wan22_14b_i2v_orbit_high_noise.safetensors`, `wan22_14b_i2v_orbit_low_noise.safetensors`, `workflow_comfyui.json`, `preview.jpg`
