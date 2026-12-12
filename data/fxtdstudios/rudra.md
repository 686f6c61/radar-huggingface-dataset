# fxtdstudios/RUDRA

## Resumen

RUDRA es un conjunto de pesos de investigación publicados por FXTD Studios (fxtdstudios) que aborda la reconstrucción de alto rango dinámico (HDR) desde material de bajo rango dinámico (SDR). No es un modelo de lenguaje ni un generador de imágenes convencional: el repositorio contiene dos familias independientes de modelos orientadas al pipeline de imagen, ambas con una convención radiométrica común basada en escena lineal normalizada a 10.000 nits con blanco difuso en 203 (ITU-R BT.2408). La primera familia, `sdr2hdr/`, realiza mapeo tonal inverso sobre una única imagen de 8 bits; la segunda, situada en la raíz del repositorio, consiste en decodificadores que convierten latentes de difusión directamente a HDR de escena lineal, evitando el VAE con mapeo tonal.

La pieza central de `sdr2hdr/` es una U-Net compacta que predice un residuo sobre un mapeo tonal inverso ACES analítico, en lugar de predecir la imagen completa. Recibe seis canales (RGB SDR más la línea base analítica) y emite cinco (un residuo en dominio logarítmico y dos máscaras). El modelo más pequeño de la familia ronda 1,2 millones de parámetros, mientras que la variante de mayor capacidad alcanza 4,77 millones, lo que lo sitúa en un régimen de extrema ligereza computacional.

El proyecto es relevante ahora porque documenta con rigor sus propios límites: el autor retiró cautelarmente el modelo `sdr2hdr_image_v8` el 30 de noviembre de 2026 por motivos de atribución de datos de entrenamiento, y publica métricas internas (PU21-PSNR y ColorVideoVDP JOD) frente a su propia línea base analítica, advirtiendo explícitamente de que ningún método publicado se ha evaluado sobre su partición. La licencia es no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net compacta (familia `sdr2hdr/`); decodificadores de latentes de difusión (familia raíz) |
| Parámetros totales | 37.011 a 4.770.117 según el archivo (p. ej. `sdr2hdr_image_v5`: 1.196.197; `sdr2hdr_shadow_v1`: 1.217.318; `sdr2hdr_image_v6`: 4.770.117; `sdr2hdr_temporal_v1`: 37.011) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; no aplica) |
| Licencia | `rudra-weights-noncommercial` (no comercial) |
| Formato de pesos | safetensors (con configuración de arquitectura embebida en metadatos); `SHA256SUMS` e `index.json` adjuntos |

## Arquitectura y entrenamiento

La familia `sdr2hdr/` emplea una U-Net que no reconstruye la imagen HDR de forma directa, sino que predice un residuo sobre un mapeo tonal inverso ACES analítico. La entrada son seis canales: RGB SDR normalizado de 8 bits más la línea base analítica; la salida son cinco canales: un residuo en dominio logarítmico y dos máscaras. La curva analítica realiza el mapeo y la red aporta únicamente lo que una curva no puede conocer. La configuración de arquitectura viaja dentro de los metadatos de cada safetensors, incluyendo el parámetro `corpus_ev`, que fija la línea base analítica sobre la que cabalga el residuo (el retirado v8 usaba `0.0`; el resto de archivos usa el valor heredado `-1`).

El entrenamiento se documenta con particiones y semillas concretas. `sdr2hdr_shadow_v1` se entrenó con la columna vertebral v5 más una compuerta de sombras entrenada, semilla 20260901; `sdr2hdr_shadow_s2` y `sdr2hdr_shadow_s3` repiten la receta con semillas 2 y 3. `sdr2hdr_image_v5` es la columna vertebral sola, sin compuerta, y `sdr2hdr_image_v6` es una ablación de 4× capacidad con 64 canales base. El retirado `sdr2hdr_image_v8` se entrenó con SDR real en la mezcla sobre un corpus de 0 EV (paso 48.000) y se retiró el 30 de noviembre de 2026 como precaución por el uso de títulos de Netflix Open Content bajo CC BY 4.0. `sdr2hdr_temporal_v1` es un refinador temporal que no es una `SDR2HDRNet` y no cargará como tal.

