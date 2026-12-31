# hibanon/edama-petit-0.1-webgpu-ptq1_0

## Resumen

edama-petit-0.1-webgpu-ptq1_0 es una variante cuantizada y podada estructuralmente del modelo japones third-intelligence/edama-petit-0.1-31b-a3b, publicada por el usuario hibanon. Su proposito es permitir conversacion natural en japones dentro de un navegador de PC mediante WebGPU, sin servidor de inferencia dedicado. Para lograrlo, el autor parte de los 31.200 millones de parametros originales en BF16 (unos 62 GB) y reduce el modelo a un unico archivo GGUF de 4,22 GB (3,93 GiB), por debajo del umbral de division automatica de wllama 4.1.0.

La arquitectura conserva el esquema hibrido Nemotron-H de 52 capas del modelo base: 23 capas Mamba-2, 23 capas MoE y 6 capas de atencion GQA. Los expertos enrutados del MoE se podan de 128 x 1856 a 96 x 1152 con top_k = 6 y se cuantizan en formato ternario PTQ1_0 (tipo GGML 143, 28 bytes por cada 128 pesos, 1,75 bits por peso efectivos). El resto de componentes se mantiene en mayor precision: Q5_0 para expertos compartidos y atencion GQA, Q4_0 para Mamba-2 y embeddings, Q8_0 para lm_head y F32 para routers y normalizacion.

Es relevante ahora porque demuestra una via practica para ejecutar un modelo MoE de decenas de miles de millones de parametros en cliente, con inferencia a coste cero en servidor, mediante cuantizacion ternaria, destilacion con conciencia de cuantizacion (QAD) y un fork parcheado de wllama con kernel MUL_MAT_ID para WebGPU. La licencia es Apache-2.0, los idiomas declarados son japones e ingles, y las descargas registradas en el Hub son 647.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Nemotron-H: 52 capas (23 Mamba-2 SSM + 23 MoE + 6 GQA) |
| Parametros totales | 15.521.934.944 segun metadatos del Hub (modelo base: 31.2B, podado estructuralmente) |
| Parametros activos | 3B en el modelo base (A3B); en esta version no disponible el recuento activo tras el podado |
| Longitud de contexto | No especificada por el autor; el ejemplo de uso configura n_ctx = 4096 |
| Tipos de cuantizacion | PTQ1_0 ternario (type 143) para expertos MoE enrutados; Q5_0 para expertos compartidos y GQA; Q4_0 para Mamba-2 y embeddings; Q8_0 para lm_head; F32 para routers y normas |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3, archivo unico edama-petit-step5a-s2e-085-chips-n4_s28-a3-ptq1_0.gguf (4.219.677.248 bytes; SHA-256 d035abd142d2ecf895bbdcfd15bffc3ff2965ee26b6730e69194f02635a40cdd) |

## Arquitectura y entrenamiento

El modelo mantiene la estructura Nemotron-H del base, que combina capas de espacio de estados Mamba-2 con capas MoE y unas pocas capas de atencion con query grouping (32 cabezas de consulta, 2 de clave-valor). Sobre esa base se aplico una poda estructural de los expertos enrutados, de 128 x 1856 a 96 x 1152, con top_k = 6 y un ancho compartido de 3712. El vocabulario es de 65.280 tokens con tokenizador BPE tipo StarCoder y normalizacion NFC.

El proceso de compresion combina tres tecnicas: poda estructural, destilacion de profesor con conciencia de cuantizacion (QAD) y cuantizacion de precision mixta. Los 401 tensores del GGUF se reparten asi: 46 tensores PTQ1_0 para expertos MoE enrutados en 23 capas; 46 en Q5_0 para expertos compartidos; 24 en Q5_0 para las 6 capas GQA; 46 en Q4_0 para Mamba-2; 1 en Q4_0 para el embedding; 1 en Q8_0 para lm_head; y 237 en F32 para routers, normas y vectores SSM. El autor menciona una fase adicional de entrenamiento denominada Step 5A que incluye conversaciones para adultos; no se detallan volumen de tokens ni composicion del dataset.

## Capacidades

- Generacion de texto conversacional en japones e ingles, orientada a dialogos multi-turno.
- Conversacion guiada por system prompt: el autor recomienda fijar rol, tono, longitud y restricciones en el prompt de sistema.
- Modelo de instrucciones conversacional: no se documentan capacidades de razonamiento simbolico ni matematicas avanzadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a japones e ingles segun los metadatos del modelo.
- Capacidades especiales: ejecucion en navegador con WebGPU sobre wllama; no se documentan modo thinking, vision ni audio.

## Casos de uso

