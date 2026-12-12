# muyleanging/Tossana-Caption-Khmer-ONNX

## Resumen

Tossana-Caption-Khmer-ONNX es un modelo de generación de descripciones de imágenes (image captioning) especializado en jemer (khmer), distribuido en formato ONNX y optimizado para ejecución en CPU sin necesidad de GPU, PyTorch ni conexión a internet. Lo desarrolla Ing Muyleang bajo el paraguas de la familia Tossana (ទស្សនៈ, "ver" en jemer), de la que forma parte junto a otros modelos de su ecosistema (Akkhara, Chakkhu, Sota, VoxPocket). El modelo resuelve un problema concreto: no existían prácticamente sistemas de captioning de calidad para jemer que pudieran desplegarse en dispositivos de gama baja o en entornos sin conectividad.

La versión publicada es la v3 de la variante ONNX, con dos formatos: int8 (119 MB, por defecto) y fp32 (462 MB). La arquitectura combina un codificador de visión SigLIP con proyección (224×224 píxeles de entrada, salida de 196 tokens de 512 dimensiones) y un decodificador autorregresivo que genera texto jemer a nivel de clúster de letras, con un vocabulario de 3404 entradas. El modelo soporta dos estilos de salida: una descripción corta (una frase) y una descripción detallada (2-4 frases, en fase de vista previa).

Su relevancia actual radica en la combinación de tres factores: especialización lingüística en un idioma de bajos recursos, cuantización int8 que reduce el tamaño a 119 MB manteniendo un CIDEr de 124,0 frente a 126,7 del modelo PyTorch de referencia, y latencias de aproximadamente 0,25 s por descripción corta en CPU de portátil. Es una release de vista previa con licencia restrictiva (tossana-preview) limitada a uso personal, evaluación e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador: SigLIP (visión) + proyección + decodificador autorregresivo transformer |
| Parametros totales | no disponible (tamaño de pesos: 119 MB int8, 462 MB fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decodificador limitado a descripciones de 2-4 frases en modo detallado) |
| Tipos de cuantizacion | int8 (por canal, MatMul/Gemm y tabla de embeddings del decodificador; no cuantiza la convolución de parches) y fp32 |
| Idiomas soportados | jemer (km) |
| Licencia | tossana-preview (uso personal, evaluación e investigación; ver LICENSE) |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, onnx-fp32/encoder.onnx, onnx-fp32/decoder.onnx) |

## Arquitectura y entrenamiento

El modelo sigue un esquema codificador-decodificador. El codificador es un SigLIP que procesa imágenes redimensionadas a 224×224 (interpolación bilineal), escaladas a rango 0-1 y normalizadas con media y desviación típica de 0,5. La salida del codificador es una secuencia de 196 tokens de 512 dimensiones (`memory`), que se calcula una sola vez por imagen. El decodificador es un transformer autorregresivo que recibe la secuencia de tokens generados y la memoria del codificador, y produce logits sobre un vocabulario de 3404 entradas. El vocabulario opera a nivel de clúster de letras jemeras (hasta 256 clústeres por imagen), con ids especiales 0-4 (`<pad>`, `<s>`, `</s>`, `<unk>`, `<blank>`) y dos tokens de estilo: 3402 (`<short>`) y 3403 (`<detail>`). La generación comienza con `[<s>, <short>]` o `[<s>, <detail>]`, y el token de estilo determina la longitud de la salida.

Los datos de entrenamiento no se detallan en la información disponible más allá de las fuentes citadas en los créditos: COCO (Lin et al., 2014), Flickr8k (Hodosh et al., 2013), MADLAD-400 (Kudugunta et al., 2023), SigLIP (Zhai et al., 2023), DOCCI (Onoe et al., 2024), Localized Narratives (Pont-Tuset et al., 2020), PixMo-Cap (Deitke et al., 2024) y Qwen2.5-VL (2025), además de los datasets jemer phonsobon y COCO-Khmer/Flickr8k-Khmer. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. La innovación técnica destacable es la cuantización int8 selectiva (MatMul/Gemm y embeddings, preservando la convolución de parches), que permite ejecución en onnxruntime-web además de en CPU nativa, y la decodificación por búsqueda de haz (beam 5) con bloqueo de secuencias repetidas de 4 clústeres en el modo detallado.

## Capacidades