## Capacidades

- Mapeo tonal inverso de una sola imagen: reconstruye HDR de escena lineal a partir de un fotograma SDR de 8 bits.
- Predicción de residuo sobre línea base analítica ACES, con salida en RGB de escena lineal normalizado a 10.000 nits y blanco difuso en 203 (ITU-R BT.2408).
- Decodificación de latentes de difusión directamente a HDR de escena lineal, omitiendo el VAE con mapeo tonal (familia de decodificadores en la raíz).
- Refinado temporal mediante `sdr2hdr_temporal_v1` (37.011 parámetros).
- Carga autocontenida: cada archivo safetensors incluye su configuración de arquitectura, lo que permite instanciar la red sin archivos auxiliares.
- Integración con ComfyUI (`library_name: comfyui`) y pipeline declarado `image-to-image`.
- Soporte de formatos de salida HDR (OpenEXR, Radiance) según las etiquetas del repositorio.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento: es un modelo de imagen especializado.

## Casos de uso

- Remasterización de catálogos SDR a HDR: aplicar `sdr2hdr_shadow_v1` o sus variantes de semilla sobre fotogramas de 8 bits para generar versiones de escena lineal, usando la compuerta de sombras para evitar la regresión en escenas de bajo rango dinámico que sufre la columna vertebral sola.
- Restauración de material con curvas tonales desconocidas: la condición `hard` del benchmark (curva desconocida, croma 4:2:0, banding, JPEG) refleja el caso de material comprimido o mal graduado, donde el modelo reporta +1,12 dB de media en PU21-PSNR.
- Integración en pipelines de ComfyUI: al declarar `library_name: comfyui`, el modelo puede insertarse como nodo de mapeo tonal inverso dentro de flujos de imagen a imagen existentes.
- Generación HDR en difusión: los decodificadores de la raíz permiten obtener salida HDR de escena lineal directamente desde latentes, útil para pipelines de síntesis que necesiten OpenEXR o Radiance sin pasar por un VAE con mapeo tonal.
- Investigación en mapeo tonal inverso: las ablaciones publicadas (v5 sin compuerta, v6 con 4× capacidad, tres semillas de compuerta) permiten reproducir y comparar recetas con puntos de control concretos.
- Refinado temporal de secuencias: `sdr2hdr_temporal_v1` puede emplearse como paso posterior para estabilizar la coherencia entre fotogramas en vídeo convertido a HDR.
- Evaluación metodológica: sirve como caso de estudio de buenas prácticas de publicación, al incluir intervalos de confianza bootstrap al 95 %, particiones held-out y retirada cautelar de pesos por motivos de licencia de datos.

## Benchmarks y rendimiento

Resultados sobre 429 fotogramas held-out a 1280×720 nativos, frente a la línea base analítica inversa-ACES sobre la que se apoya el modelo. `clean` es entrada bien graduada; `hard` es la condición de despliegue (curva tonal desconocida, croma 4:2:0, banding, JPEG).

| Modelo | clean dB | clean JOD | hard dB | hard JOD |
|---|---:|---:|---:|---:|
| shadow_v1 | +0,07 | +0,113 | +1,24 | +0,389 |
| shadow_s2 | +0,71 | +0,068 | +0,96 | +0,308 |
| shadow_s3 | +0,45 | +0,089 | +1,18 | +0,358 |
| media ± sd | +0,41 ± 0,33 | +0,090 ± 0,023 | +1,12 ± 0,15 | +0,352 ± 0,041 |
| image_v5 | −3,00 | −0,046 | +1,43 | +0,443 |
| image_v6 | −2,75 | +0,004 | +0,96 | +0,343 |

Resultados del retirado `sdr2hdr_image_v8` frente a la inversa analítica, con intervalos de confianza bootstrap al 95 %:

