# JasonYANG170/PCB-Color-Silk

## Resumen

PCB-Color-Silk es un paquete de herramientas y pesos publicado por JasonYANG170 en Hugging Face para generar serigrafía (silkscreen) en color de placas de circuito impreso (PCB) destinadas a EasyEDA (嘉立创 EDA Professional). Combina un modelo de texto a imagen FLUX.2 Klein 4B en cuantización Q4_K_M, un codificador de prompts Qwen3-4B Q4_K_M, el VAE de FLUX.2 y un pequeño modelo de composición basado en regresión ridge de 91 pesos que predice dónde es visible el motivo principal según las áreas imprimibles. La tarea que resuelve es concreta: dado un Gerber ZIP o un JSON de placa con contorno, pads, taladros y componentes, produce un PNG transparente alineado con el contorno para importarlo en la capa de serigrafía superior.

El punto relevante no es tanto la generación de imágenes como el pipeline de ingeniería que la rodea: extracción de geometría del Gerber, cálculo de zonas prohibidas (内缩 de 0,40 mm en el borde y expansión de 0,35 mm en zonas de exclusión), selección y recorte de la imagen generada contra dichas zonas, y verificación posterior del PNG. El paquete incluye ejecutables para Windows x64 con entorno Python autónomo y variantes para NPU Intel (OpenVINO IR) y Rockchip (RKNN/RKLLM para RK3576 y RK3588).

La relevancia actual es acotada pero práctica: la serigrafía multicolor en EasyEDA existe como proceso comercial, y este proyecto automatiza una parte normalmente manual del flujo de diseño. El modelo subyacente (FLUX.2 Klein 4B) no ha sido ajustado con estilo PCB; la calidad estética de la ilustración es del modelo original y el componente propio solo controla geometría y encuadre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de varios componentes: FLUX.2 Klein 4B (texto a imagen) + Qwen3-4B (codificador de prompts) + FLUX.2 VAE + modelo de composición ridge de 91 pesos; FLUX.2 Klein no disponible en detalle de arquitectura en la información proporcionada |
| Parametros totales | 3.875.544.576 elementos en el tensor del componente FLUX.2 Klein 4B Q4_K_M; suma de componentes del paquete: 7.982.059.135 elementos en disco (incluye VAE y buffers) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M para FLUX.2 Klein 4B y para Qwen3-4B según los repositorios referenciados; VAE sin cuantización indicada |
| Idiomas soportados | zh (chino) según metadatos; los prompts de ejemplo están en chino |
| Licencia | no disponible en los metadatos del Hub; el repositorio incluye ficheros en `licenses/` (RUNTIME.md y WEIGHTS.md) con las licencias originales de cada componente |
| Formato de pesos | GGUF (FLUX.2 Klein, Qwen3), ONNX (modelo de layout `models/layout.onnx`), OpenVINO IR y RKNN en las variantes Intel y Rockchip; VAE FLUX.2 en formato del paquete original; pesos de layout en NPZ |

Otros datos del repositorio: tamaño del repo 5,5 GB; tres ficheros de pesos principales que suman aproximadamente 5,27 GB; pipeline declarado en el Hub: `text-to-image`; salida de imagen con lienzo de 1320 × 660 píxeles en el ejemplo incluido.

## Arquitectura y entrenamiento

FLUX.2 Klein 4B es el generador de imágenes de Black Forest Labs a partir del cual se construye este paquete; se distribuye aquí en cuantización Q4_K_M con el repositorio `unsloth/FLUX.2-klein-4B-GGUF`. Qwen3-4B, también en Q4_K_M, se emplea para codificar el prompt de texto. El VAE de FLUX.2 decodifica la imagen latente. El componente verdaderamente entrenado por el autor del paquete es el modelo de composición: una regresión ridge de 91 coeficientes que, a partir de la proporción de área imprimible en 12 ventanas de distinto tamaño, predice la visibilidad del motivo principal en cada posición candidata de la placa.

La articulación entre ambos mundos es determinista: para temas fijos (por ejemplo, las máquinas con ojos y colmillos o el reproductor de casete) las posiciones se leen directamente de las coordenadas de taladros y pads sin pasar por la regresión. Para ilustraciones generadas con FLUX (`mountains`, `orbit`, `ocean`, `jade`), el modelo de composición propone la zona principal y el pipeline recorta y escala la imagen según las áreas imprimibles. Las restricciones geométricas —inserción de 0,40 mm desde el borde y expansión de 0,35 mm de las zonas prohibidas— se aplican en el cálculo del PNG final.

