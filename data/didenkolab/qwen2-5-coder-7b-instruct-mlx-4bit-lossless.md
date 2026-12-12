# didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless

## Resumen

Esta ficha describe un paquete de pesos derivado de Qwen2.5-Coder-7B-Instruct, el modelo de codigo de la familia Qwen2.5 desarrollado por Alibaba Cloud. El modelo original es un transformer decoder-only de 7.610 millones de parametros, especializado en generacion de codigo, con una ventana de contexto de 32.768 tokens y capacidad de instrucciones. La version que nos ocupa no modifica el modelo en si: es una reempaquetado sin perdida del checkpoint MLX 4-bit de la comunidad (mlx-community/Qwen2.5-Coder-7B-Instruct-4bit), publicado por Didenko Lab para Apple Silicon.

El aporte concreto de este repositorio es de compresion de almacenamiento. Aplica una transformacion de etiquetas de codigos de cuantizacion por grupo de 64 pesos (alineando el cero de cada grupo mediante la escala y el sesgo ya almacenados) y codificacion por entropia con rANS, logrando reducir el checkpoint de 4.295,89 MB a 3.787,4 MB, un 11,84% menos, sin cambiar un solo tensor logico. No hay entrenamiento, poda ni cuantizacion adicional: los 735 tensores y los hashes SHA-256 del checkpoint original se preservan y pueden restaurarse.

