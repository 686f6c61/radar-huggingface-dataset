# larlyssa/vesuvius-clean-aff18-open

## Resumen

`vesuvius-clean-aff18-open` es un modelo de segmentación 3D de volúmenes de papiro obtenidos mediante tomografía computarizada (CT), desarrollado por el usuario larlyssa en el contexto del Vesuvius Challenge. El modelo resuelve un problema muy concreto: a partir de un recorte de CT de hasta 256³ vóxeles, predice de forma conjunta una máscara de la lámina de papiro (`band_prob`), normales de superficie 3D sin signo (`normals`), afinidades multi-escala de misma lámina en 18 canales (`aff18`) y una probabilidad opcional de hueco entre láminas (`gap_prob`). Estas cuatro salidas están pensadas para alimentar un solver de Mutex Watershed 3D que separa capas de papiro apiladas.

La relevancia del modelo es doble. Por un lado, es un checkpoint puramente MIT (pesos en `safetensors` de 107 MB, sin pickle) que evita dependencias de repositorios externos y datos reservados del GP2027, lo que lo hace apto para el checklist del premio de tinta 3D de 150 000 USD. Por otro, con solo 26,8 M de parámetros y una latencia de aproximadamente 0,15 s por volumen de 256³ en A100, ofrece un coste de inferencia muy bajo comparado con alternativas como `ATLAS-15k` (66 M de parámetros, 270 MB).

La arquitectura es una `DeeperViT3d` de 288 dimensiones, 10 capas, 6 cabezas y RoPE 3D mixto con SwiGLU, seguida de una FPN 3D de 128-64-32-32. Está entrenada estrictamente desde el DINOvol oficial de ScrollPrize sobre 2 659 cubos auditados del bucket abierto, sin datos de GP2027 ni mallas de trazadores aprendidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CleanAff18OpenNet`: `DeeperViT3d-288d-10L-6H-MixedRoPE3D-SwiGLU` + FPN 3D 128-64-32-32 |
| Parametros totales | 26 760 951 (26 761 031 elementos totales, 240 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada limitada a recortes de 256³ vóxeles por inferencia (tiling con solapamiento para volúmenes mayores) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo de visión 3D, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (107,07 MB, fp32, sin pickle) |

## Arquitectura y entrenamiento

El modelo es un transformer 3D (`DeeperViT3d`) con 288 dimensiones de embedding, 10 capas y 6 cabezas de atención, usando RoPE 3D mixto y activación SwiGLU. Sobre el tronco se añade una FPN 3D con canales 128-64-32-32 que produce cuatro cabezas de salida alineadas con vóxeles: máscara de lámina (`band_prob`, 1 canal), normales 3D sin signo (`normals`, 3 canales), afinidades de misma lámina en 18 canales (`aff18`: 3 atractivas y 15 repulsivas multi-escala) y probabilidad de hueco entre láminas (`gap_prob`, 1 canal, opcional).

El entrenamiento parte del DINOvol oficial `scrollprize/dinovol_ps8_9.6um_101626` (checkpoint `teacher_305k.pt`) y usa 2 659 cubos auditados del bucket abierto. Las normales se supervisan en escaneos nativos de 113/116 keV (Structure Tensor 3D clásico, ramas B y A2) y en `PHerc1667` (rama A1), mientras que `band_prob`, `gap_prob` y `aff18` se supervisan estrictamente con la rama A (`PHerc1667` L2 y `PHerc0009B` pre-GP2027, con `w_aff_same_st = 0.0`). No se usan datos de GP2027, `ATLAS-15k`, `AtlasMiniH` ni mallas de trazadores aprendidos. El modelo se entrenó a resoluciones de 8,64-9,60 µm; para otros escaneos (4 µm, 20 µm) se recomienda remuestrear a ~8,5-9,6 µm para una calibración correcta de las afinidades.

## Capacidades

- Segmentación 3D de láminas de papiro en recortes de CT de hasta 256³ vóxeles.
- Predicción de máscara de espesor completo (`band_prob`) con separación limpia de huecos de aire (`void_band = 0.0052`).
- Predicción de normales de superficie 3D sin signo y unitarias (`med|cos| = 0.9912` en GT de scroll 113 keV no visto; `0.995` en `ATLAS-15k` heredado).
- Predicción de afinidades de misma lámina en 18 canales (3 atractivas y 15 repulsivas multi-escala) con margen `same - diff = 0.7395`.
- Predicción opcional de probabilidad de hueco entre láminas (`gap_prob`).
- Inferencia sobre volúmenes mayores que 256³ mediante tiling con solapamiento y mezcla Hann, con alineación hemisférica de normales.
- Acepta entrada `uint8 [0..255]` o `uint16` autoescalado; rechaza floats normalizados con `ValueError`.
- No soporta tool calling, agentes, texto ni capacidades multilingües: es un modelo puramente de visión 3D.

## Casos de uso

- Segmentación y separación de capas en rollos de papiro: el modelo genera `aff18` y `band_prob` que alimentan el solver Mutex Watershed 3D (`layer_separator_3d`) para separar vueltas apiladas y muy próximas, un paso previo imprescindible para la lectura virtual de los textos.
- Extracción de geometría de superficie para renderizado: las normales unitarias (`normals`) permiten reconstruir la superficie del papiro con iluminación realista y detectar pliegues o zonas dañadas en el volumen.
- Limpieza de volúmenes CT ruidosos: `band_prob` con `void_band = 0.0052` discrimina el núcleo de papiro frente al aire, lo que sirve para enmascarar y limpiar volúmenes antes de otros procesados.
- Investigación en el Vesuvius Challenge: al ser MIT y no depender de GP2027 ni de mallas de trazadores, es una base reproducible para experimentar con nuevas estrategias de segmentación y comparar contra `ATLAS-15k`.
- Procesado por lotes de grandes volúmenes: `predict_volume(ct_u8, tile_size=128, stride=96)` permite procesar escaneos completos con tiling solapado y mezcla Hann, útil en pipelines automatizados de digitalización.
- Validación de calidad de escaneos: la comparación entre `band_prob`, `gap_prob` y las normales permite detectar zonas con núcleos finos o regiones multi-capa deshilachadas donde la calibración de afinidades puede degradarse.
- Docencia y prototipado: con 26,8 M de parámetros y 107 MB, se puede cargar en entornos con recursos limitados para demostrar técnicas de segmentación 3D instancia y transformers volumétricos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre scrolls públicos retenidos (0 cubos de evaluación en entrenamiento):

| Metrica | Null aleatorio | `ATLAS-15k` (CC BY-NC) | `Clean-Aff18-Open v1.1` (MIT) |
|---|---:|---:|---:|
| Error mediano de superficie en GT de scroll 113 keV no visto (vox) ↓ | 0,890 | 0,773 | 0,765 (-14,0 % vs null) |
| `med\|cos\|` de normales en GT de scroll 113 keV no visto ↑ | — | 0,995 | 0,9912 |
| `\|cos\|` de normales en mitad de lámina de `PHerc1667` ↑ | — | — | 0,9908 |
| `\|cos\|` de normales ST en 113/116 keV no etiquetado (rama B) ↑ | — | — | 0,9904 |
| `void_band` de `band_prob` en aire ↓ | — | 0,0471 (recorte `PHerc0813`) | 0,0052 de media (0,0058 en `PHerc0813`, 8,1× más limpio) |
| Margen de afinidad 18 canales (`same - diff`) ↑ | — | — | 0,7395 (`same = 0,9226`, `diff = 0,1831`) |
| Parámetros / tamaño / latencia (256³, A100) | — | 66,0 M · 270 MB | 26,8 M · 107 MB · ~0,15 s |

## Requisitos de hardware

- VRAM estimada: el checkpoint fp32 ocupa 107 MB; con activaciones para un recorte de 256³ la huella es moderada, aunque no se publica una cifra exacta de VRAM pico (no disponible).
- GPU recomendadas: A100 para la latencia publicada de ~0,15 s por 256³; H100 previsiblemente inferior; RTX 4090 y GPUs consumer de gama alta deberían poder ejecutar recortes de 128³ o 256³ con tiling.
- Cabe en GPU consumer: sí, dado el tamaño del modelo (26,8 M de parámetros), aunque la latencia exacta en consumer no está publicada.
- Opciones de despliegue: paquete `vesuvius-surface-kit` (pip desde GitHub) con `predict_crop` y `predict_volume`; pesos `safetensors` cargables con `strict=True` y `HF_HUB_OFFLINE=1`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje).
- Latencia y throughput: ~0,15 s por volumen de 256³ en A100; para volúmenes mayores, el coste escala con el número de tiles solapados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Clean-Aff18-Open v1.1` | 26,8 M | recortes ≤256³ | error de superficie 0,765 vox; `void_band` 0,0052; margen aff 0,7395 | MIT | Hugging Face (107 MB) |
| `ATLAS-15k` (legacy) | 66,0 M | no disponible | error de superficie 0,773 vox; `void_band` 0,0471; `med\|cos\|` 0,995 | CC BY-NC | no disponible en la información |
| `AtlasMiniH` | no disponible | no disponible | no disponible | no disponible | mencionado como excluido del entrenamiento |
| DINOvol `scrollprize/dinovol_ps8_9.6um_101626` | no disponible | no disponible | usado como inicialización del profesor | no disponible | Hugging Face (ScrollPrize) |

