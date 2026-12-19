# charles23r/kimi-k3-tiny-random-bf16

## Resumen

`charles23r/kimi-k3-tiny-random-bf16` es un modelo de prueba ("fixture") de la arquitectura Kimi-K3 de Moonshot AI, construido a escala reducida con pesos aleatorios. No es un modelo entrenado: no genera texto util, sino ruido determinista cuyo proposito es verificar que una implementacion (port) de la arquitectura reproduce exactamente los calculos de la implementacion de referencia oficial. Lo publica el usuario charles23r en Hugging Face con 16,18 millones de parametros y 94 descargas.

El modelo replica todos los componentes del Kimi-K3 real —capas KDA (atencion lineal con estado de tamano fijo), capas de atencion low-rank sin codificacion posicional, residuales de atencion, feed-forward denso, mezcla de expertos con experto compartido, activacion SiTU, y un encoder de vision con proyector— pero con dimensiones minimas: 6 capas de 48 de ancho frente a las 93 capas de 7168 del modelo completo. Usa el tokenizador tiktoken original de Kimi-K3 y publica salidas de referencia (ids de continuacion, logits, estados ocultos y tokens suaves de imagen) para comparar implementaciones.

Su relevancia es practica para desarrolladores que portan la arquitectura Kimi-K3 a otros frameworks o runtimes: permite validar capa por capa sin necesitar los cientos de miles de millones de parametros del modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kimi-K3 híbrida: KDA (atencion lineal con estado fijo) + atencion low-rank sin codificacion posicional con output gate + MoE con experto compartido + encoder de vision |
| Parametros totales | 16.181.692 |
| Parametros activos | no disponible (MoE con 8 expertos, 2 por token, 2 compartidos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 y f32; expertos almacenados en denso en lugar de MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos del Hub; el tokenizador se distribuye bajo Kimi K3 License (`LICENSE-Kimi-K3`) |
| Formato de pesos | safetensors (bf16, con selectos tensores en f32) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: todos los pesos se inicializan de forma aleatoria mediante `make_fixture.py`, que siembra cada parametro explicitamente porque el codigo de referencia deja varios sin inicializar y su escala de 0,02 hace que cada subcapa resulte despreciable frente al residual. La arquitectura reproduce la del Kimi-K3 de Moonshot AI a escala de juguete:

- **Capas**: 6 de ancho 48 (frente a 93 de ancho 7168 en el modelo real).
- **Capas KDA** (atencion lineal con estado de tamano fijo): capas 0, 1, 2 y 4, con 5 cabezas de dimension 8 (frente a 69 capas con 96 cabezas de 128).
- **Capas de atencion** low-rank, sin codificacion posicional y con output gate: capas 3 y 5, con 4 cabezas (frente a 24 capas con 96 cabezas).
- **Residuales de atencion**: bloques de 2 capas (frente a bloques de 12); la entrada de una capa es una mezcla aprendida de bloques anteriores.
- **Feed-forward denso**: solo en la capa 0.
- **MoE**: 8 expertos, 2 por token, 2 compartidos, con latente de 32 dimensiones y su normalizacion (frente a 896 expertos, 16 por token, 2 compartidos y latente de 3584).
- **Activacion**: SiTU con cotas 2 y 3 (en el modelo real, cotas 4 y 25; se cambiaron a proposito porque a este ancho ninguna activacion alcanza 4 ni 25).
- **Encoder de vision y proyector**: 2 capas de ancho 16 (frente a 27 capas de ancho 1024).

Los nombres de tensores y los tipos de datos coinciden con los de la version oficial: bf16 salvo f32 para `A_log`, `dt_bias`, los pesos de convolucion corta, `o_norm.weight` y `e_score_correction_bias`. La unica diferencia es que los expertos, que la version oficial empaqueta en MXFP4 (`weight_packed`, `weight_scale`), aqui se almacenan en denso (`weight`). El operador KDA de la referencia es un kernel Triton, por lo que reconstruir el fixture requiere GPU CUDA.

## Capacidades

- **No es un modelo de generacion de texto**: produce ruido determinista; su unico proposito es la verificacion de implementaciones.
- **Verificacion de ports**: permite comprobar que un port reproduce los ids de continuacion, los logits del primer paso, la salida de cada capa decodificadora, el estado oculto final y los tokens suaves proyectados de una imagen de ruido con semilla.
- **Cobertura de componentes**: incluye las dos rutas KDA (la fragmentada para prompt y la recurrente para paso con cache), atencion low-rank, residuales de atencion, MoE con experto compartido, activacion SiTU y encoder de vision.
- **Tokenizador**: usa el vocabulario tiktoken original de Kimi-K3 con su patron de division; incluye `tokenizer_reference.json` con 23 textos y sus ids, y un script que valida un `tokenizer.json` construido contra tiktoken en 4000 textos adicionales.
- **Deteccion de errores por componente**: `check_fixture.py` silencia un componente cada vez y comprueba que cada uno de los 44 componentes probados cambia al menos 6 de los 16 tokens de continuacion.
- **No dispone de tool calling, razonamiento, capacidades multilingues ni modo de pensamiento**, al no estar entrenado.

## Casos de uso

- **Validacion de ports de arquitectura Kimi-K3**: un equipo que implementa la arquitectura en otro framework (por ejemplo, un runtime propio o un backend alternativo) puede cargar este fixture y comparar, capa por capa, sus logits y estados ocultos contra `reference.safetensors` para localizar discrepancias numericas.
- **Pruebas de integracion de kernels**: al incluir las dos rutas KDA (fragmentada y recurrente), sirve para verificar que un kernel de atencion lineal implementado por el usuario coincide con la referencia en ambos modos de ejecucion.
- **Verificacion de tokenizadores**: los 23 textos de `tokenizer_reference.json` y las 4000 comprobaciones adicionales permiten validar que una implementacion del tokenizador tiktoken con el patron de Kimi-K3 produce los mismos ids que la referencia.
- **Pruebas de carga y serializacion**: con 16,2 M de parametros y safetensors, es util para probar pipelines de carga de pesos, conversiones de dtype (bf16/f32) y empaquetado de expertos (denso frente a MXFP4) sin consumir recursos significativos.
- **Integracion de vision en el pipeline**: `reference.safetensors` incluye los tokens suaves proyectados de una imagen de ruido con semilla, lo que permite validar el encoder de vision y el proyector de forma aislada.
- **Pruebas de regresion en CI**: el modelo cabe en cualquier GPU consumer y la comparacion de ids es exacta, por lo que puede ejecutarse como test automatizado en integracion continua tras cambios en el codigo de modelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no esta entrenado y genera ruido, por lo que las metricas de calidad no son aplicables.

## Requisitos de hardware

- **VRAM para inferencia**: el modelo tiene 16,18 M de parametros; en bf16 ocupa aproximadamente 32 MB de pesos, mas los tensores f32 selectos y el estado de las capas KDA, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB en practica).
- **GPU recomendadas**: cualquier GPU con soporte CUDA, ya que el operador KDA de la referencia es un kernel Triton; para reconstruir el fixture se indica explicitamente que se necesita GPU CUDA. No se especifican modelos concretos.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU NVIDIA consumer con CUDA.
- **Opciones de despliegue**: la model card solo describe el uso con `transformers==4.57.6`, `fla-core`, `einops` y `safetensors`, cargando los ficheros de modelado de la revision de referencia de Kimi-K3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (fixtures de arquitectura a escala reducida con pesos aleatorios para verificacion de ports).

