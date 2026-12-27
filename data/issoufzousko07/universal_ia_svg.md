# issoufzousko07/Universal_IA_svg

## Resumen
Universal_IA_svg (v5) es un modelo multimodal de conversion imagen a SVG desarrollado por Zousko Nicanor (Universal AI) y publicado en Hugging Face con licencia MIT. Combina un codificador visual de alta resolucion (SAM ViT-B a 2048 px nativos con chunked attention para GPU de 15 GB, mas CLIP-L/14 y un proyector lineal) con un decodificador de lenguaje tipo DeepSeek-V2 MoE de 12 capas (hidden_size 1280, vocab_size 129280). El objetivo es generar codigo SVG limpio y estructurado en capas semanticas `<g id="...">`, apto para diseno vectorial, motion design y parallax 2.5D.

El modelo tiene 3.336.106.240 parametros totales segun metadatos del Hub y un repositorio de 35,3 GB. Declara 113 descargas y 1 like desde su creacion el 23 de diciembre de 2026. Se distribuye con `custom_code` y soporte de etiquetas think para modo de razonamiento.

Su relevancia actual radica en que cubre una tarea poco congestionada (imagen a SVG editable con capas semanticas) con una arquitectura MoE hibrida de vision y lenguaje, y con resultados publicados de validez XML y similitud estructural (SSIM) sobre lotes de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje: encoder SAM ViT-B + CLIP-L/14 + proyector lineal; decoder DeepSeek-V2 MoE de 12 capas |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (nativo); no se documentan otras |
| Idiomas soportados | frances, ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo usa una arquitectura multimodal personalizada denominada `UniversalIASVGForCausalLM`. La rama visual combina SAM ViT-B con resolucion nativa de 2048 px y chunked attention para encajar en GPUs de 15 GB de VRAM, junto con CLIP-L/14 y un proyector lineal hacia el espacio de lenguaje. El decodificador es un MoE de DeepSeek-V2 con 12 capas, `hidden_size=1280` y `vocab_size=129280`, con atencion MHA autonoma, RoPE calculado dinamicamente y buffers `position_ids` dinamicos, compatible con transformers 4.x y 5.x.

El modelo parte de `baidu/Unlimited-SVG` y `deepseek-ai/DeepSeek-OCR`, y el autor lo presenta como un finetune de esos pesos base con arquitectura propia de salida. En la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La salida estructurada incluye calificadores semanticos generados automaticamente (por ejemplo `background`, `distant-city`, `main-subject`, `hologram-front`, `foreground-palms`), disenados para animacion en capas y parallax 2.5D.

## Capacidades
- Generacion de codigo SVG vectorial a partir de imagenes de alta resolucion (hasta 2048 px nativos).
- Salida estructurada en capas semanticas `<g id="...">` para composicion y animacion.
- Modo de razonamiento mediante etiquetas think.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Generacion de XML valido de forma consistente en los lotes publicados (100 % de validez XML en los benchmarks del autor).
- Soporte de prompts en frances e ingles.
- Capacidad de generar escenas completas con decenas de miles de tokens SVG (se reportan hasta 10 807 tokens y 199 primitivas en una pieza 16:9).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso
- Vectorizacion de ilustraciones y logotipos: convertir imagenes raster en SVG editable con capas, util para diseno grafico y produccion editorial.
- Motion design y animacion 2.5D: los calificadores `<g>` generados permiten animar planos en parallax sin retrabajo manual, como en el corto "Abidjan 2050".
- Prototipado de escenas para videojuegos o fondos de interfaz: generar fondos vectoriales escalables a partir de referencias visuales.
- Automatizacion de assets para web: producir SVG ligeros y escalables para iconos, banners y escenas, reduciendo peso frente a capturas raster.
- Flujos de estudio hibridos: vectorizar decorados cartoon y combinarlos con personajes riggidos en herramientas como Remotion.
- Documentacion tecnica y educativo: generar diagramas y dibujos vectoriales a partir de bocetos o imagenes de referencia.
- Conversion por lotes en pipelines de diseno: el autor reporta 6 de 6 planos con XML valido y 1 598 primitivas en un lote 16:9.

