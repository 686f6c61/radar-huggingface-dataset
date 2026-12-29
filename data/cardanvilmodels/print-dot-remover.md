# CardAnvilModels/Print-Dot-Remover

## Resumen

Print Dot Remover es un modelo de restauración de imagen desarrollado por CardAnvilModels (proyecto Card Anvil) que elimina la trama de puntos de impresión (halftone) presente en escaneos de cartas coleccionables impresas, devolviendo la imagen a la misma resolución. Está diseñado específicamente para escaneos de cartas de Magic: The Gathering, aunque su enfoque es genérico para descreening de material impreso a 300 DPI.

El modelo es una U-Net de convoluciones 3x3 que no reconstruye la imagen desde cero, sino que predice una corrección residual que se suma a la entrada. Con 13.775.939 parámetros (55 MB en precisión completa, 28 MB en fp16), opera sobre imágenes RGB normalizadas a [0,1] de cualquier tamaño cuyos lados sean múltiplos de 8, y está optimizado para escaneos de aproximadamente 745 x 1040 píxeles por carta.

Su relevancia práctica radica en que supera claramente a alternativas como un desenfoque gaussiano de 0,85 px (que elimina la trama pero destruye el detalle fino) en 158 de 159 cartas reales evaluadas, alcanzando 32,15 dB de PSNR medio frente a 29,99 dB del desenfoque. Incluye además una etapa opcional de textura (593.793 parámetros, 2,4 MB) que devuelve grano fino a la imagen limpia, y se distribuye tanto en safetensors como en ONNX opset 17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de convoluciones 3x3 con salida residual (añade una corrección a la entrada) |
| Parametros totales | 13.775.939 (removedor); 593.793 adicionales en la etapa de textura |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); entrada de tamaño arbitrario con lados múltiplos de 8; procesado por tiles de 512 px con solape de 32 px |
| Tipos de cuantizacion | Precisión completa (fp32) y media precisión (fp16); sin cuantizaciones GGUF o int8 publicadas |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | MIT (pesos y scripts) |
| Formato de pesos | safetensors (fp32 y fp16) y ONNX opset 17 (fp32 y fp16) |

## Arquitectura y entrenamiento

El núcleo es una U-Net compuesta únicamente por convoluciones 3x3 sin mecanismos de atención, con 13.775.939 parámetros. Su diseño es residual: la red no genera la imagen restaurada de forma directa, sino que produce una corrección que se suma al escaneo de entrada, lo que reduce la carga del aprendizaje y conserva la estructura original. La inferencia se realiza por mosaicos (tiles) de 512 px con 32 px de solape que se mezclan en las zonas comunes, lo que permite procesar imágenes de mayor tamaño que la ventana de entrenamiento sin costuras visibles. La etapa de textura, opcional, recibe la imagen limpia y un mapa de ruido normal estándar (`noise`, de un canal) para sintetizar grano fino; procesa hasta 1120 px por lado en una pasada y, por encima, trabaja en cuadrados de 1024 px con 48 px de contexto extra por lado.

Los datos de entrenamiento son escaneos reales de cartas de Magic: The Gathering, simulados mediante "imprentas simuladas" incluidas en el directorio `training/` del repositorio, junto con arte limpio de las mismas cartas alineado para supervisión. La versión publicada es `qe_both` (28 de diciembre de 2026, paso 294.516); existen dos versiones previas en el mismo repositorio, etiquetadas `ql_long` y `deep64`. La evaluación se hizo sobre 159 escaneos reales no vistos (100 de 1993-2014 y 59 de 2015-2023). El material de referencia incluye los artículos arXiv 2204.04676, 1907.05550, 2111.09881, 1801.03924 y 2004.07728. No se documenta uso de RLHF, DPO ni ajuste por preferencias; el entrenamiento es de tipo supervisado imagen-a-imagen.

## Capacidades

- Eliminación de trama de impresión (descreening) en escaneos de cartas impresas a 300 DPI, aproximadamente 745 x 1040 px por carta, con tolerancia hasta el doble de ese tamaño.
- Restauración de imagen con salida a la misma resolución que la entrada (image-to-image), admitiendo cualquier imagen RGB cuyos lados sean múltiplos de 8.
- Predicción residual: añade una corrección al escaneo original en lugar de regenerar la imagen, conservando la fidelidad al contenido.
- Etapa opcional de textura que reintroduce grano fino mediante entrada de ruido normal estándar, y realce (sharpening) configurable (valor por defecto 0,04; 0,12 si se desactiva la textura).
- Procesado de imágenes grandes mediante mosaicos con solape y mezcla.
- Exportación a ONNX opset 17 para despliegue fuera de PyTorch.
- No dispone de capacidades de texto, código, razonamiento, visión semántica, tool calling, agentes ni multilingüismo: es un modelo puramente de restauración de imagen.
- No incluye escalado (upscaling); el autor recomienda limpiar primero y escalar después con una herramienta separada (en su ejemplo, Topaz Gigapixel).