## Limitaciones y advertencias

- Ámbito de supervisión asimétrico: las normales se supervisan en escaneos nativos de 113/116 keV y en `PHerc1667`, pero `band_prob`, `gap_prob` y `aff18` solo con la rama A (`PHerc1667` L2 y `PHerc0009B` pre-GP2027), lo que puede limitar la generalización de estas tres salidas a otros escaneos.
- Resolución: entrenado a 8,64-9,60 µm; escaneos a 4 µm o 20 µm deben remuestrearse a ~8,5-9,6 µm para una calibración correcta de afinidades.
- Calibración del Mutex Watershed: los valores por defecto de `LayerSeparatorConfig` (`rep_boost=-2`) separan bien en dominio, pero en escaneos 113 keV no vistos con núcleos más apretados o regiones multi-capa deshilachadas la repulsión de corto alcance (`r=2,4`) puede ser más blanda y producir fusiones parciales; conviene ajustar `band_thr` y `rep_boost` sobre un recorte de validación.
- La visualización principal usa `rep_boost=+2`, filtrado de fragmentos `<50 px` y relleno al vecino más cercano sobre `band_prob >= 0.50`, parámetros que no son los de por defecto.
- No es un modelo lingüístico: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación en el sentido de falsos positivos de máscara o afinidad en regiones fuera de distribución (escaneos con geometría muy distinta a la de entrenamiento).
- Licencia MIT para código y pesos, pero el uso de datos derivados del Vesuvius Challenge puede estar sujeto a los términos de ScrollPrize; verificar `PROVENANCE.md` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/larlyssa/vesuvius-clean-aff18-open
- Repositorio del kit de inferencia y entrenamiento: https://github.com/fayrose/vesuvius-surface-kit
- DINOvol de referencia: https://huggingface.co/scrollprize/dinovol_ps8_9.6um_101626
- Provenance (dentro del repo del modelo): `PROVENANCE.md` y `provenance.json` en https://huggingface.co/larlyssa/vesuvius-clean-aff18-open
- Vesuvius Challenge: https://scrollprize.org