## Benchmarks y rendimiento
Benchmark 1: 4 obras en AMD MI300X, bfloat16, 2048 px.

| Imagen | XML valido | Tokens SVG | SSIM (mayor mejor) | LPIPS (menor mejor) |
|---|---|---|---|---|
| Didier Drogba | True | 4 614 | 0,753 | 0,160 |
| Catedral Saint-Paul | True | 5 371 | 0,588 | 0,320 |
| Basilica de Yamoussoukro | True | 7 136 | 0,521 | 0,264 |
| Laurent Gbagbo | True | 4 838 | 0,489 | 0,395 |
| Media (4/4) | 100 % | 5 490 | 0,588 | 0,285 |

Benchmark 2: lote de produccion en Google Colab T4 (15 GB, bfloat16).

| Lote | Planos | XML valido | Primitivas SVG | SSIM medio |
|---|---|---|---|---|
| Abidjan 2050 (6 planos 16:9) | 6 / 6 | 100 % | 1 598 | 0,5315 |

Otros datos declarados: una pieza GTA VI 16:9 en bfloat16 sobre T4 genero 10 807 tokens, 199 primitivas y XML valido; en el estudio hibrido "Didier Drogba 2005", 4 de 4 decorados con XML valido, 1 035 vectores y SSIM de hasta 0,6543.

## Requisitos de hardware
- VRAM: inferencia en bfloat16 ejecutada por el autor en Google Colab T4 con 15 GB de VRAM; soporte de chunked attention para encajar en ese limite.
- GPU recomendadas: el autor reporta pruebas en AMD MI300X y T4. Para el peso total de 3,33 mil millones de parametros se recomienda GPU con al menos 15 GB en bfloat16; no se documentan requisitos para cuantizaciones menores.
- Consumer GPU: si cabe, segun el autor, en una T4 de 15 GB (consumidor/cloud gratuita). No hay datos para RTX 4090 u otras.
- Despliegue: libreria transformers 4.x y 5.x con `custom_code`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; se menciona la generacion de hasta 10 807 tokens SVG y 199 primitivas en una ejecucion sobre T4, sin tiempo medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal_IA_svg v5 | 3,33 B | no disponible | Imagen a SVG multimodal | MIT | Hugging Face |
| baidu/Unlimited-SVG | no disponible | no disponible | Imagen a SVG | no disponible | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-OCR | no disponible | no disponible | OCR multimodal | no disponible | Hugging Face (modelo base) |

No se disponen de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion visual: el SVG generado puede no corresponderse fielmente con la imagen de entrada; los SSIM publicados (0,489 a 0,753) evidencian variabilidad.
- Sesgos conocidos: no se documentan; el entrenamiento y los ejemplos publicados estan centrados en contenido cultural y geografico de Costa de Marfil, lo que puede sesgar la fidelidad en otros dominios.
- Idiomas: solo se declaran frances e ingles; no hay soporte documentado de espanol.
- Contexto: longitud de contexto no disponible, lo que limita planificar prompts extensos o multiples imagenes.
- Produccion: el repositorio de 35,3 GB y el uso de `custom_code` implican descarga y dependencias no estandar; la licencia MIT permite uso comercial, pero no se documentan garantias de estabilidad ni pruebas fuera de los lotes citados.
- No se documenta soporte de tool calling, agentes ni cuantizacion (GGUF, AWQ), lo que restringe despliegues ligeros.

## Enlaces
- Hugging Face: https://huggingface.co/issoufzousko07/Universal_IA_svg
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- Demos en video (en la model card): `assets/demo_v5/universal-ia-svg-v5-demo.mp4`, `assets/demo_v5/universal-ia-svg-v5-gta6-16x9-2m10.mp4`, `assets/demo_v5/abidjan-2050-universal-ia-svg-v5.mp4`, `assets/demo_v5/drogba-2005-animation-universal-ia-svg-v5.mp4`
- Paper, blog y repositorio: no disponibles en la informacion proporcionada.
