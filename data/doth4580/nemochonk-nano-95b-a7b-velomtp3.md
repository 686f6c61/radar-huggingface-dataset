# doth4580/NemoChonk-Nano-95B-A7B-VeloMTP3

## Resumen

NemoChonk-Nano-95B-A7B-VeloMTP3 es un empaquetado auto-contenido del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por el usuario doth4580 sobre la base de Mistral AI. Se trata de un transformer híbrido de tipo MoE (mezcla de expertos) con 95.000 millones de parámetros totales y 7.000 millones activos, equipado con un codificador de visión Pixtral y una ventana de contexto entrenada de 1 millón de tokens.

Su relevancia radica en que incorpora, dentro de los propios shards consolidados en safetensors, un borrador especulativo MTP (multi-token prediction) de 3 derivaciones residuales denominado VeloDraft-MTP3-Nano-95B v2.1. Esto permite activar decodificación especulativa de forma automática sin necesidad de descargar un segundo repositorio ni pasar banderas adicionales, manteniendo intacta la distribución de salida del modelo original (trunk preservado al 100 %).

El pack está orientado a despliegues en hardware Blackwell (GB10) mediante el motor VeloEngine y cuantización MXFP4 en los expertos enrutados, con licencia Mistral 5 Ecosystem Open Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 40 bloques (32 Gated Delta-Product + 8 DeepSeek Sparse Attention), codificador de visión Pixtral de 30 capas y cabeza MTP de 1 capa |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1M tokens (entrenado) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados OCP), MXFP8 (escalas UE8M0 bloque-32), BF16/F32 (tensores densos y MTP) |
| Idiomas soportados | Inglés y código |
| Licencia | mistral-5-ecosystem-open-weight (etiqueta `other` en Hugging Face) |
| Formato de pesos | Safetensors consolidados (`consolidated-00001..00004-of-00004.safetensors`, 63,4 GB) |

## Arquitectura y entrenamiento

El modelo base emplea 40 bloques híbridos: 32 bloques Gated Delta-Product y 8 bloques de DeepSeek Sparse Attention, con 512 expertos enrutados MXFP4 por bloque MoE y top-10 de enrutamiento. Incluye un codificador de visión Pixtral de 30 capas con proyector de fusión espacial de parches. La ventana de contexto entrenada es de 1.000.000 de tokens.

Sobre esa base, el pack añade el módulo VeloDraft-MTP3-Nano-95B v2.1, que introduce una etapa de fusión residual de 3 derivaciones (3-Tap Residual Fusion) antes de `mtp_linear`. Durante el forward del trunk se capturan activaciones normalizadas por RMS en tres profundidades (bloque 3, bloque 21 y estado oculto final), y se concatenan proyectadas mediante `mtp_fc_3tap.weight` (`[3072, 9216]` en BF16, inicializada a cero para identidad matemática inicial). Solo se entrenaron 105,40M parámetros (19 tensores, 202 MiB); los 512 expertos MTP, los embeddings, la cabeza LM y los 40 bloques del trunk permanecieron congelados.

El entrenamiento del borrador se realizó en política pura (on-policy) con Soft-KL, generando 34.221 rollouts (46,66M tokens totales, 40,74M de tokens de asistente) sobre 5 regímenes (código, razonamiento, JSON, prosa y chat) usando plantillas Tekken v15 de chat y razonamiento. No se emplearon pesos de borradores externos ni código de entrenamiento de terceros; todo el entrenamiento se hizo con un entrenador propio en PyTorch DDP.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso (etiquetas think en las plantillas de chat).
- Generación de código en múltiples lenguajes (el modelo declara `code` como idioma soportado).
- Comprensión imagen-texto mediante el codificador de visión Pixtral y el proyector de parches.
- Decodificación especulativa nativa con 3 derivaciones (MTP de 3 taps) activada automáticamente en `TP = 1..8` con `velo_inference`.
- Verificación sin pérdida: muestreo por rechazo exacto de Leviathan a temperatura > 0 y argmax codicioso a temperatura 0.
- Razonamiento en modo extendido según la plantilla Tekken v15 de chat y razonamiento.
- Contexto de hasta 1M de tokens para documentos y conversaciones largas.

## Casos de uso

- Atención al cliente automatizada: el modelo sostiene conversaciones multiturno con hasta 1M de tokens de contexto, lo que permite conservar historiales extensos y documentación de producto sin truncar información.
- Generación de código en producción: la capacidad de código y la decodificación especulativa con MTP reducen la latencia de generación en pipelines de asistencia a programadores o revisión de código.
- Análisis de documentos e imágenes combinados: gracias al codificador Pixtral, puede procesar capturas, diagramas o facturas junto con texto para extracción y resumen estructurados.
- Procesamiento de repositorios completos: la ventana de 1M tokens permite ingestión de código de módulos enteros para tareas de refactorización, búsqueda semántica o generación de pruebas.
- Búsqueda y razonamiento sobre bases documentales largas: con razonamiento explícito y contexto masivo, es adecuado para resúmenes de actas, informes técnicos o expedientes extensos.
- Extracción estructurada y salida JSON: el entrenamiento en el régimen JSON permite generación consistente de datos estructurados en integraciones de API.
- Despliegues con throughput alto en hardware Blackwell: el pack incluye cuantización MXFP4 en los expertos y decodificación especulativa nativa, lo que encaja en servidores GB10 con `velo_inference` y tensor paralelo 1 a 8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack pesa 63,4 GB en safetensors; los expertos están cuantizados en MXFP4 (4 bits) y los tensores densos y MTP en BF16/F32. La VRAM real depende de cuánto se deje en GPU frente a offload, no disponible de forma concreta.
- GPU recomendadas: hardware Blackwell (familia GB10), según los tags del modelo y el motor VeloEngine indicado en la descripción.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: VeloEngine (`velo_inference`), con tensor paralelo `TP = 1..8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-VeloMTP3 | 95B (7B activos) | 1M | Si (Pixtral) | Mistral 5 Ecosystem Open Weight | Finetune publicado hoy (30-12-2026), 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (7B activos) | 1M | Si (Pixtral) | Mistral 5 Ecosystem Open Weight | Modelo base oficial |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El pack declara solo inglés y código como idiomas; el multilingüe fuera de esos ámbitos no está soportado.
- Licencia Mistral 5 Ecosystem Open Weight: las condiciones de uso comercial deben consultarse en `LICENSE.md`; se etiqueta como `other` en Hugging Face.
- Se trata de un finetune centrado en el borrador MTP; cualquier modificación del trunk, embeddings o cabeza LM invalida la garantía de verificación sin pérdida.
- El modelo base es un "Preview"; la calidad y los sesgos del modelo base no están documentados en la información disponible.
- Riesgo de alucinación inherente a modelos generativos de esta clase; no se documentan tasas.
- El uso de la decodificación especulativa está condicionado al motor VeloEngine y al hardware Blackwell declarado; otros motores no están documentados.
- La cuantización MXFP4 en expertos puede afectar ligeramente a la precisión frente a versiones en BF16; el autor no proporciona comparativa numérica.
- Repositorio recién publicado (descargas y likes a cero) sin comunidad que haya validado ejecuciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/NemoChonk-Nano-95B-A7B-VeloMTP3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` dentro del repositorio
