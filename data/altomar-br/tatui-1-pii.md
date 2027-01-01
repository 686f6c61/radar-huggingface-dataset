# altomar-br/tatui-1-pii

## Resumen

Tatuí-1 (`altomar-br/tatui-1-pii`) es un detector de PII (información personal identificable) híbrido desarrollado por Altomar, orientado a portugués (pt-BR) y español de América Latina. Resuelve el problema de la detección y el enmascarado reversible de datos personales en textos reales —documentos, registros administrativos y mensajes de aplicación— con una ventana de contexto de 4.096/8.192 tokens.

La arquitectura combina un encoder `ModernBERT-small` de 22 capas (`H=384`, 6 cabezas, FFN 1.152) con una cabeza de etiquetado `BIOES + Linear-Chain CRF` y una capa de validadores determinísticos para documentos nacionales (CPF, CNPJ, CURP, CUIT, RUT, CEP, teléfonos, etc.). El modelo tiene 57,9 millones de parámetros y se distribuye cuantizado en `Q8_0`, con un repositorio de 0,1 GB (63,81 MB en disco).

Su relevancia actual radica en que propone un despliegue completamente local —CPU nativa, WebAssembly de 497,6 KiB, sin GPU, sin Python y sin telemetría— y en una evaluación ciega sobre 1.699 documentos sin exclusiones, comparada con alternativas como GLiNER-PII, LiquidAI LFM2.5-350M, Desert Ant Redact y Microsoft Presidio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBERT-small` (22 capas, `H=384`, 6 cabezas, FFN 1.152) + cabeza `BIOES + Linear-Chain CRF` + validadores determinísticos |
| Parametros totales | 57.928.586 (57,9 M; los metadatos del Hub reportan 59.737.994) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 / 8.192 tokens |
| Tipos de cuantizacion | `Q8_0` (bloques de 32 valores `i8` con escala `FP16`); el tag del Hub indica 8-bit |
| Idiomas soportados | Portugues (pt-BR) y espanol de America Latina (19 paises lusofonos e hispanofonos); vocabulario `LATAM-40k` con code-switching en |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` unico; runtime `atlantico.wasm` (Rust + WebAssembly) |

## Arquitectura y entrenamiento

El modelo parte de un encoder `ModernBERT-small` de 22 capas con dimensión oculta 384, 6 cabezas de atención y FFN de 1.152, entrenado sobre un vocabulario BPE propio de 40.960 tokens (`LATAM-40k`) podado para pt-BR, es-LATAM y code-switching con inglés. Sobre las representaciones del encoder se aplica una cabeza de etiquetado en esquema `BIOES` con CRF de cadena lineal, que modela las transiciones entre etiquetas para evitar secuencias inválidas. Encima se superpone una capa de validadores determinísticos que comprueban dígitos verificadores y formatos de documentos por país.

Los validadores cubren identificadores brasileños (`CPF`, `CNPJ` numérico y alfanumérico 2026, `CNH`, `PIS/NIS`, `CNS/SUS`, `Título de Eleitor`, `OAB`, `CNJ-20`, `CEP`, placa Mercosul, `PIX`, teléfono BR), identificadores de América Latina (`CURP_MX`, `RFC_MX`, `CUIT_CUIL_AR`, `RUT_CL`, `NIT_CC_CO`, `RUC_DNI_PE`, `CI_RUT_UY`, `CI_RUC_EC`, `RUC_CI_PY`, `NIT_CI_BO`, `RIF_CI_VE`, documentos centroamericanos y teléfonos de 19 países) y entidades globales (`EMAIL`, tarjeta, `IBAN`, `IP`, `URL`, clave secreta). La información disponible no detalla el volumen de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO; tampoco se describe un proceso de preferencias, que sería atípico en una tarea de etiquetado de secuencias.

Como innovación técnica destacable, la release `Q8_0` reporta paridad exacta de tokenizer BPE entre Rust y Hugging Face (0 divergencias en 1.699 documentos), además de paridad numérica FP32 entre Rust y PyTorch (el dato aparece truncado en la información disponible). La cobertura regional se organiza en dos niveles: nivel 1 (Brasil, México, Argentina, Chile, Colombia, Perú) con benchmark ciego, entrenamiento dedicado y validadores; nivel 2 (Uruguay, Ecuador, Paraguay, Bolivia, Venezuela, República Dominicana y Centroamérica y Caribe) con validadores dedicados y capa neural es-LATAM.

## Capacidades