- Asistente conversacional en navegador sin backend: un chat estatico desplegado en Cloudflare Pages o Vite puede cargar el GGUF de 4,22 GB desde un CDN con COOP/COEP y ejecutar inferencia en la GPU del cliente, eliminando el coste de servidor.
- Demos y prototipos de personajes o agentes con system prompt: el modelo responde de forma natural en japones; sirve para validar prompts de rol, tono y restricciones antes de pasar a un modelo de mayor tamano en produccion.
- Aplicaciones educativas en japonés: practica de conversacion con respuestas cortas en un entorno sin subida de datos a servidores externos.
- Herramientas de escritorio o extension de navegador que necesitan generacion de texto offline con privacidad local, aprovechando que el archivo se cachea en almacenamiento del navegador tras la primera descarga.
- Evaluacion de cuantizacion ternaria en MoE: caso de investigacion para comparar calidad frente al base de 31.2B en BF16, usando la misma interfaz de chat.
- Pruebas de cuantizacion y de kernel WebGPU: el artefacto PPQ1_0 permite validar el kernel MUL_MAT_ID en WebGPU y compararlo con backends convencionales en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El archivo GGUF ocupa 4,22 GB (3,93 GiB), pero el autor advierte de que el consumo real en inferencia supera el tamano del archivo.
- GPU recomendadas: no disponible; la model card solo exige soporte de WebGPU y de la extension shader-f16 en el navegador.
- Compatibilidad con GPU de consumo: no se indica un modelo concreto; se pide una GPU con memoria suficiente y 6-8 GB de almacenamiento libre en el navegador para cachear el archivo.
- Despliegue: navegador de PC con WebGPU (Chrome, Edge, Safari de escritorio 26+) usando wllama 4.1.0 parcheado con el fork hibalos/wllama (rama feat/webgpu-ptq1_0-q2_0). No se mencionan vLLM, TGI ni Ollama; llama.cpp no se cita, aunque el formato GGUF es compatible en principio.
- Requisitos de entorno: HTTPS o localhost/127.0.0.1 y cabeceras Cross-Origin-Opener-Policy: same-origin y Cross-Origin-Embedder-Policy: require-corp para habilitar SharedArrayBuffer.
- Latencia y throughput: no disponibles.
- No soportado en movil: en iOS Safari el uso de memoria de pestana (Jetsam) no admite el modelo de 4,22 GB; solo PC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| edama-petit-0.1-webgpu-ptq1_0 (este) | 15,52B (metadatos Hub) | No especificada (ejemplo: 4096) | GGUF unico 4,22 GB, PTQ1_0 ternario | Apache-2.0 | Si, con wllama parcheado |
| third-intelligence/edama-petit-0.1-31b-a3b | 31,2B totales, 3B activos | No disponible | BF16, ~62 GB | Consultar modelo base (no disponible) | No (tamano excesivo) |
| Alternativas cuantizadas en Q4_0 para PC | No disponible | No disponible | GGUF | Variable | No disponible en la informacion |

## Limitaciones y advertencias

- Los datos de entrenamiento de la fase Step 5A incluyen conversaciones para adultos; el modelo puede generar contenido sexual o inapropiado y no garantiza seguridad para todos los publicos. Se recomienda control de salida y evaluacion de seguridad adicionales.
- Es una vista previa de investigacion: el autor indica que no se han hecho verificaciones exhaustivas de seguridad ni de veracidad para produccion.
- El formato PTQ1_0 (type 143) no lo soporta wllama 4.1.0 oficial de npm; sin el fork parcheado de hibalos/wllama no funciona la inferencia en WebGPU.
- Requiere servidor con cabeceras COOP/COEP correctas; sin ellas no se habilitan los hilos de wllama.
- No funciona en movil en iOS Safari por los limites de memoria de pestana.
- Idiomas cubiertos limitados a japones e ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion: no se documenta un estudio especifico; al estar cuantizado en ternario y podado estructuralmente, la calidad debe validarse frente al modelo base.
- La licencia Apache-2.0 permite uso comercial, pero las advertencias de contenido para adultos y la ausencia de evaluacion de seguridad deben tenerse en cuenta en despliegues publicos.
- Preparar el fork y los wasm (index.js, **wllama-esm.wasm**, wllama-compat.wasm) y servir cabeceras COOP/COEP anade carga operativa al despliegue.

## Enlaces

- Repositorio del modelo: https://huggingface.co/hibanon/edama-petit-0.1-webgpu-ptq1_0
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Fork de wllama con soporte PTQ1_0: https://github.com/hibalos/wllama/tree/feat/webgpu-ptq1_0-q2_0
- Workflow de construccion: https://github.com/hibalos/wllama/blob/7456305023cbc8a184f8f0086ac209892243f89b/.github/workflows/build-wllama-ptq1_0.yml
- Paper o blog del autor: no disponible
