# kishor1123/docshred-dinov3

## Resumen

DocShred DINOv3 es una familia de modelos de visión basados en DINOv3 (ViT-S/16 y ViT-B/16, backbone de `timm`) afinados para reconstruir documentos triturados: dados los fragmentos de una página, predicen qué pieza encaja a la derecha o debajo de otra. Pertenece al autor `kishor1123` y se distribuye en un repositorio de 7,0 GB con pesos en safetensors y ONNX, además de variantes cuantizadas en 4 bits.

El modelo resuelve un problema concreto de visión: la reconstrucción automática de documentos destruidos por máquinas de corte en tiras (strip-cut), corte cruzado (cross-cut) y micro-corte. Cada fragmento se codifica en unos pocos vectores unitarios y la compatibilidad entre piezas se calcula con un único producto matricial, lo que permite puntuar una página completa (unas 2.200 piezas en micro-corte) de forma eficiente.

Su relevancia reciente reside en que incluye modelos retrainados específicamente para tiras de trituradoras reales, cuyas juntas no encajan con precisión, superando la degradación observada en datos simulados. En 100 páginas reales del conjunto S-Cdip, la variante cuantizada robusta (`strip/jepa_s_ft_robust/int4`, 14 MB) alcanza un 80,6 % de acierto en vecino derecho y 40 páginas reconstruidas perfectamente de 100.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-S/16 y ViT-B/16, parche 16) más Shred-JEPA (predictor en espacio latente) |
| Parámetros totales | no disponible (repo de 7,0 GB; variantes cuantizadas de Shred-JEPA de 14 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no hay contexto textual) |
| Tipos de cuantización | 4 bits (int4) para las variantes robustas de Shred-JEPA; pesos safetensors en 32 bits para los originales |
| Idiomas soportados | no disponible (modelo de imagen; sin evaluación multilingüe) |
| Licencia | `dinov3-license` (licencia hermana de DINOv3; consultar `LICENSE.md`) |
| Formato de pesos | safetensors, ONNX y variantes cuantizadas int4 |

## Arquitectura y entrenamiento

La familia se construye sobre el backbone DINOv3 de `timm`, en dos tamaños: ViT-S/16 y ViT-B/16, ambos con parches de 16 píxeles. Sobre ese backbone se añade un afínamiento (finetune) supervisado que aprende a mapear cada fragmento a un vector unitario; la puntuación de que la pieza *j* esté a la derecha o debajo de la pieza *i* es un producto escalar, de modo que toda la página se evalúa con una única operación matricial. Existe un modelo por tipo de trituradora (strip-cut, cross-cut, micro-cut).

Además, el repositorio incluye Shred-JEPA, una variante que predice en espacio latente cómo debe ser el fragmento vecino, con variantes base, afinadas (`_ft`) y elongadas con 40.000 pasos adicionales (`_long`). Los entrenamientos se hicieron sobre el dataset DocShred; las variantes `_flat` se entrenaron solo con piezas planas, lo que dispara el rendimiento en documentos planos pero lleva a colapso con piezas curvadas (por ejemplo, 5,6 % de acierto en cross-cut curvado frente a 69,8 % en la versión general). Las versiones `_robust` se reentrenaron con bordes de piezas de trituradora real que nunca encajan, corrigiendo la sobredependencia de la línea de corte simulada.

## Capacidades

- Coincidencia de vecinos entre fragmentos: cálculo de compatibilidad derecha/abajo mediante producto escalar sobre embeddings por fragmento.
- Reconstrucción de páginas trituradas por tiras (strip-cut), corte cruzado (cross-cut) y micro-corte.
- Modelado de piezas curvadas o deformadas, con variantes específicas para tiras reales de trituradora.
- Predicción en espacio latente del aspecto del vecino (Shred-JEPA).
- Ejecución en dispositivo mediante demo web con modelo cuantizado a 4 bits (sin subida de imágenes).
- Despliegue en plataformas embebidas: ejemplo medido en NVIDIA Jetson AGX Orin (0,09 s por página, 16 W).
- Soporte de exportación a ONNX para integración en pipelines de inferencia.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión general descriptiva, audio ni razonamiento multilingüe.

## Casos de uso

