# hibanon/edama-petit-0.1-webgpu-ptq1_0

## Resumen

edama-petit-0.1-webgpu-ptq1_0 es una versión cuantizada y estructuralmente podada del modelo híbrido MoE japonés third-intelligence/edama-petit-0.1-31b-a3b, publicada por el usuario hibanon. Su objetivo es llevar un modelo de 31.200 millones de parámetros (unos 62 GB en BF16) a un único archivo GGUF de 4,22 GB (3,93 GiB) que pueda ejecutarse íntegramente en el navegador de un PC mediante WebGPU y la librería wllama, sin costes de inferencia en servidor.

La arquitectura conserva el esquema Nemotron-H híbrido de 52 capas del modelo base: 23 capas Mamba-2, 23 capas MoE y 6 capas de atención GQA. Los expertos enrutados se han podado de 128×1856 a 96×1152 (top_k = 6, anchura compartida de 3712) y se han cuantizado en formato ternario PTQ1_0 (tipo GGML 143, 28 bytes por cada 128 pesos, 1,75 bits por peso efectivos con escalas FP16), mientras que el resto de componentes usa Q4_0, Q5_0, Q8_0 o F32.

Es relevante porque demuestra una ruta práctica para ejecutar modelos MoE de gran tamaño en el cliente (GPU de consumo vía navegador) combinando poda estructural, destilación con conciencia de cuantización (QAD) y cuantización mixta agresiva, con soporte de conversación en japonés e inglés. Se trata de una publicación experimental con 0 descargas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Nemotron-H (52 capas: 23 Mamba-2 + 23 MoE + 6 GQA) |
| Parametros totales | 15.521.934.944 (metadatos del Hub para los pesos del GGUF); el modelo base declara 31b |
| Parametros activos | top_k = 6 sobre 96 expertos enrutados por capa (anchura de experto 1152; shared width 3712) |
| Longitud de contexto | 4096 tokens en el ejemplo de uso (n_ctx = 4096); máximo nativo no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (tipo GGML 143) en expertos MoE enrutados; Q5_0 en expertos compartidos y atención GQA; Q4_0 en SSM Mamba-2 y embeddings; Q8_0 en lm_head; F32 en normas y router; sin tensores Q2_0 |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 (con LICENSE y NOTICE en el repositorio) |
| Formato de pesos | GGUF v3 (archivo único de 4.219.677.248 bytes / 4,22 GB; SHA-256 d035abd142d2ecf895bbdcfd15bffc3ff2965ee26b6730e69194f02635a40cdd) |

## Arquitectura y entrenamiento

El modelo parte de third-intelligence/edama-petit-0.1-31b-a3b, un MoE híbrido de 52 capas que combina 23 capas Mamba-2 (SSM), 23 capas de mezcla de expertos y 6 capas de atención con GQA (32 cabezas y 2 de KV), con vocabulario de 65.280 tokens basado en BPE de nivel de byte al estilo StarCoder y normalización NFC.

El proceso de compresión consta de poda estructural del MoE enrutado (de 128×1856 a 96×1152, manteniendo top_k = 6 y una anchura compartida de 3712), destilación de logits y estados ocultos desde el modelo profesor de 31B con conciencia de cuantización (QAD) y un ajuste adicional orientado a conversaciones de turnos cortos (Step 5A). La cuantización es mixta y se aplica sobre los 401 tensores del GGUF: los expertos enrutados usan PTQ1_0 ternario con bloques de 128 pesos en 28 bytes, mientras que las capas más sensibles (atención, expertos compartidos, SSM) se mantienen en Q4_0 y Q5_0 para preservar el seguimiento de contexto y el tono del idioma. No se menciona el número de tokens de entrenamiento ni si hubo RLHF o DPO, por lo que esos datos no están disponibles.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con énfasis en naturalidad del japonés (tono, ritmo de respuesta y supresión de erratas según el autor).
- Razonamiento de múltiples pasos dentro de la ventana de contexto configurada (4096 tokens en el ejemplo recomendado).
- Modo de razonamiento mediante etiquetas think: el formato de chat exige incluir etiquetas think vacías en los turnos previos del asistente y detener el prefijo de generación justo después de la etiqueta de cierre.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de visión ni audio.
- Diseño sin personaje fijado en los pesos: el rol y el tono se controlan mediante prompt de sistema.
- Compatible con el pipeline text-generation y con endpoints_compatible según los metadatos del Hub.

## Casos de uso