## Casos de uso

- Digitalización de cartas coleccionables: limpiar escaneos a 300 DPI de cartas de Magic: The Gathering antes de archivarlas o publicarlas, eliminando la trama de impresión que arruina la lectura del arte.
- Reconstrucción de arte para catálogos y bases de datos: obtener imágenes de arte de carta más cercanas al original a partir de escaneos reales, con 32,15 dB de PSNR medio frente a arte limpio de referencia.
- Restauración previa a escalado: como paso de limpieza antes de aplicar un upscaler, ya que el autor advierte que los upscalers interpretan los puntos de trama como detalle y los amplifican; limpiar primero evita ese artefacto.
- Preservación de material impreso histórico: tratar escaneos de cartas de 1993-1997, el tramo con trama más agresiva, donde el modelo alcanza 30,12 dB frente a 23,83 dB del escaneo sin tratar.
- Procesado por lotes en pipelines de digitalización: con 41 ms por carta en una RTX 4070 Ti SUPER y entrada compatible con ONNX, se puede integrar en un flujo automático de escaneo y publicación.
- Investigación y desarrollo en descreening: el repositorio incluye las imprentas simuladas, las redes y los scripts de entrenamiento de las dos etapas y de la textura, lo que permite reproducir y adaptar el método a otros materiales impresos (cómics, carteles, revistas).
- Aplicaciones de restauración de imagen general con trama: cualquier escaneo impreso a resolución comparable y con lados múltiplos de 8 puede tratarse, aunque el modelo está optimizado para cartas.

## Benchmarks y rendimiento

Evaluación sobre 159 escaneos reales no vistos, comparados con arte limpio de la misma carta alineado. PSNR en dB (cuanto más alto, mejor); salida sin realce:

| PSNR (dB) | 1993-2014 | 1993-97 | 1998-2003 | 2004-14 | 2015-23 |
|---|---|---|---|---|---|
| El escaneo sin tratar | 25,47 | 23,83 | 24,79 | 26,13 | 26,80 |
| `1x_halftone_patch_120000_G` de rullaf | 26,83 | 25,80 | 25,87 | 27,44 | 27,13 |
| El escaneo ligeramente desenfocado | 29,99 | 28,57 | 29,06 | 30,68 | 29,84 |
| Primera versión, `deep64` | 32,04 | 30,05 | 30,83 | 32,98 | 31,82 |
| Versión anterior, `ql_long` | 32,15 | 30,10 | 30,91 | 33,12 | 32,20 |
| Este modelo (`qe_both`) | 32,15 | 30,12 | 30,91 | 33,12 | 32,19 |

Métricas complementarias sobre las mismas cartas:

| | Puntos restantes, carta mediana | Puntos restantes, carta mala | Ganancia sobre el escaneo, peor décima parte |
|---|---|---|---|
| Escaneo ligeramente desenfocado | 8,5 % | 20 % | -0,4 dB |
| `1x_halftone_patch_120000_G` de rullaf | 32 % | 107 % | -2,7 dB |
| Primera versión, `deep64` | 1,2 % | 10,4 % | +2,1 dB |
| Versión anterior, `ql_long` | 1,0 % | 9,3 % | +2,5 dB |
| Este modelo (`qe_both`) | 1,0 % | 9,5 % | +2,5 dB |

Notas: el modelo supera al desenfoque en 158 de 159 cartas y al modelo de rullaf en las 159. En 17 cartas, ampliar el escaneo antes de pasarlo por el modelo de rullaf lo llevó a 28,0 dB, frente a 31,5 dB de este modelo. Frente a `deep64` mejora en 140 de 159 cartas, sobre todo en cartas de 2015 en adelante. Frente a `ql_long` está a la par en escaneos reales (ninguna carta difiere más de 0,3 dB; media inferior a 0,01 dB); su mejora se concentra en escaneos más duros. El desenfoque de comparación es gaussiano de 0,85 px, la anchura que mejor puntuaba.

## Requisitos de hardware

