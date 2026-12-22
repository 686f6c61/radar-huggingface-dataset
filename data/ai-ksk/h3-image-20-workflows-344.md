# AI-KSK/h3-image-20-workflows-344

## Resumen

Este repositorio de Hugging Face, `AI-KSK/h3-image-20-workflows-344`, no contiene un modelo de IA entrenado, sino el registro escrito de un episodio de la serie china AI-KSK (episodio 344) dedicado a la integración de **MiniMax H3 Image** en ComfyUI mediante veinte workflows. El autor, AI-KSK, documenta cómo construir pipelines de generación y edición de imagen alrededor del checkpoint abierto de MiniMax H3 Image, combinándolo con LoRAs de la comunidad, nodos personalizados y trucos de muestreo.

El interés del material radica en que cubre técnicas prácticas de despliegue local: cuantización a 4 bits (W4A8: pesos de 4 bits y activaciones de 8 bits), destilación en dos pasos (pDMD), salida nativa de 16 megapíxeles sin LoRA de upscale, edición con hasta 16 imágenes de referencia, transferencia de pose, edición local con y sin máscara, outpainting, refinado por teselas, hojas de cuatro vistas para personajes y productos, storyboards y texturas sin costuras. Trece de los veinte workflows están desplegados en la plataforma online RunningHub.

Es relevante porque documenta el estado del arte de la edición de imagen open-weights en ComfyUI con un modelo pesado (H3 Image), y porque el propio repositorio advierte de que no redistribuye grafos, pesos ni LoRAs: solo el registro escrito, dos pósteres promocionales y una portada. El repositorio ocupa 0.0 GB, no tiene descargas ni likes, y fue creado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe la arquitectura del modelo MiniMax H3 Image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoint simplificado oficial), W4A8 (pesos de 4 bits, activaciones de 8 bits), destilacion pDMD en dos pasos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos; los grafos ComfyUI no se redistribuyen) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de MiniMax H3 Image, ni datos de entrenamiento, ni número de tokens, ni procesos de RLHF o DPO. Lo que sí describe es la capa de integración construida por AI-KSK sobre el modelo: veinte workflows de ComfyUI que combinan el checkpoint oficial con LoRAs de la comunidad, nodos personalizados y ajustes de muestreo.

Entre las innovaciones técnicas documentadas en el episodio destacan: el checkpoint INT8 simplificado oficial a seis pasos; una variante W4A8 que, según el autor, se mantiene muy cerca del baseline INT8 con el mismo prompt, resolución y semilla; una destilación pDMD de dos pasos; salida nativa de 16 megapíxeles sin LoRA de upscale; fusión de hasta 16 referencias indexadas como `Picture 1` a `Picture 16` en el prompt; y un director de pose 3D. El autor no entrenó el modelo, no redistribuye los pesos y no reclama autoría sobre ningún LoRA ni paquete de nodos.

## Capacidades

