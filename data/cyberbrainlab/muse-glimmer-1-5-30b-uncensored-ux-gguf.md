# CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF es una cuantización GGUF de un modelo de lenguaje de 30.000 millones de parámetros derivado de Muse-Glimmer-1.5-30B, publicado por el usuario CyberBrainLab sobre el modelo intermedio sin censura de zaakirio. El modelo original pertenece a la familia Muse-Glimmer de meta-models y está orientado principalmente a tareas de generación de código, con soporte de entrada de imagen mediante un proyector multimodal (mmproj) y decodificación especulativa opcional mediante un borrador DFlash.

La contribución concreta de este repositorio es la cuantización: aplica el esquema de tipos de tensor de Unsloth (UD-Q8_K_XL) adaptado a Muse Glimmer 1.0, manteniendo en BF16 los embeddings, la salida y las proyecciones K/V de las 52 capas de atención, y cuantizando el resto en Q8_0 con normas en F32. El resultado ocupa 32,3 GB y está pensado para entornos con 48 GB de VRAM (por ejemplo, dos GPU de 24 GB).

Es relevante ahora porque cubre un hueco de oferta para despliegues de un modelo de 30B en configuraciones de 32-48 GB de VRAM con llama.cpp, un rango de memoria intermedio que suele quedar mal servido por cuantizaciones demasiado agresivas o demasiado grandes. El modelo base incorpora además un proceso de "uncensoring" mediante Heretic, lo que reduce las barreras de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer, 52 capas de atención); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_K_XL (esquema UX): token_embd y output en BF16, attn_k y attn_v en BF16 en las 52 capas, resto de pesos en Q8_0, normas en F32. Sin imatrix |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (32,3 GB); mmproj GGUF Q8_0 (2,06 GB) y borrador DFlash INT4-Q4_K (1,88 GB) como archivos opcionales separados |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un transformer de 30B con 52 capas de atención, según la tabla de tipos de tensor del repositorio. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Sí se documentan dos componentes técnicos relevantes para la inferencia. Por un lado, el modelo admite entrada de imagen mediante un proyector multimodal separado (mmproj en Q8_0, 2,06 GB, publicado por Unsloth). Por otro, soporta decodificación especulativa con un modelo borrador DFlash en INT4-Q4_K (1,88 GB, publicado por Meta), que acelera la generación al proponer tokens que el modelo principal verifica en paralelo. La cuantización propiamente dicha se realizó con llama.cpp y conserva en BF16 las proyecciones K y V de todas las capas, una decisión de diseño orientada a preservar la fidelidad de la atención.

El autor reporta una comparación frente al modelo fuente en BF16 medida sobre un texto privado de validación: 99,19 % de acuerdo en Top-1 y una KLD media de 0,00078. El propio autor aclara que no reclama mejor calidad que otros archivos Q8.

## Capacidades

- Generación de texto y código: el autor indica que el modelo está orientado al coding.
- Entrada multimodal de imagen mediante el mmproj opcional (Q8_0, 2,06 GB).
- Decodificación especulativa mediante el borrador DFlash opcional (INT4-Q4_K, 1,88 GB).
- Multilingüe limitado a inglés y japonés; el autor advierte que el japonés es "débil".
- Modelo "uncensored": el proceso de eliminación de barreras de seguridad se realizó con la herramienta Heretic sobre el modelo de zaakirio.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local sobre dos GPU de 24 GB: el archivo Q8_K_XL de 32,3 GB cabe en 48 GB de VRAM (por ejemplo, RTX 3090 Ti + RTX 3090, configuración en la que el autor lo probó) y ofrece una cuantización de alta fidelidad para autocompletado, generación de funciones y revisión de código sin depender de API externas.
- Generación de código acelerada con decodificación especulativa: cargando el borrador DFlash INT4-Q4_K (1,88 GB) junto al modelo principal se reduce la latencia por token en tareas de generación larga, útil en bucles de edición de código o en pipelines de CI/CD que necesitan respuestas rápidas.
- Análisis de capturas y diagramas técnicos: con el mmproj Q8_0 (2,06 GB) el modelo puede recibir imágenes, lo que permite describir diagramas de arquitectura, leer errores en capturas de pantalla o interpretar bocetos de interfaz en un flujo de desarrollo.
- Investigación sobre modelos sin censura: el modelo sirve para estudiar el efecto de la eliminación de barreras de seguridad (Heretic) en el comportamiento del modelo, comparando respuestas frente al Muse-Glimmer-1.5-30B original en tareas sensibles.
- Evaluación de cuantizaciones GGUF: el repositorio documenta Top-1 y KLD frente al BF16, lo que lo convierte en un caso de referencia para medir el impacto de esquemas Q8_K_XL con capas de atención en BF16.
- Despliegue en servidores con 48 GB de VRAM para cargas de código en inglés: al estar el modelo orientado al coding y con buen rendimiento en inglés, encaja en equipos de desarrollo que quieran un asistente de código privado con llama.cpp.
- Procesamiento de documentación técnica en inglés y japonés: aunque el autor señala que el japonés es débil, el modelo puede usarse para tareas auxiliares de traducción o resumen en ese par de idiomas con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la comparación de la cuantización frente al modelo BF16 fuente:

