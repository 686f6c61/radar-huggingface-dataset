# lucasan123/rectoknife-3d-ink

## Resumen
RectoKnife-3D es un conjunto de checkpoints de segmentación volumétrica 3D para detección de tinta de carbono en rollos de papiro carbonizados del Vesubio (en concreto, los escaneos de Herculano). El autor, lucasan123, lo publica bajo licencia MIT en el marco del Vesuvius Challenge 2027. El objetivo es dado un volumen de tomografía de alta resolución (en torno a 8,6–9,4 µm/voxel) predecir directamente el área con tinta dentro de un recorte cúbico de 128³ o 192³ vóxeles, sin mallado, sin peelings 2D y sin lector 2D en inferencia.

El modelo se construye sobre backbones fundacionales 3D del proyecto ScrollPrize: `dinovol_ps8_9.6um` (31,3 M de parámetros) y `winding_surface_model_v3` (70,8 M). El componente propio del autor es un decodificador sin checkerboard, con padding por replicación, junto con un mecanismo denominado Recto-Sheet Depth Knife y un postprocesado sin pesos denominado LN-STAD (variante de STAD-3D).

Es relevante ahora porque demuestra una cadena completamente libre de pesos con licencia CC-BY-NC, y porque su mejor checkpoint (v4.1) obtiene un AUC-ROC de 0,767 en el conjunto `PHerc0841` (fuera de entrenamiento) con protocolo limpio, lo que sirve como referencia reproducible para la comunidad que trabaja en segmentación de tinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone fundacional 3D (`dinovol_ps8_9.6um` o `winding_surface_model_v3`) + decodificador convolucional 3D sin checkerboard con padding por replicación; postprocesado LN-STAD sin pesos |
| Parametros totales | 31,3 M (variantes DinoVol 9,6 µm) o 70,8 M (variantes WSM v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de recorte nativa de 128³, 160³ o 192³ vóxeles (equivale a 1,20–1,80 mm de lado según el checkpoint) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch `.pt` en float32/EMA; nótese que los checkpoints DinoVol ocupan 125,2–125,7 MB y los WSM v3 283,5 MB, lo que sugiere fp32) |
| Idiomas soportados | No aplica (modelo de visión 3D) |
| Licencia | MIT (100 % permisiva, sin pesos CC-BY-NC) |
| Formato de pesos | PyTorch `.pt` (EMA); repo total 1,1 GB |

## Arquitectura y entrenamiento
Cada checkpoint acopla un backbone fundacional 3D de ScrollPrize (`dinovol_ps8_9.6um_101626` de 31,3 M de parámetros o `winding_surface_model_v3` de 70,8 M) con un decodificador 3D propio del autor: sin artefactos checkerboard, con padding por replicación en lugar de zero-padding, y un módulo "Recto-Sheet Depth Knife" pensado para localizar la hoja en profundidad. El postprocesado `LN-STAD` (variante de `STAD-3D` de archie-fox) no tiene pesos entrenados y se aplica in-crop. En inferencia no se requiere ningún peso de profesor docente, ni lector 2D, ni mallado.

Los checkpoints se entrenaron sobre 17 o 26 rollos del Vesubio (entre 214 y 434 bloques, según checkpoint), con recortes cúbicos nativos de 128³, 160³ o 192³ vóxeles correspondientes a 1,20–1,80 mm. La integración de los backbones se realizó sobre los pesos fundacionales autorizados por ScrollPrize. La card indica que se verificó zero-leakage mediante `verify_zero_leakage.py`, con al menos 448 vóxeles (~4,2 mm) de margen por debajo del rango `[floor(2*Z/3), Z)` en los 13 rollos reservados al Grand Prize. No se documentan detalles sobre volumen total de tokens/vóxeles, composición exacta de las etiquetas, o si se usó RLHF/DPO (no aplicable a un modelo de segmentación). Los datos etiquetados provienen de `scrollprize/ink_9um` (MIT), `domenicor046/reader-v4` (MIT) y `Qualzz20/ATLAS-15k` (MIT).

