# jiangzhuo9357/FuguMT-tstt-q8

## Resumen

FuguMT-tstt-q8 es un paquete de conversión y cuantización a int8 de los modelos de traducción automática FuguMT (inglés-japonés y japonés-inglés) desarrollados por staka sobre arquitectura Marian-NMT. El autor del repositorio, jiangzhuo9357, ha transformado los checkpoints originales en ficheros `.tstt` pensados para inferencia en el navegador sobre CPU mediante WebAssembly, usando el motor de traducción Marian de AhaOnAir.

El problema que resuelve es el despliegue de traducción neuronal en entornos sin GPU y sin servidor: cada par de idiomas ocupa menos de 80 MB en disco y se distribuye troceado en partes de 24 MiB con manifiesto JSON de verificación SHA-256, de modo que un navegador puede descargar y cachear el modelo por fragmentos. La cuantización int8 de las proyecciones lineales del encoder y decoder mantiene la calidad muy cerca del modelo original en float32 (una caída de 0,34 puntos COMET-22 en en→ja sobre FLORES-200).

Es relevante porque demuestra un flujo reproducible de conversión de modelos Marian a un formato orientado a dispositivos, con licencia CC BY-SA 4.0 heredada del modelo base y sin dependencia de exportaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian-NMT |
| Parametros totales | no disponible (tamaño de fichero: 78.797.923 bytes en→ja; 64.262.562 bytes ja→en) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; decodificación greedy hasta 256 tokens |
| Tipos de cuantizacion | int8 simétrico por fila de salida en proyecciones lineales; embeddings int8 en grupos de 32 (excepto en→ja, int8 por fila más residual int8); biases, LayerNorm y final_logits_bias en float32 |
| Idiomas soportados | inglés y japonés (pares en→ja y ja→en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.tstt` (formato propio de AhaOnAir) troceado en partes de 24 MiB con manifiesto `.tstt.json` |

## Arquitectura y entrenamiento

Se trata de dos modelos Marian-NMT independientes, uno por dirección (en→ja y ja→en), derivados de los checkpoints originales de staka (`staka/fugumt-en-ja` y `staka/fugumt-ja-en`). La conversión parte de `pytorch_model.bin`, `vocab.json` y `source.spm` en commits fijados, y aplica cuantización int8 simétrica por fila de salida (escala max|w|/127, redondeo half-to-even) a todas las proyecciones lineales del encoder y decoder, manteniendo en float32 los sesgos, LayerNorm y `final_logits_bias`.

La conversión incluye dos transformaciones que no alteran el resultado computado: multiplicar el peso y sesgo de `q_proj` por `head_dim^-0.5` (1/8, exacto en coma flotante binaria) y apilar las matrices q/k/v (y k/v de la atención cruzada) en una sola matriz. El tokenizador se almacena dentro del fichero (piezas, puntuaciones y tabla de normalización del SentencePiece original más `vocab.json`) y reproduce el comportamiento de `MarianTokenizer` de Hugging Face, verificado idéntico en miles de textos. Los datos de entrenamiento originales no se detallan en la información disponible; la model card remite a las fichas de los modelos base.

## Capacidades

- Traducción automática neuronal inglés→japonés y japonés→inglés.
- Inferencia en CPU mediante WebAssembly en el navegador con el motor Marian de AhaOnAir.
- Decodificación greedy hasta 256 tokens.
- Tokenización compatible con `MarianTokenizer` de Hugging Face.
- Descarga y verificación por fragmentos con SHA-256 por parte y por fichero completo.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción en el navegador sin servidor: el modelo se descarga por partes de 24 MiB y se ejecuta en CPU vía WebAssembly, adecuado para extensiones, demos o aplicaciones web que no pueden enviar texto a un backend.
- Privacidad en traducción de documentos: al ejecutarse en el cliente, el texto no sale del dispositivo, lo que encaja en flujos con datos sensibles en inglés o japonés.
- Traducción offline en dispositivos con recursos limitados: cada par ocupa menos de 80 MB, viable en portátiles sin GPU o en entornos embebidos.
- Procesamiento por lotes de textos cortos en japonés e inglés: la ventana de decodificación de 256 tokens cubre frases, titulares, descripciones de producto y comentarios.
- Integración en pipelines de localización ligera: útil para pre-traducir contenido en inglés o japonés antes de revisión humana, con la advertencia de la licencia share-alike.
- Evaluación y comparación de cuantización: el repositorio sirve como referencia reproducible para medir el impacto de int8 frente a float32 en modelos Marian.

## Benchmarks y rendimiento

COMET-22 (Unbabel/wmt22-comet-da, ×100) con traducciones greedy, comparando el fichero int8 en WebAssembly frente al modelo original en float32:

| Par | Conjunto | Frases | Original (f32) | Este fichero (int8) |
|---|---|---|---|---|
| en→ja | FLORES-200 devtest | 100 | 88,32 | 87,98 |
| en→ja | WMT24++ | 100 | 78,79 | 78,79 |
| ja→en | FLORES-200 devtest | 100 | 86,62 | 86,42 |

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU mediante WebAssembly.
- GPU recomendadas: no disponible (el formato `.tstt` está orientado a CPU en navegador).
- Cabe en cualquier equipo con navegador moderno con soporte WebAssembly; el modelo en→ja ocupa unos 79 MB y el ja→en unos 64 MB.
- Opciones de despliegue: motor Marian de AhaOnAir en WebAssembly; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FuguMT-tstt-q8 (este) | Marian-NMT int8 | ~79 MB (en→ja), ~64 MB (ja→en) | en↔ja | CC BY-SA 4.0 | Hugging Face, formato `.tstt` |
| staka/fugumt-en-ja y ja-en | Marian-NMT float32 | no disponible | en↔ja | CC BY-SA 4.0 | Hugging Face, PyTorch |
| Helsinki-NLP/opus-mt-en-ja | Marian-NMT | no disponible | en→ja | CC BY 4.0 (según ficha del proyecto OPUS-MT) | Hugging Face |

## Limitaciones y advertencias

- Solo cubre los pares inglés-japonés y japonés-inglés; no es un modelo multilingüe general.
- La licencia CC BY-SA 4.0 obliga a compartir las obras derivadas bajo la misma licencia y a atribuir a staka; puede ser restrictiva para uso comercial propietario.
- El formato `.tstt` es específico del motor AhaOnAir; no es directamente cargable en frameworks estándar sin reconversión.
- La decodificación está limitada a 256 tokens, insuficiente para documentos largos sin segmentación previa.
- Riesgo de alucinación y errores en terminología especializada inherente a modelos NMT de tamaño reducido; se recomienda revisión humana.
- La cuantización int8 introduce una pequeña degradación medible (hasta 0,34 puntos COMET-22 en en→ja FLORES-200).
- El repositorio no está afiliado ni respaldado por staka; no se ofrece garantía.
- No se han publicado datos sobre sesgos ni sobre el conjunto de entrenamiento original en la información disponible.

## Enlaces

- https://huggingface.co/jiangzhuo9357/FuguMT-tstt-q8
- https://huggingface.co/staka/fugumt-en-ja
- https://huggingface.co/staka/fugumt-ja-en
- https://staka.jp/wordpress/?p=413
- https://github.com/s-taka/fugumt
- https://creativecommons.org/licenses/by-sa/4.0/
