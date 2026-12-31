# ElvanoSaputra12/pihc-v4-5-99k

## Resumen

PIHC v4.5 (131k) es un modelo de lenguaje de nivel de caracter (character-level) extremadamente pequeno, con 131.119 parametros, entrenado desde cero en PyTorch por ElvanoSaputra12. Se trata de un Transformer solo decodificador con 2 capas, 4 cabezas de atencion y una dimension de embedding de 56, disenado como ejercicio de entrenamiento from-scratch sobre datasets publicos (TinyStories y alpaca-cleaned) junto con pares de identidad, multilingues y de respaldo anadidos por el autor.

Su relevancia no reside en el rendimiento, sino en su valor pedagogico y experimental: sirve para estudiar el pipeline completo de entrenamiento, tokenizacion a nivel de caracter, serializacion con safetensors y despliegue minimo en CPU. Con 131k parametros y una ventana de contexto de 128 caracteres, su utilidad practica en produccion es practicamente nula fuera de entornos de investigacion, pruebas de infraestructura o demos educativas.

El modelo se publica bajo licencia MIT, en ingles, con formato de pesos safetensors F32 y una huella en disco practicamente despreciable (el repositorio ocupa 0.0 GB segun los metadatos del Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo decodificador, tokenizacion a nivel de caracter |
| Parametros totales | 131.119 (aproximadamente 131k) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 caracteres (block_size) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32; sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (F32), libreria pytorch con pytorch_model_hub_mixin |

Detalles adicionales de arquitectura segun la model card: 2 capas, 4 cabezas de atencion, dimension de embedding 56.

## Arquitectura y entrenamiento

PIHC v4.5 es un Transformer decoder-only de 2 capas con 4 cabezas de atencion y dimension de embedding 56, operando sobre una tokenizacion a nivel de caracter (vocabulario reducido al conjunto de caracteres del ingles y simbolos presentes en los datos). La ventana de contexto es de 128 caracteres, lo que limita la generacion a fragmentos muy cortos. No se documenta el uso de atencion lineal, decodificacion especulativa, RoPE, GQA ni otras tecnicas modernas; la model card solo indica "Transformer from-scratch".

El entrenamiento combina los datasets publicos roneneldan/TinyStories y yahma/alpaca-cleaned, junto con pares de identidad, multilingues y de respaldo (fallback Q&A) anadidos por el autor. No se especifica el numero total de tokens vistos, la composicion exacta del dataset, la funcion de perdida, la tasa de aprendizaje ni si hubo fases de RLHF, DPO o instruction tuning formal. Dado el tamano (131k parametros) y la ventana (128 caracteres), el modelo no puede sostener instrucciones complejas ni razonamiento multi-paso.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, limitada a secuencias de hasta 128 caracteres de contexto.
- Generacion de continuaciones cortas y plausibles en estilo de cuento infantil, influida por TinyStories.
- Respuestas muy basicas a pares de identidad y Q&A de respaldo incluidas en el entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue practicamente inexistente (idioma declarado: solo ingles).
- No se documentan capacidades de vision, audio, thinking mode ni modo de razonamiento explicito.

## Casos de uso

- Docencia y aprendizaje de entrenamiento from-scratch: el modelo sirve como referencia minima para entender el ciclo completo (tokenizacion a nivel de caracter, definicion de un Transformer de 2 capas, entrenamiento, guardado en safetensors y carga con pytorch_model_hub_mixin).
- Pruebas de infraestructura de inferencia: por su tamano (131k parametros) se puede usar como "hello world" para validar pipelines de carga de modelos, endpoints de generacion o integracion con Hugging Face Hub sin consumir recursos.
- Experimentos de investigacion sobre modelos ultra-pequenos: util para estudiar fenomenos de memorizacion, sobreajuste y limites de capacidad en redes con 2 capas y 56 dimensiones de embedding.
- Generacion de micro-textos de demostracion: en demos educativas o talleres se puede emplear para ilustrar como un modelo de caracteres produce continuaciones en estilo TinyStories.
- Benchmarking de herramientas de perfilado: su reducido coste permite medir overhead de frameworks (PyTorch, ONNX, etc.) sin que el modelo sea el cuello de botella.
- Pruebas de evaluacion de seguridad y sesgo a escala minima: util como caso base para comparar metodologias de evaluacion antes de aplicar las a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en F32 (131.119 parametros x 4 bytes, aproximadamente 0,5 MB de pesos mas overhead de activaciones). Cabe en cualquier GPU, iGPU o incluso CPU.
- GPU recomendadas: ninguna en particular; el modelo funciona en CPU sin problemas y en cualquier GPU consumer (RTX 4090, RTX 3090, GTX 1650, etc.) con uso de memoria despreciable.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (cargando safetensors con pytorch_model_hub_mixin, segun la model card), y en teoria cualquier runtime que soporte la arquitectura Transformer decoder-only; no se publican variantes GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia minima, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas ni de modelos equivalentes documentados en la informacion proporcionada. Como referencia estructural, el modelo es comparable en orden de magnitud a otros Transformers caracter-level experimentales de decenas o cientos de miles de parametros (por ejemplo, variantes didacticas de Karpathy tipo nanoGPT), pero no se dispone de datos comparativos verificados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PIHC v4.5 (131k) | 131.119 | 128 caracteres | MIT | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad generativa extremadamente limitada: 131k parametros y 128 caracteres de contexto impiden tareas de razonamiento, codigo real, matematicas o conversaciones multi-turno.
- Tokenizacion a nivel de caracter: reduce la eficiencia por token y limita la cobertura a caracteres vistos en entrenamiento.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; los datasets (TinyStories, alpaca-cleaned) pueden inducir sesgos propios de sus fuentes.
- Riesgo de alucinacion: alto en relacion con su tamano; no puede sostener hechos verificables y producira texto incoherente fuera de patrones aprendidos.
- Limitaciones de idioma: solo ingles declarado; el resto de idiomas (incluido el castellano) no esta soportado de forma fiable.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: no es apto para cargas de trabajo reales de atencion al cliente, generacion de codigo, agentes u otras tareas donde se espere coherencia; no se han publicado evaluaciones cuantitativas.
- Descargas registradas: 0 y 1 like en el Hub en la fecha de consulta, lo que indica que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ElvanoSaputra12/pihc-v4-5-99k
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Repositorio de pesos: https://huggingface.co/ElvanoSaputra12/pihc-v4-5-99k/tree/main
