# Angais/NibblitSeg-v1

## Resumen

NibblitSeg v1 es un modelo de segmentación de partes guiado por texto para sprites de pixel art de 32×32 píxeles. Lo desarrolla Angais y resuelve un problema muy concreto: dado un sprite y una lista de nombres de partes (por ejemplo, "shackle", "body", "keyhole"), el modelo etiqueta cada píxel con la parte correspondiente o con la clase de fondo. Es un modelo de segmentación de vocabulario abierto (open-vocabulary) aplicado a un dominio muy restringido, el pixel art de baja resolución.

La arquitectura combina una entrada específica para pixel art de 18 canales (RGBA, diferencias entre vecinos y coordenadas), un U-Net convolucional de tres escalas, cuatro bloques transformer con RoPE en el cuello de botella y un decodificador de consultas de tres capas que produce máscaras a resolución completa. Los nombres de las partes se codifican con la torre de texto congelada de SigLIP (`google/siglip-base-patch16-224`). El modelo tiene 20.050.009 parámetros en fp16.

Es relevante por su enfoque: en lugar de un vocabulario cerrado de partes, acepta consultas en lenguaje natural y devuelve cero píxeles para partes ausentes en el 94,3% de los casos, lo que lo hace útil para pipelines de anotación o generación de assets. Su alcance es estrecho (solo 32×32) y su licencia es CC0 1.0, lo que facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional de 3 escalas + 4 bloques transformer con RoPE en el cuello de botella + decodificador de consultas de 3 capas y cabeza de máscara por producto escalar a resolución completa |
| Parametros totales | 20.050.009 (fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 32×32; sin contexto de texto secuencial) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no disponible (los prompts de partes se codifican con SigLIP, cuyo multilingüismo no se documenta en la model card) |
| Licencia | CC0 1.0 (dominio público); el codificador de texto SigLIP es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo parte de un stem de 18 canales diseñado para pixel art: canales RGBA, diferencias entre píxeles vecinos y coordenadas espaciales. Sobre esa representación opera un U-Net convolucional de tres escalas; en el cuello de botella se insertan cuatro bloques transformer con codificación posicional rotatoria (RoPE). Un decodificador de consultas de tres capas genera una consulta por cada nombre de parte solicitado, y una cabeza de producto escalar a resolución completa produce logits de forma `(K+1, H, W)`, donde la clase 0 es fondo/otro y las clases 1..K son las partes consultadas.

Los nombres de las partes se embeben con la torre de texto congelada de SigLIP (`google/siglip-base-patch16-224`), que se descarga en el primer uso. El entrenamiento se realizó sobre sprites renderizados proceduralmente por Nibblit con etiquetas de parte por píxel; el mejor checkpoint fue el de la época 10. La model card no detalla el volumen de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (en un modelo de segmentación no aplica de forma directa). La innovación destacable es el uso de consultas de texto congeladas para un vocabulario abierto de partes en un dominio de muy baja resolución.

## Capacidades

- Segmentación de partes por píxel guiada por texto en sprites de 32×32.
- Vocabulario abierto: acepta nombres de partes arbitrarios en la consulta.
- Manejo explícito de partes ausentes: devuelve exactamente 0 píxeles para partes no presentes (94,3% de acierto en el examen).
- Consulta de una sola parte o de varias partes simultáneamente.
- Distinción de copias nombradas (por ejemplo, `ladybug 1…N`), aunque no las cuenta por sí solo.
- Asignación forzada de primer plano (`force_assign_foreground=True`) para evitar que todo caiga en fondo.
- Salida de mapa de partes y recuento de píxeles por parte; utilidad de colorización incluida.
- No soporta tool calling, agentes, visión general ni audio: es un modelo de segmentación de imagen especializado.

## Casos de uso

