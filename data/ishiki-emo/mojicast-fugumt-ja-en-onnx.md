# ishiki-emo/mojicast-fugumt-ja-en-onnx

## Resumen

Mojicast fugumt-ja-en-onnx es una conversión a ONNX del modelo de traducción automática japonés-inglés FuguMT (staka/fugumt-ja-en), publicada por el desarrollador ishiki-emo para su uso en el navegador mediante onnxruntime-web. Se trata de una versión cuantizada a int8 de la arquitectura MarianMT original, empaquetada en dos grafos ONNX (encoder y decoder) con un formato de entrada/salida propio que evita duplicar pesos en el decodificador, reduciendo el tamaño total del repositorio a unos 95 MB.

El modelo resuelve la traducción directa ja→en en entornos sin GPU y sin backend de servidor, pensado para la aplicación de subtitulado en tiempo real Mojicast. No incorpora entrenamiento adicional: los pesos provienen íntegramente del modelo base de staka, y la conversión solo reorganiza el cálculo del decodificador y aplica cuantización dinámica QUInt8.

Su relevancia radica en demostrar un pipeline completo de traducción neuronal ejecutable en WASM dentro del navegador, con un footprint inferior a 100 MB, lo que lo hace adecuado para demos, prototipos y aplicaciones de subtitulado en cliente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (cuantización dinámica QUInt8 sobre ONNX) |
| Idiomas soportados | japonés (ja) → inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx), SentencePiece (source.spm, target.spm), vocab.json |

## Arquitectura y entrenamiento

El modelo subyacente es FuguMT, un MarianMT de traducción japonés-inglés desarrollado por staka. La conversión mantiene la arquitectura transformer encoder-decoder original, pero reorganiza el grafo: el encoder calcula una única vez las claves y valores de cross attention del lado fuente (ck0..cv5, cv0..cv5 con forma [1,8,S,64]), y el decoder se ejecuta paso a paso recibiendo esas K/V junto con las K/V de self attention acumuladas (sk*, sv*), devolviendo los logits y las nuevas K/V para el siguiente paso. Esta separación evita almacenar dos ramas de pesos en el decodificador (primera iteración y siguientes), lo que reduce el tamaño del artefacto.

El proceso de conversión consistió en revertir el modelo original de fp16 a fp32, exportarlo a ONNX en dos grafos y aplicar cuantización dinámica QUInt8 con onnxruntime. No hay datos públicos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esa información pertenece al modelo base y no se detalla en la model card de esta conversión. Se incluyen los tokenizadores SentencePiece originales y un JSON auxiliar (source.spm.json) para segmentar en JavaScript.

## Capacidades

- Traducción de texto japonés a inglés, unidireccional.
- Ejecución en navegador mediante onnxruntime-web (WASM), sin GPU ni servidor.
- Decodificación paso a paso con gestión explícita de caché de atención (self y cross).
- Soporte de beam search mediante reordenación de los tensores sk*/sv* en el eje de batch.
- Tokenización SentencePiece integrada mediante los ficheros source.spm y target.spm, con utilidad JSON para segmentación en JS.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada exclusivamente al par ja→en.

## Casos de uso

- Subtitulado en tiempo real en el navegador: la aplicación Mojicast usa este modelo para traducir subtítulos japoneses a inglés en cliente, sin enviar audio ni texto a un servidor, gracias a su tamaño de ~95 MB y a la ejecución WASM.
- Demos educativas de traducción neuronal: permite ilustrar el funcionamiento de un encoder-decoder con caché de atención directamente en una página web, sin infraestructura de backend.
- Extensiones de navegador para lectura de contenido japonés: el modelo puede traducir fragmentos de páginas o documentos en el propio cliente, preservando la privacidad del texto.
- Prototipos de accesibilidad: subtitulado de vídeo o streaming en directo para usuarios que consumen contenido japonés, integrado en reproductores web.
- Aplicaciones offline o de bajo recurso: al no requerir GPU, puede desplegarse en equipos modestos o entornos con conectividad limitada una vez descargados los pesos.
- Evaluación de pipelines de cuantización: sirve como referencia para comparar la calidad de la cuantización dinámica int8 frente al modelo fp32 original en tareas de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario objetivo (ejecución en CPU vía WASM); en GPU, el modelo int8 ocupa del orden de 90 MB de pesos más las activaciones, por lo que cabría en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: no es un modelo pensado para GPU; en su caso de uso se ejecuta en CPU del navegador.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU sin aceleración dedicada.
- Opciones de despliegue: onnxruntime-web (WASM) es el objetivo declarado; también puede ejecutarse con onnxruntime en Python/C++ u otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mojicast fugumt-ja-en-onnx | MarianMT (encoder-decoder) | ja→en | no disponible | CC BY-SA 4.0 | ONNX int8 |
| staka/fugumt-ja-en (base) | MarianMT (encoder-decoder) | ja→en | no disponible | CC BY-SA 4.0 | safetensors/PyTorch |
| Helsinki-NLP/opus-mt-ja-en | MarianMT (encoder-decoder) | ja→en | no disponible | CC BY 4.0 | safetensors/PyTorch |

La comparación con Helsinki-NLP/opus-mt-ja-en se ofrece como referencia de la misma familia arquitectónica; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Traducción unidireccional: solo ja→en; no traduce en sentido inverso.
- La cuantización int8 puede alterar ligeramente la traducción respecto a fp32 (parafraseo), según indica el autor.
- Formato de entrada/salida no estándar: el decoder requiere pasar explícitamente las K/V de cross attention y las K/V de self attention acumuladas, lo que complica su integración frente a un ONNX convencional (encoder + decoder_model_merged).
- El decoder gestiona una sola posición por paso (T desde 0), por lo que la generación es inherentemente secuencial.
- Riesgo de alucinación y errores en frases largas o dominios especializados, propio de los modelos MarianMT; no se documentan evaluaciones al respecto.
- Licencia CC BY-SA 4.0: cualquier redistribución o modificación debe mantener la atribución y publicarse bajo la misma licencia, lo que condiciona su uso en productos propietarios.
- No se especifican sesgos conocidos ni composición del dataset de entrenamiento original en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishiki-emo/mojicast-fugumt-ja-en-onnx
- Modelo base: https://huggingface.co/staka/fugumt-ja-en
- Proyecto Fugu-Machine Translator: https://staka.jp/wordpress/?p=413
- Repositorio de la aplicación Mojicast: https://github.com/ishiki-emo/mojicast