## Capacidades
- Segmentación volumétrica 3D de tinta de carbono en tomografías de papiro carbonizado.
- Localización de la hoja (sheet) en profundidad dentro de un recorte cúbico, con mecanismos `Recto-Sheet Depth Knife` y postprocesado `LN-STAD`.
- Inferencia end-to-end "crop-only": no requiere malla, peeling 2D ni lector 2D.
- Soporte multi-escala de recorte (128³, 160³, 192³ vóxeles).
- Compatible con escaneos de ~8,64 µm/voxel y ~9,366–9,6 µm/voxel según el checkpoint.
- No dispone de generación de texto, tool calling, agentes, razonamiento simbólico ni capacidades multimodales de lenguaje.

## Casos de uso
- Reconstrucción asistida de papiros del Vesubio: aplicar los checkpoints sobre OME-Zarr procedentes de micro-CT para producir mapas de probabilidad de tinta por hoja, como paso previo a un lector 2D o a inspección humana.
- Investigación arqueológica reproducible: usar `v4.1` como referencia de AUC sobre `PHerc0841` (0,767 con IC 95 % 0,716–0,811) para validar nuevas técnicas de segmentación.
- Benchmarking de modelos fundacionales 3D en patrimonio cultural: comparar `dinovol_ps8_9.6um` frente a `WSM v3` como backbones bajo un mismo decodificador y protocolo.
- Generación de propuestas de regiones candidatas: reducir el espacio de búsqueda en volúmenes enormes filtrando x, y, z antes de pasar a lectores 2D más costosos.
- Detección de profundidad de hoja para generar superficies de rectificación: usar el `Sharp5.5` (11,63×–12,70×) como métrica de localización de hoja para alimentar etapas de flattening.
- Fine-tuning en rollos nuevos: usar `v4_dino9um_160` como base y afinar sobre escaneos propios para obtener variantes tipo `v4.1`.
- Validación de leakage en pipelines de competición: reutilizar `verify_zero_leakage.py` para comprobar separación entre particiones de entrenamiento y los 13 rollos reservados.
- Despliegue en entornos con alta restricción de VRAM: variante `v2_dino9um_128_17sc_ema` con recorte de 128³ (~1,20 mm) y 125,7 MB de pesos.

## Benchmarks y rendimiento
Protocolo limpio (56 639 puntos de etiqueta oficiales fuera de tiles de `PR #2877`, rollo `PHerc0841`, 9,366 µm/voxel, fuera de entrenamiento):

| Modelo | AUC-ROC (IC 95 %) | Nota |
|---|---|---|
| RectoKnife v4.1 (`v4_dino9um_160` afinado) | 0,767 (0,716–0,811) | Aceptado por su puntuación en estos puntos; pueden ser ligeramente optimistas |
| RectoKnife `0.8 v4_dino9um_160 + 0.2 v2_dino9um_128` | 0,746 (0,690–0,798) | Pesos elegidos en otro segmento (`w00`) |
| RectoKnife v4 (`v4_dino9um_160` solo) | 0,744 | |
| `ink_9um` (referencia) | 0,693 | Referencia externa |
| `reader-v4` (referencia) | 0,802 | Referencia externa |
| `argus-v3` (referencia) | 0,811 | Referencia externa |
| `vesuvius-3d-ink` (referencia) | 0,822 | Referencia externa |

Otras métricas de desarrollo (con caveats de selección): `Comp=0,7835` y `0306B Sharp5.5=11,63×` para `v4_wsm3_160`; `0306B Sharp5.5=12,70×` y 0,00 % FP en zona en blanco de `0841` para `v3_wsm3_192`; `ROC m3=0,7766` y `s2=0,8733` para `v2_dino9um_160`; 0,728 en test limpio para `v2_dino9um_128`. Sobre 40 letras aleatorias del mismo rollo, los modelos propios se sitúan en 0,65–0,68 y el ranking entre ensembles cambia. Los modelos localizan la hoja y las áreas entintadas, pero no producen letras legibles por sí solos.