| Banco | PU21 dB vs inversa | CVVDP JOD vs inversa |
|---|---:|---:|
| real (Meridian, 287 fotogramas) | +0,02 [−0,03, +0,08], 38/287 por delante | +0,020 [+0,003, +0,036] |
| oog | −0,29 | −0,09 |
| mix | −0,03 | −0,12 |
| aces | −11,2 | −0,87 |

Frente a `shadow_v1` sobre los mismos 287 fotogramas: +4,14 dB [+4,10, +4,17], 287/287, +0,026 JOD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio completo es de 0,2 GB y los modelos individuales van de 37.011 a 4,77 millones de parámetros, por lo que la huella de pesos es de unos pocos megabytes.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, cualquier GPU consumer moderna debería alojarlos con holgura, pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido número de parámetros, aunque no se documenta oficialmente.
- Opciones de despliegue: ComfyUI (librería declarada), carga directa en PyTorch mediante `SDR2HDRNet.from_config` y `safetensors.torch.load_file` con el paquete `rudra` instalado desde el repositorio de GitHub (`pip install -e .`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUDRA `sdr2hdr_shadow_v1` | 1.217.318 | no aplica | +0,07 dB clean / +1,24 dB hard (frente a su línea base) | no comercial | Hugging Face |
| RUDRA `sdr2hdr_image_v6` | 4.770.117 | no aplica | −2,75 dB clean / +0,96 dB hard | no comercial | Hugging Face |
| RUDRA `sdr2hdr_image_v5` | 1.196.197 | no aplica | −3,00 dB clean / +1,43 dB hard | no comercial | Hugging Face |

No se dispone de comparación con métodos externos de mapeo tonal inverso: el propio autor advierte de que ningún método publicado se ha evaluado sobre su partición, por lo que las cifras deben leerse como progreso interno y no como comparación entre modelos.

## Limitaciones y advertencias

- Ningún método publicado se ha puntuado sobre la partición del autor; todas las cifras son frente a su propia línea base analítica y deben interpretarse como progreso interno.
- La columna vertebral sola regresa en entrada limpia: `image_v5` pierde 3,0 dB de PU21-PSNR en fotogramas bien graduados, con el fallo concentrado en escenas de bajo rango dinámico (los 60 peores: −10,76 dB con pico mediano de 238 nits; los 60 mejores: +3,41 dB con 19.590 nits). La compuerta es lo que lo corrige.
- Las métricas discrepan: la misma pérdida de 3,0 dB equivale a −0,046 JOD en CVVDP, muy por debajo de una diferencia apenas perceptible; no debe citarse la fila PU21 sin el JOD al lado.
- El retirado `sdr2hdr_image_v8` no supera su propia compuerta: dentro de altas luces recortadas no mejora a la inversa (−0,36 stops a 0 EV, empata a +1 y +2 EV) y eleva el negro por debajo de unos 2 nits; en `aces`, donde la inversa es exacta, pierde 11 dB.
- La ganancia alcanzable está acotada por la entrada (texto truncado en la model card original).
- Licencia `rudra-weights-noncommercial`: restringe el uso comercial de los pesos.
- `sdr2hdr_temporal_v1` no es una `SDR2HDRNet` y no cargará como tal.
- `sdr2hdr_image_v8` fue retirado el 30 de noviembre de 2026 como precaución por el uso de títulos de Netflix Open Content bajo CC BY 4.0; sus pesos no deben tratarse como disponibles para uso.
- Riesgo de sesgo y alucinación: no aplica en el sentido de modelos de lenguaje, pero el comportamiento está calibrado sobre corpus concretos (Netflix Meridian, renders sintéticos) y puede no generalizar a otras cinematografías o curvas tonales.

## Enlaces

- Hugging Face: https://huggingface.co/fxtdstudios/RUDRA
- GitHub del proyecto: https://github.com/fxtdstudios/RUDRA
- Licencia de pesos: https://github.com/fxtdstudios/RUDRA/blob/main/checkpoints/LICENSE
- Sitio de FXTD Studios: https://fxtdstudios.com
