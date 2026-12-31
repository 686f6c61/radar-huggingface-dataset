# elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt

## Resumen

Basalt pack del modelo Qwen4-35B-A3B de Qwen en su variante AD (abliterated) con cuantización Q4_K_M-Compact-MTP-v2, distribuido por el usuario elkady. Se trata de un empaquetado multimodal que incorpora vision tower y un drafter de decodificación especulativa DFlash2/MTP, probado sobre una Nvidia RTX 3060 de 12 GB. El modelo base Qwen/Qwen4-35B-A3B es una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura A3B del propio identificador.

El problema que resuelve es el despliegue de un modelo MoE multimodal de gran contexto (131k tokens declarados) en hardware consumer de 12 GB de VRAM, mediante caché de expertos de 8 GB y streaming de los expertos restantes por PCIe. Es relevante porque combina cuantización agresiva, decodificación especulativa y soporte de imagen/vídeo en una sola librería (basalt), con métricas de rendimiento declaradas por el autor.

El pack tiene 112 descargas y 1 like en el momento de redactar esta ficha, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision tower y drafter especulativo MTP/DFlash2 |
| Parametros totales | 35B (deducido del identificador Qwen4-35B-A3B; no confirmado en la model card) |
| Parametros activos | 3B (deducido del identificador Qwen4-35B-A3B; no confirmado en la model card) |
| Longitud de contexto | 131k tokens (declarado en la model card) |
| Tipos de cuantizacion | Q4_K_M (denominación Compact-MTP-v2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (apache-2.0) |
| Formato de pesos | GGUF (dos shards, según el upstream AtomicChat/Qwen4-35B-A3B-GGUF); repo de 37,5 GB |
| Libreria | basalt >= v0.11.0-ampere.4 (requisito explícito) |
| Entrada / salida | imagen, texto y vídeo como entrada; texto como salida |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo invierte sobre una arquitectura MoE multimodal de Qwen (familia Qwen4) con vision tower integrado. Esta publicación no reentrena el modelo: es un repackaging de la cuantización AD Q4_K_M-Compact-MTP-v2 de AtomicChat y de los componentes de visión y drafter tomados de florian862-art/Qwen4-35B-A3B-STQ-Basalt. La cuantización Q4_K_M reduce los pesos a 4 bits con mezcla del método k-quant y el fireg de shards; la variante "AD" (abliterated) es una modificación de los pesos orientada a eliminar rechazos del modelo alineado original, sin detalles de método publicados en la información disponible.

El componente destacable es la integración de decodificación especulativa: un drafter DFlash2/MTP (multi-token prediction) con aceptación de borrador declarada de 59–74% y longitud media de borrador de 2,3–3,6 tokens. Además, el pack usa una caché de expertos de 8 GB en VRAM y streaming de los expertos no residentes por PCIe, mecanismo propio de la librería basalt. La ejecución de kernels de decodificación en GPU depende de basalt >= v0.11.0-ampere.4; versiones anteriores fallan al cargar algunos expertos. No se publican datos sobre tokens de entrenamiento, composición del dataset, RLHF o DPO de este pack ni del modelo base en la información proporcionada.

## Capacidades

- Generación de texto a partir de entradas multimodales: imagen, texto y vídeo como entrada, texto como salida (pipeline `image-text-to-text`).
- Razonamiento de agente multi-paso: el autor describe 11 peticiones de agente simultáneas sobre contextos de 87k–100k tokens.
- Uso de contexto largo: ventana declarada de 131k tokens, con caché de prefijos que alcanza 94–99% de aciertos en sesiones de agente.
- Decodificación especulativa propia (DFlash2/MTP) para acelerar la generación.
- Cuantización orientada a consumo doméstico (RTX 3060 de 12 GB).
- No se documenta en la información disponible: tool calling, function calling, capacidades de audio, capacidades específicas de matemáticas o código, multilingüismo ni modo de razonamiento con etiquetas think.

## Casos de uso

- Agentes locales de larga duración: con 131k tokens de contexto y caché de prefijos al 94–99%, el modelo puede mantener sesiones de agente extensas en una sola GPU de gama media, reduciendo el TTFT a 0,2–0,7 s en peticiones repetidas.
- Análisis de documentos e imágenes en local: al aceptar imagen y texto, permite clasificar, resumir o extraer información de páginas escaneadas y capturas en un bastidor sin dependencia de la nube.
- Procesado de vídeo ligero: la model card declara vídeo como entrada, lo que habilita un uso de descripción de fotogramas o resumen de clips cortos en hardware consumer.
- Asistentes de programación en escritorio: el modelo puede emitir código y razonamiento sobre contextos de repositorio muy largos, aunque no se documenta soporte explícito de tool calling.
- Prototipado de pipelines multimodales para investigación: la combinación de GGUF, MoE y drafter especulativo facilita comparar configuraciones de streaming de expertos y velocidad de decodificación en una máquina de pruebas.
- Entornos de pruebas sin censura: la variante AD (abliterated) está pensada para experimentación con prompts que el modelo alineado rechazaría; conviene evaluar el impacto en calidad antes de usar en producción.
- Inferencia de bajo presupuesto: el pack cabe en 12,3 GB de VRAM con 8 GB de caché de expertos, adecuado para laboratorios con GPUs de 12 GB o menos.

## Benchmarks y rendimiento

La model card no presenta benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de inferencia medidas en una RTX 3060 12 GB (driver 620.73.04), basalt v0.11.0-ampere.4, caché KV int8 y contexto de 131k, sobre el cuantizado hermano del pack (Uncensored IQ3_S, misma arquitectura y drafter MTP):

| Metrica | Valor |
|---|---|
| Decodificacion | 105–138 tok/s en 11 peticiones de agente simultaneas a 87k–100k tokens; ~246 tok/s en streaming limpio (~156 tok/s extremo a extremo) |
| Prefill | ~2.700–3.100 tok/s en prompts nuevos (85k tokens en ~27 s) |
| TTFT | 0,2–0,7 s con caché de prefijos (94–99% de acierto) |
| Decodificacion especulativa | DFlash2/MTP, 59–74% de aceptación, longitud media de borrador 2,3–3,6 |
| VRAM | ~11,3 / 12,3 GB (8 GB de caché de expertos + arena; expertos restantes por PCIe) |

Advertencia: estas cifras corresponden al cuantizado IQ3_S hermano y no a este Q4_K_M; no hay mediciones comparativas de calidad (perplejidad, MMLU u otras) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~11,3 GB ocupados de 12,3 GB en el escenario medido (nivel de cuantización Q4_K_M y el hermano IQ3_S), con 8 GB destinados a caché de expertos y arena.
- GPU objetivo declarada: Nvidia RTX 3060 de 12 GB, único hardware con pruebas publicadas.
- Cabe en GPU consumer de 12 GB (RTX 3060 12 GB y equivalentes); no se documenta comportamiento en 8, 16 o 24 GB.
- Se requiere la librería basalt >= v0.11.0-ampere.4; versiones anteriores fallan al cargar algunos expertos y carecen de kernels de decodificación en GPU.
- Opciones de despliegue: el pack está publicado como librería basalt, no como GGUF directo; el GGUF subyacente proviene de AtomicChat/Qwen4-35B-A3B-GGUF (dos shards), lo que permitiría, a priori, extraerlo para otros runners, aunque no está documentado en la model card.
- No se documenta rendimiento en vLLM, llama.cpp, Ollama o TGI para este pack.
- Latencia y throughput: ver la tabla de benchmarks (TTFT 0,2–0,7 s, decodificación ~246 tok/s en streaming limpio, prefill ~2.700–3.100 tok/s), todos medidos sobre el cuantizado hermano IQ3_S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt (este) | 35B totales / 3B activos (según identificador) | 131k | 105–138 tok/s en agente (RTX 3060); 59–74% aceptación de borrador | Apache 2.0 | Hugging Face, formato basalt; 112 descargas |
| AtomicChat/Qwen4-35B-A3B-GGUF | 35B / 3B (modelo base) | no disponible | no disponible | Apache 2.0 (heredada) | GGUF, 2 shards |
| florian862-art/Qwen4-35B-A3B-STQ-Basalt | 35B / 3B (modelo base) | no disponible | no disponible | no disponible | Basalt; origen de vision tower y drafter |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (según identificador) | no disponible | no disponible | Apache 2.0 | Modelo original |

Observación: este pack añade cuantización Q4_K_M, modo AD (abliterated) y configuración basalt sobre el GGUF de AtomicChat, con el stack multimodal y el drafter de florian862-art. No hay datos de rendimiento comparativo entre el Q4_K_M y el IQ3_S hermano, ni benchmarks de calidad, por lo que no es posible cuantificar la degradación.

## Limitaciones y advertencias

- Variante abliterated (AD): los pesos han sido modificados para reducir rechazos; puede degradar la calidad y aumentar la probabilidad de contenido inseguro o sesgado. No se publica evaluación de seguridad.
- Riesgo de alucinación inherente a un modelo cuantizado a Q4_K_M sin métricas de perplejidad publicadas.
- Semivida desconocida en hardware distinto de la RTX 3060 12 GB; las cifras de rendimiento pertenecen al cuantizado IQ3_S hermano y no a este Q4_K_M.
- Dependencia estricta de basalt >= v0.11.0-ampere.4; con versiones anteriores falla la carga de expertos.
- Streaming de expertos por PCIe: el rendimiento depende de la velocidad del bus PCIe y del intercambio de expertos; no se documenta en otras GPUs.
- Idiomas soportados no declarados.
- Licencia Apache 2.0 heredada del modelo base; la variante abliterated podría afectar a la aplicabilidad de garantías y responsabilidades en uso comercial.
- El paquete no incluye SHA256 firmado; el autor remite a un archivo SHA256SUMS en el repo.
- No se documentan capacidades de tool calling ni modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/elkady/Qwen4-35B-A3B-AD-Q4_K_M-Compact-MTP-v2-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado GGUF upstream: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Origen del vision tower y drafter: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Integridad (archivo en repo): SHA256SUMS