- Generación de texto a imagen con checkpoint INT8 simplificado a seis pasos y variante W4A8 para tarjetas más pequeñas.
- Destilación pDMD en dos pasos para reducir el coste de muestreo.
- Salida nativa de 16 megapíxeles sin LoRA de upscale, con detalle resuelto en grietas de piedra, granos de musgo, agua y marcos de invernadero.
- Edición con una referencia y fusión de hasta 16 referencias mediante claves `Picture 1` a `Picture 16`.
- Reemplazo de personaje con un LoRA de dos imágenes.
- Preservación de identidad (LoRA E10).
- Transferencia de pose y director de pose 3D.
- Edición local manual con máscara y edición local automática sin máscara.
- Outpainting con LoRA y muestreador LCM.
- Regeneración y cosido por teselas.
- Pasada de realismo EasyFix para retratos fotorrealistas.
- Hojas de cuatro vistas para personajes y hojas multiángulo para productos.
- Director de storyboard que dibuja una página 2x2 y la divide en cuatro fotogramas.
- Texturas sin costuras nativas con nodos de teselado horizontal y vertical.
- Banco de pruebas experimental con una ranura de LoRA libre para checkpoints de la comunidad.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación local de imagen en tarjetas de gama media: usar la variante W4A8 con el mismo prompt, resolución y semilla que el baseline INT8 permite obtener resultados cercanos con menor huella de memoria, según el autor.
- Producción rápida con dos pasos: la destilación pDMD reduce el número de pasos de muestreo, útil para iterar sobre prompts antes de lanzar una generación final de mayor calidad.
- Edición de imagen con múltiples referencias: la fusión de hasta 16 imágenes indexadas en el prompt sirve para composiciones que requieren coherencia entre varios elementos de referencia.
- Reemplazo de personaje y preservación de identidad: los LoRAs de reemplazo de dos imágenes y de identidad E10 permiten sustituir personajes en escenas existentes manteniendo rasgos faciales.
- Control de pose: el director de pose 3D y la transferencia de pose permiten fijar la postura del sujeto antes de generar, útil en ilustración y previsualización de escenas.
- Retoque local: la edición manual con máscara y la edición automática sin máscara permiten corregir zonas concretas de una imagen sin regenerarla completa.
- Ampliación de encuadre: el outpainting con LoRA y muestreador LCM extiende los bordes de una imagen existente.
- Refinado por teselas: la regeneración y el cosido por teselas permiten aumentar el detalle de imágenes grandes por regiones.
- Hojas de personaje y producto: las hojas de cuatro vistas y multiángulo generan material de referencia consistente para diseño de personajes o catálogo de producto.
- Storyboards: el director de storyboard produce una página 2x2 dividida en cuatro fotogramas, útil para previsualización narrativa.
- Texturas para 3D: las texturas sin costuras nativas con teselado horizontal y vertical sirven para materiales repetibles.
- Retratos fotorrealistas: la pasada EasyFix actúa como refinado de realismo sobre retratos generados.
- Ejecución sin GPU local: trece de los veinte workflows están desplegados en RunningHub, por lo que se pueden ejecutar en la nube sin hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica. El episodio indica que H3 Image es un modelo pesado y que el checkpoint cuantizado W4A8 es la respuesta para tarjetas más pequeñas.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090 u otros) en la información disponible.
- Cabe en GPU de consumo: no se confirma qué tarjetas concretas lo soportan; el material solo afirma que la variante W4A8 está pensada para tarjetas más pequeñas.
- Opciones de despliegue: ComfyUI (los veinte workflows están construidos sobre esta interfaz) y RunningHub como plataforma online para trece de ellos, lo que permite ejecutarlos sin GPU local.
- Latencia y throughput: no disponibles. Se mencionan seis pasos para el checkpoint INT8 y dos pasos para la destilación pDMD, pero sin tiempos medidos.
- No se redistribuyen grafos ComfyUI, pesos ni LoRAs en el repositorio; el montaje ejecutable se muestra en el vídeo del episodio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de generación o edición de imagen con los que comparar parámetros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene el modelo: solo el registro escrito de los veinte workflows, dos pósteres promocionales y una portada. No hay grafos ComfyUI, pesos ni LoRAs redistribuidos.
- El autor no entrenó MiniMax H3 Image, no redistribuye sus pesos y no reclama autoría sobre ningún LoRA ni paquete de nodos.
- El episodio reconoce que H3 Image es un modelo pesado; el rendimiento en tarjetas pequeñas depende de la cuantización W4A8.
- Las versiones de los LoRAs de la comunidad (reemplazo de personaje, identidad E10, transferencia de pose, outpainting) no se indican en pantalla; el propio material advierte de que la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- El prompt de escritura y el paquete de workflows se comparten mediante un enlace de Quark del episodio; la descripción no lista imagen de Compshare ni página de Notion para este episodio.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de los idiomas declarados (en, zh).
- La licencia declarada del repositorio es apache-2.0, pero no se especifican restricciones de uso comercial de los LoRAs de terceros ni del modelo base MiniMax H3 Image.
- El repositorio tiene 0 descargas y 0 likes, y no se indica pipeline; su utilidad es documental, no como artefacto listo para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/h3-image-20-workflows-344
- Índice de la serie AI-KSK en siete plataformas: AIKSK.cc (mencionado en la model card, sin URL directa)
- Original en chino en Bilibili (mencionado en la model card, sin URL directa)
- Plataforma online de workflows: RunningHub (trece workflows desplegados, sin URL directa)
- Paquete de workflows y guía de prompts: enlace de Quark del episodio (mencionado, sin URL directa)