El entrenamiento del modelo de composición usó 320 placas sintéticas con 102.400 puntos de muestreo y 80 placas sintéticas de test. Las métricas publicadas son de geometría, no de estética: error absoluto medio de 0,00604 en la predicción de visibilidad frente a 0,04030 de una línea base de ventana única, y separación media de 0,00526 respecto al mejor punto de la placa frente a 0,08470 de la línea base. Los resultados se acompañan de una verificación de ida y vuelta de 6/6 PNG sobre la misma placa de ejemplo, todos con la misma máscara transparente. No se indica que FLUX.2 Klein o Qwen3 hayan recibido ajuste fino específico para PCB.

## Capacidades

- Generación de ilustraciones completas de placa y de texturas de fondo mediante FLUX.2 Klein 4B a partir de prompts en texto; los prompts de ejemplo están en chino.
- Temas predefinidos que no dependen de FLUX: `beast` y `tape` usan las coordenadas de taladros y pads para colocar ojos, colmillos, bobinas o botones.
- Temas que combinan generación y composición: `mountains`, `orbit`, `ocean` y `jade`.
- Composición automática de la imagen según la geometría de la placa: el modelo ridge decide dónde es visible el motivo principal y el pipeline ajusta escala y recorte.
- Análisis de Gerber ZIP: extracción de contorno (GKO), máscara de soldadura superior (GTS), serigrafía superior (GTO), máscara adhesiva superior (GTA) y archivos DRL de taladros, para construir el JSON de placa.
- Cálculo de zonas prohibidas a partir de los pads, taladros, componentes y contorno, con márgenes configurables (0,40 mm y 0,35 mm por defecto).
- Verificación del PNG generado (`pcb_silk.check_png`) de forma independiente a la generación.
- Inferencia local completa, sin red, con runtime autónomo en Windows x64 y entrada de GUI Tk para abrir Gerber o JSON de placa.
- Ejecución opcional en NPU Intel (OpenVINO IR) y en placas Rockchip RK3576/RK3588 (RKNN), con el modelo de composición como carga principal en dichos dispositivos.
- Exportación a ONNX del modelo de layout mediante `tools.export_layout`.
- No hay soporte de tool calling, agentes, visión ni razonamiento multi-paso; el modelo de texto a imagen y el codificador de prompts son los eslabones del pipeline de imagen, no asistentes de lenguaje.

## Casos de uso

- Producción de serigrafía multicolor en placas de hobby en EasyEDA: exportar el Gerber ZIP de la placa, convertirlo con `pcb_silk.gerber_board`, ejecutar `infer.py` con el tema deseado e importar `import.png` con «放置原图» alineando al rectángulo exterior del contorno. Encaja porque el PNG ya está recortado y verificado contra las zonas imprimibles.
- Customización estética de placas de enseñanza o entrenamiento: usar el tema `mountains` o `orbit` para placas con fechas, asignaturas o logos internos, sin tocar el diseño eléctrico. La composición automática evita tapar pads y taladros.
- Generación de pruebas de proceso en una línea de fabricación: se puede ejecutar con `--art` sobre los ejemplos incluidos para validar el pipeline sin descargar los pesos de FLUX, lo que permite comprobar la calibración de ventana y márgenes de serigrafía de la máquina antes de un lote real.
- Placas para robótica educativa con temas temáticos: `beast` o `tape` ubican de forma determinista ojos o bobinas en los agujeros de montaje, de modo que la serigrafía queda integrada con la mecánica del robot sin trabajo manual de alineación.
- Integración en un flujo de CI de diseño electrónico: ejecutar `gerber_board` e `infer.py` en un job que valide que un cambio de layout no invalida las zonas prohibidas ni los márgenes de la serigrafía, usando `check_png` como test de regresión.
- Proyecto sobre placa de bajo coste (RK3576 o RK3588): usar la variante RKNN/RKLLM para generar la serigrafía directamente en la propia placa que alimenta un dispositivo educativo, con el modelo de layout como única carga de NPU.
- Prototipado offline en un portátil: la variante Intel con OpenVINO IR funciona en CPU, NPU AI Boost o iGPU, útil para iterar sobre prompts con `--seed` y `--prompt` en un portátil sin GPU dedicada.
- Edición de artes existentes: aportar una ilustración concreta mediante `--art` y dejar que el pipeline ajuste escala y recorte para que los detalles queden dentro del área imprimible, caso típico de placas con logotipos propios.
- Revisión previa a fabricación: usar los `board.json` y `report.json` que emite cada ejecución para revisar las distancias mínimas y que la alternativa de seguridad (0,40 mm en el borde, 0,35 mm en zonas de exclusión) se cumple antes de enviar el pedido.