- Reconstrucción forense de documentos corporativos triturados en tiras: usar `strip/dinov3_b_long` (96,6 % de páginas perfectas en datos planos) para ordenar fragmentos de una página de 6 mm de ancho (unas 37 piezas).
- Recuperación documental en archivos con micro-corte: con unas 2.200 piezas por página, la etapa de codificación vectorial y un único producto matricial permite puntuar todas las hipótesis de vecino a la vez; `micro/dinov3_b_long` alcanza 96,6 % en necio derecho plano.
- Reconstrucción de tiras de trituradora real: usar las variantes `quantized/strip/jepa_s_ft_robust/int4` (80,6 % de vecino derecho, 92,1 % de uniones tras resolver, 40 páginas perfectas de 100 en S-Cdip).
- Edición o despliegue embebido: la variante int4 de 14 MB cabe en un Jetson AGX Orin, puntúa una página en 0,09 s con 16 W, y permite reconstrucción local sin enviar documentos a la nube.
- Demostración interactiva en navegador: la webdemo permite cargar PNG propios y emparejar piezas con el modelo int4 en cliente, útil para verificación rápida en entornos con restricciones de privacidad.
- Investigación sobre JEPA y autosupervisión: las variantes Shred-JEPA (`jepa_s`, `jepa_s_ft`, `jepa_s_ft_long`) ofrecen un banco de pruebas controlado para comparar predicción en espacio latente frente a matching discriminativo.
- Evaluación de pipelines de visión documental: el repositorio proporciona benchmarks detallados por tipo de corte y curvatura, útil para calibrar las etapas de detección y clasificación de piezas antes de la reconstrucción.

## Benchmarks y rendimiento

Resultados del split de test (4.999 páginas), en porcentaje. "Right" y "below" indican la proporción de piezas cuyo verdadero vecino obtiene la puntuación más alta entre todas las piezas de la página; "páginas perfectas" mide páginas enteramente reordenadas.

### Strip-cut (tiras de 6 mm, unas 37 piezas por página)

| Modelo | Plano: derecha | Plano: páginas perfectas | Curvado: derecha | Curvado: páginas perfectas |
|---|---|---|---|---|
| `strip/dinov3_s` | 99,6 | 70,9 | 31,3 | 1,5 |
| `strip/dinov3_s_long` | 99,7 | 84,3 | 39,3 | 7,3 |
| `strip/dinov3_s_flat` | 100,0 | 99,4 | 4,1 | 0,0 |
| `strip/dinov3_b` | 99,9 | 88,4 | 34,9 | 1,9 |
| `strip/dinov3_b_long` | 99,9 | 96,6 | 44,2 | 9,7 |
| `strip/dinov3_b_long_c2` | 99,8 | 94,7 | 44,6 | 12,1 |
| `strip/jepa_s` | 31,7 | 0,1 | 18,7 | 0,0 |
| `strip/jepa_s_ft` | 99,7 | 96,1 | 31,1 | 0,5 |
| `strip/jepa_s_ft_long` | 99,7 | 95,0 | 36,5 | 1,2 |

### Cross-cut (4 x 40 mm, unas 450 piezas por página)

| Modelo | Plano: derecha | Plano: debajo | Curvado: derecha | Curvado: debajo |
|---|---|---|---|---|
| `cross/dinov3_s` | 74,3 | 95,4 | 38,3 | 55,7 |
| `cross/dinov3_s_flat` | 97,1 | 98,7 | 5,6 | 4,6 |
| `cross/dinov3_b` | 87,0 | 97,6 | 53,4 | 63,5 |
| `cross/dinov3_b_long` | 95,8 | 98,9 | 69,8 | 72,4 |
| `cross/jepa_s` | 6,2 | 31,0 | 4,9 | 16,6 |
| `cross/jepa_s_ft` | 81,7 | 96,8 | 46,5 | 59,6 |
| `cross/jepa_s_ft_long` | 93,8 | 98,0 | 63,7 | 66,6 |

### Micro-cut (2 x 15 mm, unas 2.200 piezas por página)

| Modelo | Plano: derecha | Plano: debajo | Curvado: derecha | Curvado: debajo |
|---|---|---|---|---|
| `micro/dinov3_s` | 78,8 | 94,7 | 53,1 | 69,9 |
| `micro/dinov3_s_flat` | 92,3 | 96,2 | 6,8 | 22,9 |
| `micro/dinov3_b` | 90,8 | 97,2 | 70,8 | 76,0 |
| `micro/dinov3_b_long` | 96,6 | 98,6 | 84,9 | 80,8 |
| `micro/jepa_s` | 2,4 | 50,1 | 1,8 | 31,7 |
| `micro/jepa_s_ft` | 83,5 | 95,9 | 60,4 | 72,7 |
| `micro/jepa_s_ft_long` | 94,7 | 97,5 | 78,9 | 76,7 |