- Detección y enmascarado de PII con 23 rótulos en pt-BR y 18 rótulos en es-LATAM.
- Enmascarado reversible, según la model card.
- Validación determinística de documentos nacionales mediante dígitos verificadores (CPF, CNPJ, CURP, CUIT, RUT, RUC, CI, NIT, RIF, CEP, IBAN, tarjetas, etc.).
- Detección de entidades globales: `EMAIL`, `TELEFONE`, `URL`, `IP`, tarjeta de crédito, `IBAN` y claves secretas.
- Etiquetado de secuencias en esquema `BIOES` con decodificación CRF.
- Procesamiento en texto real de documentos administrativos, fiscales y mensajería de aplicación.
- Ejecución 100 % local en CPU nativa y en navegador vía WebAssembly (`atlantico.wasm`), sin telemetría.
- Soporte de code-switching pt/es con inglés en el vocabulario.
- No se documentan tool calling, function calling, capacidades de agente ni generación de texto: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Redacción de PII en flujos de atención al cliente: el modelo etiqueta y enmascara nombres, direcciones, correos y teléfonos en conversaciones multi-turno, con contexto de hasta 4.096/8.192 tokens, y permite reidentificar de forma reversible cuando el proceso autorizado lo exige.
- Conformidad con LGPD en documentos administrativos brasileños: validadores de CPF, CNPJ, CNH, PIS/NIS, CNS, CEP y placa Mercosul aportan una comprobación adicional a la salida neuronal, reduciendo falsos positivos en documentos reales.
- Cumplimiento normativo en es-LATAM: detección de CURP y RFC en México, CUIT/CUIL en Argentina, RUT en Chile, NIT/CC en Colombia y RUC/DNI en Perú sobre registros fiscales y formularios.
- Enmascarado en mensajería de aplicación: la latencia mediana de 21 ms en CPU Apple arm64 permite procesar mensajes antes de su almacenamiento o envío a terceros.
- Procesamiento en el navegador: el runtime WebAssembly de 497,6 KiB (200,9 KiB gzip, sin dependencias) permite redactar datos en formularios web del lado del cliente antes de que salgan del dispositivo.
- Despliegue on-premise en entornos sin GPU: el empaquetado `Q8_0` de 63,81 MB y el runtime en Rust encajan en equipos de escritorio y servidores modestos, sin cadena de dependencias Python.
- Preprocesamiento de corpus para investigación: los rótulos `BIOES` sobre documentos en texto real permiten filtrar y anonimizar datasets de entrenamiento antes de su publicación.
- Auditoría de salida de sistemas de IA: el modelo puede actuar como capa de verificación de contenido generado antes de exponerlo a un usuario final.

## Benchmarks y rendimiento

Evaluación ciega sobre 1.699 documentos sin exclusiones, en el paquete final `Q8_0` (63,81 MB / 60,85 MiB), ejecutando 100 % en Rust nativo (`libatlantico`) con perfil `strict`. Proporción de PII protegida:

Portugués (pt-BR, 23 rótulos):

| Sistema | Documentos reales (2.780 PII) | CVM reales (147 PII) | Mensajes de app (1.028 PII) |
|---|---|---|---|
| Tatuí-1 Q8_0 (60,85 MiB) | 98,60 % (7 vazamentos, 0,25 %) | 99,32 % (1, 0,68 %) | 99,81 % (1, 0,10 %) |
| GLiNER-PII | 49,78 % (947, 34,06 %) | 79,59 % (30, 20,41 %) | 54,77 % (408, 39,69 %) |
| LiquidAI LFM2.5-350M | 37,70 % (1.300, 46,76 %) | 50,34 % (65, 44,22 %) | 50,58 % (356, 34,63 %) |
| Desert Ant Redact | 36,87 % (1.380, 49,64 %) | 38,78 % (90, 61,22 %) | 49,90 % (450, 43,77 %) |
| Microsoft Presidio | 33,74 % (1.555, 55,94 %) | 21,09 % (103, 70,07 %) | 40,56 % (535, 52,04 %) |

Español LATAM (MX, AR, CL, CO, PE, 18 rótulos):

| Sistema | Documentos reales (2.072 PII) | Mensajes de app (867 PII) | Textos limpios intactos |
|---|---|---|---|
| Tatuí-1 Q8_0 (60,85 MiB) | 97,59 % (50 vazamentos, 2,41 %) | 97,81 % (19, 2,19 %) | 246/246 (100 %) |
| LiquidAI LFM2.5-350M | 63,27 % (693, 33,45 %) | 61,25 % (322, 37,14 %) | 124/246 (50,4 %) |
| GLiNER-PII | 60,47 % (743, 35,86 %) | 77,05 % (199, 22,95 %) | 204/246 (82,9 %) |
| Desert Ant Redact | 35,09 % (1.339, 64,62 %) | 50,63 % (427, 49,25 %) | 183/246 (74,4 %) |
| Microsoft Presidio (`es_core_news_lg`) | 34,60 % (1.198, 57,82 %) | 55,02 % (364, 41,98 %) | 77/246 (31,3 %) |