## Limitaciones y advertencias

- **No genera texto util**: los pesos son aleatorios y la salida es ruido; usarlo para cualquier tarea de generacion, razonamiento o codigo produce resultados sin sentido.
- **Licencia no disponible en los metadatos del Hub**: el tokenizador se distribuye bajo la Kimi K3 License (`LICENSE-Kimi-K3`), pero la licencia del resto del repositorio no consta; debe verificarse antes de cualquier uso comercial o redistribucion.
- **Dependencia de GPU CUDA para reconstruir**: el operador KDA de la referencia es un kernel Triton, por lo que regenerar el fixture requiere CUDA.
- **Tolerancia numerica**: las dos rutas KDA (fragmentada y recurrente) coinciden en todos los ids pero difieren hasta 0,05 en logits; la model card recomienda comparar ids de forma exacta y logits con tolerancia, y tomar como referencia la ruta recurrente para los logits del primer paso.
- **Diferencias deliberadas respecto al modelo real**: las cotas de SiTU (2 y 3 frente a 4 y 25) y el almacenamiento denso de los expertos (frente a MXFP4) son intencionadas; un port que asuma los valores del modelo real no coincidira.
- **Idiomas y contexto**: no disponibles; al no estar entrenado, no tiene capacidades multilingues ni de contexto largo reales.
- **Sesgos y alucinacion**: no aplican en el sentido habitual, pero cualquier evaluacion de calidad sobre este modelo carece de validez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charles23r/kimi-k3-tiny-random-bf16
- Modelo de referencia Kimi-K3 de Moonshot AI: https://huggingface.co/moonshotai/Kimi-K3