- Generación de descripciones de imágenes en jemer, en dos estilos: descripción corta (una frase) y descripción detallada (2-4 frases, en vista previa).
- Procesamiento de imágenes RGB de 224×224 píxeles con normalización estándar (media y desviación típica de 0,5).
- Ejecución completamente offline en CPU, sin PyTorch ni GPU, mediante onnxruntime.
- Ejecución en navegador mediante onnxruntime-web (gracias a que la cuantización int8 no afecta a la convolución de parches).
- Generación con búsqueda de haz (beam 5) y reglas de decodificación equivalentes a `generate` de Hugging Face.
- Modo detallado con bloqueo de secuencias de 4 clústeres repetidas para reducir repeticiones.
- Salida con puntuación de confianza junto a la descripción generada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión más allá del captioning, audio ni otros idiomas distintos del jemer.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede describir una foto en jemer en aproximadamente 0,25 s en CPU de portátil, lo que permite integrarlo en aplicaciones móviles o de escritorio que funcionen sin conexión y sin GPU.
- Digitalización de archivos fotográficos en jemer: generación automática de metadatos descriptivos para bibliotecas y archivos que necesitan indexar imágenes con texto en jemer, ejecutándose en servidores sin GPU.
- Aplicaciones de mensajería y redes sociales en jemer: generación de texto alternativo (alt text) para imágenes subidas por usuarios, con despliegue en el propio dispositivo (119 MB int8) para preservar la privacidad y evitar costes de servidor.
- Herramientas educativas de aprendizaje de jemer: descripciones detalladas de 2-4 frases que sirven como material de lectura y vocabulario visual para estudiantes, con la cautela de que el modo detallado puede inventar detalles.
- Procesamiento por lotes en entornos con recursos limitados: el codificador se ejecuta una sola vez por imagen y el decodificador una vez por token, lo que permite procesar grandes volúmenes de fotos en CPU con latencias de 0,24-0,29 s por imagen corta.
- Prototipado e investigación en visión-lenguaje para idiomas de bajos recursos: el modelo sirve como referencia reproducible (con script de inferencia incluido) para experimentos de captioning en jemer sin necesidad de infraestructura GPU.
- Aplicaciones web sin backend: la variante int8 puede ejecutarse en onnxruntime-web, lo que permite ofrecer captioning de imágenes en el navegador del usuario sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), sobre 300 fotos de test COCO-Khmer, beam 5, métricas BLEU-4 y CIDEr calculadas sobre clústeres de letras jemeras:

| Version | Tamano | BLEU-4 / CIDEr (v2) | BLEU-4 / CIDEr (v3) | Misma caption que PyTorch (v3) | CPU por foto (v3) |
|---|---:|---:|---:|---:|---:|
| PyTorch (referencia) | 483 MB | 51,1 / 120,5 | 52,6 / 126,7 | — | — |
| ONNX fp32 (`onnx-fp32/`) | 462 MB | 50,4 / 120,2 | 52,0 / 125,6 | 93% (279/300) | ≈0,29 s |
| ONNX int8 (por defecto) | 119 MB | 51,3 / 122,6 | 51,8 / 124,0 | 70% (209/300) | ≈0,24 s |

El autor indica que los resultados completos (2.910 fotos de caption corto y 231 de descripción detallada) están en la model card de la versión PyTorch. Las captions de test no han sido revisadas por personas.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecución en CPU. En GPU, el requisito sería mínimo (menos de 1 GB para int8), pero no es el escenario objetivo.
- GPU recomendadas: no aplica; el modelo se ejecuta en CPU. Cualquier GPU compatible con onnxruntime podría usarse, pero no se documenta.
- Cabe en cualquier CPU moderna: el modelo int8 ocupa 119 MB en disco y se ejecuta con onnxruntime, numpy y pillow.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (navegador), script `tossana_infer.py` incluido en el repo, y línea de comandos (`python tossana_infer.py photo.jpg` o `--detail`).
- Latencia: aproximadamente 0,24 s por caption corto y aproximadamente 3 s por descripción detallada en CPU de portátil (según la model card); 0,29 s por caption corto en la variante fp32.
- Throughput: no disponible de forma agregada; el codificador se ejecuta una vez por imagen y el decodificador una vez por token generado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de captioning en jemer en la documentación proporcionada. Como referencia interna de la misma familia, la versión PyTorch del mismo modelo (Tossana-Caption-Khmer) ofrece 483 MB, BLEU-4 52,6 y CIDEr 126,7, frente a los 119 MB, BLEU-4 51,8 y CIDEr 124,0 de la variante ONNX int8. Para alternativas externas de captioning multilingüe o en idiomas de bajos recursos: no disponible.

## Limitaciones y advertencias

- Puede nombrar incorrectamente objetos: el autor documenta el caso de una lata de Monster Energy descrita como "botella de cerveza", y el modelo no conoce la mayoría de marcas.
- El modo detallado puede inventar detalles que no están en la foto (fase de vista previa); el autor indica que está investigando un mecanismo de protección.
- Las captions de test no han sido revisadas por personas, por lo que las métricas pueden no reflejar calidad percibida.
- Solo soporta jemer; no hay capacidades multilingües.
- La licencia tossana-preview restringe el uso a personal, evaluación e investigación; el uso comercial no está permitido según los términos indicados.
- Es una release de vista previa (v3); la v2 permanece en el historial del repositorio y la API puede cambiar.
- El tamaño del vocabulario (3404 clústeres) y la resolución de entrada fija (224×224) limitan el detalle fino que el modelo puede captar.
- No dispone de tool calling, razonamiento multi-paso ni otras capacidades de agente.
- Riesgo de alucinación en descripciones detalladas y en objetos poco representados en los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face (ONNX): https://huggingface.co/muyleanging/Tossana-Caption-Khmer-ONNX
- Versión PyTorch: https://huggingface.co/muyleanging/Tossana-Caption-Khmer
- Demo (corta / detallada, ONNX / PyTorch): https://huggingface.co/spaces/muyleanging/Tossana-Caption-Demo
- Sitio web: https://muyleanging.github.io/tossana-web/
- Licencia: LICENSE (en el repositorio de Hugging Face)