## Requisitos de hardware
- Pesos: 125,2 MB (DinoVol 9,6 µm) y 283,5 MB (WSM v3). El repo completo ocupa 1,1 GB.
- VRAM de inferencia: no disponible en la información proporcionada; por tamaño del backbone (31–71 M) y del recorte (128³–192³ vóxeles), es esperable que la variante más exigente sea la de 192³ sobre WSM v3, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada. La variante `v2_dino9um_128` se etiqueta como "fast low-VRAM", lo que sugiere compatibilidad con GPU consumer, pero no se nombran modelos concretos (A100, H100, RTX 4090, etc.).
- Despliegue: el README referencia un flujo de inferencia OME-Zarr "one-command" en el repositorio GitHub `lucasan123/rectoknife-3d-ink`. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica a un modelo de segmentación 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / recorte | AUC-ROC en `PHerc0841` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RectoKnife-3D v4.1 | 31,3 M (backbone) | 160³ vóxeles (~1,6 mm) | 0,767 | MIT | Hugging Face (este repo) |
| `scrollprize/ink_9um` | No disponible | No disponible | 0,693 (mismo protocolo) | MIT | Hugging Face |
| `domenicor046/reader-v4` | No disponible | No disponible | 0,802 (mismo protocolo) | MIT | Hugging Face |
| `argus-v3` | No disponible | No disponible | 0,811 (mismo protocolo) | No disponible | No disponible |
| `vesuvius-3d-ink` | No disponible | No disponible | 0,822 (mismo protocolo) | No disponible | No disponible |

Los modelos externos tienen AUC superior en el protocolo limpio; los RectoKnife-3D destacan por ser 100 % MIT (sin pesos CC-BY-NC), end-to-end crop-only y por ofrecer métricas de localización de hoja (`Sharp5.5`) junto con las de clasificación de tinta.

## Limitaciones y advertencias
- Los checkpoints no producen letras legibles por sí solos: localizan hoja y áreas entintadas, pero la lectura final requiere etapas posteriores.
- La puntuación de 0,767 de `v4.1` se obtuvo sobre puntos de los que se disponía al aceptar el modelo; el propio autor advierte que puede ser ligeramente optimista.
- En 40 letras aleatorias del mismo rollo, el rendimiento cae a 0,65–0,68 y el orden entre ensembles cambia: el modelo es sensible al criterio de evaluación.
- Números de desarrollo (0,777 en tiles de `PR #2877`, benchmark de 12 bloques, panoramas) usaron los mismos datos para seleccionar pesos o pseudo-etiquetas de `reader-v4` como verdad: no son comparables con el protocolo limpio.
- El AUC medio de v4.1 (0,767) queda por debajo de referencias externas (`reader-v4` 0,802, `argus-v3` 0,811, `vesuvius-3d-ink` 0,822) en el mismo conjunto.
- La métrica de localización de hoja (`Sharp5.5` 11,63–12,70×) solo se publica en benchmarks de desarrollo, no en el protocolo limpio.
- Licencia MIT, sin restricciones para uso comercial, pero no se acompaña de los pesos de los backbones ni de verificaciones independientes.
- No hay información sobre sesgos (no aplica en el sentido habitual, pero sí sobre distribución de rollos: entrenado con 17–26 rollos, lo que puede limitar la generalización a otros estilos de carbonización).
- No hay datos de latencia, throughput ni VRAM publicados: cualquier planificación de producción debe medirse localmente.
- El pipeline de inferencia (`ome-zarr`, `verify_zero_leakage.py`, decodificador con padding por replicación) depende del repositorio GitHub del autor; el repo de Hugging Face solo publica los pesos.

## Enlaces
- Hugging Face: https://huggingface.co/lucasan123/rectoknife-3d-ink
- GitHub (código, protocolos, comparativas visuales, inferencia OME-Zarr): https://github.com/lucasan123/rectoknife-3d-ink
- Repo de referencia `STAD-3D`: https://github.com/archie-fox/stad3d
- `scrollprize/ink_9um`: https://huggingface.co/scrollprize/ink_9um
- `domenicor046/reader-v4`: https://huggingface.co/domenicor046/reader-v4
- `Qualzz20/ATLAS-15k`: https://huggingface.co/Qualzz20/ATLAS-15k
- `dinovol_ps8_9.6um_101626` (backbone DinoVol, ScrollPrize whitelisted): no disponible enlace directo en la información proporcionada
- `winding_surface_model_v3` (backbone WSM v3, ScrollPrize whitelisted): no disponible enlace directo en la información proporcionada
