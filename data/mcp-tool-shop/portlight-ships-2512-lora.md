# mcp-tool-shop/portlight-ships-2512-lora

## Resumen

Portlight Ships Anatomy LoRA es un adaptador LoRA para el modelo de difusion texto-a-imagen Qwen-Image-2512, desarrollado por mcp-tool-shop. Su proposito es generar representaciones de perfil (broadside) de 14 clases de cascos de barcos de vela historicos, en una composicion limpia orientada a assets de videojuegos. El adaptador se activa mediante el token disparador `plsvessel` y esta entrenado sobre renders 3D sinteticos de tipo turntable, no sobre fotografias reales.

El modelo resuelve un problema concreto de produccion de assets: obtener vistas laterales consistentes, con control direccional babor/estribor y sin artefactos de transparencia, cosa que el modelo base no garantiza de forma fiable. Con un rank 16 y alpha 16, el checkpoint liberado (v2, paso 3.000) se selecciono tras comparar cuatro ejecuciones de entrenamiento con metricas objetivas (similitud DINOv2, auditoria con Qwen3-VL-8B y cumplimiento direccional).

Es relevante ahora porque demuestra un flujo de trabajo reproducible de LoRA especializado para generacion de assets con evaluacion cuantitativa publicada, sobre una base Apache-2.0 y con licencia del adaptador MIT. El repositorio ocupa 0,3 GB y el fichero de pesos pesa 295.145.448 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (Qwen-Image-2512); rank 16, alpha 16 |
| Parametros totales | No disponible (adaptador LoRA de 295.145.448 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT (adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (`portlight_ships_2512_v2.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 16 aplicado sobre Qwen-Image-2512 (revision `25468b98e3276ca6700de15c6628e51b7de54a26`), un modelo de difusion texto-a-imagen. Se entreno hasta el paso 3.000 y se selecciono como version de publicacion (v2) frente a otras tres ejecuciones (v1, v3 y v5-lr1e4-s101/s202).

El dataset de entrenamiento, `mcp-tool-shop/portlight-ships-anatomy` (MIT), se derivo a `ships-rgb-v2`: 672 elementos de 768x768 en RGB a partir de 336 renders fuente. La composicion combina prompts cortos de clase y rumbo frente a captions completos de plan de aparejo, y fondos grises neutros `#808080` frente a entornos de mar y cielo iluminados. El fondo gris neutro evita el sangrado de transparencia y la desaparicion de velas blancas sobre fondo blanco. Todas las imagenes de entrenamiento son renders 3D sinteticos; las salidas generadas con el LoRA son, por tanto, contenido generado por IA.

## Capacidades

- Generacion texto-a-imagen de 14 clases de cascos de barcos de vela historicos en composicion de perfil (broadside).
- Control direccional babor/estribor: 54,9% de cumplimiento global de lado (52,7% estribor, 57,1% babor), con un lift direccional de +9,8 pp frente al azar.
- Composicion limpia de assets: 99,6% de perfiles limpios (223/224) y 0,0 de defectos de texto, recorte u off-prompt en la auditoria VLM.
- Activacion mediante token disparador `plsvessel`.
- Soporte de prompts cortos de clase (`plsvessel, a <casco>, ...`) y de captions completos de plan de aparejo.
- Generacion de vistas de perfil consistentes para integracion en pipelines de assets.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio (es un modelo texto-a-imagen).

## Casos de uso

- Generacion de assets para videojuegos navales: producir vistas de perfil de cascos historicos con el token `plsvessel` para sprites o fichas de catalogo, aprovechando el 99,6% de perfiles limpios medido.
- Iteracion de diseno de flotas: generar las 14 clases de casco con seeds controladas (42 a 49) para comparar variantes y elegir la composicion mas adecuada.
- Control de orientacion en produccion: usar prompts de babor o estribor sabiendo que el modelo mantiene control bidireccional (54,9% de cumplimiento) en lugar del colapso direccional de la ablacion v3 (9,8% de babor).
- Prototipado rapido de arte conceptual: obtener vistas laterales de barcos de vela sobre fondo gris neutro para retocar despues en herramientas 2D/3D.
- Documentacion tecnica y manuales: ilustrar clases de casco con imagenes generadas y etiquetadas, declarando que son contenido sintetico.
- Investigacion en LoRA especializados: reutilizar el flujo de evaluacion publicado (DINOv2, SigLIP2, auditoria Qwen3-VL-8B) como referencia para entrenar adaptadores de dominio acotado.

## Benchmarks y rendimiento

Resultados medidos sobre 224 renders retenidos por brazo (14 cascos x 2 perfiles x seeds 42 a 49):

| Modelo / brazo | DINOv2 centroid cos | DINOv2 max train cos (media / p95) | SigLIP2 no-trigger cos | Qwen3-VL-8B pass | Defectos (texto / recorte / off-prompt / estilo) |
|---|---:|---:|---:|---:|---:|
| base (Qwen-Image-2512) | 0,58173 | 0,73003 / 0,89913 | 0,15001 | 0,9866 | 0,0 / 0,0 / 0,0045 / 0,0089 |
| v2 (liberado) | 0,81913 | 0,89536 / 0,94963 | 0,19212 | 0,9955 | 0,0 / 0,0 / 0,0 / 0,0045 |
| v3 (ablacion 2x junk) | 0,80746 | 0,89011 / 0,94573 | 0,19654 | 0,9955 | 0,0 / 0,0 / 0,0 / 0,0045 |

Auditoria visual de cumplimiento de lado (672 teselas puntuadas a ojo, seeds 42 a 49):

| Modelo | Perfiles broadside | No broadside | Estribor conforme | Babor conforme | Cumplimiento global | Lift direccional vs. azar |
|---|---:|---:|---:|---:|---:|---:|
| base | 89,7% (201/224) | 23 | 53,6% (60/112) | 37,5% (42/112) | 45,5% (102/224) | -0,9 pp |
| v2 (liberado) | 99,6% (223/224) | 1 | 52,7% (59/112) | 57,1% (64/112) | 54,9% (123/224) | +9,8 pp |
| v3 | 100,0% (224/224) | 0 | 94,6% (106/112) | 9,8% (11/112) | 52,2% (117/224) | +4,5 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen-Image-2512, no del adaptador (295 MB).
- GPU recomendadas: no disponible para el adaptador; el modelo base requiere una GPU con memoria suficiente para difusion de imagen, dato no especificado.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `diffusers` (pipeline `text-to-image`); no se documentan otras opciones como vLLM, llama.cpp u Ollama (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| portlight-ships-2512-lora (v2) | LoRA rank 16 (295 MB) | No disponible | DINOv2 cos 0,81913; cumplimiento de lado 54,9%; VLM pass 0,9955 | MIT | Hugging Face |
| Qwen-Image-2512 (base) | No disponible | No disponible | DINOv2 cos 0,58173; cumplimiento de lado 45,5%; VLM pass 0,9866 | Apache-2.0 | Hugging Face |
| portlight v3 (ablacion) | LoRA rank 16 | No disponible | DINOv2 cos 0,80746; cumplimiento de lado 52,2% (colapso a babor 9,8%) | No publicada como release | Solo referencia interna |

No se dispone de comparacion con LoRA de barcos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con renders 3D sinteticos; puede no generalizar a fotografias reales de barcos ni a estilos artisticos no vistos.
- El control direccional es imperfecto: 54,9% de cumplimiento global, con 52,7% en estribor y 57,1% en babor; no es determinista.
- En la ablacion v3 se observo colapso a babor (9,8%) y transformacion de juncos en embarcaciones motoras modernas en 6/8 seeds; el v2 liberado evita ese fallo, pero el margen es limitado.
- Riesgo de alucinacion visual: el modelo puede generar aparejos o detalles de casco no presentes en el dataset; los resultados son contenido generado por IA y deben declararse como tal.
- Cobertura limitada a 14 clases de casco y a composicion de perfil; no se documentan otras vistas (proa, popa, cenital).
- Idioma: solo ingles segun la model card; los prompts deben redactarse en ingles.
- Licencia del adaptador MIT, pero el uso comercial esta sujeto tambien a la licencia Apache-2.0 del modelo base Qwen-Image-2512.
- El dataset de evaluacion usa CC-BY-4.0; revisar atribucion si se redistribuyen resultados.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcp-tool-shop/portlight-ships-2512-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/mcp-tool-shop/portlight-ships-anatomy
- Dataset de evaluacion: https://huggingface.co/datasets/mcp-tool-shop/qwen-image-2512-lora-evals
- Resumen de evaluacion v3 vs. base: `eval/ships_v3_baseline_summary.json` (en el repositorio del modelo)
- Puntuaciones de cumplimiento de lado: `eval/side_compliance_scores.json` (en el repositorio del modelo)
- Puntuaciones por render: `ships_v3_baseline_scores.jsonl` (en el dataset de evaluacion)
- Comparativa de 14 cascos (prompt corto): `samples/14hull-class-comparison.png`
- Comparativa de 14 cascos (plan de aparejo): `samples/14hull-canon-comparison.png`
- Hoja de contacto del paso 3000: `samples/step3000-contact-sheet`