### Tiras reales (100 páginas S-Cdip, 2.291 tiras, 300 dpi; sin entrenamiento real previo salvo en los modelos robustos)

| Modelo | Tamaño | Vecino derecho | Uniones tras resolver | Páginas perfectas |
|---|---|---|---|---|
| `strip/jepa_s_ft_long`, antes del reentrenamiento | 93 MB | 52,8 | 64,6 | 6 de 100 |
| `quantized/strip/jepa_s_ft_robust/int4` | 14 MB | 80,6 (78,7-82,4) | 92,1 | 40 de 100 |
| `quantized/strip/jepa_s_ft_robust150/int4` | 14 MB | 83,3 (81,4-85,1) | 92,4 | 36 de 100 |
| Vision-language judge (sin reentrenar) | 4,6 GB | 87,0 (84,4-89,5) | 94,0 | 51 de 100 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 7,0 GB en total, mientras que las variantes cuantizadas de Shred-JEPA ocupan 14 MB.
- GPU recomendadas: no disponibles explícitamente; el ejemplo de inferencia embebida usa NVIDIA Jetson AGX Orin (0,09 s por página, 16 W).
- Cabe en GPU de consumo: no se especifica; las variantes int4 de 14 MB son compatibles con dispositivos de muy baja memoria (navegador y Jetson).
- Opciones de despliegue: exportación ONNX y uso vía `timm`; demo web cliente con int4. No se indican despliegues con vLLM, llama.cpp ni TGI (no aplica a modelo de visión).
- Latencia y throughput: 0,09 s por página en Jetson AGX Orin para el modelo int4 robusto; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strip/dinov3_b_long` (este repo) | no disponible (ViT-B/16) | no aplica | 99,9 % posible derecha plana, 96,6 % páginas perfectas planas; 44,2 % curvado | dinov3-license | safetensors, ONNX |
| `strip/jepa_s_ft_robust/int4` (este repo) | no disponible (14 MB int4) | no aplica | 80,6 % derecha real; 40/100 páginas perfectas reales | dinov3-license | int4 |
| `kishor1123/docshred-vlm-judge` | no disponible (4,6 GB) | no disponible | 87,0 % derecha real, 51/100 páginas perfectas | no disponible | Hugging Face |

No se han identificado en la información proporcionada otros modelos comparables de reconstrucción de documentos triturados fuera de la propia familia DocShred.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en generación de texto; el riesgo es asignar un vecino incorrecto con puntuación alta, especialmente en páginas muy curvadas (por ejemplo, 44,2 % de acierto en strip-cut curvado).
- Dependencia del tipo de corte: cada modelo está entrenado para un tipo de trituradora concreto (strip-cut, cross-cut o micro-cut); usar el modelo de un tipo distinto degradará el rendimiento.
- Fragilidad con piezas reales: los modelos generales aprendieron principalmente de la línea de corte simulada y sufren una caída fuerte (52,8 % de acierto en tiras reales) si no se usan las variantes `_robust`.
- Las variantes `_flat` están limitadas a piezas planas; con piezas curvadas su acierto baja a 4,1 % en strip-cut.
- Las variantes robustas de cross-cut y micro-cut solo se probaron con piezas simuladas; su validez en piezas reales no está verificada.
- Limitaciones de idioma: el modelo es de visión y no evalúa capacidades textuales; no disponible.
- Licencia `dinov3-license`: consultar `LICENSE.md` antes de uso comercial; hay restricciones propias de DINOv3 que pueden limitar despliegues comerciales, no detalladas aquí.
- Restricciones de producción: el repositorio ocupa 7,0 GB y no se proporcionan cifras de latencia para GPUs convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/docshred-dinov3
- Dataset DocShred: https://huggingface.co/datasets/kishor1123/DocShred
- Código, resultados y white paper: https://github.com/kishordgupta/docshred
- Demo web: https://kishordgupta.github.io/docshred/webdemo/
- Vision-language judge relacionado: https://huggingface.co/kishor1123/docshred-vlm-judge
- Referencia S-Cdip (Paixão et al., 2020): https://github.com/thiagopx/deeprec-pr20
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
- Notas de cuantización y despliegue: `quantized/README.md` en el repositorio
