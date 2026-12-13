# D3vil-Reap3r/ie643-wan22-camera-adapter-v2

## Resumen

El modelo `ie643-wan22-camera-adapter-v2` es un adaptador de control de cámara (camera-control adapter) para el modelo de imagen-a-vídeo Wan2.2-TI2V-5B, desarrollado por el usuario D3vil-Reap3r. No se trata de un modelo generativo completo, sino de un conjunto de pesos ligeros (14,26 millones de parámetros entrenables, 57,1 MB en `float32`) que se acoplan a un backbone Wan2.2 congelado para dotarlo de control explícito de movimiento de cámara virtual: paneo izquierda/derecha, inclinación arriba/abajo y zoom de acercamiento/alejamiento.

El adaptador resuelve un problema concreto en generación de vídeo: conseguir que una imagen estática se convierta en un clip de 121 fotogramas a 24 fps y resolución 1280x704 donde la cámara se mueve de forma controlada y predecible. Un único valor de intensidad `s` en el rango [0, 1] determina la amplitud del movimiento, hasta un máximo de 8 grados de paneo/inclinación o un factor de zoom de 1,25x. El backbone Wan, el VAE y el codificador de texto permanecen intactos.

La relevancia de este adaptador radica en su naturaleza modular: al no modificar el modelo base, permite añadir control de cámara a un pipeline de Wan2.2 sin reentrenar los 5B parámetros del backbone. El repositorio solo contiene los pesos del adaptador, el código Python necesario (`fpcamera`), los ficheros de configuración y la calibración de intensidad, mientras que los pesos de Wan se descargan por separado desde su repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre backbone Wan2.2-TI2V-5B (diffusion transformer para imagen-a-vídeo) |
| Parametros totales | 14,26 M entrenables (adaptador); backbone Wan2.2-TI2V-5B de 5B parámetros congelado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo de difusión vídeo) |
| Tipos de cuantizacion | no disponible (pesos en `float32`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_000415.safetensors`, 57,1 MB) más manifiesto JSON y `config.json` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo Wan2.2-TI2V-5B en su variante Diffusers, con revisión fijada `b8fff7315c768468a5333511427288870b2e9635`. El backbone, el VAE y el codificador de texto están congelados; únicamente se entrenan 14,26 millones de parámetros que inyectan la señal de control de cámara en el proceso de difusión. El checkpoint publicado corresponde al paso de entrenamiento 415 (`adapter_000415.safetensors`, sha256 `83df1e3fef3e9eb910e4638aa5ef8249cb4f815a5cb036969295f03ffd3904bd`).

Un detalle técnico crítico es el modo de relleno del guide: el adaptador se entrenó con `fill_mode: replicate`, de forma que las regiones que revela el movimiento de cámara se rellenan con la característica de borde más cercana de la guía, no con ceros. Ejecutarlo con relleno a ceros produce un marco gris plano alrededor de la imagen. El código de inferencia lee el modo desde `adapter/config.json` y rechaza la caída a ceros si ese fichero falta. Los datos de entrenamiento provienen de fotografías de COCO 2017 e imágenes de Flickr bajo licencias Creative Commons, que no se redistribuyen en el repositorio. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset más allá de esa referencia.

## Capacidades

- Generación de vídeo a partir de una imagen estática: produce clips de 121 fotogramas a 24 fps y resolución 1280x704.
- Control explícito de cámara virtual: paneo izquierda/derecha, inclinación arriba/abajo, zoom de acercamiento/alejamiento y modo estático.
- Control de amplitud mediante un único valor de intensidad `s` en [0, 1], con máximos entrenados de 8 grados de paneo/inclinación y 1,25x de zoom.
- Alternativa de control físico directo mediante `amplitude_deg` (paneo/inclinación) o `zoom_ratio` (zoom) en lugar de `strength`.
- Reutilización de pipeline cargado (`pipe=`) para evitar recargar el modelo de 5B entre vídeos.
- Verificación de integridad del backbone mediante hash (`verify_backbone`), desactivable en llamadas repetidas.
- No soporta tool calling, agentes, visión general ni audio; su alcance es exclusivamente imagen-a-vídeo con control de cámara.

## Casos de uso

- Cinemagraphs y vídeos de producto: a partir de una foto fija de un producto se genera un clip con zoom de acercamiento controlado para fichas de e-commerce, usando `motion="zoom_in"` y una intensidad moderada.
- Previsualización de planos en preproducción audiovisual: convertir un storyboard o una foto de localización en un plano con paneo o inclinación para evaluar encuadres antes de rodar.
- Contenido para redes sociales: animar fotografías con movimientos de cámara suaves (paneo lento) para publicaciones que requieren vídeo a partir de imágenes estáticas.
- Fondos animados para presentaciones o webs: generar clips de 5 segundos con zoom o paneo a partir de una imagen corporativa, con control determinista mediante `seed` y `strength`.
- Restauración y dinamización de archivo fotográfico: dar movimiento de cámara a fotografías históricas o de archivo para documentales, controlando la amplitud para evitar artefactos en los bordes revelados.
- Investigación en generación de vídeo condicionada: servir como base para experimentos de control de cámara, al ser un adaptador ligero y reproducible con revisión de backbone fijada y calibración de intensidad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 43 GiB de memoria pico en las pruebas del autor (backbone de 5B más adaptador y pipeline de difusión).
- GPU recomendadas: GPU con al menos 43 GiB de VRAM, como A100 (40/80 GB), H100 o similares de clase profesional.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) según el pico de memoria reportado.
- Opciones de despliegue: el código propio `fpcamera` (paquete Python incluido en `code/fpcamera_src.zip`) sobre `diffusers 0.36.0`, `torch 2.11.x` y `transformers 4.57.6`; el código rechaza otras versiones de diffusers y transformers.
- Latencia y throughput: aproximadamente 6 minutos por vídeo de 50 pasos en las ejecuciones del autor.
- Requiere CUDA y descarga previa del backbone Wan2.2-TI2V-5B en la revisión fijada, cargado con `local_files_only=True`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Control de camara | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ie643-wan22-camera-adapter-v2 | 14,26 M (adaptador) + 5B backbone | 121 frames, 24 fps, 1280x704 | Si (pan/tilt/zoom con intensidad) | Apache-2.0 | Hugging Face + GitHub |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | 5B | no disponible | No nativo | Apache-2.0 | Hugging Face |
| Alternativas de imagen-a-video con control de camara | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la categoría funcional.

## Limitaciones y advertencias

- El adaptador no incluye los pesos de Wan2.2-TI2V-5B; es obligatorio descargar el backbone por separado en la revisión fijada `b8fff7315c768468a5333511427288870b2e9635`.
- El modo de relleno debe ser `replicate`; usar ceros produce un marco gris plano alrededor de la imagen. Si se construye una carpeta propia, hay que mantener `config.json` y el manifiesto `ckpt_*.json` junto a los pesos o pasar `guide_fill_mode="replicate"` explícitamente.
- Los tres ficheros de `adapter/` deben permanecer juntos: el cargador lee el manifiesto y `config.json` adyacentes a los pesos.
- Dependencia estricta de versiones: `diffusers 0.36.0` y `transformers 4.57.6`; el código rechaza otras versiones.
- Requisito de hardware elevado (unos 43 GiB de VRAM pico), lo que excluye GPU de consumo de 24 GB.
- Amplitud máxima entrenada limitada a 8 grados de paneo/inclinación y 1,25x de zoom; amplitudes superiores no están cubiertas por el entrenamiento.
- No se han publicado resultados de benchmarks ni evaluaciones cuantitativas de calidad en la información disponible.
- Riesgo de artefactos en las regiones reveladas por el movimiento de cámara, especialmente con intensidades altas o imágenes con bordes complejos.
- Sesgos conocidos: no documentados en la información disponible; los datos de entrenamiento (COCO 2017 y Flickr) pueden introducir sesgos de contenido y composición.
- Licencia Apache-2.0 para adaptador, código y configuración; el modelo base Wan2.2-TI2V-5B se rige por sus propios términos Apache-2.0. Las fotografías de entrenamiento no se redistribuyen.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/D3vil-Reap3r/ie643-wan22-camera-adapter-v2
- Repositorio fuente (código, documentación, tests, informe): https://github.com/D3vil-coder/ie643-wan22-camera-adapter
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