| Metrica | Valor |
|---|---|
| Acuerdo Top-1 frente a BF16 | 99,19 % |
| KLD media frente a BF16 | 0,00078 |

Medido sobre un único texto privado de validación; el autor no reclama mejor calidad que otros archivos Q8.

## Requisitos de hardware

- VRAM recomendada: 48 GB (el autor sugiere 2 × 24 GB). El archivo principal ocupa 32,3 GB; con mmproj (2,06 GB) y DFlash (1,88 GB) el total es de aproximadamente 36,2 GB más la caché KV.
- GPU probadas: RTX 3090 Ti + RTX 3090 (configuración de referencia del autor).
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de 24 GB cada una; no cabe en una única GPU de consumo de 24 GB con Q8_K_XL.
- Opciones de despliegue: llama.cpp (herramienta con la que se generó la cuantización); el formato GGUF es compatible con el ecosistema llama.cpp y Ollama, aunque no se documenta compatibilidad explícita con vLLM o TGI.
- Latencia y throughput: no disponibles. Se menciona que el borrador DFlash acelera la generación mediante decodificación especulativa, pero sin cifras.
- Planificada una variante UZ-Q4_K_XL para entornos de 32 GB de VRAM, aún no publicada en el momento de la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF (este) | 30B | No disponible | GGUF Q8_K_XL, 32,3 GB | Apache 2.0 | Cuantización UX de la versión sin censura de zaakirio; orientado a coding; inglés y japonés |
| zaakirio/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | Pesos del modelo base (formato no disponible) | Apache 2.0 (según el repositorio) | Modelo intermedio sin censura mediante Heretic; sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | No disponible | Apache 2.0 (según license_link del modelo base) | Modelo original con barreras de seguridad |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | No disponible | GGUF (incluye mmproj Q8_0) | Apache 2.0 (según el repositorio base) | Cuantizaciones de referencia de Unsloth; el esquema UD-Q8_K_XL de la versión 1.0 sirvió de base para el layout UX |

## Limitaciones y advertencias

- Modelo sin censura: el proceso con Heretic reduce las barreras de seguridad, por lo que puede producir contenido que el modelo original rechazaría. El autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como cualquier LLM de 30B, puede generar información incorrecta con apariencia de certeza.
- Idioma: cobertura limitada a inglés y japonés, y el propio autor advierte que el rendimiento en japonés es débil. No hay datos sobre otros idiomas.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que dificulta planificar cargas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base enlaza a la licencia de meta-models; conviene verificar las condiciones del modelo original antes de un despliegue comercial.
- Cuantización: la evaluación de fidelidad (Top-1 y KLD) se hizo sobre un único texto privado, por lo que no es una medida representativa de todos los dominios; el autor no reclama mejor calidad que otros archivos Q8.
- Hardware: el archivo Q8_K_XL requiere 48 GB de VRAM recomendados; en 32 GB hay que esperar la variante UZ-Q4_K_XL, aún no publicada.
- Repositorio: 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado; el soporte de tool calling, agentes y modo de razonamiento no está documentado.
- Componentes opcionales: mmproj y DFlash no están incluidos en el repositorio y deben descargarse de los enlaces de Unsloth y Meta respectivamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF
- Modelo base sin censura: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- mmproj Q8_0 (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/blob/main/mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf
- Borrador DFlash INT4-Q4_K (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
