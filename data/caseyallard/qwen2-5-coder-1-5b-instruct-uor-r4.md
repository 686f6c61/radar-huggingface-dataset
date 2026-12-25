# caseyallard/Qwen2.5-Coder-1.5B-Instruct-uor-r4

## Resumen

Qwen2.5-Coder-1.5B-Instruct-uor-r4 es una conversion del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen a un formato propietario denominado UOR-R4 (3-Plane Z/256Z, 4-bit ternario con bit-planes), orientado a ejecucion offline en navegador mediante WebGPU o WASM SIMD128 dentro de la aplicacion UOR-R4 WebStudio. El autor de la conversion es el usuario de Hugging Face caseyallard, y el modelo base es el conocido modelo de codigo de 1.500 millones de parametros de Qwen.

El interes de esta ficha radica en que no es un modelo entrenado desde cero, sino un "bridge model" compilado: el autor recalca que esta arquitectura 3-Plane Z/256Z es distinta de su arquitectura nativa de enteros puros con armonicos esfericos multicapa (.uorlh2). El resultado es un unico fichero binario de 925,18 MiB (frente a los 3.087.467.144 bytes del BF16 original), con una relacion senal-ruido media de 19,89 dB y una esparsidad del 14,74 %.

La relevancia actual es limitada pero especifica: permite ejecutar un modelo de codigo de 1,5B en el navegador sin conexion, algo poco habitual en el ecosistema open source. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la informacion publicada es escasa fuera de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only), 28 capas, hidden=1536, intermediate=8960, vocab=151936 |
| Parametros totales | 1,5 mil millones (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3-Plane Signed Ternary NAF Z/256Z (4-bit) en formato UOR4 v1; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ habituales, pero no se detallan aqui |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | UOR4 v1 (.uor-r4.bin), fichero unico de 970.125.364 bytes (925,18 MiB) |

Datos adicionales del fichero: SHA-256 `51c0da0d561e6dbd65510e36c4d2ef4e0181856c1d55f978be5595938ea7495a`, manifestLen = 4.814.883, tamano del repo 1,0 GB, tamano original en BF16 3.087.467.144 bytes.

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-1.5B-Instruct es un transformer decoder-only de la familia Qwen2, con 28 capas, dimension oculta de 1536, dimension intermedia de 8960 y vocabulario de 151936 tokens. No es un modelo Mixture-of-Experts. Sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se aporta informacion en la model card consultada.

La innovacion tecnica de esta variante concreta es la conversion a UOR-R4: un esquema de cuantizacion ternaria con signo en representacion NAF (Non-Adjacent Form) sobre el anillo Z/256Z, empaquetada en tres bit-planes de 4 bits. El autor reporta una SNR media de 19,89 dB y una esparsidad del 14,74 % tras la conversion. El objetivo del formato es la ejecucion directa en WebGPU y WASM SIMD128 sin dependencias de runtime nativo, con almacenamiento en IndexedDB para uso offline. No se documenta si hubo fine-tuning adicional sobre el modelo base ni que hiperparametros se usaron en la conversion.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento y generacion de texto general, con enfasis en tareas de programacion.
- Relleno de codigo (code completion) y generacion a partir de instrucciones en lenguaje natural.
- Ejecucion offline en navegador via WebGPU o WASM SIMD128 dentro de UOR-R4 WebStudio.
- Almacenamiento local en IndexedDB, sin necesidad de conexion tras la descarga inicial.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo embebido en una aplicacion web offline: el modelo se descarga una vez a IndexedDB y queda disponible para autocompletar y explicar codigo sin enviar datos a un servidor, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad intermitente.
- Prototipado rapido en el navegador: desarrolladores que quieran probar generacion de codigo en una demo WebGPU sin montar infraestructura de inferencia, aprovechando el fichero unico de 925 MiB.
- Educacion y formacion en programacion: un asistente local que sugiere fragmentos de codigo y explica errores en un entorno controlado, con coste cero de API.
- Herramientas de documentacion tecnica en cliente: generacion de comentarios y resumenes de funciones dentro de un editor web o extension, con la ventaja de no requerir backend.
- Evaluacion de formatos de cuantizacion: investigadores interesados en comparar la calidad de la cuantizacion ternaria 3-Plane Z/256Z frente al BF16 original en tareas de codigo.
- Integracion en pipelines de CI/CD ligeros: comprobaciones de estilo o generacion de tests en entornos sin GPU dedicada, siempre que el navegador o runtime WASM sea aceptable para el caso de uso.
- Demostraciones de inferencia en cliente para articulos tecnicos o benchmarks de WebGPU, dado que el formato esta pensado explicitamente para ese escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de la conversion (SNR media de 19,89 dB y esparsidad del 14,74 %), no resultados en MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 925,18 MiB, por lo que la huella de memoria en GPU deberia rondar 1-2 GB incluyendo buffers de activaciones y KV cache, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ejecutarse sobre WebGPU, cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: plausible por tamano, aunque no confirmada por el autor; el requisito real es soporte de WebGPU o WASM SIMD128 en el navegador.
- Opciones de despliegue: UOR-R4 WebStudio (WebGPU o WASM SIMD128). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato UOR4 v1 es propietario, por lo que estas herramientas no lo cargaran sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-uor-r4 | 1,5B | no disponible | UOR4 v1 (4-bit ternario) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible en esta ficha | safetensors BF16 y cuantizaciones GGUF/AWQ/GPTQ | apache-2.0 | Hugging Face, ampliamente usado |
| caseyallard/uor-r4-t7-s3-uorlh2 | no disponible | no disponible | .uorlh2 (enteros puros, armonicos esfericos) | no disponible | Hugging Face, mencionado por el autor |

La comparativa relevante es frente al modelo base: misma arquitectura qwen2 y mismos 1,5B parametros, pero el formato UOR4 reduce el peso de 3,09 GB en BF16 a 925 MiB con una SNR de 19,89 dB. Frente al modelo .uorlh2 del mismo autor, la diferencia es de arquitectura de cuantizacion (bridge 3-Plane Z/256Z frente a enteros puros multicapa). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen2.5-Coder-1.5B-Instruct, no documentados aqui.
- Riesgo de alucinacion: presente como en cualquier LLM de 1,5B; la cuantizacion ternaria a 4 bits con SNR de 19,89 dB puede degradar la precision respecto al BF16 original, especialmente en tareas de codigo sensibles a detalles sintacticos.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto efectiva tras la conversion ni los idiomas soportados; el modelo base es multilingue, pero no se confirma que la conversion preserve el comportamiento.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar que la licencia del modelo base se mantiene y que el formato UOR4 no impone restricciones adicionales no documentadas.
- Caveat de produccion: el formato .uor-r4.bin es propietario de UOR-R4 WebStudio; no es cargable por vLLM, llama.cpp, Ollama ni TGI sin conversion. El repositorio tiene 0 descargas y 0 likes, y la model card no documenta validacion de calidad ni pruebas de regresion frente al modelo base.
- La fecha de creacion del repositorio (2026-12-25) y la ausencia de pipeline declarado sugieren un proyecto experimental; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caseyallard/Qwen2.5-Coder-1.5B-Instruct-uor-r4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Arquitectura nativa .uorlh2 del mismo autor: https://huggingface.co/caseyallard/uor-r4-t7-s3-uorlh2