## Benchmarks y rendimiento

Resultados publicados por el autor: son métricas del modelo de composición, no del generador de imágenes.

| Métrica | Línea base de ventana única | Modelo de composición |
|---|---:|---:|
| Error absoluto medio en visibilidad predicha (↓) | 0,04030 | 0,00604 |
| Puntuación sintética del objetivo en la posición recomendada (↑) | 0,87397 | 0,95340 |
| Diferencia media respecto a la mejor posición de la placa (↓) | 0,08470 | 0,00526 |

Evaluación complementaria del pipeline: 6/6 PNG de la placa de ejemplo pasan la verificación independiente de lectura con la misma máscara transparente. Entrenamiento sobre 320 placas sintéticas con 102.400 puntos y validación sobre 80 placas sintéticas. El propio README advierte que estas cifras miden geometría y no evalúan la calidad estética ni la impresión física.

No se han publicado resultados de benchmarks de FLUX.2 Klein 4B ni de Qwen3-4B en la información disponible, ni comparativas con otros generadores de imágenes.

## Requisitos de hardware

- La inferencia con los temas `beast` y `tape` es solo CPU: tras instalar las dependencias de `requirements.txt`, funciona sin descargar los 5,27 GB de pesos de FLUX. El README lo recomienda como flujo offline mínimo.
- Para la generación con FLUX.2 Klein 4B + Qwen3-4B + VAE, el repo suma unos 5,27 GB de pesos; el tamaño en disco es distinto de la memoria en ejecución. Los tres pesos son Q4_K_M y la ejecución se hace local con el binario incluido. No se indica uso de VRAM exacto.
- En Windows, el backend por defecto es Vulkan en GPU; existe `--backend cpu` para ejecutar con CPU cuando no hay una GPU Vulkan adecuada. El entorno autónomo incluido ocupa el tamaño extra descomprimido al primer arranque, sin cifra concreta en la información disponible.
- Variante Intel: OpenVINO IR para NPU AI Boost, iGPU o CPU; la documentación está en `docs/intel.md` y no incluye cifras de latencia en la información disponible.
- Variante Rockchip: modelos RKNN independientes para RK3576 y RK3588, con datos de simulación en `docs/device_metrics.json`; no hay medidas de rendimiento real en la información disponible para estos dispositivos.
- No se recomienda una GPU concreta en la información disponible; el repo indica, sin modelo de GPUs, que hace falta una tarjeta con Vulkan en Windows. A100, H100 o RTX 4090 no se mencionan.
- Opciones de despliegue: ejecutable autónomo (`start.cmd`), CLI con Python ≥3.12, GUI Tk (`app.py`), ONNX Runtime para el modelo de layout (`--layout-device onnx`), OpenVINO IR, RKNN/RKLLM, y entorno autónomo `.portable-w1\python.exe` en el paquete de Windows.
- No se dan cifras de latencia ni de throughput para los modelos de imagen en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCB-Color-Silk (JasonYANG170) | FLUX.2 Klein 4B (3,87 B) + Qwen3-4B + VAE + 91 pesos de layout; 7,98 B en disco | No aplica | Serigrafía de PCB en EasyEDA y texto a imagen | No disponible en el Hub; depende de las licencias de FLUX.2 Klein y Qwen3-4B, detalladas en `licenses/` | Hugging Face, Windows x64, Intel, Rockchip |
| FLUX.2 Klein 4B (`black-forest-labs/FLUX.2-klein-4B`) | 3,87 B en la cuantización aquí usada | No aplica | Texto a imagen genérico | Del fabricante; no disponible en esta ficha | Hugging Face |
| Qwen3-4B (`Qwen/Qwen3-4B-GGUF`) | 4,02 B en Q4_K_M | No disponible en esta ficha | LLM de texto (codifica prompts) | Del fabricante; no disponible en esta ficha | Hugging Face |
| FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU (mismo autor) | Mismos pesos base y 91 pesos de layout | No aplica | Igual, con OpenVINO IR | El mismo paquete | Disponible en el mismo perfil del autor |
| FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM (mismo autor) | Mismos pesos base y 91 pesos de layout | No aplica | Igual, para placas Rockchip | El mismo paquete | Disponible en el mismo perfil del autor |