- Chat conversacional en navegador de escritorio: el modelo carga un único GGUF de 4,22 GB mediante WebGPU y wllama 4.1.0 (compilación parcheada), permitiendo conversaciones en japonés sin servidor ni coste de inferencia ($0 según el autor).
- Asistentes integrados en aplicaciones web sin backend: al ejecutarse en el cliente, la inferencia se hace local en la GPU del usuario y solo requiere servidores estáticos con los encabezados COOP/COEP.
- Prototipado rápido de asistentes con roles dinámicos: al no haber un personaje fijado en los pesos, se pueden probar distintos tonos y personalidades con cambios en el prompt de sistema y los parámetros de muestreo recomendados (temp 0,45, top_k 24, top_p 0,88).
- Demo offline con caché en OPFS: el modelo se descarga por rangos HTTP (206 Partial Content) y se guarda en el almacenamiento del navegador, permitiendo reutilizar los pesos en sesiones posteriores con un nombre de archivo inmutable o una URL fijada a un commit.
- Evaluación de técnicas de compresión de MoE: sirve como caso de estudio reproducible de poda estructural + QAD + cuantización ternaria para investigadores que quieran replicar el proceso sobre otros modelos híbridos.
- Generación de texto de turnos cortos con baja latencia esperada: el ajuste Step 5A está orientado a intercambios breves, encajando en interfaces de chat con respuestas de hasta ~96 tokens (nPredict 96 en el ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 4,22 GB (3,93 GiB) y el autor advierte de que el uso real de memoria en inferencia supera el tamaño del archivo; no se proporciona una cifra concreta.
- GPU compatibles: PC con navegador WebGPU que soporte la extensión shader-f16 (Chrome, Edge, Safari de escritorio 26 o superior). No hay lista de modelos de GPU concretos.
- No cabe en dispositivos móviles: iOS Safari queda descartado por los límites de memoria por pestaña (Jetsam).
- Almacenamiento: se requiere espacio libre suficiente en el almacenamiento del navegador para cachear los 4,22 GB.
- Requisitos de entorno: HTTPS o localhost con SharedArrayBuffer y los encabezados Cross-Origin-Opener-Policy: same-origin y Cross-Origin-Embedder-Policy: require-corp.
- Despliegue: wllama 4.1.0 parcheado (rama feat/webgpu-ptq1_0-q2_0 de hibalos/wllama, commit 7456305023cbc8a184f8f0086ac209892243f89b) o su compilación compat para Safari; los artefactos de GitHub Actions caducan a los 30 días, por lo que la reproducción a largo plazo requiere ejecutar el flujo de trabajo .github/workflows/build-wllama-ptq1_0.yml.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución |
|---|---|---|---|---|
| edama-petit-0.1-webgpu-ptq1_0 | 15.521.934.944 en el GGUF (base 31B, MoE con top_k 6) | 4096 en el ejemplo de uso | Apache-2.0 | Navegador WebGPU con wllama parcheado |
| third-intelligence/edama-petit-0.1-31b-a3b | 31B totales, MoE (≈62 GB BF16) | No disponible | No disponible en esta ficha | Servidor o GPU con cuantización estándar |
| Otros modelos GGUF para wllama | No disponible | No disponible | No disponible | Navegador WebGPU con wllama oficial |

No se dispone en la información proporcionada de datos de rendimiento de los modelos alternativos, ni de cifras de comparación con modelos del mismo tamaño fuera de la familia edama-petit.

## Limitaciones y advertencias

- Contenido adulto: los datos de ajuste adicional (Step 5A) incluyen conversaciones para adultos y el modelo puede generar contenido sexual o inapropiado; no está garantizada la seguridad para todos los públicos y el autor recomienda controlar la salida y evaluar la seguridad según el uso.
- Estado de investigación: es una vista previa experimental sin validación exhaustiva de seguridad ni de factualidad, no apta como está para producción comercial sin evaluación previa.
- Requiere una compilación parcheada: el wllama 4.1.0 oficial no incluye el kernel MUL_MAT_ID necesario para PTQ1_0 en WebGPU, por lo que la inferencia en navegador no funciona con la versión estándar.
- Idiosincrasia del formato de prompt: los turnos previos del asistente deben incluir etiquetas think vacías y el prefijo de generación debe detenerse justo tras la etiqueta de cierre; si no se respeta, se degradan los límites de token en japonés, inglés y números.
- Riesgo de tokens de bytes UTF-8 incompletos: el vocabulario de 65.280 tokens contiene 1.040 identificadores que no son UTF-8 válidos por sí solos y pueden producir fragmentos de caracteres; el autor sugiere aplicar logit_bias de -100 sobre ellos.
- Alucinación: al ser un modelo fuertemente comprimido y podado, no se han publicado evaluaciones de factualidad; conviene limitar su uso a tareas conversacionales.
- Idiomas limitados a japonés e inglés; no hay datos sobre otros idiomas.
- Caché del navegador: wllama no revalida ETag ni SHA-256 por URL, por lo que conviene usar nombres de archivo inmutables o URL fijadas a commit para evitar versiones obsoletas en caché.
- Los pesos en caché no garantizan una aplicación completamente offline.
- Contexto: no se documenta la longitud máxima nativa; el ejemplo recomendado usa 4096 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/hibanon/edama-petit-0.1-webgpu-ptq1_0
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- wllama parcheado (rama feat/webgpu-ptq1_0-q2_0): https://github.com/hibalos/wllama/tree/feat/webgpu-ptq1_0-q2_0
- Flujo de trabajo de compilación: https://github.com/hibalos/wllama/blob/7456305023cbc8a184f8f0086ac209892243f89b/.github/workflows/build-wllama-ptq1_0.yml