- Anotación automática de sprites para datasets de pixel art: dado un sprite y una lista de partes, genera mapas de píxeles etiquetados que pueden revisarse y corregirse, reduciendo el trabajo manual en pipelines de etiquetado.
- Generación de assets con partes separadas: a partir de un sprite existente, obtener máscaras por parte (cuerpo, asa, ojo) para reutilizarlas en animación o recoloreado.
- Control de calidad en herramientas de creación de sprites: verificar que un sprite contiene las partes esperadas y que no hay partes ausentes o mal etiquetadas antes de publicarlo.
- Segmentación de texto en carteles y pantallas: el grupo de examen de texto en carteles, etiquetas y pantallas obtiene 99,4% de precisión de píxel y 98,8 de mIoU, por lo que es adecuado para extraer regiones de texto en sprites de señalización.
- Segmentación de relojes y objetos con estructura repetida: el grupo de relojes alcanza 97,3% de precisión, útil para extraer esferas y agujas en assets de interfaz.
- Procesamiento por lotes de tilesets: separar partes de objetos en conjuntos de tiles, con la advertencia de eliminar antes las sombras proyectadas opacas que de otro modo se etiquetan como partes.
- Investigación en segmentación de vocabulario abierto de baja resolución: servir de base o baseline para experimentos con consultas de texto congeladas en dominios de imagen muy pequeños.

## Benchmarks y rendimiento

Examen retenido de 6.509 sprites nunca vistos en entrenamiento, partición completa y sin pista de sujeto:

| Metrica | Valor |
|---|---:|
| Precisión de píxel | 89,6% |
| IoU medio (mIoU) | 84,6 |
| Partes ausentes → exactamente 0 px | 94,3% |
| IoU de consulta de una sola parte | 80,2 |
| Precisión de fondo opaco (canvas acc.) | 95,4% |

Desglose por grupo de examen:

| Grupo de examen | Sprites | Precisión de píxel | mIoU |
|---|---:|---:|---:|
| Texto en carteles, etiquetas, pantallas | 1.308 | 99,4% | 98,8 |
| Relojes | 336 | 97,3% | 94,7 |
| Grupos de copias idénticas | 1.275 | 94,7% | 93,9 |
| Dos objetos en relación espacial | 984 | 91,7% | 89,8 |
| Nuevas combinaciones de objetos conocidos | 800 | 86,7% | 76,7 |
| Objetos de programas nunca vistos en entrenamiento | 1.816 | 77,7% | 66,3 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 20,05M parámetros en fp16 los pesos ocupan aproximadamente 40 MB, más el codificador de texto SigLIP congelado (que se descarga aparte y añade su propio consumo, no cuantificado en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior cubre holgadamente el modelo y el codificador de texto.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos unos pocos GB de VRAM, incluidas GTX 1650 o superiores.
- Opciones de despliegue: el paquete oficial `nibblitseg` (instalación vía `pip install git+https://github.com/Angais/nibblitseg`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos de segmentación de pixel art ni de vocabulario abierto, y no se dispone de datos de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con sprites de 32×32; no se garantiza su funcionamiento en otras resoluciones.
- Rendimiento notablemente inferior en tipos de objeto nunca vistos (77,7% de precisión de píxel y 66,3 de mIoU en objetos de programas no vistos en entrenamiento).
- Separa copias que se nombran explícitamente (`ladybug 1…N`) pero no las cuenta por sí solo.
- Los nombres cercanos a una parte real pueden capturar esa parte: pedir "wings" a un árbol devuelve sus hojas.
- Las sombras proyectadas opacas en tilesets externos se etiquetan como partes si no se eliminan antes.
- Riesgo de alucinación de partes: aunque el 94,3% de las partes ausentes devuelven 0 píxeles, en el resto de casos puede asignar píxeles a una parte inexistente.
- No se documentan sesgos demográficos ni lingüísticos; el dominio es pixel art, por lo que los sesgos relevantes serían de vocabulario de partes.
- Licencia CC0 1.0 permite uso comercial sin restricciones para los pesos del modelo; el codificador SigLIP subyacente es Apache-2.0 y debe cumplirse su licencia por separado.
- En producción conviene validar el comportamiento con el vocabulario de partes concreto del dominio, dado el efecto de nombres cercanos a partes reales.

## Enlaces

- Hugging Face: https://huggingface.co/Angais/NibblitSeg-v1
- Página del proyecto y demo: https://angais.github.io/nibblitseg/
- Código: https://github.com/Angais/nibblitseg
- Vídeo de muestra: https://angais.github.io/nibblitseg/assets/nibblitseg_v1.mp4
- Codificador de texto SigLIP: https://huggingface.co/google/siglip-base-patch16-224