No se han encontrado en la información disponible otros generadores de serigrafía de PCB con los que comparar. La comparabilidad real de este paquete con FLUX.2 Klein 4B por separado es la del componente generador en sí, mientras que el valor diferencial está en el modelo de layout y las utilidades de Gerber.

## Limitaciones y advertencias

- Solo se soporta la cara superior de una placa única: el README indica explícitamente «目前支持单板顶面». Placas de doble cara o paneles con varias placas no están cubiertos.
- El flujo de Gerber requiere exportar GKO, GTS, GTO, GTA y todos los archivos DRL en un mismo ZIP y revisar a mano que la orientación del contorno y los componentes sean correctos; los taladros de tornillo y cables no extraídos del Gerber deben añadirse como zonas prohibidas manualmente.
- La verificación `check_png` solo cubre los objetos registrados en el JSON de placa; los requisitos reales de fabricación y la alineación final en el pedido hay que revisarlas aparte.
- Límite de tamaño de archivo: menos de 2.000.000 bytes, según el README.
- El modelo subyacente está entrenado para chino; los prompts de `--prompt` se ofrecen en chino y el resto de idiomas no está garantizado.
- FLUX.2 Klein no está ajustado con estilo PCB: el propio README dice que no se hizo ajuste fino. La calidad estética de la ilustración no se evalúa, y los benchmarks miden solo geometría.
- La evaluación del modelo de layout se ha hecho sobre placas sintéticas, no sobre placas reales de usuario; la separación entre simulación y producción no está medida en la información disponible.
- El modelo de layout de los RK se ha validado en simulador (`docs/device_metrics.json`), no en placa real según la información disponible.
- Riesgo de alucinación visual: el modelo de texto a imagen puede dibujar texto o formas que se solapen con pads y taladros; el pipeline mitiga la geometría con la máscara transparente, no el contenido generado.
- La licencia del repositorio no aparece en los metadatos del Hub; para uso comercial del paquete hay que revisar `licenses/RUNTIME.md` y `licenses/WEIGHTS.md`, que contienen las licencias de los componentes (FLUX.2 Klein, Qwen3, VAE), además de los términos de uso de los modelos originales.
- Los pesos de FLUX.2 Klein están en cuantización Q4_K_M y el VAE sin cuantizar; el paquete no ofrece cuantizaciones alternativas.
- Hay que descargar el repositorio completo con `hf download --local-dir` o iniciar desde el entorno autónomo; bajar solo scripts o punteros LFS deja sin pesos al ejecutable.
- No hay soporte para contenido visual (fotos, logotipos) fuera del pipeline `--art`; la funcionalidad no cubre renderizado 3D del PCB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/PCB-Color-Silk
- Variante para Intel NPU: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU
- Variante para Rockchip: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM
- FLUX.2 Klein 4B GGUF: https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF
- Qwen3-4B GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- FLUX.2 Klein 4B (modelo original): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Documentación de EasyEDA, importación de imagen: https://prodocs.lceda.cn/cn/pcb/place-image/
- Documentación de EasyEDA, serigrafía en color: https://prodocs.lceda.cn/cn/pcb/other-draw-colorful-silkscreen/
- Ficheros del repositorio citados en la model card: `examples.md`, `docs/intel.md`, `docs/rockchip.md`, `docs/arm64.md`, `docs/board-format.md`, `docs/layout.md`, `docs/model_size.json`, `docs/device_metrics.json`, `evaluation.json`, `prompts.json`, `licenses/RUNTIME.md`, `licenses/WEIGHTS.md`
- No se han encontrado papers, blogs externos, demos ni repositorios de GitHub en la información disponible.
