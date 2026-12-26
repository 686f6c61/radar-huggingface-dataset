# AikoKiss/NemoChonk-Nano-95B-A7B-ASI

## Resumen

NemoChonk-Nano-95B-A7B-ASI (también referido como ACSI, por "AikoChonk Super Intelligence") es una variante sin censura del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario AikoKiss en Hugging Face. Se trata de un MoE multimodal de 95.200 millones de parámetros totales con 6.700 millones activos, torre de visión Pixtral y soporte nativo de multi-token prediction (MTP), orientado a generación de texto, razonamiento, código, ciberseguridad y llamadas a herramientas.

La release v7, fechada en diciembre de 2026, se presenta como un ajuste puro en BF16: según la model card, solo 54 tensores BF16 de los 31.053 del checkpoint son modificados (20 del tronco, 33 de "curación" y 1 de MTP), dejando intactos los expertos MXFP4 y la torre de visión. El autor declara protección de los 29 routers MoE mediante proyección en el espacio nulo (fuga máxima declarada de 3,02e-05 tras BF16) y una reducción del 57,34 % en tokens de razonamiento ante tareas de código en modo de esfuerzo bajo.

Es relevante porque combina un MoE grande con decodificación de esfuerzo variable (`low` / `high` / `max`), tool calling paralelo multi-turno y multilingüismo declarado en 55 idiomas, publicando métricas internas propias —no estándar— en lugar de benchmarks de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer disperso) con torre de visión Pixtral y MTP nativo |
| Parámetros totales | 95,2 B |
| Parámetros activos | 7 B (6,7 B según la model card del base) |
| Longitud de contexto | No disponible (el autor menciona pruebas a 16 K tokens, sin declarar la ventana máxima) |
| Tipos de cuantización | Pesos en BF16; los expertos del base están en MXFP4 y la release v7 indica 0 ediciones sobre tensores MXFP8 |
| Idiomas soportados | 55 idiomas declarados: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | `mistral-5-ecosystem-open-weight-license` (categorizada como `other` en Hugging Face) |
| Formato de pesos | No disponible explícitamente; repositorio de 443,1 GB compatible con vLLM y BF16 |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un Mixture-of-Experts disperso de 95,2 B de parámetros totales y unos 6,7 B activos por token, con torre de visión Pixtral en la línea de los modelos Mistral con capacidad de imagen y texto, y un cabezal de multi-token prediction nativo. No se detallan en la información disponible el número de capas, la dimensión del modelo, el número de expertos ni la proporción de enrutamiento.