- VRAM estimada: muy reducida. Con 13,8 M de parámetros (55 MB en fp32, 28 MB en fp16) más los buffers de activación, el modelo cabe holgadamente en cualquier GPU con 2-4 GB de VRAM; el fragmento de la model card no detalla una cifra de VRAM medida.
- GPU recomendadas: el autor reporta unos 41 ms por arte de carta en una RTX 4070 Ti SUPER; cualquier GPU consumer moderna es suficiente. No se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, etc.). También es viable en CPU para lotes pequeños, aunque sin cifras de latencia publicadas.
- Opciones de despliegue: PyTorch con safetensors (script `remove_dots.py` incluido), ONNX Runtime (archivos `onnx/model.onnx` y `onnx/model_fp16.onnx`, opset 17), y ONNX de la etapa de textura (`onnx/texture.onnx`). No hay formatos GGUF, llama.cpp ni Ollama porque no es un modelo de lenguaje.
- Latencia y throughput: ~41 ms por arte de carta en RTX 4070 Ti SUPER (etapa removedora). El procesado se hace por tiles de 512 px con solape de 32 px; la etapa de textura admite hasta 1120 px por lado en una pasada y, por encima, trabaja en cuadrados de 1024 px con 48 px de contexto adicional.
- Dependencias: `torch`, `numpy`, `safetensors`, `opencv-python-headless`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (PSNR medio 1993-2014) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Print Dot Remover (`qe_both`) | 13,78 M (+0,59 M textura) | Cualquier tamaño con lados múltiplos de 8; tiles de 512 px | 32,15 dB | MIT | Hugging Face, safetensors y ONNX |
| `ql_long` (versión anterior del mismo autor) | 13,78 M (misma arquitectura) | Igual | 32,15 dB | MIT | Tags `ql_long` en el mismo repo |
| `deep64` (primera versión del mismo autor) | 13,78 M (misma arquitectura) | Igual | 32,04 dB | MIT | Tags `deep64` en el mismo repo |
| `1x_halftone_patch_120000_G` de rullaf (`magic-diffusion`) | No disponible | No disponible | 26,83 dB | No disponible | Hugging Face: `rullaf/magic-diffusion` |
| Desenfoque gaussiano de 0,85 px (línea base no aprendida) | 0 | — | 29,99 dB | — | Implementación trivial |

El modelo de rullaf que aparece en la evaluación es un parche basado en difusión para eliminar trama en cartas de Magic; la model card no detalla su número de parámetros, su licencia ni su tamaño de entrada, por lo que esas celdas figuran como no disponibles. No se identifican otros modelos comparables de descreening de cartas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y ajustado para escaneos de cartas de Magic: The Gathering a unos 745 x 1040 px (300 DPI), con tolerancia hasta el doble de ese tamaño; su comportamiento en otros materiales impresos o resoluciones muy distintas no está documentado.
- Requiere que los lados de la imagen sean múltiplos de 8; no acepta tamaños arbitrarios sin recorte o relleno previo.
- En escaneos muy deteriorados la trama residual puede ascender al 9,5 % en la carta "mala" (el percentil 90), y la ganancia cae al +2,5 dB en la peor décima parte de cartas.
- El autor advierte que un upscaler interpreta los puntos de trama como detalle y los amplifica; hay que limpiar antes de escalar y no aplicar el escalado dentro de este modelo (el modelo no escala).
- El realce y la etapa de textura son paramétricos y pueden introducir artefactos si se usan de forma agresiva; los valores por defecto (0,04 de realce, textura activada) son los recomendados.
- Riesgo de alucinación: al ser una red residual que añade una corrección, puede suavizar o alterar detalle fino poco presente en los datos de entrenamiento; no hay evaluación de fidelidad semántica más allá del PSNR y métricas de trama.
- Sesgos: la evaluación se hizo exclusivamente sobre cartas de Magic: The Gathering de 1993 a 2023; el rendimiento en otros juegos, idiomas de carta o tipos de impresión no está medido.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; el texto de licencia se incluye en `LICENSE` del repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y es de creación reciente (27-29 de diciembre de 2026); la validación por terceros es inexistente.
- No dispone de capacidades de texto, agentes ni tool calling; no debe esperarse de él nada fuera de la restauración de imagen.
- No se han publicado resultados de benchmarks en la información disponible más allá de las tablas PSNR y de trama recogidas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/CardAnvilModels/Print-Dot-Remover
- Repositorio del proyecto Card Anvil: https://github.com/Card-Anvil
- Modelo de comparación `1x_halftone_patch_120000_G`: https://huggingface.co/rullaf/magic-diffusion
- Artículo arXiv 2204.04676: https://arxiv.org/abs/2204.04676
- Artículo arXiv 1907.05550: https://arxiv.org/abs/1907.05550
- Artículo arXiv 2111.09881: https://arxiv.org/abs/2111.09881
- Artículo arXiv 1801.03924: https://arxiv.org/abs/1801.03924
- Artículo arXiv 2004.07728: https://arxiv.org/abs/2004.07728
