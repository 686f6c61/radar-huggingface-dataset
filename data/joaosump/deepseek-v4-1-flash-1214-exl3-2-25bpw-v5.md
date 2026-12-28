# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v5

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v5 es una cuantización de 2,25 bits por peso (bpw) del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario joaosump. Se trata de un modelo Mixture-of-Experts (MoE) multimodal (pipeline image-text-to-text) optimizado para ejecutarse en el motor de inferencia Luma (versión 1.9.4 o superior, Linux y NVIDIA), con expertos EXL3 en el formato GGUF propio de Luma.

El objetivo de esta cuantización es reducir el espacio de memoria para que todos los expertos enrutados quepan en 56 GB de VRAM más 128 GB de RAM manteniendo un contexto de 1M de tokens. Incluye un modelo borrador (draft model) en la carpeta `dspark/`, formado por 64 de los 384 expertos originales cuantizados a 2 bits y reentrenados para la forma de muestreo de Luma, lo que habilita decodificación especulativa.

Su relevancia reciente radica en que, según los datos del autor, esta versión logra una divergencia KL de 0,079 en los 70 textos públicos de QuantMark (medida no oficial), frente a 0,098 de EXLR8 K2, 0,102 de Maya-M y 0,106 de Unsloth UD-IQ2_XXS, con 163 GB de tamaño. No obstante, la model card advierte de que la subida estaba en progreso y de que los archivos no estaban verificados en el momento de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), según tags; arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según banner y descripción del autor) |
| Tipos de cuantizacion | EXL3 2.25 bpw; expertos entre 1.5 y 3 bits por experto (1,434 expertos a 1.5 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF con expertos EXL3 dentro del layout de Luma; safetensors (según tags) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de DeepSeek (DeepSeek-V4.1-Flash-1214) con 384 expertos por capa, según se desprende de la descripción del modelo borrador que recorta 64 de 384 expertos. La cuantización aplica EXL3 en el formato GGUF propio de Luma, con anchos de bits variables por experto: 13,496 de los 15,360 expertos fueron recuantizados con nuevos anchos; 1,434 expertos permanecen a 1.5 bits, mientras que los expertos grandes conservan 2.5 o 3 bits porque concentran código y trabajo de agentes. El autor indica que sustituir 3,810 expertos de 1.5 bits por expertos de unos 2.1 bits redujo la KL un 26% a cambio de un 5% más de bytes.

El modelo borrador incluido en `dspark/` consta de 64 de 384 expertos a 2 bits, reentrenados para el esquema de muestreo de Luma; solo propone conjeturas que el modelo principal verifica, por lo que la calidad no cambia. Requiere una RTX 50 como primera GPU. Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La calibración de los 13,496 expertos nuevos enmascara cualquier token en rachas de 13 o más que aparezca en los 210 textos públicos de QuantMark; 762 de los 1,864 expertos antiguos provienen de un conjunto que comparte un 9-10% de esas rachas con textos de agentes y de sesión.

## Capacidades

- Generación de texto y razonamiento, incluyendo trabajo de agentes según los datos del autor sobre uso de expertos.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Generación de código: los expertos grandes conservan 2.5-3 bits precisamente por concentrar código y tareas de agentes.
- Soporte multi-step reasoning y uso de agentes (mencionado en los textos de evaluación del modelo).
- Capacidades multilingües (la cuantización es más cercana al original en texto multilingüe, según el autor).
- Decodificación especulativa mediante el modelo borrador incluido en `dspark/`.
- Ventana de contexto de 1M de tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con 1M de tokens de contexto permiten mantener el historial completo de sesiones o dossiers de cliente sin truncar, algo útil para soporte técnico complejo.
- Asistentes de código en producción: el modelo concentra bits en los expertos que cubren código y agentes, por lo que es adecuado para autocompletado, refactorización y generación de tests en pipelines de CI/CD, siempre que se ejecute sobre Luma.
- Agente autónomo con herramientas: la combinación de contexto largo y trabajo agéntico permite desplegar flujos multi-paso con memoria persistente, según los resultados del autor, que miden mejor fidelidad que otros cuantos en texto agéntico.
- Análisis de documentos extensos e imágenes: el pipeline image-text-to-text y los 1M de contexto permiten procesar informes, capturas de pantalla o planos junto con su documentación en una sola pasada.
- Procesamiento de logs y eventos de sistema: el autor destaca mayor fidelidad en logs de sistema que otros cuantos, lo que encaja en monitorización, análisis de incidentes y correlación de trazas.
- Investigación sobre cuantización de MoE: el repositorio sirve como referencia reproducible para estudiar particiones de bits por experto y decodificación especulativa con draft model.
- Despliegue en estaciones de trabajo con 56 GB de VRAM y 128 GB de RAM: permite ejecutar un modelo de un nivel que normalmente requiere infraestructura mayor, con lectura de expertos menos usados desde SSD cuando falta memoria.

## Benchmarks y rendimiento

Datos de divergencia KL en los 70 textos públicos de QuantMark (71,874 tokens puntuados; menor es mejor). La medición de v5 la realizó el autor en Luma y no es una entrada oficial:

| Cuantizacion | Tamano | Todos los 70 textos | Media de dominios | Codigo (7 textos) |
|---|---:|---:|---:|---:|
| v5 (este repo) | 163 GB | 0.079 | 0.070 | 0.050 |
| EXLR8 K2 | 145 GB | 0.098 | 0.090 | 0.072 |
| Maya-M | 172 GB | 0.102 | 0.095 | 0.077 |
| Unsloth UD-IQ2_XXS | 165 GB | 0.106 | 0.100 | 0.083 |
| Maya-S | 149 GB | 0.146 | 0.135 | 0.111 |
| Xylolabs 256GB | 159 GB | 0.157 | 0.145 | 0.124 |
| AtomicChat AD-IQ1_M | no disponible | no disponible | no disponible | no disponible |

Notas del autor: la concordancia top-1 frente al profesor de QuantMark es de 88,7% (media de dos colocaciones de expertos); la columna de código solo tiene 7 textos (2,284 tokens) y debe leerse como tendencia. STQ 2.25 (formato de otro motor) es un 9% más cercano en la media de dominios; v5 es mejor en texto agéntico, multilingüe y logs de sistema, STQ lo es en razonamiento, texto literario, científico, legal y prosa, y en código están a la par.

## Requisitos de hardware

- VRAM: 56 GB para que todos los expertos quepan con 1M de contexto; GPU NVIDIA de 24 GB o más como requisito mínimo.
- RAM: unos 128 GB.
- Almacenamiento: unos 375 GB de SSD rápido (171 GB de la cuantización descargada, 203 GB de tablas Engram del modelo base, 18 GB de repo según Hugging Face).
- GPU recomendadas: RTX 50 como primera GPU (necesaria para el modelo borrador `dspark/`) y una segunda tarjeta de 24 GB según la configuración de `run.sh`; con una sola GPU, primera GPU antigua o menos RAM hay que editar las primeras líneas de `run.sh`.
- Modo de memoria reducida: los expertos menos usados se leen desde SSD, con latencia mayor; Luma registra qué expertos usa cada carga y mejora su colocación en el siguiente arranque.
- Opciones de despliegue: exclusivamente Luma 1.9.4+ en Linux x86-64 con AVX2; no es compatible con ExLlamaV3, TabbyAPI ni llama.cpp (para ExLlamaV3 existe la variante v3).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | KL (todos los 70) | Licencia | Disponibilidad / motor |
|---|---:|---|---:|---|---|
| v5 (este repo) | 163 GB | 1M | 0.079 | MIT | Luma 1.9.4+ únicamente |
| EXLR8 K2 | 145 GB | no disponible | 0.098 | no disponible | ExLlamaV3 (layout propio) |
| Maya-M | 172 GB | no disponible | 0.102 | no disponible | no disponible |
| Unsloth UD-IQ2_XXS | 165 GB | no disponible | 0.106 | no disponible | llama.cpp (formato GGUF estándar) |
| STQ 2.25 | mismo orden | no disponible | 9% mejor en media de dominios | no disponible | otro formato y otro motor |

Todos los datos de KL provienen del autor o de las puntuaciones publicadas por QuantMark a fecha 2026-12-28, con cuantos de 145 a 175 GB.

## Limitaciones y advertencias

- Solo funciona en Luma 1.9.4 o superior sobre Linux x86-64 con AVX2 y GPU NVIDIA; no se puede cargar en ExLlamaV3, TabbyAPI ni llama.cpp.
- La model card indicaba "Upload in progress": los archivos no estaban verificados en el momento de publicación.
- El modelo borrador requiere una RTX 50 como primera GPU para la decodificación especulativa.
- Con menos de 56 GB de VRAM o 128 GB de RAM, los expertos menos usados se leen de SSD y la inferencia es más lenta.
- El autor declara solapamiento de calibración en 762 de los 1,864 expertos antiguos (9-10% de coincidencia en rachas con textos de agentes y de sesión de QuantMark), además del ajuste de la mezcla guiado por esos textos; las cifras de KL podrían estar optimizadas respecto a la evaluación pública.
- La medición de KL de v5 es propia y no oficial; la columna de código se basa en solo 7 textos (2,284 tokens).
- STQ 2.25 obtiene mejor media de dominios (9%), por lo que la superioridad de v5 depende del tipo de texto.
- Idiomas soportados, número de parámetros y datos de entrenamiento del modelo base no están disponibles, lo que dificulta evaluar sesgos, alucinaciones y cobertura lingüística.
- Licencia MIT heredada de la cuantización; conviene verificar la licencia y condiciones del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v5
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Luma: https://github.com/joaosump/luma
- Instalación de Luma: https://github.com/joaosump/luma#install
- Variante v3 para ExLlamaV3: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3
- Benchmark QuantMark: https://github.com/kindlingai/quantmark
- STQ 2.25 (formato alternativo): https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Apoyo al autor: https://ko-fi.com/joaosump