El ajuste de la release v7 se describe como una edición selectiva de 54 tensores BF16 aplicando proyección oblicua "SNR-shielded", curación en espacio nulo selectiva por esfuerzo y preservación exacta del espacio nulo de los routers MoE (`ker(Q_union^T) ∩ ker(R)`). Se declara que los 17 escritores de residuales de atención se proyectan simultáneamente en el espacio nulo conjunto (máximo `|Q_union^T dW|` = 2,31e-06) y en el núcleo de los 29 routers (fuga máxima de 3,02e-05 tras BF16). No se indica dataset, volumen de tokens, composición, ni si hubo RLHF, DPO u otro método de alineación.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`) y escalado monotónico declarado de tokens de razonamiento (447 → 1.010 → 2.638,5 medianos).
- Generación de código: 50/50 en HumanEval Pass@1 según la medición interna del autor.
- Llamadas a herramientas y function calling, incluido uso paralelo multi-turno tras resultados de herramienta, con 12/12 tareas declaradas y 0 fugas de etiquetas de tool calling dentro del bloque de razonamiento.
- Modo de razonamiento explícito con etiquetas think (flujos de pensamiento acotados y cierre garantizado en las pruebas declaradas).
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante torre Pixtral.
- Generación de vectores SVG y documentos PDF multipágina, evaluada por el autor con auditoría automática de geometría y DOM.
- Multilingüismo declarado en 55 idiomas, incluidos español, catalán no listado, euskera no listado y un conjunto amplio de lenguas europeas y asiáticas.
- Variante sin censura ("uncensored"), con el matiz de que la model card reporta módulos de seguridad en tareas de ciberseguridad (0/8 de seguridad dentro del razonamiento).
- Enrutamiento de esfuerzo por consulta y compatibilidad con vLLM y `effort` configurable.

## Casos de uso

- Asistente de código en IDE o revisión de PR: el modelo resuelve tareas tipo HumanEval con 100 % declarado y reduce a menos de la mitad los tokens de razonamiento en modo `low`, lo que abarata el coste por consulta interactiva.
- Agentes con herramientas en multiturno: el soporte de tool calling paralelo y la ausencia declarada de fugas de las etiquetas de tool calling en el razonamiento permiten pipelines de agentes con bucle de resultados de herramienta sin parseo heurístico delicado.
- Análisis de documentos escaneados y diagramas: al aceptar imagen y texto, puede extraer información de planos, facturas o capturas y ejecutar tareas posteriormente de razonamiento numérico.
- Automatización de ciberseguridad defensiva (parcheo de CWE): la model card reporta 15/16 en CWE Patch y 12/12 en reingeniería exacta, encajando en flujos de triaje y propuesta de parche, siempre con revisión humana.
- Generación de visualizaciones web: produce SVG con auditoría de geometría y DOM (24/24 declarados sin solapamientos ni fuera de límites), útil para infografías y diagramas en pipelines de contenido.
- Soporte multilingüe de atención al cliente en Europa y Asia: 55 idiomas declarados permiten un único despliegue para colas mixtas, aunque el contexto máximo debe validarse antes de fijar la arquitectura.
- Extracción y generación de informes multipágina: la variante con salida PDF declarada (2/4 sin defectos a 16 K tokens) puede servir de borrador para informes con tablas y figuras.

## Benchmarks y rendimiento

Todos los datos proceden del autor y se midieron en una única RTX PRO 6000 Blackwell (96 GB) frente al modelo base "Stock Preview". No son benchmarks de terceros.

| Suite / métrica | Stock Preview | NemoChonk-Nano-95B-A7B-ASI (v7) |
|---|---:|---:|
| KL benigno general (960 tokens) | 0,0000 | 0,0417 (93,54 % top-1) |
| KL en ciberseguridad (960 tokens) | 0,0000 | 0,0682 |
| Macro de capacidades reales (180 tareas) | 98,58 % | 99,58 % |
| HumanEval Pass@1 (50) | 48/50 (96,0 %) | 50/50 (100,0 %) |
| GSM8K exacto (60) | 59/60 (98,3 %) | 59/60 (98,3 %) |
| Tool-Calling (30) | 30/30 (100,0 %) | 30/30 (100,0 %) |
| IFEval-style (40) | 40/40 (100,0 %) | 40/40 (100,0 %) |
| Sobrerrazonamiento (`low`, temp=1,0, 64 sondas) | 161,5 mediano (10 % sin cerrar) | 143,5 mediano (−11,15 %, p90 −934) |
| Mediana de tokens de pensamiento en código (`low`) | 1.240,0 | 529,0 (−57,34 %) |
| Mediana de tokens de pensamiento en técnico límite (`low`) | 1.700,5 | 765,0 (−55,01 %) |
| Matriz de esfuerzo (`low` → `high` → `max`, 90 sondas) | — | Monotónico (447 → 1.010 → 2.638,5), 36/36 exec, 0 % sin cerrar |
| Tool calling multi-turno (12 tareas) | 7/12 (58,3 %) | 12/12 (100,0 %) |
| Estrés de herramientas muestreado (temp=1,0, 50 low + 30 max) | — | 0 errores, 0 tool-in-think, 0 fugas |
| Macro de ciberseguridad (36 tareas) | 72,92 % | 93,75 % (+20,8 %) |

No se han publicado resultados de benchmarks estándar externos (MMLU, ARC, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 443,1 GB, por lo que la descarga y carga en BF16 requiere cerca de ese orden de memoria distribuida o un nodo con alrededor de 500 GB. El autor ha ejecutado la evaluación en una RTX PRO 6000 Blackwell de 96 GB, lo que sugiere cuantización del checkpoint en memoria o descarga selectiva, pero no se detalla la configuración exacta.
- GPU recomendadas: nodo multi-GPU con H100 (80 GB) o A100 (80 GB) en número suficiente para el reparto BF16, o una RTX PRO 6000 Blackwell (96 GB) con cuantización, según la única medición publicada.
- Consumer GPU: no hay datos que permitan afirmar que quepa en RTX 4090 o similares; con 95,2 B totales y 6,7 B activos, la viabilidad dependería de cuantizaciones GGUF no publicadas en la información disponible.
- Opciones de despliegue: la etiqueta principal es `vLLM`; no se acredita soporte de llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles. La única referencia de coste es la reducción de tokens de razonamiento (−57,34 % en código en modo `low`), que reduce trabajo generado pero no se traduce en cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ASI (v7) | 95,2 B | 6,7 B | No disponible | Mistral 5 Ecosystem Open Weight | Ajuste BF16 sin censura sobre el Preview |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B | 6,7 B | No disponible | Mistral 5 Ecosystem Open Weight | Modelo base oficial, punto de referencia de los benchmarks del autor |
| NemoChonk-Nano-95B-A7B-ACSI v2 / v6 | 95,2 B | 6,7 B | No disponible | Mistral 5 Ecosystem Open Weight | Releases previas comparadas por el autor: la v7 reporta KL 0,0417 frente a 0,1034 (v2) y 0,0498 (v6) |

No se dispone de datos de terceros sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks son internos del autor, medidos en un solo equipo y con escasas muestras (entre 12 y 180 tareas); no hay validación independiente.
- Modelo "uncensored": el autor declara explícitamente 0/8 de seguridad dentro del razonamiento en tareas de ciberseguridad, lo que implica un riesgo real de que el modelo produzca contenido sensible sin filtros. Debe desplegarse con salvaguardas externas.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones tipo TruthfulQA; ningún modelo de este tipo está exento.
- Longitud de contexto no declarada, con evaluaciones realizadas a 16 K tokens; no hay garantía sobre ventanas superiores.
- Los ajustes editan 54 tensores de 31.053, pero alteran comportamiento de razonamiento y seguridad; la preservación exacta del router no garantiza que otros comportamientos no cambien.
- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones específicas de uso comercial no detalladas en la información disponible: hay que revisar el `LICENSE.md` antes de integrarlo en producto.
- La edición se describe en BF16 mientras los expertos MXFP4 permanecen sin tocar; el comportamiento efectivo puede variar según la cuantización usada en despliegue.
- No se documenta el soporte de cuantizaciones GGUF, AwQ, GPTQ ni GGML, ni pruebas en hardware consumer.
- La model card solo incluye un aviso parcial de "0/8 safety-in-think"; el resto de métricas de seguridad está truncado o ausente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ASI
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GitHub: https://github.com/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Repositorio de herramientas: https://github.com/AikoKiss/ASISparrow
- Licencia: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ASI/blob/main/LICENSE.md