Recorte de 5 rótulos universales (`PESSOA`, `ENDERECO`, `EMAIL`, `TELEFONE`, `URL`):

| Evaluación | Tatuí-1 | GLiNER-PII | Desert Ant Redact |
|---|---|---|---|
| Eval-Real-PT (5 rótulos) | F2 = 0,9786 (`strict`) / 0,9836 (`balanced`, R = 100 %, 0 vazamentos) | F2 = 0,7753 (+20,83 pts) | F2 = 0,4977 (+48,59 pts) |
| Eval-Real-ES (5 rótulos) | F2 = 0,9846 (`strict`) | F2 = 0,7599 (+22,47 pts) | F2 = 0,4557 (+52,89 pts) |

Latencia mediana en CPU Apple arm64: 21 ms en mensajes de aplicación y 39–42 ms en documentos completos.

## Requisitos de hardware

- Inferencia en CPU: el modelo se evaluó en CPU nativa (Apple arm64) con latencia mediana de 21 ms (mensajes) y 39–42 ms (documentos completos); no requiere GPU.
- Huella en disco/memoria: 63,81 MB (60,85 MiB) para el paquete `Q8_0` en `safetensors`; 57,9 M de parámetros, lo que sitúa la inferencia en el orden de decenas de MB de memoria de trabajo, más el buffer de activaciones.
- GPU: no disponible en la información proporcionada; no se publica VRAM necesaria ni recomendaciones de A100, H100 o RTX 4090.
- GPU de consumo: no consta; el objetivo declarado del modelo es la ejecución en CPU y en navegador.
- Opciones de despliegue: runtime propietario `atlantico` (Rust, `libatlantico`) y su distribución en WebAssembly (`atlantico.wasm`, 497,6 KiB bruto / 200,9 KiB gzip, sin dependencias). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se publica latencia mediana por documento.

## Comparativa con modelos similares

| Sistema | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento pt-BR / es-LATAM (PII protegida) |
|---|---|---|---|---|---|
| Tatuí-1 (`altomar-br/tatui-1-pii`) | 57,9 M | 4.096 / 8.192 | Apache-2.0 | Hub de Hugging Face + runtime `atlantico` (Rust/WASM) | 98,60 % / 97,59 % |
| GLiNER-PII | no disponible | no disponible | no disponible | no disponible | 49,78 % / 60,47 % |
| LiquidAI LFM2.5-350M | 350 M (según la denominación publicada) | no disponible | no disponible | no disponible | 37,70 % / 63,27 % |
| Desert Ant Redact | no disponible | no disponible | no disponible | no disponible | 36,87 % / 35,09 % |
| Microsoft Presidio | no disponible | no disponible | no disponible | no disponible | 33,74 % / 34,60 % |

Nota: la comparativa recoge únicamente los datos presentes en la información proporcionada; los campos ausentes no se han completado.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo por género, etnia o variante dialectal; la cobertura de América Latina se divide en niveles y el nivel 2 no cuenta con entrenamiento dedicado del mismo grado que el nivel 1.
- Alucinación: al ser un modelo discriminativo de etiquetado no genera texto, pero sí puede etiquetar entidades inexistentes; en textos limpios el resultado es 0 falsos positivos solo en es-LATAM (246/246); no se publica una cifra equivalente para pt-BR en la información disponible.
- Limitaciones de idioma: el vocabulario está podado para pt-BR y es-LATAM con code-switching en; no hay cobertura declarada de pt-EU, es-ES u otros idiomas, por lo que el rendimiento fuera de ese ámbito no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación; no obstante, no se ofrece garantía de exactitud sobre ningún conjunto de textos, y el propio autor recomienda el perfil `strict` para minimizar fugas.
- Caveats de producción: la ausencia de telemetría y la ejecución local implican que cualquier actualización de validadores o taxonomía debe gestionarse manualmente; el runtime `atlantico` no se publica en la información disponible como compatible con herramientas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI), por lo que la integración depende de ese runtime.
- Dato truncado: la model card disponible se corta en la sección de garantías verificadas (paridad numérica FP32 Rust frente a PyTorch), de modo que no se puede confirmar su magnitud exacta.
- Tracción mínima en el Hub: 0 descargas y 0 likes en el momento de la consulta, con creación y actualización el mismo día; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altomar-br/tatui-1-pii
- Resultados consolidados RedactBench-LATAM (Q8_0): https://huggingface.co/altomar-br/tatui-1-pii/blob/main/results/redactbench-latam-q8.json
- Manifiesto de exportación (`EXPORT.json`): https://huggingface.co/altomar-br/tatui-1-pii/blob/main/EXPORT.json
- Especificación de la taxonomía (`taxonomy.json`): https://huggingface.co/altomar-br/tatui-1-pii/blob/main/taxonomy.json
