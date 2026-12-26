# abbuibuibui/EnomotoRion-Lora

## Resumen

EnomotoRion-Lora es un LoRA de personaje no oficial para Enomoto Rion, personaje de la serie *Can a Boy-Girl Friendship Survive?*, entrenado por el usuario abbuibuibui sobre la línea AutismMix Pony (derivada de SDXL). El repositorio contiene actualmente solo los pesos de esa línea, ubicados en el directorio `autism_pony/`; según la model card, los archivos para WAI/Illustrious y MOSS-Image se publicarán más adelante en la raíz y en `moss/`, respectivamente.

Se trata de un adaptador de bajo rango (rank 64, alpha 32) entrenado con 59 imágenes fijas, 2 repeticiones por imagen, 7 épocas y 280 pasos de optimizador. Su propósito es reproducir la identidad visual del personaje —cabello largo castaño oscuro, flequillo recto y ojos violetas— en generaciones de texto a imagen con modelos base de la familia Pony.

Es relevante porque ejemplifica el flujo habitual de publicación de LoRAs de personaje para SDXL/Pony: versiones intermedias (E1 a E7), una versión recomendada (E6 con factor 1.0), hashes SHA-256 verificables y una receta de prompt e imagen negativa documentada. No obstante, el modelo tiene 0 descargas y 0 likes en el momento del análisis, por lo que no hay evidencia de uso comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de bajo rango sobre modelos base SDXL de la línea AutismMix Pony (difusión latente) |
| Parametros totales | No disponible (adaptador LoRA con rank 64 y alpha 32; no se indica el número de parámetros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (por ejemplo, `autism_pony/rion_enomoto-000006.safetensors`, 456 524 500 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) aplicado sobre un modelo de difusión de la familia SDXL, concretamente sobre la línea AutismMix Pony. El autor entrena con rank 64 y alpha 32, un compromiso entre capacidad de captura de identidad y tamaño del archivo. El repositorio se organiza por episodios o checkpoints: `rion_enomoto-000001` a `rion_enomoto-000006` corresponden a E1–E6, y el archivo sin numerar `autism_pony/rion_enomoto.safetensors` corresponde a E7, que según la model card no es la versión recomendada.

El entrenamiento se realizó sobre 59 imágenes fijas con 2 repeticiones, 7 épocas y 280 pasos de optimizador. Las leyendas (captions) están redactadas en prosa en lenguaje natural y describen la vestimenta directamente en el prompt, sin token de outfit independiente. La identidad se ancla mediante la descripción "long dark brown hair, blunt bangs, violet eyes". La versión recomendada es E6 con factor 1.0, y su SHA-256 es `2abf42e1c9e81998b69b30358ffe3828442b11aac1ac37b67b98f22067c57fd9`. Las imágenes de ejemplo se renderizaron con AutismMix Confetti a 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se documenta el número de tokens de entrenamiento (no aplica) ni si se usó RLHF/DPO (no aplica a modelos de difusión).

## Capacidades

- Generación de imágenes de personaje con identidad consistente (Enomoto Rion) sobre checkpoints de la línea AutismMix Pony.
- Reproducción de rasgos específicos: cabello largo castaño oscuro, flequillo recto y ojos violetas.
- Control de vestimenta mediante descripción textual en el prompt, sin token de outfit dedicado.
- Soporte de prompts con etiquetas de calidad típicas de Pony (`score_9, score_8_up, score_7_up, source_anime`).
- Capacidad multilingüe de la documentación (inglés y chino); el modelo en sí es de texto a imagen y su interfaz de prompt es textual.
- No dispone de tool calling, razonamiento agéntico, visión ni modo thinking, al no ser un modelo de lenguaje.

## Casos de uso

- Ilustración de fan art: generar retratos del personaje en escenarios cotidianos (interiores, planos medios) con la receta de prompt documentada, usando E6 a factor 1.0 sobre AutismMix Pony.
- Creación de material promocional o de divulgación sobre la serie: producir imágenes coherentes del personaje con distintos vestuarios descritos en el prompt, sin necesidad de tokens adicionales.
- Producción de variaciones de pose y encuadre: combinar el trigger `rion_enomoto` con términos de plano (`medium shot`, `full body`) y dirección de mirada (`looking at viewer`).
- Integración en pipelines de `diffusers`: cargar el safetensors como adaptador LoRA mediante la librería diffusers y aplicar pesos de 1.0 sobre el checkpoint base.
- Pruebas de identidad y consistencia en investigación de personalización: usar los checkpoints E1–E6 para estudiar cómo evoluciona la fidelidad de identidad a lo largo del entrenamiento.
- Generación condicionada por control negativo: aplicar la imagen negativa documentada para evitar rasgos no deseados (pelo azul, ojos azules, ahoge, pelo corto negro, ojos marrones) en el personaje.
- Base para derivados comunitarios: servir de punto de partida para quien quiera reentrenar o ajustar el LoRA sobre la misma línea Pony.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un LoRA sobre SDXL, requiere la VRAM del checkpoint base SDXL/Pony más el adaptador (el archivo E6 pesa aproximadamente 456 MB).
- GPU recomendadas: no especificadas por el autor. Para SDXL en general se suelen emplear GPU con al menos 8–12 GB de VRAM, pero no hay dato confirmado en la información disponible.
- ¿Cabe en GPU de consumo? No disponible de forma explícita.
- Opciones de despliegue: `diffusers` (cargando el LoRA sobre el checkpoint base); otras opciones como Automatic1111, ComfyUI o Forge no se mencionan en la model card.
- Latencia y throughput estimados: no disponible. Las imágenes de ejemplo se generaron a 832×1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2, pero sin datos de tiempos.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Como referencia estructural, este LoRA pertenece a la categoría de adaptadores de personaje sobre SDXL/Pony, pero no hay datos de otros LoRAs concretos en la fuente proporcionada.

## Limitaciones y advertencias

- Es un derivado hecho por fanáticos, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- El repositorio contiene actualmente solo la línea AutismMix Pony; la model card advierte explícitamente de no cargar estos archivos en Illustrious ni en MOSS.
- E7 (`autism_pony/rion_enomoto.safetensors`, sin numerar) no es la versión recomendada; el uso recomendado es E6 a factor 1.0.
- Las imágenes de ejemplo son solo tres y no constituyen una matriz de evaluación completa.
- Riesgo de sesgo o alucinación: no disponible como dato documentado; al ser un modelo de difusión, el riesgo relevante es la deriva de identidad o artefactos visuales, no la alucinación textual.
- Limitaciones de idioma y contexto: el modelo no es de lenguaje; los idiomas listados (en, zh) corresponden a la documentación.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (cláusulas de uso responsable) que deben revisarse antes de un uso comercial.
- Uso en producción: no hay evidencia de uso comunitario (0 descargas, 0 likes) ni métricas publicadas; cualquier despliegue debería validar la fidelidad de identidad con pruebas propias.
- No se documenta el checkpoint base exacto (versión de AutismMix Pony) como dependencia obligatoria, solo las imágenes de ejemplo generadas con AutismMix Confetti.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/EnomotoRion-Lora
- README en chino: ./README_zh.md (referenciado en la model card, ruta relativa al repositorio)
- Archivo recomendado: `autism_pony/rion_enomoto-000006.safetensors` (SHA-256: `2abf42e1c9e81998b69b30358ffe3828442b11aac1ac37b67b98f22067c57fd9`)
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