Es relevante para desarrolladores que trabajan en Mac con memoria unificada y quieren reducir el espacio en disco y el tiempo de descarga del checkpoint 4-bit, manteniendo exactamente el mismo comportamiento de inferencia y el mismo consumo de memoria activa tras la carga. La contrapartida es que el formato empaquetado no es compatible directamente con `mlx_lm.load` ni con Transformers: requiere el cargador propio del repositorio o restaurar primero el directorio MLX estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos empaquetados en formato MLX con decodificador rANS propio |
| Parametros totales | 7.610 millones (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | 4-bit (heredada del checkpoint MLX de origen; este repo no recuantiza) |
| Idiomas soportados | en (segun model card; el modelo base Qwen2.5 soporta multilingue, pero no se declara aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en formato propietario con decodificador C++ (rANS); restaurable a safetensors MLX estandar |
| Tamano del repo | 3,8 GB (3.787,4 MB empaquetado frente a 4.295,89 MB del original) |
| Biblioteca | mlx |
| Hardware objetivo | Apple Silicon (memoria unificada) |
| Modelo base | mlx-community/Qwen2.5-Coder-7B-Instruct-4bit |
| Fecha de publicacion | 11 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, entrenado por Alibaba Cloud sobre un corpus masivo de codigo y texto. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de las fases de RLHF/DPO del modelo original; esos datos pertenecen a la model card de Qwen y no se reproducen aqui.

La innovacion tecnica de este repositorio no esta en el modelo sino en el contenedor. Cada grupo de 64 pesos comparte una escala `s` y un sesgo `b` en binary16. Antes de la codificacion por entropia, el autor reetiqueta los codigos de cuantizacion de 4 bits para alinear el cero de cada grupo mediante `z = round(-b/s)` y `symbol = sign(s) × (code - z) mod 16`, de modo que la distribucion de simbolos sea mas concentrada y comprima mejor. Los simbolos transformados se codifican con rANS y las dos matrices binary16 (escalas y sesgos) se almacenan por separado como planos de bytes o bits comprimidos. El decodificador usa los valores binary16 exactos y redondea los empates alejandose de cero. Esta reetiquetacion ahorra 29,71 MB de los aproximadamente 508 MB totales. No hay entrenamiento, poda ni cuantizacion adicional; la cuantizacion a 4 bits ya se hizo aguas arriba.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con especial enfasis en Python, JavaScript, TypeScript, Java, C++ y Go (heredado del modelo base Qwen2.5-Coder).
- Razonamiento sobre codigo: explicacion, refactorizacion, depuracion y generacion de pruebas unitarias.
- Generacion de texto general y respuesta a instrucciones en formato conversacional.
- Relleno de codigo (code completion) en el editor, con contexto de hasta 32.768 tokens.
- Soporte de tool calling / function calling segun el modelo base Qwen2.5-Coder-Instruct (no verificado en este empaquetado concreto).
- Capacidades multilingues limitadas a `en` segun la model card de este repositorio; el modelo base soporta mas idiomas, pero no se declara aqui.
- No incluye vision, audio ni modo thinking explicito en la informacion disponible.
- Inferencia local en Apple Silicon mediante el cargador `q4.py` y el decodificador nativo `decoder.cpp` incluidos en el repositorio.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: cargar el paquete con `q4.py` y usarlo para autocompletar y explicar fragmentos sin enviar codigo a la nube, aprovechando que el checkpoint ocupa 3,8 GB en disco y comparte memoria unificada.
- Generacion de funciones y pruebas unitarias en pipelines de CI: invocar `complete(model, tokenizer, prompt, max_tokens)` desde scripts de Python para producir codigo de test a partir de firmas de funciones, con contexto suficiente para incluir el modulo completo.
- Refactorizacion y traduccion entre lenguajes: pasar un fragmento de codigo y pedir su equivalente en otro lenguaje o su version con tipado estatico, aprovechando la ventana de 32.768 tokens para ficheros de tamano medio.
- Documentacion automatica de APIs: generar docstrings y comentarios a partir del codigo fuente en un proceso batch nocturno en una maquina Apple Silicon, sin coste de API.
- Entornos educativos y de investigacion: desplegar un asistente de programacion en aulas con equipos Mac sin conexion, con la garantia de que los pesos coinciden bit a bit con el checkpoint MLX 4-bit original verificado por SHA-256.
- Prototipado de agentes de codigo: usar el modelo como generador de pasos en un bucle de agente local, restaurando primero el directorio MLX estandar si se necesita compatibilidad con `mlx_lm.load` y otras herramientas del ecosistema.
- Distribucion de modelos en redes con ancho de banda limitado: el empaquetado reduce la descarga un 11,84% respecto al checkpoint original, lo que ayuda en entornos con cuotas de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones de tamano en disco y una prueba de humo cualitativa (generacion de una funcion `square` en Python), no metricas de calidad tipo MMLU, HumanEval o GSM8K. Cualquier cifra de rendimiento del modelo base Qwen2.5-Coder-7B-Instruct debe consultarse en la model card oficial de Qwen, no en este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 4,3 GB de memoria activa tras la carga (el autor indica que el consumo de memoria activa es el mismo que el del checkpoint MLX 4-bit original).
- Espacio en disco: 3,8 GB para el paquete empaquetado; unos 5,4 GB adicionales si se restaura el directorio MLX original.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (serie M1, M2, M3, M4 en configuraciones de 8 GB o mas; se recomienda 16 GB para trabajar con contexto largo). No esta pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo Apple Silicon; no aplica a RTX 4090, A100 o H100 por el formato MLX.
- Opciones de despliegue: cargador propio `q4.py` con decodificador C++ compilado localmente; tras restaurar, `mlx_lm.load` y el ecosistema MLX estandar. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos de software: Python 3.12, compilador C++17 (Command Line Tools de Apple), `huggingface_hub==1.32.0` y las dependencias de `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|---|
| didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless | 7,6 B | 32.768 | 4-bit | Apache 2.0 | MLX empaquetado, Apple Silicon | 3,8 GB en disco, requiere cargador propio |
| mlx-community/Qwen2.5-Coder-7B-Instruct-4bit | 7,6 B | 32.768 | 4-bit | Apache 2.0 | MLX estandar, Apple Silicon | 4,3 GB en disco, compatible con `mlx_lm.load` |
| Qwen/Qwen2.5-Coder-7B-Instruct (BF16) | 7,6 B | 32.768 | BF16 | Apache 2.0 | safetensors, GPU NVIDIA/AMD/Apple | Referencia de calidad; mayor huella de memoria |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (2,4 B activos, MoE) | 128.000 | BF16/GGUF | DeepSeek License | safetensors/GGUF, GPU y CPU | Alternativa MoE con mas contexto, licencia mas restrictiva |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no se dispone de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es compatible directamente con `mlx_lm.load` ni con Transformers: pasar el ID del repositorio a esas herramientas fallara. Hay que usar `q4.py` o restaurar primero el directorio MLX estandar.
- El cargador compila el decodificador C++ localmente en un directorio temporal; requiere revisar `q4.py` y `decoder.cpp` antes de ejecutarlos y disponer de un compilador C++17.
- "Lossless" se refiere exclusivamente a la compresion del checkpoint 4-bit concreto: no implica que la cuantizacion 4-bit sea sin perdida respecto al modelo BF16 original, que ya se cuantizo aguas arriba.
- La model card declara solo el idioma `en`; el rendimiento en castellano no esta garantizado ni documentado en este repositorio.
- Riesgo de alucinacion y de generar codigo incorrecto o inseguro, inherente a los modelos de lenguaje; no hay evaluacion de seguridad publicada en este repositorio.
- Sesgos conocidos del modelo base Qwen2.5-Coder no documentados en esta model card; deben consultarse en la documentacion oficial de Qwen.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base y del checkpoint MLX de origen.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue publicado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- Los articulos METHOD y RESEARCH describen experimentos locales (112 y 116) distintos de la release 111 descargable; no asumir que las cifras de los articulos corresponden a los pesos publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit/tree/019cc73c45c770444708a6dd8690c66243cc5c80
- Instrucciones en ruso: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/README.ru.md
- Sumas de verificacion SHA-256: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/SHA256SUMS
- Hashes del origen: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/source.json
- Mediciones: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/measurements.json
- Metodo (METHOD.md): https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/METHOD.md
- Metodo en ruso: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/METHOD.ru.md
- Investigacion (RESEARCH.md): https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/RESEARCH.md
- Investigacion en ruso: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/RESEARCH.ru.md
- Cargador Python: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/q4.py
- Decodificador nativo: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/blob/main/decoder.cpp
- Fichero original upstream: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit/blob/019cc73c45c770444708a6dd8690c66243cc5c80/model.safetensors
- Release 111: https://huggingface.co/didenkolab/Qwen2.5-Coder-7B-Instruct-MLX-4bit-Lossless/tree/03c84dcc11d30e823d2a8c73d86668fca006be38
