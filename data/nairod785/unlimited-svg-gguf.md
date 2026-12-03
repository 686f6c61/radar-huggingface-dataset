# Nairod785/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la conversión a formato GGUF del modelo multimodal `baidu/Unlimited-SVG`, publicada por el usuario Nairod785 para su uso con llama.cpp. El modelo original, desarrollado por Baidu, resuelve una tarea concreta: recibir una imagen y generar un SVG estructurado y editable que la reproduce mediante formas vectoriales. Esta versión GGUF traslada esa capacidad a un motor de inferencia local, sin necesidad de PyTorch ni de GPU de datacenter.

La relevancia de esta conversión está en la portabilidad: con cuantizaciones de 4 y 8 bits más un codificador visual en BF16, el modelo completo cabe en tarjetas de consumo de 6-8 GB de VRAM manteniendo un contexto de hasta 31.232 tokens. La arquitectura combina un codificador visual basado en SAM y CLIP con un decodificador de aproximadamente 2.930 millones de parámetros totales.

El autor mantiene además una aplicación de escritorio y línea de comandos llamada Limn que descarga estos ficheros, ejecuta el modelo localmente y dibuja el SVG en tiempo real a medida que se genera. La licencia del modelo original es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual SAM + CLIP, decodificador tipo LLM) |
| Parametros totales | 2.934.734.080 (decodificador; el codificador visual va aparte en mmproj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 31.232 tokens (configuracion recomendada, `-c 31232`) |
| Tipos de cuantizacion | Q8_0 (decodificador, 3,13 GB), Q4_K_M (decodificador, 1,95 GB), BF16 (codificador visual y proyector, 0,87 GB) |
| Idiomas soportados | No disponible (la salida es SVG, un formato independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo original de Baidu combina un codificador visual con un decodificador de lenguaje que emite directamente el marcado SVG. El codificador visual integra SAM (Segment Anything Model) y CLIP, y se distribuye en este repositorio como un fichero `mmproj` separado en BF16 de 0,87 GB. El decodificador, de unos 2.930 millones de parámetros, es el que se cuantiza a Q8_0 o Q4_K_M. La imagen se procesa como una única vista de 2048 x 2048 sin teselado, y el SVG resultante se escribe sobre un lienzo de 1024 x 1024 cuyo `viewBox` debe recortarse al área de la imagen de entrada.

La conversión se realizó a partir del checkpoint BF16 `baidu/Unlimited-SVG` (revisión `b75458ab68df9088cbb3ad64db7ea59ac6d062d6`), verificado por SHA-256, usando `convert_hf_to_gguf.py` de la rama del PR #33456 y posteriormente `llama-quantize` sin matriz de importancia. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacable de esta conversión es el soporte de la vista de 2048 x 2048 y el cálculo de la atención global del codificador SAM en bloques de filas, lo que permite que esa resolución quepa en 8 GB de VRAM.

## Capacidades

- Generación de SVG vectorial a partir de una imagen de entrada (image-to-SVG), con salida estructurada y editable.
- Procesamiento de imagen a resolución nativa de 2048 x 2048 en una sola vista, sin teselado.
- Generación en streaming: el SVG se emite token a token y puede dibujarse en tiempo real.
- Capacidad conversacional declarada en los tags del repositorio (pipeline `image-text-to-text`).
- No se ha documentado en la información disponible soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; la tarea principal produce un formato neutral respecto al idioma.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo convierte un PNG o JPG de un logo en un SVG editable, lo que permite a un equipo de diseño ajustar colores y formas sin redibujar desde cero. La vista única de 2048 x 2048 evita artefactos de teselado en imágenes con detalles finos.
- Digitalización de iconos para interfaces: a partir de capturas o bocetos rasterizados se generan iconos vectoriales listos para integrar en un sistema de diseño, con salida directamente consumible por herramientas como Figma o Illustrator.
- Aplicaciones de escritorio offline: Limn ya utiliza estos ficheros para ejecutar el modelo localmente y dibujar el SVG en vivo, un escenario válido para estudios que no quieren enviar material gráfico a servicios en la nube.
- Preprocesado en pipelines de impresión y corte: convertir ilustraciones rasterizadas a trazos vectoriales antes de enviarlas a plotters, cortadoras láser o impresión a gran formato, donde el SVG es el formato de entrada requerido.
- Automatización de documentación técnica: generar diagramas vectoriales a partir de capturas de pantalla o esquemas rasterizados para incrustarlos en manuales y wikis con escalado sin pérdida.
- Prototipado rápido en GPU de consumo: con la cuantización Q4_K_M (1,95 GB) y un total de unos 6 GB de VRAM con contexto completo, un desarrollador puede desplegar el modelo en una RTX con 6-8 GB para experimentar con vectorización sin infraestructura dedicada.

## Benchmarks y rendimiento

El autor reporta una comparación de similitud estructural (SSIM) de los dibujos generados frente a la imagen de entrada, sobre un conjunto fijo de imágenes:

| Modelo / cuantizacion | SSIM medio frente a la imagen de entrada |
|---|---|
| Unlimited-SVG GGUF Q8_0 | 0,975 - 0,980 |
| Unlimited-SVG GGUF Q4_K_M | 0,975 - 0,980 |
| Referencia PyTorch BF16 de Baidu | 0,931 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada con contexto completo de 31k tokens: unos 7,0 GB con Q8_0 y unos 6,0 GB con Q4_K_M (codificador visual incluido en ambas cifras).
- GPU recomendadas: tarjetas de consumo con 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) para Q8_0; tarjetas con 6 GB (RTX 2060, GTX 1660 Super con margen ajustado) para Q4_K_M. Para mayor throughput, A100 o H100, aunque el modelo es pequeño y no las requiere.
- Cabe en GPU de consumo: sí, en las gamas indicadas.
- Opciones de despliegue: llama.cpp mediante `llama-server`; requiere una compilación con los cambios del PR #33456 (vista de 2048 y atención SAM por bloques). El autor publica builds para Windows, Linux y macOS en sus releases con etiqueta `limn-engine-*`. También es utilizable a través de la aplicación Limn.
- Comando de referencia: `llama-server -m Unlimited-SVG-Q8_0.gguf --mmproj mmproj-Unlimited-SVG-BF16.gguf -c 31232 -ngl 99 -fa on --no-webui`, con prompt `<image> SVG:`, temperatura 0 y `n_predict` de hasta 30000.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG GGUF (esta ficha) | ~2,93 B (decodificador) | 31.232 tokens | Image-to-SVG | MIT | GGUF para llama.cpp |
| baidu/Unlimited-SVG (original) | ~2,93 B (decodificador) | No disponible | Image-to-SVG | MIT | Pesos PyTorch (BF16) |
| Alternativas especializadas en vectorización | No disponible | No disponible | Image-to-SVG | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Puede entrar en bucles de generación en imágenes muy densas; el autor indica que Limn detiene un trazado que se repite, pero en un despliegue propio hay que implementar esa salvaguarda.
- Requiere una compilación específica de llama.cpp (PR #33456); la versión mainline tesela a 1024 y redibuja mal algunas imágenes, como un logo que sale deformado.
- El prompt debe enviarse sin plantilla de chat, en el endpoint nativo `/completion`, con el marcador de media leído de `/props` (cambia en cada arranque).
- El preprocesado de la imagen es obligatorio: aplanar la transparencia sobre blanco, rellenar a cuadrado y redimensionar a 2048 x 2048 con interpolación bicúbica; el SVG se genera en un lienzo de 1024 x 1024 cuyo `viewBox` hay que recortar.
- El modelo solo cambia el formato del original; cualquier sesgo o limitación del modelo de Baidu se hereda. No hay información sobre sesgos evaluados.
- Riesgo de alucinación: al ser un modelo generativo de formas, puede omitir o inventar elementos de la imagen de entrada; el SSIM reportado (0,975-0,980) es una media y no garantiza fidelidad en todos los casos.
- Licencia MIT, que permite uso comercial, pero se debe citar el trabajo de Baidu al utilizar el modelo.
- Idiomas soportados no documentados; la utilidad principal es la salida SVG, no el diálogo multilingüe.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nairod785/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio del modelo base en GitHub: https://github.com/baidu/Unlimited-SVG
- Aplicación Limn (image-to-SVG): https://github.com/NairoDorian/Limn_Image_to_SVG
- Builds de llama.cpp con soporte de la vista 2048: https://github.com/NairoDorian/llama.cpp/releases
- PR de llama.cpp con los cambios necesarios: https://github.com/ggml-org/llama.cpp/pull/33456
- PR original de conversión: https://github.com/ggml-org/llama.cpp/pull/33436
